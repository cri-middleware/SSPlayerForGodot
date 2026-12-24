# 🤖 CLI ツールによるコンバートと自動化

Godot エディタの「SS Importer」ドックを使った直感的なインポート方法は [アセットのインポートとエディタ連携](usage_asset_pipeline.md) を参照してください。

このドキュメントでは、Godot エディタを起動せずにコマンドラインから変換を行う方法を解説します。これは CI/CD (継続的インテグレーション) やビルドパイプラインに変換処理を組み込みたい場合、あるいは大量のアセットを一括変換したい場合に非常に便利です。コーディングアシスタントが自分のシェルで変換するときも、同じ手順です。

## SpriteStudio-SDK の `ssconverter-cli` を使う

SpriteStudio プロジェクト (`.sspj`) から SpriteStudio のランタイムバイナリ (`.ssab` / `.ssqb`) への変換は、SDK に同梱されている `ssconverter-cli` という独立したコマンドラインツールを使用して行われます（エディタのインポータは同じ変換を `libssconverter` で行います）。

### 1. ツールの取得

[SpriteStudio-SDK の Releases](https://github.com/cri-middleware/SpriteStudio-SDK/releases) から、該当プラットフォーム (Windows / macOS / Linux) 向けの `ssconverter-cli` バイナリをダウンロードします。選ぶのは、アドオンのビルドに使ったリリースです。アドオンの Release のノートに書かれていて、SS Importer ドックの下部の **converter:** 行にもその版が出ます。一致している必要があるのは `.ssab` のスキーマで、`ssconverter-cli --version` が表示します（`ssab schema v1`）。同じスキーマを表示するなら、ほかの SDK のリリースでも使えます。スキーマが違う `.ssab` は読み込めません。

### 2. コマンドラインからの実行

`.sspj` と、`-o` で書き込む先のプロジェクト内のフォルダを渡します。指定するのは、SS Importer ドックが書くフォルダ、つまりドックの出力フォルダ（変えていなければ `res://ssab_generated`）の中の、`.sspj` と同じ名前のフォルダです。こうすると、コマンドラインとドックが同じ場所に書きます。

**Windows:**
```powershell
.\ssconverter-cli.exe path\to\Ringo.sspj -o my_game\ssab_generated\Ringo
```

**macOS / Linux:**
```bash
./ssconverter-cli path/to/Ringo.sspj -o my_game/ssab_generated/Ringo
```

`-o` を付けないと、元の `.sspj` と同じディレクトリに `<sspj 名>/` フォルダが作られ、そこに出力されます。そのフォルダごと、`res://` 配下の任意のディレクトリにコピーしてください。

### 3. フォルダの中身

フォルダには、`.ssab`（アニメパック単位）と `.ssqb`（シーケンス単位）、参照しているテクスチャとサウンドが入ります。Godot はこれらを `SSABResource` / `SSQBResource` として読み込みます。`.ssqb` は読み込めますが、再生するノードはありません。

隣の画像が描画されるのは、Godot がインポートしてからです。エディタを開かずにプロジェクトを動かす CI では、[コマンドラインで再生を検証する](verify_playback.md#初回の前に-プロジェクトを-1-度インポートする) のとおり、先にインポートします。続けて同じページのスモークテストを回すと、スキーマの違うものなど、アドオンが読めない `.ssab` を見つけられます。そうした `.ssab` は読み込めず、テストが失敗します。

> [!IMPORTANT]
> **`<sspj 名>/` フォルダはまとめたまま**扱い、コピーするときもフォルダごとにしてください。`.ssab` は参照するテクスチャ・サウンド・Instance パーツの参照先を、自身のディレクトリを基準にしたパスで解決します。中身を分けて配置すると解決に失敗します。詳しくは [生成アセットの構成と配信](generated_assets.md#依存関係) を参照してください。

### 4. 結果の読み方

指定したパスが存在しないとき、`.sspj` が見つからないとき、プロジェクトの変換に失敗したときは、0 以外の終了ステータスで終わり、該当するものをそれぞれ標準エラーに出します。書き出したバイナリごとに `Wrote <path> (animations: …)` の行を出すので、`SpriteStudioPlayer2D` で再生できるアニメーションの名前が分かります。

### 5. フォルダを `.sspj` に結ぶ

コマンドラインで書いたフォルダは、そのまま再生・書き出しができ、CI でも動きます。まだ無いのは、ドックが `.ssplayer_sources.cfg` に残す `.sspj` の記録です。インスペクターの **Open SSPJ** と **Reconvert** は、この記録を読みます。

そのフォルダの `.ssab` のどれかで、インスペクターかファイルシステムドックの右クリックメニューから **Reconvert** を 1 回押してください。Godot が `.sspj` の場所を尋ね、答えるとその `.sspj` を同じフォルダへ変換し直して、フォルダ内の `.ssab` と `.ssqb` をすべて、ドックでインポートしたときと同じように記録します。以後は **Open SSPJ** と **Reconvert** が尋ねずに動き、コマンドラインからも同じフォルダへ書き続けられます。

---

## 高度なオプション

`ssconverter-cli` には、変換時の挙動を制御するためのオプションが用意されています。詳細なオプション一覧や仕様については、SDK リポジトリの [cli/README.ja.md](https://github.com/cri-middleware/SpriteStudio-SDK/blob/HEAD/cli/README.ja.md) を参照してください。
