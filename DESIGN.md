# Especificación de Rediseño UI/UX — Forge 3D

Estudio de **animación 3D mobile-first** basado en **Godot 4.7.2-stable**.

## Principios

1. **El viewport 3D manda:** 65–75% de la pantalla libre al trabajar.
2. **Ergonomía táctil primero:** todo botón interactivo mide mínimo **44–48 dp**.
3. **Cero ruido de videojuegos:** ocultar `2D`, `Script`, `AssetLib`, `Play`/`Debug`, `Signals`, `Groups`, `Debugger`, `Profiler`.
4. **Acceso progresivo:** un solo botón de **Modo Avanzado** para mostrar herramientas de Godot cuando realmente hagan falta.
5. **Orden del renderer:** **Movie Maker primero**, **Google Filament** como renderer secundario en una fase posterior.

---

## Tokens visuales (Tema oscuro Forge 3D)

| Token | Valor | Uso |
|---|---|---|
| `--bg-root` | `#0B1016` | Fondo principal / viewport (igual al logo) |
| `--bg-surface` | `#121A24` | Barras, drawers, timeline |
| `--bg-elevated` | `#192431` | Botones, tarjetas, inputs |
| `--border` | `#243447` | Divisores sutiles |
| `--text-primary` | `#F2F6FA` | Texto principal |
| `--text-muted` | `#8BA0B8` | Etiquetas secundarias |
| `--accent` | `#19D3F3` | Cian eléctrico del logo Forge 3D (playhead, selección, acción primaria) |
| `--accent-soft` | `rgba(25, 211, 243, 0.16)` | Fondo de estados activos |
| `--axis-x` / `--axis-y` / `--axis-z` | `#FF5A5F` / `#52D273` / `#4D9EFF` | Gizmos y ejes XYZ |
| `--radius` | `12px` | Paneles y tarjetas |
| `--radius-sm` | `8px` | Botones compactos |

---

## Arquitectura de pantalla

### 1. Barra superior compacta (48 dp)
- **Izquierda:** Menú (`Archivo`, `Importar GLB/FBX`, `Exportar`, `Movie Maker`, `Renderer: Godot Mobile` [próximamente `Filament`]), `Undo`, `Redo`.
- **Centro:** Selector de modo (`Objeto` · `Pose` · `Cámara` · `Render`).
- **Derecha:** Botón **Panel** (abre/cierra el drawer derecho) y toggle **Avanzado**.

### 2. Viewport 3D (Cámara orbital táctil — sin joysticks)
- **Se eliminan los joysticks virtuales** de la pantalla.
- Cámara **orbital** pura por gestos:
  - **1 dedo:** orbitar alrededor del objeto/pivote.
  - **2 dedos:** *pan* (mover) y *pinch* (zoom).
  - **Tap:** seleccionar objeto o hueso.
  - **Doble tap / gizmo de ejes (`X/Y/Z`):** enfocar o alinear vista rápida.
- Arriba a la derecha: indicador minimalista de ejes (`X/Y/Z`), toggle `Persp/Orto`, selector de *shading* (`Solid`, `Material`, `Wire`).

### 3. Barra flotante izquierda (gizmos táctiles)
Botones apilados de `44–48 dp`:
- `Mover`
- `Rotar`
- `Escalar`
- Espacio: `Local` / `Global`
- `Snap` (imán)

### 4. Timeline / Dope Sheet colapsable (abajo)
- **Compacto (52 dp):** `Play/Pause`, frame actual / total, botón `+ Keyframe`, botón para expandir/contraer.
- **Expandido (220–260 dp):**
  - Pestañas: `Dope Sheet` | `Curvas`
  - Interpolación rápida: `Lineal` · `Suave` · `Step`
  - Scrubber táctil con *playhead* naranja y pistas por objeto/hueso.

### 5. Drawer lateral derecho deslizable (280 dp)
Solo **2 pestañas**:
- **Escena (Outliner):** árbol limpio de modelos, huesos (`Skeleton3D`), cámaras y luces; toggle de visibilidad. **Se quita la UI/botón de "Agregar Nodo" de Godot** para mantenerlo limpio (sin borrar el sistema de nodos interno, que sigue vivo por debajo).
- **Propiedades (Inspector esencial):**
  - `Transform` (Posición, Rotación, Escala con sliders arrastrables)
  - `Skeleton3D` (pose, reset)
  - `Animation` (clip activo, duración, velocidad)
  - `Material` (color base, metallic, roughness)

### 6. Pantalla de inicio (Proyectos)
- Cuadrícula de proyectos recientes con miniaturas.
- Acciones rápidas: `+ Nuevo proyecto` e `Importar GLB/FBX`.
