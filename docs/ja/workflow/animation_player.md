# 🎞️ AnimationPlayer との連携 (シネマティクスとステートマシン)

Godot 標準の `AnimationPlayer` と組み合わせることで、`SpriteStudioPlayer2D` のアニメーション再生を Godot の強力なタイムライン機能やステートマシン機能と連携させることができます。

これにより、**攻撃判定（Hitbox）の同期、効果音（SE）の再生タイミング、カメラの揺らし、カットシーンの作成**などを、複雑なコードを書かずに視覚的に行えるようになります。

---

## 1. アニメーションライブラリの生成

`SpriteStudioPlayer2D` を `AnimationPlayer` で制御するためには、まず対象の `.ssab` に含まれるすべてのアニメーション（walk, attack など）を Godot が読み込める `AnimationLibrary`（`_anims.res`）に変換する必要があります。

1. Godot エディタ上で、ファイルシステムドックの `.ssab` をダブルクリックするか、それを使う `SpriteStudioPlayer2D` を選択して、インスペクターにボタンを表示します。
2. インスペクター上部、**Reconvert** の隣にある **「Gen AnimLib」** ボタン（AnimationPlayer 用ライブラリの生成）をクリックします。
3. 成功すると、同じフォルダに `[元のファイル名]_anims.res` というファイルが生成されます。

> [!NOTE]
> 生成された `_anims.res` の中には、元の SpriteStudio アニメーションと同じ名前の「Value Track（値トラック）」が自動生成されています。このトラックは対象ノードの `current_animation`（アニメーション名）と `frame_no`（再生ヘッド）を制御します。

### アニメーションを変えたとき

Reconvert は `_anims.res` を作り直しません。SpriteStudio でアニメーションを足す・名前を変える・消す、フレーム数や FPS を変える、のどれかをしたときは、Reconvert のあとで **Gen AnimLib** を押し直してください。押し直すまでは、足したアニメーションが AnimationPlayer の一覧に出ず、名前を変えたものや消したものは一覧に残り、尺と速度も前のままです。開いているシーンの AnimationPlayer には、押し直した時点で反映されます。ポーズや動きだけを直したときは、Reconvert だけで反映されます（`_anims.res` が持つのは、アニメーション名・尺・フレーム番号だけです）。

> [!WARNING]
> Gen AnimLib は `_anims.res` を丸ごと作り直します。このライブラリのアニメーションにトラックを足している場合（[3. 応用例](#3-応用例)）、押し直すとそのトラックは消えます。押し直す前に「アニメーション」パネルの **「編集」＞「トラックをコピー…」** で控え、押し直したあとに **「トラックを貼り付け」** で戻してください。

---

## 2. AnimationPlayer のセットアップ

生成されたライブラリを実際にシーンへ適用する手順です。

1. **ノードの準備** シーン上に `SpriteStudioPlayer2D` ノードを配置し、対象の `.ssab` を `Ssab` にセットして、**Autoplay** をオフにします。再生ヘッドは `AnimationPlayer` が駆動するため、ノード自身も再生していると毎フレーム競合します。`play()` も呼ばないでください。
2. **AnimationPlayer の追加** シーン内に `AnimationPlayer` ノードを追加します。
3. **ターゲットの指定（重要！）** 追加した `AnimationPlayer` ノードを選択し、インスペクター内の **`Root Node`** を、手順1の **`SpriteStudioPlayer2D` ノード** に設定します。*※自動生成されたアニメーションは「対象ノード自身の `current_animation` と `frame_no` を制御する」ようになっているため、Root Node を対象ノードに向ける必要があります。*
4. **ライブラリの読み込み** エディタ下部の「アニメーション (Animation)」パネルを開き、「アニメーション」メニュー ＞ **「アニメーションの管理... (Manage Animations)」** をクリックします。出てきたウィンドウのフォルダアイコン（ライブラリをロード）を押し、生成された `_anims.res` を読み込みます。

これで AnimationPlayer のドロップダウンに、SpriteStudio で作成したアニメーション一覧が表示されるようになります！

`AnimationPlayer` が再生ヘッドを駆動しているあいだは、到達したフレームごとに、そのフレームの `user_data`・`signal_emitted`・`audio` が 1 回発火します。飛び越えたフレームは発火しません。

> [!IMPORTANT]
> **`AnimationPlayer` が再生ヘッドを駆動しているあいだは、組み込みのサウンドは鳴りません。** 毎フレームの設定がシークになり、シークでは音が鳴らないためです。音は同じタイムラインの **Audio Playback Track** か、`audio` シグナルから鳴らしてください。

---

## 3. 応用例

AnimationPlayer と連携できるようになると、以下のような高度な制御が可能になります。

### A. イベントや効果音との同期（Call Method Track / Audio Track）
AnimationPlayer のタイムライン上で「トラックを追加」し、`Call Method Track` や `Audio Playback Track` を追加します。「剣を振り下ろしたフレーム」に合わせて効果音を鳴らしたり、GDScript の `enable_hitbox()` 関数を呼び出したりするタイミングを、目で見ながら完璧に合わせることができます。

### B. ステートマシン（AnimationTree）の利用
シーンに `AnimationTree` ノードを追加し、`Anim Player` に上記の AnimationPlayer を割り当てます。
`Tree Root` に `AnimationNodeStateMachine` を設定することで、Idle（待機）→ Walk（歩き）→ Attack（攻撃）といった状態遷移を、コードではなくノード同士を矢印で繋ぐUI（ステートマシン）で構築できるようになります。

### C. カットシーン・シネマティクス
カメラ (`Camera2D`) の位置を動かすトラックや、背景の色を変えるトラックなどを追加することで、キャラクターの動きと完全に連動したイベントシーン（カットシーン）をひとつのタイムライン上で作成できます。

### D. 再生ヘッドを自分のトラックでキーフレームする
ライブラリを生成しなくても、ノードの `frame_no` を対象にした **プロパティトラック** で、タイムラインのほかのトラックと同期させてアニメーションをスクラブできます。

1. 上の手順 1 と同じく、`Ssab` を割り当てて `Current Animation` を選び、**Autoplay** をオフにします。
2. `AnimationPlayer` で、ノードの `frame_no` プロパティを対象に **プロパティトラック** を追加します。
3. `frame_no` を時間に沿ってキーフレームします（例：尺に合わせて `0` → 最終フレーム）。`frame_no` は float なので補間されます。
4. `AnimationPlayer` を再生します。

キー値は `AnimationPlayer` のアニメーション側に保存され（ノードの `frame_no` はシーンに保存されません）、同じトラックがランタイムでも再生を駆動します。
