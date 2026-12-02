# 🎞️ Integration with AnimationPlayer (Cinematics and State Machines)

By combining `SpriteStudioPlayer2D` with Godot's standard `AnimationPlayer`, you can integrate SpriteStudio animation playback with Godot's powerful timeline and state machine features.

This enables you to visually perform tasks such as **synchronizing attack hitboxes, triggering sound effects (SE), shaking the camera, and creating cutscenes** without writing complex code.

---

## 1. Generating an Animation Library

To control `SpriteStudioPlayer2D` with an `AnimationPlayer`, you must first convert all animations (e.g., walk, attack) contained in the target `.ssab` file into an `AnimationLibrary` (`_anims.res`) that Godot can read.

1. In the Godot editor, double-click the `.ssab` in the FileSystem dock, or select a `SpriteStudioPlayer2D` that uses it, so that the Inspector shows its buttons.
2. Click the **"Gen AnimLib"** button at the top of the Inspector, next to **Reconvert**.
3. Upon success, a file named `[original_filename]_anims.res` will be generated in the same directory.

> [!NOTE]
> The generated `_anims.res` automatically contains "Value Tracks" with the exact same names as the original SpriteStudio animations. These tracks control the `current_animation` (animation name) and `frame_no` (playhead) properties of the target node.

### When the Animations Change

Reconvert does not rebuild `_anims.res`. After you add, rename or delete animations in SpriteStudio, or change their frame count or FPS, press **Gen AnimLib** again after Reconvert. Until you do, new animations are missing from the AnimationPlayer, renamed and deleted ones stay in its list, and lengths and speeds stay as they were. An AnimationPlayer in an open scene picks up the new library as soon as you press it. Edits to poses and motion alone need only Reconvert: `_anims.res` holds just the animation names, lengths and frame numbers.

> [!WARNING]
> Gen AnimLib rebuilds `_anims.res` from scratch. Tracks you added to its animations ([Advanced Use Cases](#3-advanced-use-cases)) are lost when you press it again. Copy them first with **Edit > Copy Tracks...** in the Animation panel, and put them back with **Paste Tracks** afterwards.

---

## 2. Setting Up the AnimationPlayer

Here is how to apply the generated library to your scene.

1. **Prepare the Node**
   Place a `SpriteStudioPlayer2D` node in your scene, assign the target `.ssab` file to its `Ssab` property, and turn **Autoplay** off. The `AnimationPlayer` drives the playhead, and a node that also plays itself fights it every frame: do not call `play()` on it either.
2. **Add an AnimationPlayer**
   Add an `AnimationPlayer` node to the scene.
3. **Specify the Target (Important!)**
   Select the added `AnimationPlayer` node and set its **`Root Node`** property in the Inspector to the **`SpriteStudioPlayer2D` node** from step 1.
   *Note: Since the generated animations are configured to control the `current_animation` and `frame_no` properties of the target node itself, the Root Node must point directly to the `SpriteStudioPlayer2D` node.*
4. **Load the Library**
   Open the "Animation" panel at the bottom of the editor, click the "Animation" menu > **"Manage Animations..."**.
   Click the folder icon (Load Library) in the dialog that appears, and load the generated `_anims.res` file.

You will now see a list of all animations created in SpriteStudio directly in the AnimationPlayer dropdown!

While the `AnimationPlayer` drives the playhead, each frame it lands on fires that frame's `user_data`, `signal_emitted` and `audio` once, and the frames it steps over fire nothing.

> [!IMPORTANT]
> **The built-in sound does not play while an `AnimationPlayer` drives the playhead.** Every frame it sets is a seek, and a seek sounds nothing. Play the sound from an **Audio Playback Track** on the same timeline, or from the `audio` signal.

---

## 3. Advanced Use Cases

Once integrated with `AnimationPlayer`, you unlock several advanced control methods:

### A. Synchronizing with Events and Sound Effects (Call Method Track / Audio Track)
Add a "Call Method Track" or "Audio Playback Track" on the AnimationPlayer timeline.
You can visually and perfectly sync the exact frame a character swings a sword with playing a sound effect or calling a GDScript function like `enable_hitbox()`.

### B. Using State Machines (AnimationTree)
Add an `AnimationTree` node to the scene and assign the aforementioned AnimationPlayer to its `Anim Player` property.
By setting the `Tree Root` to `AnimationNodeStateMachine`, you can visually construct state transitions (e.g., Idle -> Walk -> Attack) using a node-based interface instead of writing complex logic in code.

### C. Cutscenes and Cinematics
By adding tracks that move the camera (`Camera2D`), change background colors, or trigger other visual effects, you can create fully synchronized event scenes (cutscenes) all within a single timeline.

### D. Keyframing the Playhead on Your Own Track
Without a generated library, a **Property Track** on the node's `frame_no` scrubs the animation in step with the rest of the timeline.

1. Assign the `Ssab` resource, pick a `Current Animation` and turn **Autoplay** off, as in step 1 above.
2. In the `AnimationPlayer`, add a **Property Track** targeting the node's `frame_no` property.
3. Keyframe `frame_no` over time (e.g. `0` → the last frame across the desired duration). `frame_no` is a float, so values interpolate.
4. Play the `AnimationPlayer`.

The keyframe values live in the `AnimationPlayer`'s animation (the node's `frame_no` is not stored in the scene), and the same track drives playback at runtime.
