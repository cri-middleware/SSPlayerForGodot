# 🕹️ SpriteStudio Player for Godot

A plugin for playing back animations created with [SpriteStudio](https://www.webtech.co.jp/eng/spritestudio/) inside [Godot Engine](https://godotengine.org/).
Drag a `.sspj` onto the **SS Importer** dock, then drop the converted `.ssab` into the 2D viewport — no code to reach the first frame.

> [!TIP] Try it in your browser
> [▶️ Run the sample project](https://cri-middleware.github.io/SSPlayerForGodot/demo/) — `examples/Ringo` exported for the Web and published
> alongside this documentation. Nothing to install.

> [!TIP] No SpriteStudio data of your own yet?
> The [official sample data](https://www.webtech.co.jp/help/ja/spritestudio7/download/sample/) works as-is — that page is
> Japanese only, but the downloads themselves are language-neutral.
> [Ringo](https://www.webtech.co.jp/help/ja/spritestudio7/download/sample/#ringo) is a good character sample, and
> [Particle](https://www.webtech.co.jp/help/ja/spritestudio7/download/sample/#Perticle_sample) is a good one if you want effects.
> To make your own, you use SpriteStudio itself — see [its site](https://www.webtech.co.jp/eng/spritestudio/).

## Table of Contents

- **Setup**
    - [Installation](setup/install.md)
- **Workflow**
    - [Asset Import & Editor Integration](workflow/usage_asset_pipeline.md)
    - [Basic Usage](workflow/usage_basic.md)
    - [Playing from a Script](workflow/script_playback.md)
    - [Scripting & Events](workflow/usage_scripting.md)
    - [Motion Blending](workflow/motion_blending.md)
    - [UI Buttons](workflow/ui_buttons.md)
    - [Audio Playback](workflow/audio.md)
    - [AnimationPlayer Integration](workflow/animation_player.md)
    - [Exporting Your Project](workflow/export.md)
    - [Generated Assets and Packs](workflow/generated_assets.md) (dependencies, export modes, `.pck`)
- **Advanced Topics**
    - [CLI Conversion & CI/CD](workflow/import.md)
    - [Verifying Playback from the Command Line](workflow/verify_playback.md) (headless checks and a PNG snapshot, for CI and coding assistants)
    - [Performance Tuning and Advanced Settings](workflow/tips.md)
- **API Reference**
    - [API by Task](api/index.md)
    - Class reference: [`SpriteStudioPlayer2D`](api/reference/spritestudioplayer2d.md), [`SpriteStudioButton`](api/reference/spritestudiobutton.md), [`SpriteStudioPartAttachment2D`](api/reference/spritestudiopartattachment2d.md), [`SpriteStudioAudioBackend`](api/reference/spritestudioaudiobackend.md), [`SSABResource`](api/reference/ssabresource.md), [`SSQBResource`](api/reference/ssqbresource.md)
- [Troubleshooting](troubleshooting.md)
- [Limitations & Scope](limitations.md)
- [Migration from v1.x](migration_from_v1.md)
- **For Player & SDK Developers**
    - [Build Guide](development/build.md)
    - [How the Player Is Put Together](development/architecture.md) (the layers, and why the player is built the way it is)
- **License**
    - [License](license.md)
    - [Third-Party Notices](third_party_notices.md)

## Key Features

- **Bring your characters to life.** Breathing and blinking, swaying hair and clothes, flashy slash and magic effects — the motion is built visually in a dedicated editor (SpriteStudio) with bone rigs, mesh deformation, particles and per-part add-on shaders, and Godot just plays it. Animations crossfade and layer on tracks at runtime, so a walk eases into a run instead of snapping ([Motion Blending](workflow/motion_blending.md)). Nothing to rebuild by hand in `AnimationPlayer`.
- **Not just characters — effects, UI and whole scenes.** Combine characters, backgrounds, effects and UI into a cutscene or a full-screen sequence in the editor, and play it in Godot as a single animation. `SpriteStudioButton` makes one a Godot button that plays its own section for hover, press, disabled and focus ([UI Buttons](workflow/ui_buttons.md)).
- **Just another node.** `SpriteStudioPlayer2D` sits in your scene like any other node and is controlled from GDScript — with signals from timeline keys, built-in audio playback, per-part overrides, and cellmap texture swaps at runtime ([Scripting & Events](workflow/usage_scripting.md)). The animation lives in its own file rather than inside the scene, so teammates don't collide over scene merges in Git.
- **A seamless SpriteStudio ⇄ Godot round trip.** Drop a `.sspj` onto the SS Importer dock and it is converted inside the editor ([Asset Import & Editor Integration](workflow/usage_asset_pipeline.md)). To tweak it, click **Open SSPJ** in the Inspector, save in SpriteStudio, then click **Reconvert** — no manual export step.
- **Zero-parse loading, SIMD playback.** `.ssab` is a FlatBuffers binary read in place, so loading involves no parsing, and poses are computed by a SIMD-optimised Rust core — light enough for mobile and for scenes with many characters. Turn on **sub-frame interpolation** and motion follows high-refresh-rate displays.

## Supported Versions

- **Godot Engine**: 4.7 or later.
- **SpriteStudio**: projects authored in SpriteStudio 7.6 or later.

## For AI Assistants

These docs are also published as Markdown, so you can hand them to an AI assistant instead of pasting pages in one by one.

- [`llms.txt`](https://cri-middleware.github.io/SSPlayerForGodot/llms.txt) indexes the pages, for an assistant to read first and pick from. [`llms-full.txt`](https://cri-middleware.github.io/SSPlayerForGodot/llms-full.txt) holds every page in one file.
- On this site, the button beside each page's title copies that page as Markdown.
- The addon you installed carries the same pages for its version in `addons/spritestudio/`, starting at `README.md`, so an assistant working in your project can read them without a network.
- [Docs for Your Assistant](https://cri-middleware.github.io/SpriteStudio-Docs/ai/docs/) on the portal covers every official site and package. To tell a coding assistant about SpriteStudio before it opens these docs, install the [plugin](https://cri-middleware.github.io/SpriteStudio-Docs/ai/).

## Related Repositories

- [SpriteStudio Docs](https://cri-middleware.github.io/SpriteStudio-Docs/) — the documentation portal for the SDK and its official players, with a [glossary](https://cri-middleware.github.io/SpriteStudio-Docs/sdk/glossary/#-authoring---spritestudio-side) of SpriteStudio's terms.
- [SpriteStudio-SDK](https://github.com/cri-middleware/SpriteStudio-SDK) — the SDK itself, providing `libssruntime` / `libssconverter`.
- [SSConverterGUI](https://github.com/cri-middleware/SSConverterGUI) — a standalone desktop GUI for converting `.sspj` without a player.
