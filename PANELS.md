# Paneles de Estudio — Forge 3D

Especificación de los **3 paneles principales** de producción 3D mobile-first: **Renderizado**, **Físicas de Telas** y **Shader / Materiales**.

*(Sin controles de ejecutar juegos: todo está pensado para animar y renderizar.)*

---

## 1. Panel de Renderizado

Reemplaza los menús dispersos de Godot por una sola pantalla clara de salida y calidad.

- **Renderer:**
  - `Godot Mobile (Vulkan)` — activo por defecto.
  - `Google Filament` — espacio reservado como renderer secundario (**Fase 5**, después de Movie Maker).
- **Cámara y formato:**
  - Cámara activa (`Cam_Principal`, etc.).
  - Resolución presets: `720p`, `1080p`, `Vertical 9:16 (Reels/TikTok)`, `Cuadrado 1:1`, `4K`.
  - FPS: `24`, `30`, `60`.
- **Salida (Movie Maker primero):**
  - Modo: `Video (MP4)` · `Secuencia PNG` · `Imagen actual`.
  - Rango de frames (`Inicio` → `Fin`).
  - Fondo: `Escena` · `Color sólido` · `Transparente (Alpha)`.
- **Look & Iluminación rápida:**
  - Sombras (`Bajas` / `Medias` / `Altas`), Bloom, Tone Mapping (`ACES` / `Filmic` / `Natural`), Anti-Aliasing.
- **Acción principal:** botón grande **`Renderizar / Exportar`** con barra de progreso y cancelación.

---

## 2. Panel de Físicas de Telas y Movimiento Secundario

Enfocado en **animación** (capas, faldas, pelo, cintas, cuerdas), no en físicas de videojuegos.

- **Tipo de simulación:** `Tela (Cloth)` · `Cabello / Cadenas` · `Soft Body` · `Desactivado`.
- **Presets de tela de un toque:** `Seda` · `Algodón` · `Cuero` · `Capa pesada` · `Bandera`.
- **Sliders táctiles principales:**
  - **Gravedad** (`0.0` – `2.0x`)
  - **Rigidez (Stiffness)** — qué tanto conserva su forma
  - **Amortiguación (Damping)** — evita rebotes infinitos
  - **Viento** (Fuerza + Dirección `X/Z` + Turbulencia)
  - **Masa / Peso**
- **Colisiones y anclajes:**
  - Lista simple de huesos/colisionadores (`Torso`, `Hombros`, `Muslos`) con slider de margen.
  - Botón **`Fijar vértices (Pin)`** para marcar qué parte va sujeta al personaje.
- **Herramienta clave para animadores:**
  - **`Simular en vivo`** (preview en viewport).
  - **`Bake a Keyframes`** (convierte la simulación a keyframes en la Timeline para renderizar exacto y poder editarla).
  - **`Resetear simulación`**.

---

## 3. Panel de Shader / Materiales

Materiales **PBR y estilizados** en controles táctiles simples, sin obligar a cablear nodos desde el teléfono.

- **Presets rápidos de un toque:** `Piel`, `Metal`, `Tela`, `Plástico`, `Vidrio`, `Emisivo`, `Toon / Anime`.
- **Controles básicos (siempre visibles):**
  - **Color base** (selector de color + textura opcional).
  - **Metallic** (`0.00` – `1.00`).
  - **Roughness** (`0.00` – `1.00`).
  - **Emisión** (color + intensidad).
  - **Opacidad / Alpha** (para vidrio, hologramas, fantasmas).
- **Sección expandible — Detalle:**
  - **Normal Map** (intensidad), **Subsurface Scattering (Piel)**, **Rim Light** (clave para estilo anime/3D estilizado), **Tiling / Escala UV**.
- **Modo Avanzado:**
  - Toggle **`Editar Nodos`** para abrir el grafo visual de shaders cuando haga falta algo personalizado.
