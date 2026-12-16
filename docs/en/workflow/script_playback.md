# 📜 Playing from a Script

A `SpriteStudioPlayer2D` whose **Ssab** and **Current Animation** are set in the Inspector plays on its own when the scene starts, since **Autoplay** is on by default. A script decides what plays and when: it gives the node an `.ssab`, chooses the animation, and holds, resumes or stops it.

## Loading and Playing

```gdscript
extends Node2D

@onready var player: SpriteStudioPlayer2D = $SpriteStudioPlayer2D

func _ready() -> void:
    var ssab: SSABResource = load("res://ssab_generated/Ringo/Ringo.ssab")
    player.set_ssab_resource(ssab)
    player.set_animation("walk")
    player.play()
```

- **The path.** Conversion writes each `.sspj` to a folder of its own name, so `Ringo.sspj` becomes `res://ssab_generated/Ringo/`. To get a path exactly, right-click the `.ssab` in the FileSystem dock and choose **Copy Path**. An export mode that follows dependencies leaves out a `.ssab` that only a script loads: see [Choosing an Export Mode](generated_assets.md#choosing-an-export-mode).
- **The animation name.** `get_animation_names()` lists the animations in the `.ssab`, the same list the Inspector's **Current Animation** offers.
- **Looping.** It loops until it is stopped, since `loop_count` is `-1` by default. Call `set_loop_count(1)` before `play()` to play it once.
- **Switching animations.** `set_animation()` to a different animation stops playback at its start, even while another one plays, so call `play()` after it. `play()` takes the frame to start from, not an animation name.

## Inspector Names, Properties and Methods

Every setting in the Inspector is a property, and the guides call its setter. Either does the same: `player.loop_count = 1` is `player.set_loop_count(1)`.

| Inspector | Property | Methods |
| --- | --- | --- |
| Ssab | `ssab` | `set_ssab_resource()`, `get_ssab_resource()` |
| Current Animation | `current_animation` | `set_animation()`, `get_current_animation()` |
| Autoplay | `autoplay` | `set_autoplay()`, `is_autoplay()` |
| Loop Count | `loop_count` | `set_loop_count()`, `get_loop_count()` |
| Speed Scale | `speed_scale` | `set_speed_scale()`, `get_speed_scale()` |

Every property, with its setter and getter, is in the [class reference](../api/reference/spritestudioplayer2d.md#properties). The frame rate and the playback direction and style are set from a script only, and the scene does not save them:

```gdscript
player.set_frame_rate(30)
player.set_playback_direction(
        SpriteStudioPlayer2D.PLAYBACK_DIRECTION_BACKWARD,
        SpriteStudioPlayer2D.PLAYBACK_STYLE_NORMAL)
```

- **Constants** belong to the class. Outside a script that extends `SpriteStudioPlayer2D`, write them with the class name, as above.
- **Playing backward** is `set_playback_direction()`, not a negative `speed_scale`: a speed below `0` is stored as `0`, and the playhead stops.

## Adding the Node from a Script

A node a script creates takes the same calls:

```gdscript
func spawn_ringo() -> SpriteStudioPlayer2D:
    var player := SpriteStudioPlayer2D.new()
    add_child(player)
    player.set_ssab_resource(load("res://ssab_generated/Ringo/Ringo.ssab"))
    player.set_animation("walk")
    player.play()
    return player
```

## Holding, Resuming and Stopping

```gdscript
func _process(_delta: float) -> void:
    # Hold and release with the Space key
    if Input.is_action_just_pressed("ui_accept"):
        if player.is_pausing():
            player.resume()
        elif player.is_playing():
            player.pause()
        else:
            # Stopped: play() starts over from the section start.
            player.play()
```

> [!IMPORTANT]
> There are three states, not two. **`is_playing()` stays `true` while paused** — a pause is a hold, not a stop — so `is_pausing()` is what tells a held animation from a running one, and both are `false` before the first `play()` and after `stop()`.
>
> **`play()` is not a resume.** It rewinds to the start of the section and re-arms the loop counter. Lift a hold with `resume()`, and carry on from a stop with `play(get_frame_no())`.

Independently played Instance and Effect parts move only while the animation plays. `pause()`, `stop()` and the end of the last loop hold them where they are; `resume()` carries them on, and `play()` starts them over.

To show an animation on its first frame and start it later, call `pause()` right after `play()`. The start frame is drawn, and its events (`user_data`, `signal_emitted`, `audio`) and its sounds wait: they come once, on the first update after `resume()`. After `stop()` they do not come, and the next `play()` brings those of its own start frame. Pass a frame to `play()` to wait on another one.

`set_animation_section()` moves the playhead to the start of the section, or to its end when playing backward. A paused, stopped or finished player is drawn there too.

> [!NOTE]
> **What an animation change keeps.** Everything you set: `Loop Count`, `Speed Scale`, `Frame Skip Enabled`, `Sub Frame Enabled`, a `frame_rate` override, and the playback **direction and style** all survive `set_animation()`. Only the **playback section** resets, to the new clip's own range.
>
> The direction, style and frame rate are set from a script and are not saved with the scene ([Inspector Names, Properties and Methods](#inspector-names-properties-and-methods)).

## Doing Something When It Ends

To act once an animation has played, such as going back to idle or removing a one-shot effect, `await` its `animation_finished` signal:

```gdscript
func attack_then_wait() -> void:
    player.set_loop_count(1)
    player.set_animation("attack1")
    player.play()
    await player.animation_finished
    player.set_loop_count(-1)
    player.set_animation("wait1")
    player.play()
```

A one-shot effect removes itself the same way:

```gdscript
func play_once_and_free(effect: SpriteStudioPlayer2D) -> void:
    effect.set_loop_count(1)
    effect.play()
    await effect.animation_finished
    effect.queue_free()
```

- `animation_finished` comes only after the last loop. Under the default `loop_count` of `-1` it never comes, and the `await` never returns, so set a count first.
- The loop count stays when the animation changes: set it back to `-1` for an animation that should loop.
- A function with `await` in it is a coroutine. A caller that has to wait for it writes `await attack_then_wait()`.
- To act every time an animation ends rather than once, connect the signal instead, as in [Scripting and Events](usage_scripting.md#example-sequential-animation-playback).

## Next

- To act when an animation ends, loops or reaches a key on its timeline: [Scripting and Events](usage_scripting.md#implementing-event-driven-logic-with-signals).
- Every playback method, by task: [API by Task](../api/index.md#playback).
