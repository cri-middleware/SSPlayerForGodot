# 📖 API by Task

The add-on adds six classes, and each has a reference page with every property, method, signal and enumeration: the same text the editor shows under **Help > Search Help**. This page finds the member for a job; the reference says exactly how it behaves.

| Class | What it is |
| --- | --- |
| [`SpriteStudioPlayer2D`](reference/spritestudioplayer2d.md) | The node that plays an `.ssab` |
| [`SpriteStudioButton`](reference/spritestudiobutton.md) | A button that plays a section of an animation for each state |
| [`SpriteStudioPartAttachment2D`](reference/spritestudiopartattachment2d.md) | Makes another node follow a part |
| [`SpriteStudioAudioBackend`](reference/spritestudioaudiobackend.md) | Sends the animation's sound to your own audio code |
| [`SSABResource`](reference/ssabresource.md) | The animation data, an `.ssab` |
| [`SSQBResource`](reference/ssqbresource.md) | Sequence data, an `.ssqb`: it loads, but no node plays it |

```gdscript
@onready var player: SpriteStudioPlayer2D = $SpriteStudioPlayer2D

func _ready() -> void:
    player.ssab = load("res://ssab_generated/Sample.ssab")
    player.current_animation = "anime_1"
    player.loop_count = -1  # loop forever
    player.play()
```

## Playback

| To | Use |
| --- | --- |
| Give the node its animation data | [`ssab`](reference/spritestudioplayer2d.md#ssab) |
| Pick the animation | [`current_animation`](reference/spritestudioplayer2d.md#current_animation), [`get_animation_names()`](reference/spritestudioplayer2d.md#get_animation_names) |
| Start, hold, carry on and stop | [`play()`](reference/spritestudioplayer2d.md#play), [`pause()`](reference/spritestudioplayer2d.md#pause), [`resume()`](reference/spritestudioplayer2d.md#resume), [`stop()`](reference/spritestudioplayer2d.md#stop) |
| Start on its own when the scene starts | [`autoplay`](reference/spritestudioplayer2d.md#autoplay) |
| Ask what state playback is in | [`is_playing()`](reference/spritestudioplayer2d.md#is_playing), [`is_pausing()`](reference/spritestudioplayer2d.md#is_pausing), [`is_finished()`](reference/spritestudioplayer2d.md#is_finished), [`just_looped()`](reference/spritestudioplayer2d.md#just_looped) |
| Loop a set number of times | [`loop_count`](reference/spritestudioplayer2d.md#loop_count) |
| Change the speed | [`speed_scale`](reference/spritestudioplayer2d.md#speed_scale), [`set_frame_rate()`](reference/spritestudioplayer2d.md#set_frame_rate) |
| Play backward, or back and forth | [`set_playback_direction()`](reference/spritestudioplayer2d.md#set_playback_direction), [`is_playing_forward()`](reference/spritestudioplayer2d.md#is_playing_forward) |
| Jump to a frame | [`frame_no`](reference/spritestudioplayer2d.md#frame_no), [`get_total_frames()`](reference/spritestudioplayer2d.md#get_total_frames) |
| Play only part of an animation | [`set_animation_section()`](reference/spritestudioplayer2d.md#set_animation_section), [`set_animation_section_by_label()`](reference/spritestudioplayer2d.md#set_animation_section_by_label), [`get_label_table()`](reference/spritestudioplayer2d.md#get_label_table) |
| Step it yourself, or in the physics step | [`animation_process_mode`](reference/spritestudioplayer2d.md#animation_process_mode), [`advance()`](reference/spritestudioplayer2d.md#advance) |
| Trade smoothness against cost | [`frame_skip_enabled`](reference/spritestudioplayer2d.md#frame_skip_enabled), [`sub_frame_enabled`](reference/spritestudioplayer2d.md#sub_frame_enabled) |
| Move or mirror the drawing | [`offset`](reference/spritestudioplayer2d.md#offset), [`flip_h`](reference/spritestudioplayer2d.md#flip_h), [`flip_v`](reference/spritestudioplayer2d.md#flip_v) |
| Drive it from an `AnimationPlayer` timeline | [`frame_no`](reference/spritestudioplayer2d.md#frame_no) and [`current_animation`](reference/spritestudioplayer2d.md#current_animation) on tracks |

Guides: [Scripting and Events](../workflow/usage_scripting.md), [Performance Tuning](../workflow/tips.md), [AnimationPlayer Integration](../workflow/animation_player.md).

## Events

| To know when | Connect to |
| --- | --- |
| An animation starts, changes, finishes or loops | [`animation_started`](reference/spritestudioplayer2d.md#animation_started), [`animation_changed`](reference/spritestudioplayer2d.md#animation_changed), [`animation_finished`](reference/spritestudioplayer2d.md#animation_finished), [`animation_looped`](reference/spritestudioplayer2d.md#animation_looped) |
| A frame's poses are final, to follow a part or draw over it | [`frame_updated`](reference/spritestudioplayer2d.md#frame_updated) |
| The timeline reaches a User Data key | [`user_data`](reference/spritestudioplayer2d.md#user_data) |
| The timeline reaches a Signal key | [`signal_emitted`](reference/spritestudioplayer2d.md#signal_emitted) |
| The timeline reaches an Audio key | [`audio`](reference/spritestudioplayer2d.md#audio) |

Guides: [Scripting and Events](../workflow/usage_scripting.md#implementing-event-driven-logic-with-signals), with the [payload keys and their types](../workflow/usage_scripting.md#payload-fields).

## Parts and the Canvas

| To | Use |
| --- | --- |
| List the parts, or turn a name into an index | [`get_part_names()`](reference/spritestudioplayer2d.md#get_part_names), [`find_part_index()`](reference/spritestudioplayer2d.md#find_part_index) |
| Read where a part is on this frame | [`get_part_transform()`](reference/spritestudioplayer2d.md#get_part_transform), [`get_part_quad()`](reference/spritestudioplayer2d.md#get_part_quad), [`is_part_hidden()`](reference/spritestudioplayer2d.md#is_part_hidden) |
| Find the part under the pointer | [`hit_test_part()`](reference/spritestudioplayer2d.md#hit_test_part) |
| Make another node follow a part | [`SpriteStudioPartAttachment2D`](reference/spritestudiopartattachment2d.md): [`part_name`](reference/spritestudiopartattachment2d.md#part_name), [`remote_path`](reference/spritestudiopartattachment2d.md#remote_path), [`on_part_hidden`](reference/spritestudiopartattachment2d.md#on_part_hidden) |
| Read the box the animation was authored in | [`get_canvas_size()`](reference/spritestudioplayer2d.md#get_canvas_size), [`get_canvas_rect()`](reference/spritestudioplayer2d.md#get_canvas_rect); any animation by name: [`SSABResource.get_canvas_rect()`](reference/ssabresource.md#get_canvas_rect) |

Guides: [Part Tracking](../workflow/usage_scripting.md#part-tracking-following-a-specified-part), [Skipping Players That Are Off Screen](../workflow/tips.md#skipping-players-that-are-off-screen).

## Changing How Parts Look

| To | Use |
| --- | --- |
| Recolour a part | [`set_part_color_override()`](reference/spritestudioplayer2d.md#set_part_color_override), [`set_part_color_override_corners()`](reference/spritestudioplayer2d.md#set_part_color_override_corners), with a [`ColorBlendOperation`](reference/spritestudioplayer2d.md#colorblendoperation) |
| Show another cell on a part | [`set_part_cell_override()`](reference/spritestudioplayer2d.md#set_part_cell_override); the names from [`get_cellmap_names()`](reference/spritestudioplayer2d.md#get_cellmap_names) and [`get_cell_names()`](reference/spritestudioplayer2d.md#get_cell_names) |
| Hide or show a part | [`set_part_visibility_override()`](reference/spritestudioplayer2d.md#set_part_visibility_override) |
| Decide how long an override lasts | [`OverridePriority`](reference/spritestudioplayer2d.md#overridepriority) |
| Undo overrides | [`clear_part_color_override()`](reference/spritestudioplayer2d.md#clear_part_color_override), [`clear_part_cell_override()`](reference/spritestudioplayer2d.md#clear_part_cell_override), [`clear_part_visibility_override()`](reference/spritestudioplayer2d.md#clear_part_visibility_override), [`clear_all_part_overrides()`](reference/spritestudioplayer2d.md#clear_all_part_overrides) |
| Skip the name lookup | The `*_by_index` twin of each, with an index from [`find_part_index()`](reference/spritestudioplayer2d.md#find_part_index) |
| Swap a whole texture, for an outfit | [`set_cellmap_texture()`](reference/spritestudioplayer2d.md#set_cellmap_texture) |

Guides: [Part Overrides](../workflow/usage_scripting.md#part-overrides-color--cell--visibility), [Dynamic Texture Replacement](../workflow/usage_scripting.md#dynamic-texture-replacement-avatar-customization).

## Motion Blending

| To | Use |
| --- | --- |
| Lay an animation over the current one | [`set_track_animation()`](reference/spritestudioplayer2d.md#set_track_animation), [`set_track_alpha()`](reference/spritestudioplayer2d.md#set_track_alpha), [`set_track_blend()`](reference/spritestudioplayer2d.md#set_track_blend) |
| Switch smoothly | [`crossfade()`](reference/spritestudioplayer2d.md#crossfade), [`fade_track()`](reference/spritestudioplayer2d.md#fade_track), [`get_track_fade_progress()`](reference/spritestudioplayer2d.md#get_track_fade_progress), [`cancel_track_fade()`](reference/spritestudioplayer2d.md#cancel_track_fade) |
| Start an overlay in phase with track 0 | [`set_track_sync()`](reference/spritestudioplayer2d.md#set_track_sync) |
| Mix several animations on one track | [`add_track_source()`](reference/spritestudioplayer2d.md#add_track_source), [`set_source_weight()`](reference/spritestudioplayer2d.md#set_source_weight), [`get_track_main_source()`](reference/spritestudioplayer2d.md#get_track_main_source) |
| Give a track its own speed, rate, direction or loops | [`set_track_speed()`](reference/spritestudioplayer2d.md#set_track_speed), [`set_track_frame_rate()`](reference/spritestudioplayer2d.md#set_track_frame_rate), [`set_track_playback_direction()`](reference/spritestudioplayer2d.md#set_track_playback_direction), [`set_track_loop_count()`](reference/spritestudioplayer2d.md#set_track_loop_count) |
| Seek a track or a source | [`set_track_frame()`](reference/spritestudioplayer2d.md#set_track_frame), [`set_source_frame()`](reference/spritestudioplayer2d.md#set_source_frame) |
| Choose which layer fires the events | [`set_source_event_threshold()`](reference/spritestudioplayer2d.md#set_source_event_threshold), [`set_track_outgoing_event_threshold()`](reference/spritestudioplayer2d.md#set_track_outgoing_event_threshold) |
| Ask about a track, or empty it | [`get_track_count()`](reference/spritestudioplayer2d.md#get_track_count), [`is_track_finished()`](reference/spritestudioplayer2d.md#is_track_finished), [`track_just_looped()`](reference/spritestudioplayer2d.md#track_just_looped), [`clear_track()`](reference/spritestudioplayer2d.md#clear_track) |

Guide: [Motion Blending](../workflow/motion_blending.md).

## Sound

| To | Use |
| --- | --- |
| Turn the built-in sound on or off, and set its volume and bus | [`play_audio`](reference/spritestudioplayer2d.md#play_audio), [`audio_volume`](reference/spritestudioplayer2d.md#audio_volume), [`audio_bus`](reference/spritestudioplayer2d.md#audio_bus) |
| Send the sound to your own audio code | [`audio_backend`](reference/spritestudioplayer2d.md#audio_backend), set to a [`SpriteStudioAudioBackend`](reference/spritestudioaudiobackend.md) that overrides [`_play_audio()`](reference/spritestudioaudiobackend.md#_play_audio) |
| React to a sound without replacing it | [`audio`](reference/spritestudioplayer2d.md#audio) |
| Find the file behind a sound event | [`SSABResource.get_sound_stream()`](reference/ssabresource.md#get_sound_stream), [`SSABResource.get_sound_info()`](reference/ssabresource.md#get_sound_info) |

Guide: [Audio Playback](../workflow/audio.md).

## Buttons

| To | Use |
| --- | --- |
| Make a button from an animation | [`SpriteStudioButton`](reference/spritestudiobutton.md), with a `SpriteStudioPlayer2D` as its child |
| Play something other than the state's label | [`state_clips`](reference/spritestudiobutton.md#state_clips) |
| Fit the artwork to the button | [`stretch_mode`](reference/spritestudiobutton.md#stretch_mode), [`alignment_horizontal`](reference/spritestudiobutton.md#alignment_horizontal), [`alignment_vertical`](reference/spritestudiobutton.md#alignment_vertical) |
| Take clicks only on the artwork | [`hit_parts`](reference/spritestudiobutton.md#hit_parts), [`hit_on_artwork`](reference/spritestudiobutton.md#hit_on_artwork) |
| Calm the motion | [`reduced_motion`](reference/spritestudiobutton.md#reduced_motion) |

Guide: [UI Buttons](../workflow/ui_buttons.md).

## Resources Without a Player

| To | Use |
| --- | --- |
| Load or save from code | [`load_from_file()`](reference/ssabresource.md#load_from_file), [`save_to_file()`](reference/ssabresource.md#save_to_file), [`data`](reference/ssabresource.md#data) |
| Check that a file is usable | [`is_valid()`](reference/ssabresource.md#is_valid) |
| List the animations, cell maps and cells | [`get_animation_names()`](reference/ssabresource.md#get_animation_names), [`get_cellmap_names()`](reference/ssabresource.md#get_cellmap_names), [`get_cell_names()`](reference/ssabresource.md#get_cell_names) |
| Read an animation's canvas by name | [`get_canvas_size()`](reference/ssabresource.md#get_canvas_size), [`get_canvas_rect()`](reference/ssabresource.md#get_canvas_rect) |
| Play animations back to back | Not an `.ssqb` ([`SSQBResource`](reference/ssqbresource.md) loads, but nothing plays it): chain them on [`animation_finished`](reference/spritestudioplayer2d.md#animation_finished), as in [Choosing Between SSAB and SSQB](../workflow/tips.md#choosing-between-ssab-and-ssqb) |
