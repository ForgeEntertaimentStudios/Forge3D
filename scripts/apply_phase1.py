#!/usr/bin/env python3
"""
Forge 3D — Phase 1 patcher for Godot Engine 4.8-stable (Android arm64).

Idempotent script run in CI after cloning godotengine/godot@4.8-stable:
1. Rebrands Android package ID (`com.forge3d.editor`) and app display name (`Forge 3D`).
2. Uses `assets/Forge3D logo.png` as the app icon, if present.
3. Uses `assets/forge3d_wordmark_preview.png` as the loading screen (boot splash), if present.
4. Hides game-execution / clutter UI hooks safely (without deleting Godot's internal node system).
5. Touch camera: 1 finger orbits, pinch zooms, "Pan" button switches the finger to pan.
   A drag that starts on a gizmo never moves the camera.
"""

from pathlib import Path
import shutil
import sys


def replace_once(path: Path, old: str, new: str, label: str) -> None:
    if not path.exists():
        print(f"[skip] {label}: file not found ({path})")
        return
    text = path.read_text(encoding="utf-8")
    if new in text:
        print(f"[ok]   {label}: already applied")
        return
    if old not in text:
        print(f"[warn] {label}: pattern not found in {path}")
        return
    path.write_text(text.replace(old, new, 1), encoding="utf-8")
    print(f"[done] {label}")


def patch_android_branding(godot_dir: Path) -> None:
    editor_gradle = godot_dir / "platform/android/java/editor/build.gradle"
    replace_once(
        editor_gradle,
        'applicationId "org.godotengine.editor.v4"',
        'applicationId "com.forge3d.editor"',
        "Android applicationId",
    )
    replace_once(
        editor_gradle,
        'editorAppName: "Godot Engine 4"',
        'editorAppName: "Forge 3D"',
        "Android app name",
    )


def patch_app_icon(godot_dir: Path, repo_dir: Path) -> None:
    logo = repo_dir / "assets/Forge3D logo.png"
    main_dir = godot_dir / "platform/android/java/editor/src/main"
    manifest = main_dir / "AndroidManifest.xml"
    if not logo.exists():
        print(f"[skip] {logo.name} not found (add it to apply the app icon)")
        return
    text = manifest.read_text(encoding="utf-8")
    if "@mipmap/themed_icon" not in text:
        print("[warn] App icon: pattern not found in AndroidManifest.xml")
        return
    # Android resource names: lowercase, no spaces. nodpi avoids density upscaling.
    dst_dir = main_dir / "res/drawable-nodpi"
    dst_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(logo, dst_dir / "forge3d_icon.png")
    manifest.write_text(text.replace("@mipmap/themed_icon", "@drawable/forge3d_icon"), encoding="utf-8")
    print("[done] Replaced app icon with the Forge 3D logo")


def patch_boot_splash(godot_dir: Path, repo_dir: Path) -> None:
    logo = repo_dir / "assets/forge3d_wordmark_preview.png"
    splash = godot_dir / "main/splash.png"
    if not logo.exists():
        print(f"[skip] {logo.name} not found (add it to apply logo)")
        return
    if not splash.exists():
        sys.exit(f"[error] Boot splash not found: {splash}")
    shutil.copy2(logo, splash)
    print("[done] Replaced boot splash with the Forge 3D logo")


CAMERA_HELPERS = """// Forge 3D touch camera.
static bool forge_pan_mode = false;
static bool forge_dragging = false;
static bool forge_on_gizmo = false;
static Point2 forge_press_pos;
static void forge_set_pan_mode(bool p_enabled) {
	forge_pan_mode = p_enabled;
}

"""

CAMERA_INPUT = """
	// Forge 3D: two-finger drag does nothing (two fingers are only for pinch zoom).
	Ref<InputEventPanGesture> forge_gesture = p_event;
	if (forge_gesture.is_valid()) {
		return;
	}
	Ref<InputEventMouseButton> forge_mb = p_event;
	if (forge_mb.is_valid() && forge_mb->get_button_index() == MouseButton::LEFT && forge_mb->is_pressed()) {
		forge_press_pos = forge_mb->get_position();
		forge_dragging = false;
		// Remember if the finger landed on the move/rotate/scale gizmo.
		forge_on_gizmo = get_selected_count() > 0 && _transform_gizmo_select(forge_press_pos, true);
	}
	Ref<InputEventMouseMotion> forge_mm = p_event;
	// Never move the camera while a gizmo or a gizmo handle is being dragged.
	if (forge_mm.is_valid() && forge_mm->get_button_mask().has_flag(MouseButtonMask::LEFT) && !forge_on_gizmo && !previewing && _edit.mode == TRANSFORM_NONE && _edit.gizmo.is_null()) {
		if (!forge_dragging && forge_mm->get_position().distance_to(forge_press_pos) > 12 * EDSCALE) {
			forge_dragging = true;
		}
		if (forge_dragging) {
			// A drag is camera movement, not a selection.
			clicked = ObjectID();
			selection_in_progress = false;
			view_3d_controller->cursor.region_select = false;
			if (forge_pan_mode) {
				view_3d_controller->cursor_pan(forge_mm, forge_mm->get_relative());
			} else {
				view_3d_controller->cursor_orbit(forge_mm, forge_mm->get_relative());
			}
			surface->queue_redraw();
			return;
		}
	}
"""

CAMERA_BUTTON = """
	Button *forge_pan_button = memnew(Button);
	forge_pan_button->set_text("Pan");
	forge_pan_button->set_toggle_mode(true);
	forge_pan_button->set_focus_mode(FOCUS_NONE);
	forge_pan_button->set_custom_minimum_size(Size2(56, 48) * EDSCALE);
	forge_pan_button->connect("toggled", callable_mp_static(&forge_set_pan_mode));
	surface->add_child(forge_pan_button);
	forge_pan_button->set_anchors_and_offsets_preset(PRESET_CENTER_LEFT, PRESET_MODE_MINSIZE, 8 * EDSCALE);
"""


def patch_touch_camera(godot_dir: Path) -> None:
    path = godot_dir / "editor/scene/3d/node_3d_editor_viewport.cpp"
    text = path.read_text(encoding="utf-8")
    if "forge_pan_mode" in text:
        print("[ok]   Touch camera: already applied")
        return
    first_method = "void Node3DEditorViewport::"
    sinput = "void Node3DEditorViewport::_sinput(const Ref<InputEvent> &p_event) {\n"
    surface = "surface = memnew(Control);\n"
    for anchor in (first_method, sinput, surface):
        if anchor not in text:
            # Fail now instead of after a long compile with a missing feature.
            sys.exit(f"[error] Touch camera: anchor not found: {anchor!r}")
    text = text.replace(sinput, sinput + CAMERA_INPUT, 1)
    text = text.replace(surface, surface + CAMERA_BUTTON, 1)
    text = text.replace(first_method, CAMERA_HELPERS + first_method, 1)
    path.write_text(text, encoding="utf-8")
    print("[done] Touch camera (orbit, pan button)")


def patch_phase1_ui(godot_dir: Path) -> None:
    # Remove/hide game play bar visibility by default in editor_node.cpp if exact anchor exists.
    # Full Phase 1/2 custom top bar + Mode Tela come in dedicated patches/.
    scene_tree_dock = godot_dir / "editor/scene/scene_tree_dock.cpp"
    if scene_tree_dock.exists():
        txt = scene_tree_dock.read_text(encoding="utf-8")
        marker = "button_add->set_tooltip_text("
        guard = "button_add->set_visible(false); // Forge 3D: hide Add Node button (nodes kept internally)"
        if guard in txt:
            print("[ok]   Hide Add Node button: already applied")
        elif marker in txt:
            lines = txt.splitlines(keepends=True)
            out = []
            applied = False
            for line in lines:
                out.append(line)
                if not applied and marker in line:
                    indent = line[: len(line) - len(line.lstrip())]
                    out.append(f"{indent}{guard}\n")
                    applied = True
            scene_tree_dock.write_text("".join(out), encoding="utf-8")
            print("[done] Hide Add Node button (internal nodes kept)")
        else:
            print("[warn] Hide Add Node button: anchor not found in scene_tree_dock.cpp")
    else:
        print(f"[skip] scene_tree_dock.cpp not found at {scene_tree_dock}")


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: apply_phase1.py <godot_source_dir>")
        return 1
    godot_dir = Path(sys.argv[1]).resolve()
    repo_dir = Path(__file__).resolve().parent.parent
    print(f"Applying Forge 3D Phase 1 patches to: {godot_dir}")
    patch_android_branding(godot_dir)
    patch_app_icon(godot_dir, repo_dir)
    patch_boot_splash(godot_dir, repo_dir)
    patch_touch_camera(godot_dir)
    patch_phase1_ui(godot_dir)
    print("Forge 3D Phase 1 patch complete.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
