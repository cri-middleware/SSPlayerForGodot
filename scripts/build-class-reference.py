#!/usr/bin/env python3
"""Write the class reference pages from ss_player/doc_classes/*.xml.

The XML is the class reference the editor shows under Help > Search Help. Each
class becomes docs/<locale>/api/reference/<class>.md in the layout of Godot's own
class reference, the same English page in both locales. The pages are committed,
so they read on GitHub and ship in the add-on's docs/ like any other page:
scripts/build-docs.* rewrites them before building, and --check (docs.yml) fails
when the committed pages are not what the XML gives.

    scripts/build-class-reference.py          # write the pages
    scripts/build-class-reference.py --check  # compare only; exit 1 on a difference

It also fails on a cross-reference that does not resolve, an empty description,
BBCode it does not render, two headings with the same anchor on a page, a config
whose nav or llmstxt entries do not name exactly the pages written, and a link
from another page to an anchor these pages do not have.
Engine classes link to docs.godotengine.org for the Godot version in
compatibility_minimum, unchecked: CI builds the docs without the engine's XML.
"""

from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
XML_DIR = ROOT / "ss_player" / "doc_classes"
GDEXTENSION = ROOT / "misc" / "spritestudio.gdextension"
CONFIGS = {"en": ROOT / "mkdocs.yml", "ja": ROOT / "mkdocs.ja.yml"}
PAGE_DIR = "api/reference"
SECTIONS = ("Description", "Properties", "Methods", "Signals", "Enumerations", "Constants",
            "Property Descriptions", "Method Descriptions")

errors: list[str] = []


def fail(where: str, message: str) -> None:
    errors.append(f"{where}: {message}")


@dataclass
class Param:
    name: str
    type: str
    enum: str | None
    default: str | None


@dataclass
class Method:
    name: str
    qualifiers: str
    ret_type: str
    ret_enum: str | None
    params: list[Param]
    description: str


@dataclass
class Member:
    name: str
    type: str
    enum: str | None
    default: str | None
    setter: str
    getter: str
    description: str


@dataclass
class Signal:
    name: str
    params: list[Param]
    description: str


@dataclass
class Constant:
    name: str
    value: str
    enum: str | None
    bitfield: bool
    description: str


@dataclass
class Class:
    name: str
    inherits: str
    brief: str
    description: str
    methods: list[Method] = field(default_factory=list)
    members: list[Member] = field(default_factory=list)
    signals: list[Signal] = field(default_factory=list)
    constants: list[Constant] = field(default_factory=list)

    @property
    def page(self) -> str:
        return f"{self.name.lower()}.md"

    def enums(self) -> dict[str, list[Constant]]:
        out: dict[str, list[Constant]] = {}
        for c in self.constants:
            if c.enum:
                out.setdefault(c.enum, []).append(c)
        return out


def text_of(el: ET.Element | None) -> str:
    return (el.text or "") if el is not None else ""


def parse_params(el: ET.Element) -> list[Param]:
    params = sorted(el.findall("param"), key=lambda p: int(p.get("index", "0")))
    return [Param(p.get("name", ""), p.get("type", ""), p.get("enum"), p.get("default")) for p in params]


def parse_class(path: Path) -> Class:
    root = ET.parse(path).getroot()
    cls = Class(
        name=root.get("name", ""),
        inherits=root.get("inherits", ""),
        brief=text_of(root.find("brief_description")).strip(),
        description=text_of(root.find("description")),
    )
    for m in root.iterfind("methods/method"):
        ret = m.find("return")
        cls.methods.append(
            Method(
                name=m.get("name", ""),
                qualifiers=m.get("qualifiers", ""),
                ret_type=ret.get("type", "void") if ret is not None else "void",
                ret_enum=ret.get("enum") if ret is not None else None,
                params=parse_params(m),
                description=text_of(m.find("description")),
            )
        )
    for m in root.iterfind("members/member"):
        cls.members.append(
            Member(
                name=m.get("name", ""),
                type=m.get("type", ""),
                enum=m.get("enum"),
                default=m.get("default"),
                setter=m.get("setter", ""),
                getter=m.get("getter", ""),
                description=text_of(m),
            )
        )
    for s in root.iterfind("signals/signal"):
        cls.signals.append(Signal(s.get("name", ""), parse_params(s), text_of(s.find("description"))))
    for c in root.iterfind("constants/constant"):
        cls.constants.append(
            Constant(
                name=c.get("name", ""),
                value=c.get("value", ""),
                enum=c.get("enum"),
                bitfield=c.get("is_bitfield") == "true",
                description=text_of(c),
            )
        )
    return cls


def godot_docs_base() -> str:
    text = GDEXTENSION.read_text(encoding="utf-8")
    m = re.search(r'^compatibility_minimum\s*=\s*"(\d+\.\d+)', text, re.M)
    if not m:
        sys.exit(f"{GDEXTENSION.relative_to(ROOT)}: no compatibility_minimum")
    return f"https://docs.godotengine.org/en/{m.group(1)}/classes/"


_ESCAPE = str.maketrans({c: "\\" + c for c in "\\`*_[]"} | {"<": "&lt;"})


def esc(s: str) -> str:
    return s.translate(_ESCAPE)


def code(s: str) -> str:
    fence = "``" if "`" in s else "`"
    pad = " " if s.startswith("`") or s.endswith("`") else ""
    return f"{fence}{pad}{s}{pad}{fence}"


def anchor(heading: str) -> str:
    """The id both zensical (pymdownx slugify, lower case) and GitHub give a heading."""
    return re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")


def slug(s: str) -> str:
    """docs.godotengine.org's form of a label: lower case, hyphens for underscores."""
    return s.lower().replace("_", "-")


TAG = re.compile(r"\[(/?)([A-Za-z_@][A-Za-z0-9_.@]*)(?:([ =])([^\]]*))?\]")
REF_KINDS = {"method", "member", "signal", "constant", "enum", "param"}
STYLE = {"b": "**", "i": "*", "s": "~~"}
BUILTIN_TYPES = {"bool", "int", "float"}


class Renderer:
    def __init__(self, cls: Class, classes: dict[str, Class], base: str):
        self.cls = cls
        self.classes = classes
        self.base = base
        self.where = cls.name
        self.url_stack: list[str] = []

    # --- links -------------------------------------------------------------

    def page_of(self, owner: str) -> str:
        return "" if owner == self.cls.name else self.classes[owner].page

    def engine_page(self, owner: str) -> str:
        return f"{self.base}class_{owner.lower()}.html"

    def class_link(self, name: str) -> str:
        if name in self.classes:
            return self.classes[name].page
        return self.engine_page(name)

    def enum_link(self, enum: str) -> tuple[str, str]:
        owner, _, name = enum.rpartition(".")
        if not owner and name in self.cls.enums():
            owner = self.cls.name
        if owner in self.classes:
            if name not in self.classes[owner].enums():
                fail(self.where, f"unknown enum {enum}")
            text = name if owner == self.cls.name else f"{owner}.{name}"
            return text, f"{self.page_of(owner)}#{anchor(name)}"
        if not owner:
            return name, f"{self.engine_page('@GlobalScope')}#enum-globalscope-{slug(name)}"
        return enum, f"{self.engine_page(owner)}#enum-{owner.lower()}-{slug(name)}"

    def type_ref(self, type_: str, enum: str | None = None, bitfield: bool = False) -> str:
        if enum:
            text, link = self.enum_link(enum)
            ref = f"[{esc(text)}]({link})"
            return f"BitField\\[{ref}\\]" if bitfield else ref
        if type_ == "void":
            return "void"
        if type_.endswith("[]"):
            return f"Array\\[{self.type_ref(type_[:-2])}\\]"
        return f"[{esc(type_)}]({self.class_link(type_)})"

    def member_ref(self, kind: str, target: str) -> str:
        owner, _, name = target.rpartition(".")
        if not owner and kind == "constant" and name not in [c.name for c in self.cls.constants]:
            owner = "@GlobalScope"
        owner = owner or self.cls.name
        shown = name if owner == self.cls.name else target
        if kind == "method":
            shown += "()"
        if owner in self.classes:
            cls = self.classes[owner]
            if kind == "constant":
                const = next((c for c in cls.constants if c.name == name), None)
                if const is None:
                    fail(self.where, f"unresolved [{kind} {target}]")
                heading = const.enum if const and const.enum else name
                return f"[{code(shown)}]({self.page_of(owner)}#{anchor(heading)})"
            known = {
                "method": [m.name for m in cls.methods],
                "member": [m.name for m in cls.members],
                "signal": [s.name for s in cls.signals],
                "enum": list(cls.enums()),
            }[kind]
            if name not in known:
                fail(self.where, f"unresolved [{kind} {target}]")
            return f"[{code(shown)}]({self.page_of(owner)}#{anchor(name)})"
        if kind == "enum":
            return f"[{code(shown)}]({self.enum_link(target)[1]})"
        label = {"member": "property"}.get(kind, kind)
        o = "globalscope" if owner == "@GlobalScope" else owner.lower()
        return f"[{code(shown)}]({self.engine_page(owner)}#class-{o}-{label}-{slug(name)})"

    # --- BBCode ------------------------------------------------------------

    def inline(self, s: str) -> str:
        out: list[str] = []
        stack: list[str] = []
        pos = 0
        while True:
            m = TAG.search(s, pos)
            if not m:
                out.append(esc(s[pos:]))
                break
            out.append(esc(s[pos : m.start()]))
            pos = m.end()
            closing, tag, sep, arg = m.group(1), m.group(2), m.group(3), m.group(4)
            if closing:
                if not stack or stack[-1] != tag:
                    fail(self.where, f"unbalanced [/{tag}]")
                    continue
                stack.pop()
                if tag == "url":
                    out.append(f"]({self.url_stack.pop()})")
                elif tag == "kbd":
                    out.append("</kbd>")
                else:
                    out.append(STYLE[tag])
                continue
            if tag == "code":
                end = s.find("[/code]", pos)
                if end < 0:
                    fail(self.where, "[code] without [/code]")
                    break
                out.append(code(s[pos:end]))
                pos = end + len("[/code]")
            elif tag in STYLE:
                stack.append(tag)
                out.append(STYLE[tag])
            elif tag == "kbd":
                stack.append(tag)
                out.append("<kbd>")
            elif tag == "url":
                if sep == "=":
                    stack.append(tag)
                    self.url_stack.append(arg)
                    out.append("[")
                else:
                    end = s.find("[/url]", pos)
                    out.append(f"<{s[pos:end]}>")
                    pos = end + len("[/url]")
            elif tag == "br":
                out.append("<br>")
            elif tag in ("lb", "rb"):
                out.append("\\[" if tag == "lb" else "\\]")
            elif tag == "param" and sep == " ":
                out.append(code(arg))
            elif tag in REF_KINDS and sep == " ":
                out.append(self.member_ref(tag, arg.strip()))
            elif tag[0].isupper() or tag[0] == "@" or tag in BUILTIN_TYPES:
                out.append(f"[{code(tag)}]({self.class_link(tag)})")
            else:
                fail(self.where, f"BBCode {m.group(0)} is not rendered")
                out.append(esc(m.group(0)))
        for tag in stack:
            fail(self.where, f"[{tag}] is not closed")
        return "".join(out)

    def blocks(self, raw: str) -> list[str]:
        """One paragraph per line, as the editor shows it; [codeblock] as a fence."""
        lines = raw.split("\n")
        out: list[str] = []
        i = 0
        while i < len(lines):
            line = lines[i]
            stripped = line.strip()
            m = re.fullmatch(r"\[codeblock(?: lang=(\w+))?\]", stripped)
            if m:
                indent = len(line) - len(line.lstrip("\t"))
                body: list[str] = []
                i += 1
                while i < len(lines) and lines[i].strip() != "[/codeblock]":
                    raw_line = lines[i]
                    body.append(raw_line[indent:] if raw_line.startswith("\t" * indent) else raw_line.lstrip("\t"))
                    i += 1
                if i == len(lines):
                    fail(self.where, "[codeblock] without [/codeblock]")
                lang = m.group(1) or "gdscript"
                out.append(f"```{lang}\n" + "\n".join(body).rstrip() + "\n```")
            elif stripped.startswith("[codeblocks]"):
                fail(self.where, "[codeblocks] is not rendered")
            elif stripped:
                para = self.inline(stripped)
                if re.match(r"(#|>|[-+] )", para):
                    para = "\\" + para
                para = re.sub(r"^(\d+)([.)] )", r"\1\\\2", para)
                out.append(para)
            i += 1
        return out

    def description(self, raw: str, what: str) -> list[str]:
        self.where = f"{self.cls.name} {what}"
        paras = self.blocks(raw)
        if not paras:
            fail(self.where, "empty description")
        self.where = self.cls.name
        return paras

    # --- signatures --------------------------------------------------------

    def params(self, params: list[Param]) -> str:
        parts = []
        for p in params:
            s = f"{esc(p.name)}: {self.type_ref(p.type, p.enum)}"
            if p.default is not None:
                s += f" = {code(p.default)}"
            parts.append(s)
        return "(" + ", ".join(parts) + ")"

    @staticmethod
    def qualifiers(q: str) -> str:
        return "".join(f" *{w}*" for w in q.split())


def paragraphs(paras: list[str], indent: str = "") -> list[str]:
    out: list[str] = []
    for p in paras:
        out += [indent + line if line else line for line in p.split("\n")] + [""]
    return out


def render(cls: Class, r: Renderer) -> str:
    headings: list[str] = [*SECTIONS]

    def h3(name: str) -> str:
        headings.append(name)
        return f"### {esc(name)}"

    md: list[str] = [
        f"<!-- Generated by scripts/build-class-reference.py from ss_player/doc_classes/{cls.name}.xml."
        " Edit the XML, not this file. -->",
        "",
        f"# {cls.name}",
        "",
        f"**Inherits:** {r.type_ref(cls.inherits)}",
        "",
        r.inline(cls.brief),
        "",
        "## Description",
        "",
    ]
    md += paragraphs(r.description(cls.description, "class description"))

    if cls.members:
        md += ["## Properties", "", "| Type | Name | Default |", "| --- | --- | --- |"]
        for m in cls.members:
            default = code(m.default) if m.default is not None else ""
            md.append(f"| {r.type_ref(m.type, m.enum)} | [{esc(m.name)}](#{anchor(m.name)}) | {default} |")
        md.append("")

    if cls.methods:
        md += ["## Methods", "", "| Returns | Method |", "| --- | --- |"]
        for m in cls.methods:
            sig = f"[{esc(m.name)}](#{anchor(m.name)}){r.params(m.params)}{r.qualifiers(m.qualifiers)}"
            md.append(f"| {r.type_ref(m.ret_type, m.ret_enum)} | {sig} |")
        md.append("")

    if cls.signals:
        md += ["## Signals", ""]
        for s in cls.signals:
            md += [h3(s.name), "", f"**{esc(s.name)}**{r.params(s.params)}", ""]
            md += paragraphs(r.description(s.description, f"signal {s.name}"))

    enums = cls.enums()
    if enums:
        md += ["## Enumerations", ""]
        for name, consts in enums.items():
            kind = "flags" if any(c.bitfield for c in consts) else "enum"
            md += [h3(name), "", f"{kind} **{esc(name)}**:", ""]
            for c in consts:
                md += [f"- **{esc(c.name)}** = {code(c.value)}", ""]
                md += paragraphs(r.description(c.description, f"constant {c.name}"), "    ")

    plain = [c for c in cls.constants if not c.enum]
    if plain:
        md += ["## Constants", ""]
        for c in plain:
            md += [h3(c.name), "", f"**{esc(c.name)}** = {code(c.value)}", ""]
            md += paragraphs(r.description(c.description, f"constant {c.name}"))

    if cls.members:
        md += ["## Property Descriptions", ""]
        for m in cls.members:
            default = f" = {code(m.default)}" if m.default is not None else ""
            md += [h3(m.name), "", f"{r.type_ref(m.type, m.enum)} **{esc(m.name)}**{default}", ""]
            accessors = []
            if m.setter:
                accessors.append(f"- void **{esc(m.setter)}**(value: {r.type_ref(m.type, m.enum)})")
            if m.getter:
                accessors.append(f"- {r.type_ref(m.type, m.enum)} **{esc(m.getter)}**()")
            if accessors:
                md += accessors + [""]
            md += paragraphs(r.description(m.description, f"property {m.name}"))

    if cls.methods:
        md += ["## Method Descriptions", ""]
        for m in cls.methods:
            md += [
                h3(m.name),
                "",
                f"{r.type_ref(m.ret_type, m.ret_enum)} **{esc(m.name)}**{r.params(m.params)}{r.qualifiers(m.qualifiers)}",
                "",
            ]
            md += paragraphs(r.description(m.description, f"method {m.name}"))

    seen: set[str] = set()
    for h in headings:
        a = anchor(h)
        if a in seen:
            fail(cls.name, f"two headings share the anchor #{a}")
        seen.add(a)
    ANCHORS[cls.page] = seen

    return "\n".join(md).rstrip() + "\n"


ANCHORS: dict[str, set[str]] = {}
LINK = re.compile(r"\]\((?:\.\./)*(?:docs/)?(?:api/)?reference/([\w.-]+\.md)(?:#([^)\s]+))?\)")


def check_links() -> None:
    """Links into the pages from the other docs: zensical checks the page, not the anchor."""
    sources = [p for loc in CONFIGS for p in (ROOT / "docs" / loc).rglob("*.md")
               if f"/{PAGE_DIR}/" not in p.as_posix()]
    sources.append(ROOT / "misc" / "ADDON_README.md")
    for path in sources:
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for page, frag in LINK.findall(line):
                where = f"{path.relative_to(ROOT).as_posix()}:{lineno}"
                if page not in ANCHORS:
                    fail(where, f"links to {PAGE_DIR}/{page}, which no class writes")
                elif frag and frag not in ANCHORS[page]:
                    fail(where, f"links to {PAGE_DIR}/{page}#{frag}, which the page does not have")


def check_config(config: Path, pages: set[str]) -> None:
    text = config.read_text(encoding="utf-8")
    where = config.relative_to(ROOT).as_posix()
    named = set(re.findall(rf"\b{PAGE_DIR}/([\w.-]+\.md)\b", text))
    for page in sorted(pages - named):
        fail(where, f"{PAGE_DIR}/{page} is written but neither nav nor llmstxt names it")
    for page in sorted(named - pages):
        fail(where, f"{PAGE_DIR}/{page} is named but no class in ss_player/doc_classes writes it")
    for page in sorted(pages & named):
        path = re.escape(f"{PAGE_DIR}/{page}")
        if not re.search(rf":\s*{path}\s*$", text, re.M):
            fail(where, f"{PAGE_DIR}/{page} is missing from nav")
        if not re.search(rf"^\s*-\s*{path}:", text, re.M):
            fail(where, f"{PAGE_DIR}/{page} is missing from the llmstxt sections")


def main(argv: list[str]) -> int:
    check = argv == ["--check"]
    if argv and not check:
        print("usage: build-class-reference.py [--check]", file=sys.stderr)
        return 2
    base = godot_docs_base()
    classes = {c.name: c for c in (parse_class(p) for p in sorted(XML_DIR.glob("*.xml")))}
    rendered = {cls.page: render(cls, Renderer(cls, classes, base)) for cls in classes.values()}
    for config in CONFIGS.values():
        check_config(config, set(rendered))
    check_links()

    stale: list[str] = []
    for locale in CONFIGS:
        out = ROOT / "docs" / locale / PAGE_DIR
        on_disk = {p.name: p for p in out.glob("*.md")} if out.is_dir() else {}
        for page, text in rendered.items():
            path = out / page
            if page not in on_disk or path.read_text(encoding="utf-8") != text:
                stale.append(path.relative_to(ROOT).as_posix())
        stale += [p.relative_to(ROOT).as_posix() for name, p in on_disk.items() if name not in rendered]

    if errors:
        for e in errors:
            print(f"build-class-reference: {e}", file=sys.stderr)
        print(f"build-class-reference: {len(errors)} error(s); nothing written", file=sys.stderr)
        return 1
    if check:
        if stale:
            for path in stale:
                print(f"build-class-reference: {path} does not match ss_player/doc_classes", file=sys.stderr)
            print("build-class-reference: run scripts/build-class-reference.py and commit the result",
                  file=sys.stderr)
            return 1
        print(f"build-class-reference: {len(rendered)} classes, pages up to date")
        return 0

    for locale in CONFIGS:
        out = ROOT / "docs" / locale / PAGE_DIR
        out.mkdir(parents=True, exist_ok=True)
        for p in out.glob("*.md"):
            if p.name not in rendered:
                p.unlink()
        for page, text in rendered.items():
            (out / page).write_text(text, encoding="utf-8", newline="\n")
    print(f"build-class-reference: {len(rendered)} classes -> docs/{{{','.join(CONFIGS)}}}/{PAGE_DIR}/"
          f" ({len(stale)} changed; engine links: {base})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
