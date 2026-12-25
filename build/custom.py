# Forge 3D — Perfil inicial SCons para Godot 4.7.2-stable (Android arm64)
# Nota: validar los nombres exactos de flags contra el árbol de 4.7.2-stable
# antes de lanzar el primer build de CI.

platform = "android"
arch = "arm64"
target = "editor"

# Módulos exclusivos de videojuegos desactivados
module_enet_enabled = "no"
module_multiplayer_enabled = "no"
module_websocket_enabled = "no"
module_webrtc_enabled = "no"
module_upnp_enabled = "no"
module_openxr_enabled = "no"
module_webxr_enabled = "no"
module_navigation_2d_enabled = "no"
module_navigation_3d_enabled = "no"
module_mono_enabled = "no"

# Se mantiene soporte base 2D para la futura fase de Animación 2D
# (la UI se enfoca primero en 3D y oculta el workspace 2D por defecto).
