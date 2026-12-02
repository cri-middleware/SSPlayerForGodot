# SpriteStudio Player for Godot

Plays SpriteStudio animations in Godot 4.7 or later: the `SpriteStudioPlayer2D` node (with `SpriteStudioPartAttachment2D` and `SpriteStudioButton`), the `SSABResource` and `SSQBResource` resources, and an editor dock that converts `.sspj` projects to `.ssab`.

This folder is the whole add-on: `spritestudio.gdextension`, the native libraries in `bin/`, the editor icons, the licences, and the documentation in `docs/`.

`docs/` is the documentation of the release this folder came from, so it describes the API the binaries in `bin/` actually provide. The online documentation is built from the latest release and can be ahead of this copy.

## Where to look

| To find out | Read |
| --- | --- |
| Which method, property or signal does a job | [docs/api/index.md](docs/api/index.md) |
| What a method, property or signal does | The class reference, one page per class in `docs/api/reference/`, such as [docs/api/reference/spritestudioplayer2d.md](docs/api/reference/spritestudioplayer2d.md) |
| How to control playback and react to events from GDScript | [docs/workflow/usage_scripting.md](docs/workflow/usage_scripting.md) |
| How to check from the command line that an animation loads and plays | [docs/workflow/verify_playback.md](docs/workflow/verify_playback.md) |
| Why nothing draws, or why the node is missing | [docs/troubleshooting.md](docs/troubleshooting.md) |
| What is not supported | [docs/limitations.md](docs/limitations.md) |

The other pages in `docs/` cover installation, importing `.sspj` projects, motion blending, UI buttons, audio, AnimationPlayer integration, exporting and performance. Links between the pages work offline. The screenshots and videos those pages refer to are not included; they are in the online documentation, <https://cri-middleware.github.io/SSPlayerForGodot/> (Japanese: <https://cri-middleware.github.io/SSPlayerForGodot/ja/>).

The licence is `LICENSE.md`; third-party notices for the bundled libraries are in `licenses/`.
