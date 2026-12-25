#include "ss_translation.h"

#ifdef SPRITESTUDIO_GODOT_EXTENSION
#include <godot_cpp/classes/translation_domain.hpp>
#include <godot_cpp/classes/translation_server.hpp>
#include <godot_cpp/classes/translation.hpp>
using namespace godot;
#else
#include "core/string/translation.h"
#include "core/string/translation_server.h"
#endif

static Ref<Translation> ja_translation;

// The editor's own domain, which its docks and dialogs read. The main one is the
// game's: the messages are plain words ("Stop", "Import"), and it would have its
// own text of the same words translated.
static const char *const EDITOR_DOMAIN = "godot.editor";

static void add_ja(const char *p_message, const char *p_japanese) {
    // A plain `const char *` is read as Latin-1.
    ja_translation->add_message(p_message, String::utf8(p_japanese));
}

void register_ss_translations() {
    ja_translation.instantiate();
    ja_translation->set_locale("ja");
    
    // Warnings in node 2d
    add_ja("Assign an SSABResource to the \"ssab\" property to play an animation.", "アニメーションを再生するには、\"ssab\" プロパティに SSABResource を割り当ててください。");
    add_ja("Select an animation in the \"current_animation\" property.", "\"current_animation\" プロパティでアニメーションを選択してください。");
    add_ja("The \"material\" property has no effect on this node: every part draws with the plugin's own shader. To run a shader over the whole animation, make this node a child of a CanvasGroup and give the CanvasGroup the material.", "このノードでは \"material\" プロパティは効きません（各パーツはプラグイン独自のシェーダで描画されます）。アニメーション全体にシェーダを掛けるには、このノードを CanvasGroup の子にして、CanvasGroup にマテリアルを割り当ててください。");

    // Dock strings
    add_ja("Add SpriteStudioPlayer2D", "SpriteStudioPlayer2Dを追加");
    add_ja("Open SSPJ", "SSPJを開く");
    add_ja("Reconvert", "再コンバート");
    add_ja("Output:", "出力先:");
    add_ja("Choose output directory", "出力先ディレクトリを選択");
    add_ja("Reset to default directory", "デフォルトにリセット");
    add_ja("Open in File Manager", "ファイルマネージャーで開く");
    add_ja("Drop SSPJ or a folder here\n(drag from your file manager)", "ここにSSPJまたはフォルダをドロップ\n(ファイルマネージャーからドラッグ)");
    add_ja("Recent SSPJs", "最近のSSPJ");
    add_ja("Clear recent SSPJ files", "履歴をクリア");
    add_ja("player:", "player:");
    add_ja("converter:", "converter:");
    add_ja("Import Error", "インポートエラー");
    add_ja("No .sspj files or folders found.\nPlease drop SpriteStudio project (.sspj) files or a folder containing them.", ".sspjファイルが見つかりません。\nSpriteStudioプロジェクト(.sspj)ファイル、またはそれを含むフォルダをドロップしてください。");
    add_ja("Reveal", "ファイルの場所を開く");
    add_ja("Remove from Recent", "履歴から削除");
    add_ja("No recent files. Drop a sspj above to start.", "履歴がありません。上の枠にSSPJをドロップして開始してください。");
    add_ja("Output directory", "出力先ディレクトリ");
    add_ja("The output directory cannot be empty.", "出力先ディレクトリを空にはできません。");
    add_ja("\"%s\" is not inside the project.\nThe output directory has to be a res:// path.", "\"%s\" はプロジェクト内のパスではありません。\n出力先は res:// のパスである必要があります。");
    
    // Importer
    add_ja("Import", "インポート");
    add_ja("No .sspj files were found in the dropped folder(s).", "ドロップされたフォルダ内に.sspjファイルが見つかりませんでした。");
    add_ja("Scan stopped", "スキャン停止");
    add_ja("The folder is very large, so scanning stopped early.\nFound %d .sspj file(s) so far.\n\nImport what was found, keep scanning, or stop?", "フォルダが大きすぎるため、スキャンを中断しました。\nこれまでに %d 個の.sspjファイルが見つかりました。\n\n見つかったものをインポートしますか？スキャンを続行しますか？");
    add_ja("Import found", "インポート");
    add_ja("Stop", "停止");
    add_ja("Keep scanning", "スキャン続行");
    add_ja("Some outputs already belong to a different SpriteStudio project and would be overwritten:\n\n", "一部の出力ファイルは別のSpriteStudioプロジェクトに属しており、上書きされます:\n\n");
    add_ja("\nOverwrite them anyway?", "\n上書きして続行しますか？");
    add_ja("Output name collision", "出力名の衝突");
    add_ja("Overwrite", "上書き");
    add_ja("Cancel", "キャンセル");
    add_ja("Skipped - %s already writes to %s. Rename one .sspj, or import them into separate output folders.", "スキップ - %s が既に %s へ出力します。どちらかの.sspjをリネームするか、別々の出力フォルダにインポートしてください。");
    add_ja("Some files failed to import.\n\n", "一部のファイルのインポートに失敗しました。\n\n");
    add_ja("The converter could not start: it could not create a conversion context.", "コンバーターを開始できませんでした（変換コンテキストを作成できませんでした）。");
    add_ja("\nPlease check the Output tab for details.", "\n詳細は出力タブを確認してください。");

    TranslationServer::get_singleton()->get_or_add_domain(EDITOR_DOMAIN)->add_translation(ja_translation);
}

void unregister_ss_translations() {
    if (ja_translation.is_valid()) {
        TranslationServer::get_singleton()->get_or_add_domain(EDITOR_DOMAIN)->remove_translation(ja_translation);
        ja_translation.unref();
    }
}
