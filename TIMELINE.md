# Diseño de Timeline Profesional Mobile-First — Forge 3D

Reemplaza la timeline de `AnimationPlayer` de Godot (incómoda en pantallas táctiles) por una línea de tiempo inspirada en **Blender Dope Sheet**, **Spine** y **Procreate Dreams**, diseñada para usarse con los pulgares.

---

## Problemas de la timeline de Godot que resuelve

- Controles y diamantes de keyframe diminutos imposibles de tocar en móvil.
- Dependencia de clic derecho, teclado y scroll doble.
- Nombres de pistas largos y repetitivos (`Skeleton3D:Spine_02.rotation`).
- Difícil cambiar el timing (mover keyframes) o el *easing* rápido.

---

## Estructura de la nueva Timeline

### 1. Barra de transporte compacta (52 dp, siempre visible)
- **Izquierda:** `Prev Key`, `Play/Pause`, `Next Key`, `Loop`.
- **Centro:** Indicador grande de frame (`12 / 60`) y selector rápido de FPS (`24` / `30` / `60`).
- **Derecha:** **Auto-Key** (círculo rojo), **`+ Key`** (botón primario naranja), **Expandir/Contraer**.

### 2. Regla superior con scrubbing magnético
- Toda la banda de números es arrastrable con el dedo (sin tener que atinarle a una línea fina).
- Zoom horizontal rápido (`−` / `+` y pellizco táctil).
- Marcadores de rango de trabajo (**In / Out**).

### 3. Tres vistas claras en pestañas
1. **Dope Sheet (por defecto):**
   - Fila superior de **Resumen** (mueve todos los keyframes de ese frame juntos).
   - Pistas limpias con nombre corto (`Root`, `Pelvis`, `Spine_02`, `Arm_R`, `Cam`) y toggle de visibilidad/bloqueo.
   - Diamantes grandes y tocables; arrastrar horizontalmente re-sincroniza el keyframe al instante.
2. **Curvas (Graph Editor):**
   - Curvas por canal (`X`, `Y`, `Z`) con *handles* Bézier grandes y presets rápidos de *easing* (`Lineal`, `Suave`, `Ease In`, `Ease Out`, `Step`).
3. **Clips & Utilidades:**
   - Selector de animación activa (`Walk_Cycle`, `Idle`, `Jump`).
   - Toggle de **Onion Skin** (fantasma de poses anterior/siguiente).

### 4. Barra contextual de keyframe (aparece solo al seleccionar)
- Sin menús de clic derecho: acciones grandes en un toque → `Copiar`, `Pegar`, `Duplicar`, `Easing`, `Borrar`.

### 5. Integración con el roadmap
- Esta timeline se conecta directamente con la **Fase 2** (controles táctiles + `+ Keyframe`) y servirá como base para la reproducción y exportación en **Movie Maker (Fase 4)**.
