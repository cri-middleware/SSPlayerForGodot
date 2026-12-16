[**English**](./README.md) | [**日本語**](./README.ja.md)

# SpriteStudio Player for Godot

**Professional 2D animations for your Godot games. A plugin that balances intuitive usability with extreme performance.**

▶️ **[Try the live demo in your browser](https://cri-middleware.github.io/SSPlayerForGodot/demo/)** — a SpriteStudio animation played by Godot's Web export, with nothing to install.

A high-performance extension plugin (GDExtension / Custom Module) for playing animations (`.ssab`) created with **[SpriteStudio](https://www.webtech.co.jp/eng/spritestudio/)** on [Godot Engine](https://godotengine.org/). By combining Godot's powerful features with the expressive capabilities of a dedicated animation tool, it fully supports the development of rich 2D games.

## ✨ Why use SpriteStudio with Godot?

- **Bring your characters to life.** Breathing and blinking, swaying hair and clothes, flashy slash and magic effects — the motion is built visually in a dedicated editor (SpriteStudio) with bone rigs, mesh deformation and particles, and Godot just plays it. Animations crossfade and layer on tracks at runtime, so a walk eases into a run instead of snapping. Nothing to rebuild by hand in `AnimationPlayer`.
- **Not just characters — effects, UI and whole scenes.** Combine characters, backgrounds, effects and UI into a cutscene or a full-screen sequence in the editor, and play it in Godot as a single animation. `SpriteStudioButton` makes one a Godot button that plays its own section for hover, press, disabled and focus.
- **Just another node.** `SpriteStudioPlayer2D` sits in your scene like any other node and is controlled from GDScript — with signals from timeline keys and per-part overrides at runtime. The animation lives in its own file rather than inside the scene, so teammates don't collide over scene merges in Git.
- **A seamless SpriteStudio ⇄ Godot round trip.** Drop a `.sspj` onto the SS Importer dock and it is converted inside the editor. To tweak it, click **Open SSPJ** in the Inspector, save in SpriteStudio, then click **Reconvert** — no manual export step.
- **Zero-parse loading, SIMD playback.** `.ssab` is a FlatBuffers binary read in place, so loading involves no parsing, and poses are computed by a SIMD-optimised Rust core — light enough for mobile and for scenes with many characters. Turn on **sub-frame interpolation** and motion follows high-refresh-rate displays.

## 📚 Documentation

Comprehensive documentation is available in the `docs/` folder — the key features and supported versions are there too:

- [**Documentation site (hosted)**](https://cri-middleware.github.io/SSPlayerForGodot/)
- [**Documentation (English)**](./docs/en/index.md)
- [**ドキュメント (日本語)**](./docs/ja/index.md)
- [**For AI assistants**](https://cri-middleware.github.io/SSPlayerForGodot/llms.txt) — these docs as Markdown: `llms.txt` indexes the pages and `llms-full.txt` holds all of them in one file; the installed addon carries the same pages in `addons/spritestudio/`
- [**SpriteStudio Docs (portal)**](https://cri-middleware.github.io/SpriteStudio-Docs/) — the SDK and every official player in one place, with a [plugin](https://cri-middleware.github.io/SpriteStudio-Docs/ai/) that tells your coding assistant about SpriteStudio

## 🚀 Quick Start with GDExtension

**Using it in your game?** Read on — install the add-on, drag a `.sspj` onto the editor, place a node.
Everything after that (scripting, signals, per-part overrides) is the same path further in, in the
[documentation](./docs/en/index.md).
**Working on the Player, or the Rust runtime under it?** [CONTRIBUTING.md](./CONTRIBUTING.md), the [Build Guide](./docs/en/development/build.md) — which also covers using a changed build and checking it in Godot — and [How the Player Is Put Together](./docs/en/development/architecture.md) for the layers and the reasons that span files.

You need Godot 4.7 or later from the [official site](https://godotengine.org/download/). Projects have to be authored in **SpriteStudio 7.6 or later**.

1. **Install**: Download [`ssplayer-godot-extension-4.7.zip`](https://github.com/cri-middleware/SSPlayerForGodot/releases/latest/download/ssplayer-godot-extension-4.7.zip) (a stable link to the latest release; [GitHub Releases](https://github.com/cri-middleware/SSPlayerForGodot/releases) has every version). Extract it, copy its `addons` folder into your Godot project root, and restart the editor.
2. **Import**: Drag your `.sspj` from your file manager onto the **SS Importer** dock. It is converted into a folder named after it under `res://ssab_generated/`, the dock's default output folder (see [Asset Import and Editor Integration](./docs/en/workflow/usage_asset_pipeline.md)).

   ```
   MyGame/                         ← the folder holding project.godot
   ├── addons/
   │   └── spritestudio/           ← from the ZIP's addons/
   │       ├── spritestudio.gdextension
   │       ├── bin/
   │       └── …
   ├── ssab_generated/
   │   └── Ringo/                  ← converted from Ringo.sspj
   │       ├── Ringo.ssab
   │       ├── Ringo.png
   │       └── …
   └── project.godot
   ```

3. **Play**: Drag `res://ssab_generated/Ringo/Ringo.ssab` from the FileSystem dock into the 2D viewport. That places a `SpriteStudioPlayer2D` node with the pack in its `Ssab` property and its first animation selected. Press **Play from start** in the **SpriteStudio** bottom panel to see it play in the editor, or run the scene.

No `.sspj` of your own yet? SpriteStudio's [official sample data](https://www.webtech.co.jp/help/ja/spritestudio7/download/sample/) works as-is — the page is in Japanese, the downloads are not. [Ringo](https://www.webtech.co.jp/help/ja/spritestudio7/download/sample/#ringo) is a good character to start with, and [Particle](https://www.webtech.co.jp/help/ja/spritestudio7/download/sample/#Perticle_sample) a good one for effects. To make your own, you use SpriteStudio itself — see [its site](https://www.webtech.co.jp/eng/spritestudio/).

**Read next:** [Installation](./docs/en/setup/install.md) · [Basic Usage](./docs/en/workflow/usage_basic.md) · [Limitations & Scope](./docs/en/limitations.md) · [Troubleshooting](./docs/en/troubleshooting.md) · [Migration from v1.x](./docs/en/migration_from_v1.md)

## 🔗 Related Repositories

- [SpriteStudio Docs](https://cri-middleware.github.io/SpriteStudio-Docs/) — the documentation portal for the SDK and every official player
- [SpriteStudio-SDK](https://github.com/cri-middleware/SpriteStudio-SDK) — The SDK itself, providing `libssruntime` / `libssconverter`
- [SSConverterGUI](https://github.com/cri-middleware/SSConverterGUI) — a standalone desktop GUI for converting `.sspj` without a player

## 📄 License

See [LICENSE.md](./LICENSE.md).

For third-party library licenses (such as FlatBuffers and SpriteStudio-SDK dependencies), see [THIRD_PARTY_NOTICES.md](./THIRD_PARTY_NOTICES.md).
