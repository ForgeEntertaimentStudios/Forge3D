# Plan de la nueva base — Forge 3D

**Base:** Godot Engine `4.7.2-stable` (MIT)  
**Objetivo:** Estudio de animación 3D **mobile-first** para Android `arm64`.

## Principio de diseño

No borrar código interno de Godot que sostenga el motor (`core/`, `scene/`, `servers/`, `editor/`).  
En su lugar:

1. **Desactivar en compilación (SCons)** los módulos de videojuegos que no se necesitan para animación 3D.
2. **Ocultar en la interfaz** los paneles y modos avanzados, dejándolos compilados por si se necesitan después o en un modo avanzado.

---

## 1. Qué desactivar / eliminar

### Repositorio GitHub
- [x] Reiniciar `main` sin el código viejo.
- [x] Eliminar ramas anteriores (`build-logs`, `github-initial`, `quitar-modulos`, `v0.3.0`, `v0.3.1-timeline`, `v0.4.0-touch`).
- [ ] Decidir qué hacer con las releases anteriores (`v0.1.0` a `v0.4.0-touch`).

### Módulos de Godot a desactivar con flags de SCons (`module_*_enabled=no`)
*(Los nombres exactos de flags se validarán contra el árbol de `4.7.2-stable` al configurar el build.)*

- **Redes y multijugador:** `multiplayer`, `enet`, `websocket`, `webrtc`, `upnp`
- **VR / XR:** `openxr`, `webxr`
- **Navegación e IA de juegos:** `navigation_2d`, `navigation_3d`
- **Scripting extra:** `mono` (C#)
- **2D / juegos:** `godot_physics_2d`, `tile_map` y utilidades puramente 2D que no sean requeridas por el editor

## 2. Qué ocultar por mientras (en la UI)

Mantener compilado por debajo, pero oculto por defecto al abrir Forge 3D:

- **Workspaces/pestañas:** `2D`, `Script`, `AssetLib` y botones de ejecutar juego (`Play` / `Debug`).
- **Docks y paneles:** `Signals`, `Groups`, `Debugger`, `Profiler`, `Shader Editor`, `Output` completo.
- **Inspector:** ocultar propiedades de colisiones, navegación, redes y audio de juego.
- **Menús de motor de juegos:** `Project Settings` completo y exportador de videojuegos.

## 3. Qué queda visible al abrir

- **Viewport 3D** con controles táctiles.
- **Timeline / Dope Sheet / Curvas**.
- **Outliner / Jerarquía de escena**.
- **Inspector esencial:** `Transform`, `Skeleton3D`, `Animation`, `Material`.

## 4. Próximos pasos

1. Elegir estrategia de repositorio:
   - **Overlay + CI (recomendado):** el repo guarda `custom.py`, parches, branding y workflows; GitHub Actions descarga `godotengine/godot@4.7.2-stable`, aplica cambios y compila el APK.
   - **Fork completo:** subir todo el árbol fuente de `4.7.2-stable` a `main`.
2. Configurar `custom.py` y el workflow de Android `arm64`.
3. Aplicar el primer parche de UI (ocultar workspaces y docks no usados).
4. Rebranding (`Forge 3D`, `com.forge3d.editor`).
