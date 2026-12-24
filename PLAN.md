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
Ver perfil inicial en [`build/custom.py`](build/custom.py). *(Los nombres exactos de flags se validarán contra el árbol de `4.7.2-stable` en el primer build.)*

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

## 3. Rediseño mobile-first (aprobado)

Especificación detallada en [`DESIGN.md`](DESIGN.md) y prototipo interactivo en [`docs/ui-mockup.html`](docs/ui-mockup.html).

- **Barra superior compacta:** menú (Guardar / Importar / Exportar / Movie Maker), `Undo`/`Redo`, selector de modo (`Objeto`, `Pose`, `Cámara`, `Render`) y toggle de modo avanzado.
- **Viewport 3D protagonista (65–75%):** controles táctiles, gizmo de ejes minimalista, perspectiva/ortográfica y modo shading.
- **Barra flotante izquierda (gizmos táctiles 44–48 dp):** `Mover`, `Rotar`, `Escalar`, `Local/Global`, `Snap`.
- **Timeline / Dope Sheet colapsable abajo:** barra compacta (`Play/Pause`, frame actual, `+ Keyframe`, expandir) y modo expandido (pistas, *scrubbing*, interpolación, pestaña **Curvas**).
- **Drawer lateral derecho deslizable:** 2 pestañas (`Escena` / Outliner y `Propiedades` / Inspector esencial: `Transform`, `Skeleton3D`, `Animation`, `Material`).
- **Pantalla de inicio tipo app creativa:** galería de proyectos recientes con miniaturas, `+ Nuevo proyecto` e `Importar GLB/FBX`.

## 4. Roadmap por fases

1. **Fase 1 — Marco y limpieza visual:** ocultar `2D`, `Script`, `AssetLib` y controles de juego; tema oscuro Forge 3D y barra superior propia.
2. **Fase 2 — Controles táctiles y Timeline:** barra flotante de gizmos + Timeline/Dope Sheet/Curvas colapsable con `+ Keyframe`.
3. **Fase 3 — Drawers e inicio:** Outliner/Inspector simplificados y pantalla de proyectos.
4. **Fase 4 — Movie Maker:** render/export de video y presets desde la app.
5. **Fase 5 — Google Filament (renderer secundario):** integración posterior como renderer opcional, después de completar Movie Maker.
