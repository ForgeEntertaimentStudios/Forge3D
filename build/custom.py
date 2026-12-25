# Forge 3D — Perfil SCons verificado para Godot 4.7.2-stable (Android arm64)

platform = "android"
arch = "arm64"
target = "editor"
production = "yes"
swappy = "yes"

# Módulos exclusivos de videojuegos / no necesarios para animación 3D/2D
module_enet_enabled = "no"
module_multiplayer_enabled = "no"
module_websocket_enabled = "no"
module_webrtc_enabled = "no"
module_upnp_enabled = "no"
module_openxr_enabled = "no"
module_webxr_enabled = "no"
module_mobile_vr_enabled = "no"
module_navigation_2d_enabled = "no"
module_navigation_3d_enabled = "no"
module_mono_enabled = "no"
module_interactive_music_enabled = "no"
module_gridmap_enabled = "no"
module_objectdb_profiler_enabled = "no"

# Se conservan:
# - godot_physics_3d / jolt_physics (físicas 3D y telas)
# - godot_physics_2d (futura fase de animación 2D)
# - gltf / fbx / meshoptimizer / xatlas_unwrap (importación 3D)
# - visual_shader / glslang (materiales y shaders)
# - gdscript (scripting interno)
