# 🕹️ SpriteStudio Player for Godot

[SpriteStudio](https://www.webtech.co.jp/spritestudio/) で作成したアニメーションを [Godot Engine](https://godotengine.org/) 上で再生するためのプラグインです。`.sspj` を **SS Importer** ドックにドラッグし、変換された `.ssab` を 2D ビューポートへドロップすれば、コードを書かずに再生できます。

> [!TIP] ブラウザで試す
> [▶️ サンプルプロジェクトを再生する](https://cri-middleware.github.io/SSPlayerForGodot/demo/) — `examples/Ringo` を Web 向けに書き出し、本ドキュメントと同じサイトで公開しています。インストールは不要です。

> [!TIP] SpriteStudio のデータが手元に無くても始められます
> [公式のサンプルデータ](https://www.webtech.co.jp/help/ja/spritestudio7/download/sample/)がそのまま使えます。キャラクターなら
> [Ringo](https://www.webtech.co.jp/help/ja/spritestudio7/download/sample/#ringo)、エフェクトを含むものなら [パーティクル](https://www.webtech.co.jp/help/ja/spritestudio7/download/sample/#Perticle_sample) が手頃です。自分のアニメーションを作るには SpriteStudio 本体を使います（[製品サイト](https://www.webtech.co.jp/spritestudio/)）。

## 目次

- **セットアップ**
    - [インストール](setup/install.md)
- **ワークフロー**
    - [アセットのインポートとエディタ連携](workflow/usage_asset_pipeline.md)
    - [基本的な使い方](workflow/usage_basic.md)
    - [スクリプトから再生する](workflow/script_playback.md)
    - [スクリプト制御とイベント](workflow/usage_scripting.md)
    - [モーションブレンド](workflow/motion_blending.md)
    - [UI ボタン](workflow/ui_buttons.md)
    - [サウンド再生](workflow/audio.md)
    - [AnimationPlayer との連携](workflow/animation_player.md)
    - [プロジェクトのエクスポート](workflow/export.md)
    - [生成アセットの構成と配信](workflow/generated_assets.md)（依存関係・エクスポートモード・`.pck`）
- **応用**
    - [CLI コンバートと自動化](workflow/import.md)
    - [コマンドラインで再生を検証する](workflow/verify_playback.md)（ヘッドレスでの確認と PNG スナップショット。CI やコーディングアシスタント向け）
    - [パフォーマンスチューニングと高度な設定](workflow/tips.md)
- **API リファレンス**
    - [用途別の API 索引](api/index.md)
    - クラスリファレンス（英語）: [`SpriteStudioPlayer2D`](api/reference/spritestudioplayer2d.md)、[`SpriteStudioButton`](api/reference/spritestudiobutton.md)、[`SpriteStudioPartAttachment2D`](api/reference/spritestudiopartattachment2d.md)、[`SpriteStudioAudioBackend`](api/reference/spritestudioaudiobackend.md)、[`SSABResource`](api/reference/ssabresource.md)、[`SSQBResource`](api/reference/ssqbresource.md)
- [トラブルシューティング](troubleshooting.md)
- [制約と適用範囲](limitations.md)
- [v1.x からのマイグレーション](migration_from_v1.md)
- **Player・SDK 開発者向け**
    - [ビルドガイド](development/build.md)
    - [プレイヤーの構成](development/architecture.md)（層と、この作りになっている理由）
- **ライセンス**
    - [ライセンス](license.md)
    - [サードパーティライセンス](third_party_notices.md)

## 主な機能 (Key Features)

- **キャラクターが“生きる”。** 呼吸・まばたき、なびく髪や衣装、斬撃・魔法のエフェクトまで——動きは専用エディタ（SpriteStudio）でボーン・メッシュ変形・パーティクル・パーツ単位のアドオンシェーダを使ってビジュアルに作り込み、Godot はそれを再生するだけ。再生中のアニメーションはトラックに重ねたりクロスフェードしたりでき、歩きから走りへも飛ばずになめらかにつながります（[モーションブレンド](workflow/motion_blending.md)）。`AnimationPlayer` で組み直す必要はありません。
- **キャラクターだけでなく、エフェクトや UI、シーン全体も。** キャラクター・背景・エフェクト・UI を組み合わせたカットシーンや画面全体の演出をエディタで作り、Godot では 1 つのアニメーションとして再生できます。`SpriteStudioButton` を使えば、ホバー・押下・無効・フォーカスごとに別の区間を再生する Godot のボタンにもなります（[UI ボタン](workflow/ui_buttons.md)）。
- **いつものノードとして使える。** `SpriteStudioPlayer2D` は他のノードと同じようにシーンに置き、GDScript から操作できます（タイムラインのキーからのシグナル通知、設定不要のサウンド再生、実行時のパーツ単位の上書き、セルマップのテクスチャ差し替えに対応 — [スクリプト制御とイベント](workflow/usage_scripting.md)）。アニメーションはシーンの外の専用ファイルに入るので、チーム開発でシーンの Git コンフリクトが起きにくくなります。
- **SpriteStudio と Godot をシームレスに往復。** `.sspj` を SS Importer ドックにドロップすれば、エディタ内で変換されます（[アセットのインポートとエディタ連携](workflow/usage_asset_pipeline.md)）。直したくなったらインスペクターの **Open SSPJ** で SpriteStudio を開いて保存し、**Reconvert** を押すだけ。書き出しの手作業は要りません。
- **パース不要の読み込みと SIMD で、軽く滑らかに。** `.ssab` は FlatBuffers のバイナリをそのまま読むので、読み込み時のパースがありません。ポーズ計算は SIMD で最適化した Rust コアが担い、モバイルや大量のキャラクターを出すゲームでも滑らかに動きます。**サブフレーム補間**をオンにすれば、高リフレッシュレートのディスプレイにも追従します。

## 対応バージョン

- **Godot Engine**: 4.7 以降。
- **SpriteStudio**: SpriteStudio 7.6 以上で作成されたプロジェクト。

## AI アシスタント向け

このドキュメントは Markdown でも公開しています。ページを 1 枚ずつ貼り付けなくても、AI アシスタントにそのまま渡せます。

- [`llms.txt`](https://cri-middleware.github.io/SSPlayerForGodot/ja/llms.txt) はページの目次で、アシスタントが最初に読んで必要なページを選ぶためのものです。[`llms-full.txt`](https://cri-middleware.github.io/SSPlayerForGodot/ja/llms-full.txt) は全ページを 1 ファイルにまとめたものです。
- このサイトでは、各ページのタイトルの横のボタンで、そのページの Markdown をコピーできます。
- インストールしたアドオンにも、その版と同じページ（英語）が `addons/spritestudio/` に入っています。入口は `README.md` で、プロジェクトで作業するアシスタントはネットワークなしで読めます。
- 公式の全サイトとパッケージについては、ポータルの [アシスタントに渡すドキュメント](https://cri-middleware.github.io/SpriteStudio-Docs/ja/ai/docs/) にあります。このドキュメントを開く前からアシスタントに SpriteStudio を教えるには、[プラグイン](https://cri-middleware.github.io/SpriteStudio-Docs/ja/ai/) を入れてください。

## 関連リポジトリ

- [SpriteStudio Docs](https://cri-middleware.github.io/SpriteStudio-Docs/ja/) — SDK と公式 Player のドキュメントポータル。SpriteStudio の用語は [用語集](https://cri-middleware.github.io/SpriteStudio-Docs/ja/sdk/glossary/#-制作---spritestudio-側) にあります。
- [SpriteStudio-SDK](https://github.com/cri-middleware/SpriteStudio-SDK) — `libssruntime` / `libssconverter` を提供する SDK 本体。
- [SSConverterGUI](https://github.com/cri-middleware/SSConverterGUI) — Player を介さず `.sspj` を変換するデスクトップ GUI。
