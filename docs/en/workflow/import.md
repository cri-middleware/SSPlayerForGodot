# 🤖 CLI Conversion and Automation

For the intuitive import method using the Godot editor's "SS Importer" dock, please refer to [Asset Import and Editor Integration](usage_asset_pipeline.md).

This document explains how to perform conversion from the command line without launching the Godot editor.
This is highly useful when you want to integrate the conversion process into your CI/CD (Continuous Integration/Continuous Deployment) pipeline, build systems, or when you need to batch convert a large number of assets. A coding assistant converting in its own shell follows the same steps.

## Using SpriteStudio-SDK's `ssconverter-cli`

The conversion from a SpriteStudio project (`.sspj`) to the SpriteStudio runtime binaries (`.ssab` / `.ssqb`) is handled by a standalone command-line tool called `ssconverter-cli`, which is included in the SDK (the editor importer runs the same conversion through `libssconverter`).

### 1. Obtaining the Tool

Download the `ssconverter-cli` binary for your platform (Windows / macOS / Linux) from the [SpriteStudio-SDK Releases](https://github.com/cri-middleware/SpriteStudio-SDK/releases): the release the add-on was built on, which the add-on's Release notes name, and whose version the **converter:** line at the bottom of the SS Importer dock shows. What has to match is the `.ssab` schema, which `ssconverter-cli --version` prints (`ssab schema v1`). Another SDK release works as long as it prints the same one; a `.ssab` of another schema does not load.

### 2. Running from the Command Line

Pass the `.sspj` and, with `-o`, the folder in your project to write to. Give the one the SS Importer dock writes: the folder named after the `.sspj` inside the dock's output folder (`res://ssab_generated` unless you changed it). The command line and the dock then write the same place.

**Windows:**
```powershell
.\ssconverter-cli.exe path\to\Ringo.sspj -o my_game\ssab_generated\Ringo
```

**macOS / Linux:**
```bash
./ssconverter-cli path/to/Ringo.sspj -o my_game/ssab_generated/Ringo
```

Without `-o`, the output goes into a new `<sspj name>/` folder beside the `.sspj`. Copy that whole folder to any directory under `res://`.

### 3. What the Folder Holds

The folder holds the `.ssab` (animation packs) and `.ssqb` (sequences) files, along with the referenced textures and audio. Godot loads them as `SSABResource` / `SSQBResource`. A `.ssqb` loads, but no node plays it.

The images beside them draw only once Godot has imported them. A CI job that runs the project without opening the editor imports it first, as in [Verifying Playback from the Command Line](verify_playback.md#before-the-first-run-import-the-project-once). The smoke check on that page then catches a `.ssab` the add-on cannot read, such as one of another schema: it does not load, and the check fails.

> [!IMPORTANT]
> Keep the **whole `<sspj name>/` folder** together, and copy it as a whole. A `.ssab` resolves its textures, its audio and its Instance part targets through paths relative to its own directory, so splitting the contents apart breaks resolution. See [Generated Assets and Packs](generated_assets.md#dependencies) for the details.

### 4. Reading the Result

The run exits with a non-zero status when a path given does not exist, when no `.sspj` is found, or when a project fails to convert, and names each of them on stderr. For every binary it wrote, it prints a line, `Wrote <path> (animations: …)`, naming the animations a `SpriteStudioPlayer2D` can play.

### 5. Binding the Folder to its `.sspj`

A folder written from the command line plays, exports and runs in CI as it is. What it does not have yet is the dock's record of its `.sspj` in `.ssplayer_sources.cfg`, which the inspector's **Open SSPJ** and **Reconvert** read.

Press **Reconvert** once on one of its `.ssab` files, in the inspector or from the right-click menu of the FileSystem dock. Godot asks where the `.sspj` is, converts it into the same folder, and records every `.ssab` and `.ssqb` there, as an import through the dock does. From then on, **Open SSPJ** and **Reconvert** work on that folder without asking, and the command line can keep writing to it.

---

## Advanced Options

`ssconverter-cli` provides various options to control the conversion behavior.
For a detailed list of options and specifications, please refer to [cli/README.md](https://github.com/cri-middleware/SpriteStudio-SDK/blob/HEAD/cli/README.md) in the SDK repository.
