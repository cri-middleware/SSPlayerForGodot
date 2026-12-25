# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Fixed
- **A seek from a signal handler lands like any other.** Setting `frame_no` while a signal of the
  same tick was being handled played the sound on the frame it landed on. After `stop()`, or from
  `animation_finished`, the landing frame's `user_data`, `signal_emitted` and `audio` did not come at
  all. They now come on the next tick, and the sound does not play.
- **Part attachments follow a seek under `ANIMATION_PROCESS_MANUAL`.** A seek, a new animation and a
  part override are drawn there without `advance()`, but `frame_updated` was not emitted, so a
  `SpriteStudioPartAttachment2D` stayed where it was. It is now emitted once for each such drawing.
- **The playback panel works on a section that does not start at frame 0.** The scrubber and the
  frame box cover the section's own frames, and *Play from start* starts at its first one.
- **A multiply part no longer cuts a hole in a transparent target.** In a `CanvasGroup`, or a
  `SubViewport` with a transparent background, what lay under a part set to Multiply turned
  transparent over the part's whole rectangle.
- **The plugin's Japanese messages are for the editor, not for the game.** They were registered as the
  game's own translations: with a Japanese locale, a label of the game reading "Stop" or
  "Cancel" came out as garbled characters. The importer, which stayed in English, is now in
  Japanese in a Japanese editor. The playback panel is in English.
- **A missing `.ssab` of an instance part no longer crashes Godot.** When the instance's animation
  had the same name as one of the pack that plays it, that one was played instead, inside itself,
  without end. The part is now left out, after the error that names the file.
- **Effects and nested instances start right inside an instance that starts partway.** After a seek
  into the middle of a non-independent instance, those inside it were drawn as at its section's
  start: for one frame while playing, and until the next frame when paused or stopped.
- **`set_source_frame` on track 0's main source is a seek like `frame_no`.** The sound on the frame it
  landed on played, and a stopped player did not report the frame's events.
- **`just_looped()` and `track_just_looped()` go back to `false` after `stop()`.** They stayed `true`
  for as long as the player was stopped.
- **Gen AnimLib follows the start and end frames** set for an animation in SpriteStudio. The library
  covered every frame and held the last one for the rest. Press it again to update a library.

## [7.0.0] - 2026-12-24

Built on [SpriteStudio-SDK v7.0.0](https://github.com/cri-middleware/SpriteStudio-SDK/releases/tag/v7.0.0).

### Changed
- **The start frame's events wait until playback moves.** `pause()` right after `play()` used to let
  the start frame's `user_data`, `signal_emitted` and `audio` through while it was held. Now they
  come once, on the first update after `resume()`; after `stop()` they do not come, and the next
  `play()` brings its own. A game that relied on them arriving while paused receives them on
  `resume()`. Seeks report as before.
- **Independently played Instance and Effect parts move only while the animation plays.** They kept
  running under `pause()`, and after track 0 had ended while another track or a fade played on. Now
  they hold where they are, as they already did under `stop()` and at the end of the last loop;
  `resume()` carries them on and `play()` starts them over.
- **Assigning `ssab` keeps `current_animation` when the new pack has it.** Assigning a pack
  used to select its first animation every time, so a `current_animation` set before `ssab`
  was lost without a word, and a swap between packs that share animation names reset the
  selection. A pack without the name still selects its first animation, as `AnimatedSprite2D`
  does with its `SpriteFrames`.
- **A wrong animation name is answered with the right ones.** The error for a name the pack
  does not have, and the warning when `crossfade()`, `set_track_animation()` or
  `add_track_source()` refuses one, now end with the animations the pack has.
- **The converter refuses the per-part Inheritance Settings.** A pack whose root's inheritance
  rates differ from the defaults, or with a part that does not follow its parent's settings, fails
  to convert with an error naming the parts. It used to convert and draw differently from
  SpriteStudio, which deprecated these settings in version 6. SpriteStudio's "Convert Deprecated
  Features To Ver.6 Compatible." bakes them into keys.
- **The converter refuses a text part set as a mask.** It used to convert, then draw nothing for
  the part and mask nothing. Now it fails with an error naming the parts; use a shape, 9-slice or
  Mask part as the mask instead.
- **The FlatBuffers headers are 26.12.11, up from 25.12.19.** A source build takes them from the
  `ss_player/flatbuffers` submodule, and `ss_player/format/` checks their version at compile
  time: after pulling, run `git submodule update --init ss_player/flatbuffers`. How a `.ssab` is
  read and drawn does not change.

### Fixed
- **`play()` shows its first frame when `pause()` or `stop()` follows at once.** After `stop()` the
  node kept the picture from before `play()`, though `frame_no` had moved to the start. After
  `pause()`, the Instance and Effect parts did when the animation already stood on its first frame.
- **A playback section set on a stopped or finished player is drawn.** `set_animation_section()`,
  `set_animation_section_by_label()` and the `animation_section_*` properties moved `frame_no` to
  the section's start and left the old picture on screen until the next `play()` or seek.
- **`SpriteStudioButton` fires no events under `reduced_motion`.** The frame it holds for a state
  sent out its `user_data`, `signal_emitted` and `audio`, though nothing played.
- **A re-import keeps the start frame's events that have not fired yet.** A pack converted again
  right after `play()`, before the player's first update, lost them.
- **An effect carries on when only its independent playback changes.** Crossfading or switching to
  an animation that keys the same effect part on the same frame, with independent playback set
  differently, used to start the effect over.
- **An `OVERRIDE_PRIORITY_OVERWRITE_ON_NEXT_KEYFRAME` override set right after `play()` is kept.** On
  a start frame that has a key for it, a color or cell override could go back to the animation at
  once.

## [7.0.0-beta.2] - 2026-12-02

Built on [SpriteStudio-SDK v7.0.0-beta.1](https://github.com/cri-middleware/SpriteStudio-SDK/releases/tag/v7.0.0-beta.1).

### Fixed
- **Web exports draw their animations.** In 7.0.0-beta.1 a Web export ran but drew nothing:
  WebGL 2 rejects the way Godot's Compatibility renderer rewrites an index buffer, which the
  player does every frame. On the Web the player now rebuilds a mesh when its indices change.

## [7.0.0-beta.1] - 2026-11-18

First 7.x release of the plugin, and a rewrite of the 1.x player.
Playback is now driven by `libssruntime` from
[SpriteStudio-SDK](https://github.com/cri-middleware/SpriteStudio-SDK) and consumes
converted binaries (`.ssab`) instead of parsing `.sspj` at runtime. See the
[Migration Guide](./docs/en/migration_from_v1.md) for moving a 1.x project across.

### Added
- **`SpriteStudioPlayer2D` node**: plays an `.ssab` animation as an ordinary `Node2D`.
  Transport (`play` / `pause` / `resume` / `stop`), frame seeking, playback sections,
  direction, speed scale, loop count, frame skipping and sub-frame interpolation.
- **Asset pipeline**: the **SS Importer** dock converts a SpriteStudio project (`.sspj`) to
  `.ssab` by drag & drop and reconverts from the Inspector. `ssconverter-cli` performs the
  same conversion for CI/CD.
- **Resource classes**: `SSABResource` (animation binary) and `SSQBResource` (sequence
  binary). `.ssab` is loaded zero-copy, so playback starts without a parse step.
- **Per-part Override Layer API**: override a part's color (single or per-corner gradient),
  cell and visibility at runtime, addressed by part name or part index, each with a matching
  `clear_*` call.
- **CellMap overrides**: swap an animation's textures at runtime for equipment changes and
  color variants. Cell map / cell names are enumerable from the player and the resource.
- **`SpriteStudioPartAttachment2D` node**: mirrors one part's pose onto a `Node2D` so Godot
  content can be pinned to a part. Modeled on `RemoteTransform2D`.
- **`SpriteStudioButton` node**: a `BaseButton` drawn by the `SpriteStudioPlayer2D` placed under
  it. It fits the animation's canvas into the button, plays the label section of the state it is
  in (`normal` / `hover` / `pressed` / `disabled` / `focused`, with `selected_` labels for a toggle
  that is on, and `state_clips` to play other sections), can take the pointer only on the parts it
  names, and holds each state's first frame under `reduced_motion`.
- **Signals**: timeline `user_data` and `signal_emitted` events, audio events, animation
  lifecycle (`animation_started` / `_changed` / `_finished` / `_looped`), and `frame_updated`.
  Every timeline event carries where it came from — `part_index`, `part_name` and `frame_no` —
  in its payload, or as `signal_emitted`'s separate `info` argument.
- **Motion blending**: play several animations of one `.ssab` at once, stacked on tracks over
  the one `set_animation()` selects — overlays laid by alpha, additive tracks, crossfades and
  track fades timed in seconds, and several weighted sources on one track. Each timeline event
  also carries the `source` that fired it.
- **AnimationPlayer integration**: drive playback from Godot's own animation tooling.
- **Authored canvas queries**: `get_canvas_size()` and `get_canvas_rect()` report the box the
  animation was composed in, placed against the node's origin by its pivot. Hand the rect to a
  `VisibleOnScreenEnabler2D` to stop evaluating a player that is off screen.
- **Label sections and part outlines**: `set_animation_section_by_label()` sets the playback
  section between two labels, with offsets, and `get_label_table()` lists an animation's labels in
  frame order. `get_part_quad()` reports the outline a part is drawn with, and `hit_test_part()`
  the front-most part under a point.
- **Manual playback**: `ANIMATION_PROCESS_MANUAL` plus `advance(delta)`, for custom pause groups,
  a time scale of your own, or deterministic stepping.
- **Audio playback**: audio parts play through Godot with no setup, in the editor preview as
  well, with volume control and a `SpriteStudioAudioBackend` resource for routing every sound to
  a custom audio stack.
- **Part add-on shaders**: the thirteen SpriteStudio add-on effects (sepia, outline, bmask, HSB,
  step, move, wave, noise, blur, pixelate, scatter, circle, spot) render natively, assigned in
  SpriteStudio with nothing to wire up in Godot.
- **Builds**: GDExtension and custom module, for Windows, macOS, Linux, Android, iOS and
  Web, targeting Godot 4.7. The macOS frameworks are signed and notarized, and the iOS frameworks
  signed.
- **Documentation**: bilingual (EN/JA) documentation site, in-editor class reference and
  contribution guidelines.

### Known Limitations
- Text parts and 9-slice parts are not drawn; they keep their place in the draw order, so an
  animation that uses them plays with those parts missing.
- Six of the twelve part blend modes (Screen, Exclusion, Invert, Div2, Screen2, Overlay2)
  composite as Mix.
- Sequence playback is not implemented. `SSQBResource` loads `.ssqb` files, but no node
  consumes them yet.
- Web builds are single-threaded only and require WebAssembly SIMD, and the GDExtension needs
  Extensions Support turned on in the Web export preset.
- For the playback constraints inherited from the shared runtime, see
  [Limitations & Scope](./docs/en/limitations.md).
