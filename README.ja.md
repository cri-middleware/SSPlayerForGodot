[**English**](./README.md) | [**日本語**](./README.ja.md)

# SpriteStudio Player for Godot

**Godot のゲームに、プロフェッショナルな2Dアニメーションを。直感的な使いやすさと、極限のパフォーマンスを両立するプラグイン。**

▶️ **[ブラウザでライブデモを試す](https://cri-middleware.github.io/SSPlayerForGodot/demo/)** — Godot の Web 書き出しで再生する SpriteStudio アニメーションをブラウザで見られます。インストールは要りません。

**[SpriteStudio](https://www.webtech.co.jp/spritestudio/)** のアニメーション (`.ssab`) を [Godot Engine](https://godotengine.org/) 上で再生するためのハイパフォーマンスな拡張プラグイン（GDExtension / カスタムモジュール）です。Godot の強力な機能と、専用アニメーションツールの表現力を組み合わせることで、リッチな2Dゲーム開発をサポートします。

## ✨ SpriteStudio を Godot で使うメリット

- **キャラクターが“生きる”。** 呼吸・まばたき、なびく髪や衣装、斬撃・魔法のエフェクトまで——動きは専用エディタ（SpriteStudio）でボーン・メッシュ変形・パーティクルを使ってビジュアルに作り込み、Godot はそれを再生するだけ。再生中のアニメーションはトラックに重ねたりクロスフェードしたりでき、歩きから走りへも飛ばずになめらかにつながります。`AnimationPlayer` で組み直す必要はありません。
- **キャラクターだけでなく、エフェクトや UI、シーン全体も。** キャラクター・背景・エフェクト・UI を組み合わせたカットシーンや画面全体の演出をエディタで作り、Godot では 1 つのアニメーションとして再生できます。`SpriteStudioButton` を使えば、ホバー・押下・無効・フォーカスごとに別の区間を再生する Godot のボタンにもなります。
- **いつものノードとして使える。** `SpriteStudioPlayer2D` は他のノードと同じようにシーンに置き、GDScript から操作できます（タイムラインのキーからのシグナル通知や、実行時のパーツ単位の上書きにも対応）。アニメーションはシーンの外の専用ファイルに入るので、チーム開発でシーンの Git コンフリクトが起きにくくなります。
- **SpriteStudio と Godot をシームレスに往復。** `.sspj` を SS Importer ドックにドロップすれば、エディタ内で変換されます。直したくなったらインスペクターの **Open SSPJ** で SpriteStudio を開いて保存し、**Reconvert** を押すだけ。書き出しの手作業は要りません。
- **パース不要の読み込みと SIMD で、軽く滑らかに。** `.ssab` は FlatBuffers のバイナリをそのまま読むので、読み込み時のパースがありません。ポーズ計算は SIMD で最適化した Rust コアが担い、モバイルや大量のキャラクターを出すゲームでも滑らかに動きます。**サブフレーム補間**をオンにすれば、高リフレッシュレートのディスプレイにも追従します。

## 📚 ドキュメント

詳細な使い方は `docs/` フォルダ内のドキュメントにあります。主な機能・対応バージョンもそちらです。

- [**ドキュメントサイト (ホスト版)**](https://cri-middleware.github.io/SSPlayerForGodot/ja/)
- [**ドキュメント (日本語)**](./docs/ja/index.md)
- [**Documentation (English)**](./docs/en/index.md)
- [**AI アシスタント向け**](https://cri-middleware.github.io/SSPlayerForGodot/ja/llms.txt) — このドキュメントを Markdown で提供します。`llms.txt` はページの目次、`llms-full.txt` は全ページを 1 ファイルにまとめたものです。インストールしたアドオンにも、同じページ（英語）が `addons/spritestudio/` に入っています
- [**SpriteStudio Docs（ポータル）**](https://cri-middleware.github.io/SpriteStudio-Docs/ja/) — SDK と全公式 Player の入口。コーディングアシスタントに SpriteStudio を教える[プラグイン](https://cri-middleware.github.io/SpriteStudio-Docs/ja/ai/)もあります

## 🚀 GDExtension を用いたクイックスタート

**ゲームで使う場合**はこのまま下へ。アドオンを入れる → `.sspj` をエディタに D&D → ノードを置く。その先（スクリプト制御、シグナル、パーツ単位の上書き）も同じ道の続きで、[ドキュメント](./docs/ja/index.md)にあります。
**Player 自体や、その下の Rust ランタイムを変更する場合**は [CONTRIBUTING.md](./CONTRIBUTING.md) と[ビルドガイド](./docs/ja/development/build.md)へ。変更した版の使い方と Godot での確かめ方もビルドガイドに、層とファイルをまたぐ設計の理由は[プレイヤーの構成](./docs/ja/development/architecture.md)にあります。

[公式サイト](https://godotengine.org/download/) から 4.7 以降の Godot エディタを用意してください。対応するのは **SpriteStudio 7.6 以上**で作成されたプロジェクトです。

1. **配置**: [`ssplayer-godot-extension-4.7.zip`](https://github.com/cri-middleware/SSPlayerForGodot/releases/latest/download/ssplayer-godot-extension-4.7.zip)（常に最新リリースを指す恒久リンク。すべての版は [GitHub Releases](https://github.com/cri-middleware/SSPlayerForGodot/releases) にあります）をダウンロードします。展開して `addons` フォルダをご自身の Godot プロジェクトのルートにコピーし、エディタを再起動します。
2. **インポート**: `.sspj` をファイルマネージャーから **SS Importer** ドックへドラッグ＆ドロップします。ドックの既定の出力先 `res://ssab_generated/` の下に、`.sspj` と同じ名前のフォルダで変換されます（[アセットのインポートとエディタ連携](./docs/ja/workflow/usage_asset_pipeline.md) を参照）。

   ```
   MyGame/                         ← project.godot のあるフォルダ
   ├── addons/
   │   └── spritestudio/           ← ZIP の addons/ から
   │       ├── spritestudio.gdextension
   │       ├── bin/
   │       └── …
   ├── ssab_generated/
   │   └── Ringo/                  ← Ringo.sspj から変換される
   │       ├── Ringo.ssab
   │       ├── Ringo.png
   │       └── …
   └── project.godot
   ```

3. **再生**: ファイルシステムドックから `res://ssab_generated/Ringo/Ringo.ssab` を 2D ビューポートへドラッグ＆ドロップします。`Ssab` プロパティにそのパックが入り、先頭のアニメーションが選ばれた `SpriteStudioPlayer2D` ノードが置かれます。**SpriteStudio** ボトムパネルの **Play from start** ボタンを押すとエディタ上で再生され、シーンを実行しても再生されます。

SpriteStudio のデータが手元に無くても始められます。[公式のサンプルデータ](https://www.webtech.co.jp/help/ja/spritestudio7/download/sample/)がそのまま使えます。キャラクターなら [Ringo](https://www.webtech.co.jp/help/ja/spritestudio7/download/sample/#ringo)、エフェクトを含むものなら [パーティクル](https://www.webtech.co.jp/help/ja/spritestudio7/download/sample/#Perticle_sample) が手頃です。自分のアニメーションを作るには SpriteStudio 本体を使います（[製品サイト](https://www.webtech.co.jp/spritestudio/)）。

**次に読む:** [インストール](./docs/ja/setup/install.md) · [基本的な使い方](./docs/ja/workflow/usage_basic.md) · [制約と適用範囲](./docs/ja/limitations.md) · [トラブルシューティング](./docs/ja/troubleshooting.md) · [v1.x からのマイグレーション](./docs/ja/migration_from_v1.md)

## 🔗 関連リポジトリ

- [SpriteStudio Docs](https://cri-middleware.github.io/SpriteStudio-Docs/ja/) — SDK と公式 Player のドキュメントポータル
- [SpriteStudio-SDK](https://github.com/cri-middleware/SpriteStudio-SDK) — `libssruntime` / `libssconverter` を提供する SDK 本体
- [SSConverterGUI](https://github.com/cri-middleware/SSConverterGUI) — Player なしで `.sspj` を変換できるデスクトップ GUI

## 📄 ライセンス

[LICENSE.md](./LICENSE.md)（正文）を参照してください。参考訳は [LICENSE.ja.md](./LICENSE.ja.md) にあります。

サードパーティライブラリ（FlatBuffers, SpriteStudio-SDK の依存クレートなど）のライセンスについては、[THIRD_PARTY_NOTICES.md](./THIRD_PARTY_NOTICES.md) を参照してください。
