# 📜 スクリプトから再生する

インスペクターで **Ssab** と **Current Animation** を設定した `SpriteStudioPlayer2D` は、シーンの開始と同時に自分で再生します。**Autoplay** が既定でオンだからです。スクリプトでは、何をいつ再生するかを決めます。ノードに `.ssab` を渡し、アニメーションを選び、一時停止・再開・停止を行います。

## 読み込んで再生する

```gdscript
extends Node2D

@onready var player: SpriteStudioPlayer2D = $SpriteStudioPlayer2D

func _ready() -> void:
    var ssab: SSABResource = load("res://ssab_generated/Ringo/Ringo.ssab")
    player.set_ssab_resource(ssab)
    player.set_animation("walk")
    player.play()
```

- **パス。** 変換は `.sspj` ごとに、その名前のフォルダへ書き出します。`Ringo.sspj` なら `res://ssab_generated/Ringo/` です。正確なパスは、ファイルシステムドックで `.ssab` を右クリックし、**パスをコピー** で取れます。依存をたどるエクスポートモードでは、スクリプトが読み込むだけの `.ssab` は書き出されません。[エクスポートモードの選び方](generated_assets.md#エクスポートモードの選び方) を参照してください。
- **アニメーション名。** `get_animation_names()` が `.ssab` に入っているアニメーションを返します。インスペクターの **Current Animation** に並ぶものと同じです。
- **ループ。** `loop_count` の既定値は `-1` なので、止めるまでループします。1 回だけ再生するには、`play()` の前に `set_loop_count(1)` を呼びます。
- **切り替え。** `set_animation()` で別のアニメーションを選ぶと、ほかのアニメーションを再生中でも、新しいアニメーションの先頭で止まります。続けて `play()` を呼んでください。`play()` の引数は開始フレームで、アニメーション名ではありません。

## インスペクターの名前・プロパティ・メソッド

インスペクターの設定は、どれもプロパティです。ガイドではそのセッターを呼んでいますが、どちらも同じ働きをします。`player.loop_count = 1` は `player.set_loop_count(1)` と同じです。

| インスペクター | プロパティ | メソッド |
| --- | --- | --- |
| Ssab | `ssab` | `set_ssab_resource()`、`get_ssab_resource()` |
| Current Animation | `current_animation` | `set_animation()`、`get_current_animation()` |
| Autoplay | `autoplay` | `set_autoplay()`、`is_autoplay()` |
| Loop Count | `loop_count` | `set_loop_count()`、`get_loop_count()` |
| Speed Scale | `speed_scale` | `set_speed_scale()`、`get_speed_scale()` |

すべてのプロパティとそのセッター・ゲッターは、[クラスリファレンス](../api/reference/spritestudioplayer2d.md#properties)（英語）にあります。フレームレートと、再生の向き・スタイルはスクリプトからだけ設定でき、シーンには保存されません。

```gdscript
player.set_frame_rate(30)
player.set_playback_direction(
        SpriteStudioPlayer2D.PLAYBACK_DIRECTION_BACKWARD,
        SpriteStudioPlayer2D.PLAYBACK_STYLE_NORMAL)
```

- **定数** はクラスのものです。`SpriteStudioPlayer2D` を継承していないスクリプトからは、上のようにクラス名を付けて書きます。
- **逆再生** は `set_playback_direction()` で行います。負の `speed_scale` ではありません。`0` より小さい速度は `0` として保存され、再生ヘッドが止まります。

## スクリプトでノードを追加する

スクリプトで作ったノードにも、同じ呼び出しが使えます。

```gdscript
func spawn_ringo() -> SpriteStudioPlayer2D:
    var player := SpriteStudioPlayer2D.new()
    add_child(player)
    player.set_ssab_resource(load("res://ssab_generated/Ringo/Ringo.ssab"))
    player.set_animation("walk")
    player.play()
    return player
```

## 一時停止・再開・停止

```gdscript
func _process(_delta: float) -> void:
    # スペースキーで一時停止 / 再開
    if Input.is_action_just_pressed("ui_accept"):
        if player.is_pausing():
            player.resume()
        elif player.is_playing():
            player.pause()
        else:
            # 停止済み。play() は区間の先頭から再生し直します。
            player.play()
```

> [!IMPORTANT]
> 状態は 2 つではなく 3 つです。**`is_playing()` は一時停止中も `true` のまま**であり（一時停止は「保持」であって「停止」ではありません）、保持中かどうかを区別するのが `is_pausing()` です。初回の `play()` の前と `stop()` の後は、どちらも `false` になります。
>
> **`play()` は「再開」ではありません。** 区間の先頭へ巻き戻し、ループ回数を再設定します。保持の解除は `resume()`、停止位置からの続きは `play(get_frame_no())` を使ってください。

独立再生のインスタンスパーツとエフェクトパーツが動くのは、アニメーションの再生中だけです。`pause()`・`stop()` のほか、最後のループを終えたときも、その場で止まります。`resume()` で続きから動き、`play()` で最初からやり直します。

アニメーションを最初のフレームで表示しておき、後から動かすには、`play()` の直後に `pause()` を呼びます。開始フレームは描かれますが、そのイベント（`user_data`・`signal_emitted`・`audio`）と音は待機し、`resume()` の後の最初の更新で 1 回だけ届きます。`stop()` した場合は届かず、次の `play()` が自分の開始フレームの分を届けます。別のフレームで待機させるには、`play()` にフレームを渡してください。

`set_animation_section()` は、再生ヘッドを区間の先頭（逆再生なら末尾）へ動かします。一時停止中・停止中・終了後のプレイヤーも、その位置で描き直されます。

> [!NOTE]
> **アニメーション切り替えで残るもの。** 設定したものはすべて残ります。`Loop Count` / `Speed Scale` / `Frame Skip Enabled` / `Sub Frame Enabled`、`frame_rate` の上書き、再生**方向とスタイル** はいずれも `set_animation()` を跨いで保持されます。リセットされるのは **再生区間** だけで、新しいクリップ自身の範囲に戻ります。
>
> 方向・スタイル・フレームレートはスクリプトから設定し、シーンには保存されません（[インスペクターの名前・プロパティ・メソッド](#インスペクターの名前プロパティメソッド)）。

## 再生し終わったら処理をする

待機に戻る、使い捨ての演出を消すなど、アニメーションを再生し終えてから処理をするには、`animation_finished` シグナルを `await` します。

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

使い捨ての演出は、同じ方法で自分を消せます。

```gdscript
func play_once_and_free(effect: SpriteStudioPlayer2D) -> void:
    effect.set_loop_count(1)
    effect.play()
    await effect.animation_finished
    effect.queue_free()
```

- `animation_finished` は最後のループのあとにしか来ません。既定の `loop_count` は `-1` なので、そのままでは来ず、`await` も戻りません。先に回数を設定してください。
- ループ回数はアニメーションを切り替えても残ります。ループさせるアニメーションでは `-1` に戻します。
- `await` を含む関数はコルーチンになります。終わるまで待ちたい呼び出し側は `await attack_then_wait()` と書きます。
- 1 回きりでなく、終わるたびに処理するなら、シグナルを接続します（[スクリプト制御とイベント](usage_scripting.md#実装例-アニメーションの連続再生)）。

## 次に読む

- アニメーションの終了・ループ・タイムラインのキーに応じて処理する: [スクリプト制御とイベント](usage_scripting.md#シグナルによるイベント駆動の実装)
- 再生のメソッドを用途別に: [用途別の API 索引](../api/index.md#再生)
