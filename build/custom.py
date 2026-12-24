# Forge 3D — Perfil inicial SCons para Godot 4.7.2-stable (Android arm64)
# Nota: validar los nombres exactos de flags contra el árbol de 4.7.2-stable
# antes de lanzar el primer build de CI.

platform = "android"
arch = "arm64"
target = "editor"

# Módulos de videojuegos desactivados (no necesarios para animación 3D)
module_enet_enabled = "no"
module_multiplayer_enabled = "no"
module_websocket_enabled = "no"
module_webrtc_enabled = "no"
module_upnp_enabled = "no"
module_openxr_enabled = "no"
module_webxr_enabled = "no"
module_navigation_2d_enabled = "no"
module_navigation_3d_enabled = "no"
module_godot_physics_2d_enabled = "no"
module_mono_enabled = "no"
