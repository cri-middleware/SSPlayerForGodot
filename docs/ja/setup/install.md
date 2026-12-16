# 📥 インストール

SpriteStudio Player for Godot を使い始めるための手順です。

## 対応プラットフォーム

| プラットフォーム | 対応 | 備考 |
|---|---|---|
| Windows | ✅ | x86_64 |
| macOS | ✅ | Apple シリコンと Intel（universal ビルド） |
| Linux | ✅ | x86_64。Ubuntu 24.04 以降相当の glibc が必要 |
| Android | ✅ | `arm64-v8a`・`armeabi-v7a`・`x86_64` |
| iOS | ✅ | 実機とシミュレータ。macOS と Xcode が必要 |
| Web | ✅ | シングルスレッド。SIMD が必須（[詳細](../limitations.md#web-wasm)） |
| Nintendo Switch / Nintendo Switch 2 | 順次対応予定 | |
| PlayStation 5 | 順次対応予定 | |
| Xbox Series X\|S | 順次対応予定 | |

コンソール向けは公開の Release に含まれません。対応前のプラットフォームも含め、[お問い合わせフォーム](https://www.webtech.co.jp/help/ja/spritestudio7/inquiries/ssplayer_tool/)からご相談ください。

## A. SpriteStudio Player for Godot の GDExtension を利用する (推奨)

ビルド作業なしでプラグインを利用できる最短の手順です。

1. [公式サイト](https://godotengine.org/download/) より 4.7 以降の Godot Engine をダウンロードします。
2. [`ssplayer-godot-extension-4.7.zip`](https://github.com/cri-middleware/SSPlayerForGodot/releases/latest/download/ssplayer-godot-extension-4.7.zip)（常に最新リリースを指す恒久リンク。すべての版は [GitHub Releases](https://github.com/cri-middleware/SSPlayerForGodot/releases) にあります）をダウンロードします。[上の表](#対応プラットフォーム)で ✅ の付いた全プラットフォーム向けのバイナリが 1 つの ZIP に入っています。
3. ダウンロードした ZIP を解凍し、中にある `addons` フォルダをそのまま Godot プロジェクトのルートディレクトリにコピーします。

    ```
    MyGame/                         ← project.godot のあるフォルダ
    ├── addons/
    │   └── spritestudio/           ← ZIP の addons/ から
    │       ├── spritestudio.gdextension
    │       ├── bin/
    │       └── …
    └── project.godot
    ```

4. Godot エディタを再起動すると `SpriteStudioPlayer2D` ノードや SS Importer ドックが利用可能になります。

## B. SpriteStudio Player for Godot のカスタムモジュールを組み込んだ Godot Engine を利用する

カスタムモジュールとしてビルドして利用する場合は、[ビルドガイド](../development/build.md) を参照してください。

## 次のステップ

インストールが完了したら、以下のいずれかへ進んでください。

- まだ `.ssab` を持っていない場合 → [アセットのインポートとエディタ連携](../workflow/usage_asset_pipeline.md) で SpriteStudio プロジェクト（`.sspj`）から `.ssab` を生成します。
- すでに `.ssab` がプロジェクト内にある場合 → [基本的な使い方](../workflow/usage_basic.md) でシーンへの配置と再生を行います。
