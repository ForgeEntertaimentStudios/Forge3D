#!/usr/bin/env python3
"""
Forge 3D — Phase 1 patcher for Godot Engine 4.7.2-stable (Android arm64).

Idempotent script run in CI after cloning godotengine/godot@4.7.2-stable:
1. Rebrands Android package ID (`com.forge3d.editor`) and app display name (`Forge 3D`).
2. Installs Forge 3D logo if `assets/forge3d_logo.png` is present.
3. Hides game-execution / clutter UI hooks safely (without deleting Godot's internal node system).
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


def patch_android_branding(godot_dir: Path, repo_dir: Path) -> None:
    editor_gradle = godot_dir / "platform/android/java/editor/build.gradle"
    replace_once(
        editor_gradle,
        'applicationId "org.godotengine.editor.v4"',
        'applicationId "com.forge3d.editor"',
        "Android applicationId",
    )

    # Update app name in editor Android values if present
    for rel in [
        "platform/android/java/editor/src/main/res/values/strings.xml",
        "platform/android/java/editor/src/main/res/values/app_name.xml",
    ]:
        p = godot_dir / rel
        if p.exists():
            txt = p.read_text(encoding="utf-8")
            if "Godot Editor" in txt:
                p.write_text(txt.replace("Godot Editor", "Forge 3D"), encoding="utf-8")
                print(f"[done] Renamed 'Godot Editor' -> 'Forge 3D' in {rel}")

    # Copy Forge 3D logo if available
    logo_src = repo_dir / "assets/forge3d_logo.png"
    if logo_src.exists():
        dst_dir = godot_dir / "platform/android/java/editor/src/main/res/drawable"
        dst_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(logo_src, dst_dir / "forge3d_logo.png")
        print("[done] Copied assets/forge3d_logo.png")
    else:
        print("[skip] assets/forge3d_logo.png not found yet (add it to apply logo)")


def patch_phase1_ui(godot_dir: Path) -> None:
    # Remove/hide game play bar visibility by default in editor_node.cpp if exact anchor exists.
    # Full Phase 1/2 custom top bar + orbital camera + Mode Tela come in dedicated patches/.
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
    patch_android_branding(godot_dir, repo_dir)
    patch_phase1_ui(godot_dir)
    print("Forge 3D Phase 1 patch complete.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
