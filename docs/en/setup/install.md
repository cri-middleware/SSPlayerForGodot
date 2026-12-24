# 📥 Installation

Steps for getting started with SpriteStudio Player for Godot.

## Supported Platforms

| Platform | Support | Notes |
|---|---|---|
| Windows | ✅ | x86_64 |
| macOS | ✅ | Apple silicon and Intel, in one universal build |
| Linux | ✅ | x86_64; needs a glibc at least as new as Ubuntu 24.04's |
| Android | ✅ | `arm64-v8a`, `armeabi-v7a` and `x86_64` |
| iOS | ✅ | Device and simulator; exporting requires macOS and Xcode |
| Web | ✅ | Single-threaded; needs WebAssembly SIMD ([details](../limitations.md#web-wasm)) |
| Nintendo Switch / Nintendo Switch 2 | Planned | |
| PlayStation 5 | Planned | |
| Xbox Series X\|S | Planned | |

Console builds are not part of the public release. To discuss a console, including one not yet supported, use the [inquiry form](https://www.webtech.co.jp/contact/en.html).

## A. Use the SpriteStudio Player for Godot GDExtension (Recommended)

The shortest path to using the plugin without any build work.

1. Download Godot Engine 4.7 or later from the [official site](https://godotengine.org/download/).
2. Download [`ssplayer-godot-extension-4.7.zip`](https://github.com/cri-middleware/SSPlayerForGodot/releases/latest/download/ssplayer-godot-extension-4.7.zip) (a stable link to the latest release; [GitHub Releases](https://github.com/cri-middleware/SSPlayerForGodot/releases) has every version). The one ZIP carries the binaries for every platform marked ✅ [above](#supported-platforms).
3. Extract the ZIP and copy the `addons` folder it contains into your Godot project root directory.

    ```
    MyGame/                         ← the folder holding project.godot
    ├── addons/
    │   └── spritestudio/           ← from the ZIP's addons/
    │       ├── spritestudio.gdextension
    │       ├── bin/
    │       └── …
    └── project.godot
    ```

4. Restart the Godot editor and the `SpriteStudioPlayer2D` node and the SS Importer dock will become available.

## B. Use a Godot Engine with the SpriteStudio Player for Godot Custom Module

If you want to build and use the plugin as a custom module, refer to the [Build Guide](../development/build.md).

## Next Steps

Once installation is complete, continue to one of the following:

- If you do **not** have an `.ssab` file yet → [Asset Import and Editor Integration](../workflow/usage_asset_pipeline.md) to generate `.ssab` from your SpriteStudio project (`.sspj`).
- If you already have an `.ssab` file in your project → [Basic Usage](../workflow/usage_basic.md) to place and play it in a scene.
