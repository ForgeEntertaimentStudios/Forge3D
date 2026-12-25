# Plan de la nueva base — Forge 3D

**Repositorio:** `ForgeEntertaimentStudios/Forge3D`  
**Base:** Godot Engine `4.7.2-stable` (MIT)  
**Objetivo:** Estudio de **animación 3D y 2D mobile-first** para Android `arm64`, enfocado en **3D primero**.

## Principio de diseño

- **Eliminar / desactivar todo lo de ejecutar y exportar videojuegos** (`Play`/`Debug` de juego, plantillas de juegos, multijugador, XR, navegación, C#).
- **Conservar soporte de animación 3D y 2D** (el modo **2D** queda oculto/en pausa por mientras, porque **3D es la prioridad inicial**).
- No borrar código interno de Godot que sostenga el motor (`core/`, `scene/`, `servers/`, `editor/`): desactivar módulos de juegos con SCons y ocultar UI innecesaria.

---

## 1. Qué desactivar / eliminar

### Módulos de Godot a desactivar con flags de SCons (`module_*_enabled=no`)
Ver perfil inicial en [`build/custom.py`](build/custom.py). *(Los nombres exactos de flags se validarán contra el árbol de `4.7.2-stable` en el primer build.)*

- **Redes y multijugador:** `multiplayer`, `enet`, `websocket`, `webrtc`, `upnp`
- **VR / XR:** `openxr`, `webxr`
- **Navegación e IA de juegos:** `navigation_2d`, `navigation_3d`
- **Scripting extra:** `mono` (C#)

*(Se conserva lo necesario para animación **2D** futura, pero el foco activo y por defecto es **3D**.)*

### Qué se elimina de la experiencia de usuario (todo lo de juegos)
- Botones y flujos de **ejecutar juego** (`Play`, `Run Scene`, `Pause Game`, `Remote Debug`).
- **Exportador de videojuegos** (APK/EXE/Web de juegos) — reemplazado por **Movie Maker / Exportar Video e Imagen**.
- **AssetLib** de juegos y paneles de **Debugger / Profiler de juegos**.

## 2. Qué ocultar por mientras (sin borrar)

- **Botón/diálogo de "Agregar Nodo" de Godot:** oculto/quitado de la UI principal para que el Outliner quede limpio, **sin borrar los nodos internos de Godot** (siguen existiendo por debajo y para el modo avanzado si hace falta).
- **Joysticks virtuales del editor Android:** eliminados de la interfaz y reemplazados por **cámara orbital táctil** (1 dedo orbita, 2 dedos pan/zoom, tap selecciona).
- **Workspace 2D:** oculto por defecto mientras completamos la base 3D; se reactiva después para animación 2D.
- **Script / Nodos avanzados de Shader:** accesibles solo desde el toggle **Modo Avanzado**.
- **Configuración avanzada de Godot:** oculta tras el modo avanzado.

## 3. Rediseño mobile-first (aprobado)

- [`DESIGN.md`](DESIGN.md) — Layout principal, tema oscuro cian/azul del logo oficial, gizmos táctiles (`44–48 dp`), drawer deslizable.
- [`TIMELINE.md`](TIMELINE.md) — Timeline profesional estilo Blender/Spine/Procreate Dreams.
- [`PANELS.md`](PANELS.md) — **Panel de Renderizado**, **Físicas de Telas (`Modo Tela`)** y **Panel de Shader/Materiales**.
- [`docs/ui-mockup.html`](docs/ui-mockup.html) — Prototipo general de la app.

### Funciones esenciales incluidas en el núcleo
1. **Autosave + recuperación de sesión** (protección ante cierres por RAM/batería en Android).
2. **Importador limpio GLB / FBX** con escala y orientación automática.
3. **Biblioteca rápida de poses** (guardar/pegar pose, *Mirror* izq ↔ der y `Reset Pose`).

## 4. Roadmap por fases

1. **Fase 1 — Marco y limpieza (en curso):**
   - [x] Perfil SCons verificado contra `godotengine/godot@4.7.2-stable` ([`build/custom.py`](build/custom.py)).
   - [x] Patcher de rebranding (`com.forge3d.editor`, `Forge 3D`) y ocultado de botón *Add Node* ([`scripts/apply_phase1.py`](scripts/apply_phase1.py)).
   - [x] Workflow de GitHub Actions Android `arm64` ([`.github/workflows/build-android.yml`](.github/workflows/build-android.yml)).
   - [ ] Agregar archivo `assets/forge3d_logo.png` al repo y ejecutar el primer build APK.
2. **Fase 2 — Controles táctiles y Timeline:** gizmos flotantes + Timeline/Dope Sheet/Curvas.
3. **Fase 3 — Paneles de estudio:** Outliner/Inspector esencial, **Físicas de Telas**, **Panel de Shader** y pantalla de proyectos.
4. **Fase 4 — Panel de Renderizado & Movie Maker:** render/export de video y presets.
5. **Fase 5 — Google Filament (renderer secundario):** integración posterior después de Movie Maker.
6. **Fase 6 — Modo Animación 2D:** reactivar workspace 2D con la misma filosofía táctil.
