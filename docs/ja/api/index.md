# 📖 用途別の API 索引

このアドオンが追加するクラスは 6 つです。クラスごとのリファレンスに、プロパティ・メソッド・シグナル・列挙型のすべてが載っています。本文はエディタの **ヘルプ > ヘルプを検索** で出るものと同じ英語です。このページでやりたいことから目当てのメンバーを探し、細かい振る舞いはリファレンスで確かめてください。

| クラス | 役割 |
| --- | --- |
| [`SpriteStudioPlayer2D`](reference/spritestudioplayer2d.md) | `.ssab` を再生するノード |
| [`SpriteStudioButton`](reference/spritestudiobutton.md) | 状態ごとにアニメーションの区間を再生するボタン |
| [`SpriteStudioPartAttachment2D`](reference/spritestudiopartattachment2d.md) | 別のノードをパーツに追従させる |
| [`SpriteStudioAudioBackend`](reference/spritestudioaudiobackend.md) | アニメーションのサウンドを自前のオーディオ処理へ渡す |
| [`SSABResource`](reference/ssabresource.md) | アニメーションのデータ（`.ssab`） |
| [`SSQBResource`](reference/ssqbresource.md) | シーケンスのデータ（`.ssqb`）。読み込めるが、再生するノードはない |

```gdscript
@onready var player: SpriteStudioPlayer2D = $SpriteStudioPlayer2D

func _ready() -> void:
    player.ssab = load("res://ssab_generated/Sample.ssab")
    player.current_animation = "anime_1"
    player.loop_count = -1  # 無限ループ
    player.play()
```

## 再生

| やりたいこと | 使うもの |
| --- | --- |
| ノードにアニメーションのデータを渡す | [`ssab`](reference/spritestudioplayer2d.md#ssab) |
| アニメーションを選ぶ | [`current_animation`](reference/spritestudioplayer2d.md#current_animation)、[`get_animation_names()`](reference/spritestudioplayer2d.md#get_animation_names) |
| 再生・一時停止・再開・停止 | [`play()`](reference/spritestudioplayer2d.md#play)、[`pause()`](reference/spritestudioplayer2d.md#pause)、[`resume()`](reference/spritestudioplayer2d.md#resume)、[`stop()`](reference/spritestudioplayer2d.md#stop) |
| シーンの開始と同時に再生する | [`autoplay`](reference/spritestudioplayer2d.md#autoplay) |
| 再生の状態を調べる | [`is_playing()`](reference/spritestudioplayer2d.md#is_playing)、[`is_pausing()`](reference/spritestudioplayer2d.md#is_pausing)、[`is_finished()`](reference/spritestudioplayer2d.md#is_finished)、[`just_looped()`](reference/spritestudioplayer2d.md#just_looped) |
| 決まった回数だけループする | [`loop_count`](reference/spritestudioplayer2d.md#loop_count) |
| 速さを変える | [`speed_scale`](reference/spritestudioplayer2d.md#speed_scale)、[`set_frame_rate()`](reference/spritestudioplayer2d.md#set_frame_rate) |
| 逆再生・往復再生にする | [`set_playback_direction()`](reference/spritestudioplayer2d.md#set_playback_direction)、[`is_playing_forward()`](reference/spritestudioplayer2d.md#is_playing_forward) |
| 指定のフレームへ移る | [`frame_no`](reference/spritestudioplayer2d.md#frame_no)、[`get_total_frames()`](reference/spritestudioplayer2d.md#get_total_frames) |
| アニメーションの一部だけを再生する | [`set_animation_section()`](reference/spritestudioplayer2d.md#set_animation_section)、[`set_animation_section_by_label()`](reference/spritestudioplayer2d.md#set_animation_section_by_label)、[`get_label_table()`](reference/spritestudioplayer2d.md#get_label_table) |
| 自分で進める、物理ステップで進める | [`animation_process_mode`](reference/spritestudioplayer2d.md#animation_process_mode)、[`advance()`](reference/spritestudioplayer2d.md#advance) |
| 滑らかさと負荷を調整する | [`frame_skip_enabled`](reference/spritestudioplayer2d.md#frame_skip_enabled)、[`sub_frame_enabled`](reference/spritestudioplayer2d.md#sub_frame_enabled) |
| 描画位置をずらす・反転する | [`offset`](reference/spritestudioplayer2d.md#offset)、[`flip_h`](reference/spritestudioplayer2d.md#flip_h)、[`flip_v`](reference/spritestudioplayer2d.md#flip_v) |
| `AnimationPlayer` のタイムラインから動かす | トラックで [`frame_no`](reference/spritestudioplayer2d.md#frame_no) と [`current_animation`](reference/spritestudioplayer2d.md#current_animation) を動かす |

ガイド: [スクリプト制御とイベント](../workflow/usage_scripting.md)、[パフォーマンスチューニング](../workflow/tips.md)、[AnimationPlayer 連携](../workflow/animation_player.md)

## イベント

| 知りたいとき | 接続するシグナル |
| --- | --- |
| アニメーションの開始・切り替え・終了・ループ | [`animation_started`](reference/spritestudioplayer2d.md#animation_started)、[`animation_changed`](reference/spritestudioplayer2d.md#animation_changed)、[`animation_finished`](reference/spritestudioplayer2d.md#animation_finished)、[`animation_looped`](reference/spritestudioplayer2d.md#animation_looped) |
| そのフレームのポーズが確定したとき（パーツへの追従や重ね描き） | [`frame_updated`](reference/spritestudioplayer2d.md#frame_updated) |
| タイムラインがユーザーデータのキーに来たとき | [`user_data`](reference/spritestudioplayer2d.md#user_data) |
| タイムラインがシグナルのキーに来たとき | [`signal_emitted`](reference/spritestudioplayer2d.md#signal_emitted) |
| タイムラインがサウンドのキーに来たとき | [`audio`](reference/spritestudioplayer2d.md#audio) |

ガイド: [スクリプト制御とイベント](../workflow/usage_scripting.md#シグナルによるイベント駆動の実装)、[payload のキーと型](../workflow/usage_scripting.md#payload-のフィールド)

## パーツとキャンバス

| やりたいこと | 使うもの |
| --- | --- |
| パーツを一覧する、名前をインデックスに変える | [`get_part_names()`](reference/spritestudioplayer2d.md#get_part_names)、[`find_part_index()`](reference/spritestudioplayer2d.md#find_part_index) |
| このフレームでのパーツの位置を読む | [`get_part_transform()`](reference/spritestudioplayer2d.md#get_part_transform)、[`get_part_quad()`](reference/spritestudioplayer2d.md#get_part_quad)、[`is_part_hidden()`](reference/spritestudioplayer2d.md#is_part_hidden) |
| ポインタの下にあるパーツを調べる | [`hit_test_part()`](reference/spritestudioplayer2d.md#hit_test_part) |
| 別のノードをパーツに追従させる | [`SpriteStudioPartAttachment2D`](reference/spritestudiopartattachment2d.md): [`part_name`](reference/spritestudiopartattachment2d.md#part_name)、[`remote_path`](reference/spritestudiopartattachment2d.md#remote_path)、[`on_part_hidden`](reference/spritestudiopartattachment2d.md#on_part_hidden) |
| アニメーションを作ったときのキャンバスを読む | [`get_canvas_size()`](reference/spritestudioplayer2d.md#get_canvas_size)、[`get_canvas_rect()`](reference/spritestudioplayer2d.md#get_canvas_rect)。アニメーション名で引くなら [`SSABResource.get_canvas_rect()`](reference/ssabresource.md#get_canvas_rect) |

ガイド: [パーツトラッキング](../workflow/usage_scripting.md#パーツトラッキング指定パーツへの追従)、[画面外のプレイヤーを止める](../workflow/tips.md#画面外のプレイヤーを止める)

## パーツの見た目を変える

| やりたいこと | 使うもの |
| --- | --- |
| パーツの色を変える | [`set_part_color_override()`](reference/spritestudioplayer2d.md#set_part_color_override)、[`set_part_color_override_corners()`](reference/spritestudioplayer2d.md#set_part_color_override_corners)。合成は [`ColorBlendOperation`](reference/spritestudioplayer2d.md#colorblendoperation) |
| パーツに別のセルを表示する | [`set_part_cell_override()`](reference/spritestudioplayer2d.md#set_part_cell_override)。名前は [`get_cellmap_names()`](reference/spritestudioplayer2d.md#get_cellmap_names) と [`get_cell_names()`](reference/spritestudioplayer2d.md#get_cell_names) で引く |
| パーツを隠す・表示する | [`set_part_visibility_override()`](reference/spritestudioplayer2d.md#set_part_visibility_override) |
| 上書きをいつまで続けるか決める | [`OverridePriority`](reference/spritestudioplayer2d.md#overridepriority) |
| 上書きを外す | [`clear_part_color_override()`](reference/spritestudioplayer2d.md#clear_part_color_override)、[`clear_part_cell_override()`](reference/spritestudioplayer2d.md#clear_part_cell_override)、[`clear_part_visibility_override()`](reference/spritestudioplayer2d.md#clear_part_visibility_override)、[`clear_all_part_overrides()`](reference/spritestudioplayer2d.md#clear_all_part_overrides) |
| 名前の検索を省く | それぞれの `*_by_index` 版。インデックスは [`find_part_index()`](reference/spritestudioplayer2d.md#find_part_index) で引く |
| テクスチャを丸ごと差し替える（着せ替え） | [`set_cellmap_texture()`](reference/spritestudioplayer2d.md#set_cellmap_texture) |

ガイド: [パーツオーバーライド](../workflow/usage_scripting.md#パーツオーバーライドパーツカラー--セル--表示指定)、[動的テクスチャ差し替え](../workflow/usage_scripting.md#動的テクスチャ差し替え-アバターの着せ替え)

## モーションブレンド

| やりたいこと | 使うもの |
| --- | --- |
| 今のアニメーションに別のアニメーションを重ねる | [`set_track_animation()`](reference/spritestudioplayer2d.md#set_track_animation)、[`set_track_alpha()`](reference/spritestudioplayer2d.md#set_track_alpha)、[`set_track_blend()`](reference/spritestudioplayer2d.md#set_track_blend) |
| 滑らかに切り替える | [`crossfade()`](reference/spritestudioplayer2d.md#crossfade)、[`fade_track()`](reference/spritestudioplayer2d.md#fade_track)、[`get_track_fade_progress()`](reference/spritestudioplayer2d.md#get_track_fade_progress)、[`cancel_track_fade()`](reference/spritestudioplayer2d.md#cancel_track_fade) |
| 重ねるアニメーションをトラック 0 と位相を揃えて始める | [`set_track_sync()`](reference/spritestudioplayer2d.md#set_track_sync) |
| 1 つのトラックで複数のアニメーションを混ぜる | [`add_track_source()`](reference/spritestudioplayer2d.md#add_track_source)、[`set_source_weight()`](reference/spritestudioplayer2d.md#set_source_weight)、[`get_track_main_source()`](reference/spritestudioplayer2d.md#get_track_main_source) |
| トラックごとに速さ・フレームレート・向き・ループ回数を決める | [`set_track_speed()`](reference/spritestudioplayer2d.md#set_track_speed)、[`set_track_frame_rate()`](reference/spritestudioplayer2d.md#set_track_frame_rate)、[`set_track_playback_direction()`](reference/spritestudioplayer2d.md#set_track_playback_direction)、[`set_track_loop_count()`](reference/spritestudioplayer2d.md#set_track_loop_count) |
| トラックやソースのフレームを移す | [`set_track_frame()`](reference/spritestudioplayer2d.md#set_track_frame)、[`set_source_frame()`](reference/spritestudioplayer2d.md#set_source_frame) |
| どの層がイベントを出すか決める | [`set_source_event_threshold()`](reference/spritestudioplayer2d.md#set_source_event_threshold)、[`set_track_outgoing_event_threshold()`](reference/spritestudioplayer2d.md#set_track_outgoing_event_threshold) |
| トラックの様子を調べる、空にする | [`get_track_count()`](reference/spritestudioplayer2d.md#get_track_count)、[`is_track_finished()`](reference/spritestudioplayer2d.md#is_track_finished)、[`track_just_looped()`](reference/spritestudioplayer2d.md#track_just_looped)、[`clear_track()`](reference/spritestudioplayer2d.md#clear_track) |

ガイド: [モーションブレンド](../workflow/motion_blending.md)

## サウンド

| やりたいこと | 使うもの |
| --- | --- |
| 組み込みのサウンド再生のオン・オフ、音量、バス | [`play_audio`](reference/spritestudioplayer2d.md#play_audio)、[`audio_volume`](reference/spritestudioplayer2d.md#audio_volume)、[`audio_bus`](reference/spritestudioplayer2d.md#audio_bus) |
| サウンドを自前のオーディオ処理へ渡す | [`audio_backend`](reference/spritestudioplayer2d.md#audio_backend) に、[`_play_audio()`](reference/spritestudioaudiobackend.md#_play_audio) を実装した [`SpriteStudioAudioBackend`](reference/spritestudioaudiobackend.md) を設定する |
| 再生はそのままでサウンドに反応する | [`audio`](reference/spritestudioplayer2d.md#audio) |
| サウンドのイベントからファイルを引く | [`SSABResource.get_sound_stream()`](reference/ssabresource.md#get_sound_stream)、[`SSABResource.get_sound_info()`](reference/ssabresource.md#get_sound_info) |

ガイド: [サウンド再生](../workflow/audio.md)

## ボタン

| やりたいこと | 使うもの |
| --- | --- |
| アニメーションからボタンを作る | [`SpriteStudioButton`](reference/spritestudiobutton.md)。子に `SpriteStudioPlayer2D` を置く |
| 状態のラベル以外を再生する | [`state_clips`](reference/spritestudiobutton.md#state_clips) |
| 絵をボタンに収める | [`stretch_mode`](reference/spritestudiobutton.md#stretch_mode)、[`alignment_horizontal`](reference/spritestudiobutton.md#alignment_horizontal)、[`alignment_vertical`](reference/spritestudiobutton.md#alignment_vertical) |
| 絵の上だけでクリックを受ける | [`hit_parts`](reference/spritestudiobutton.md#hit_parts)、[`hit_on_artwork`](reference/spritestudiobutton.md#hit_on_artwork) |
| 動きを抑える | [`reduced_motion`](reference/spritestudiobutton.md#reduced_motion) |

ガイド: [UI ボタン](../workflow/ui_buttons.md)

## プレイヤーなしでリソースを扱う

| やりたいこと | 使うもの |
| --- | --- |
| コードから読み込む・保存する | [`load_from_file()`](reference/ssabresource.md#load_from_file)、[`save_to_file()`](reference/ssabresource.md#save_to_file)、[`data`](reference/ssabresource.md#data) |
| ファイルが使えるか確かめる | [`is_valid()`](reference/ssabresource.md#is_valid) |
| アニメーション・セルマップ・セルを一覧する | [`get_animation_names()`](reference/ssabresource.md#get_animation_names)、[`get_cellmap_names()`](reference/ssabresource.md#get_cellmap_names)、[`get_cell_names()`](reference/ssabresource.md#get_cell_names) |
| アニメーション名でキャンバスを読む | [`get_canvas_size()`](reference/ssabresource.md#get_canvas_size)、[`get_canvas_rect()`](reference/ssabresource.md#get_canvas_rect) |
| アニメーションを続けて再生する | `.ssqb` は使わない（[`SSQBResource`](reference/ssqbresource.md) は読み込めるが、再生するノードはない）。[`animation_finished`](reference/spritestudioplayer2d.md#animation_finished) でつなぐ。[SSAB と SSQB の使い分け](../workflow/tips.md#ssab-と-ssqb-の使い分け) を参照 |
