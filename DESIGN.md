---
type: registro
---

# DESIGN: arte/fact0s

Sistema visual, tipográfico, espacial y de interacción de `arte/fact0s`. Refleja la arquitectura vigente en el repositorio.

## 1. Dispositivo de lectura y memoria

La obra reconstruye seis artefactos vinculados a la última dictadura cívico-militar argentina (`libro`, `silueta`, `tijeras`, `tv`, `pajaros`, `vuelo`) como esculturas tipográficas ASCII sobre las que se inscriben fragmentos literarios y documentos históricos verificables (`assets/texts/texts.json`).

- **Apertura en Gelman (`scrollY = 0`)**: al pulsar `Entrar` en `#loader`, la experiencia se abre en negro sobre `#interpoema` y revela carácter por carácter el fragmento de Juan Gelman (*Bajo la lluvia ajena*, 1980), con sus cinco versos originales. Debajo del autor aparece un chevron de 22px que flota de forma sinusoidal hasta el primer scroll.
- **Secuencia por pieza**:
  1. El artefacto 3D entra en escena con levitación continua y se despliega la `.narrativa` en dos líneas.
  2. La primera línea aparece entre `p = 0.14` y `p = 0.34`; la segunda entra 0.08 después. Ambas ascienden con parallax y salen por el borde superior sin desvanecerse por opacidad.
  3. El scroll articula la transformación completa del artefacto (`estadoDe(p)` en `0.05..0.82`).
  4. Finalizada la animación (`estado = 1`), el modelo asciende hasta salir por completo de pantalla (`actualizarParallax`, `velocidadMaximaEfectiva`) antes del fundido a negro.
  5. En negro pleno aparece `#interpoema` con el poema del artefacto siguiente y su autor.
  6. Al seguir scrolleando, el poema y su autor hacen fade-out con parallax vertical sin borrar su texto del DOM. Recién cuando termina ingresa el modelo siguiente.

## 2. Parallax en tres planos y encuadre responsivo

| Plano | Elemento | Escala y movimiento |
|---|---|---|
| Primer plano | `.narrativa` y `#interpoema` | `33px` en narrativa y `clamp(32px, 4.6vw, 58px)` en poema. Movimiento vertical con `translate3d`, salida por arriba en las piezas y desplazamiento en fase durante el fade-out de los poemas. |
| Plano medio | `.glyph-scene` | Escala por pieza en `encuadrarPieza` con `FIT_BOX` y `EscenaGlifos.fitMultiState`. En desktop el modelo alterna lado derecho e izquierdo respecto de la columna de texto; las tijeras usan un factor de `0.8` para no tapar el HUD ni la narrativa. |
| Fondo | `#bg` (`src/fondo.js`) | Retratos de ausencias por celdas en canvas, deriva lenta y actualización incremental por tiles sucios. |

### Encuadre responsivo sin superposición

- En desktop (`> 1100px`), `centroEscenaPara` ubica cada modelo en el hemisferio opuesto al texto (`[0.65, 0.50]` o `[0.35, 0.50]`; `[0.35, 0.56]` para `tv`; `[0.65, 0.44]` para `pajaros`). La columna `.piece-inner > *` ocupa `min(38vw, 580px)`.
- En ventanas angostas o móviles (`<= 1100px`), el modelo se ubica en el tercio superior (`[0.5, 0.31]`, `[0.5, 0.27]` para `pajaros`) con `targetH = 0.46`. La narrativa se alinea en la franja inferior para evitar superposición.

## 3. Barra de recorrido lateral (`#hud-progress`)

Centrada verticalmente en el margen derecho (`right: 26px`, `top: 50%`, `transform: translateY(-50%)`), ofrece orientación y navegación directa sin ruido numérico.

- No muestra contadores `01 / 06` ni etiquetas permanentes.
- `.hud-track` queda dibujada de punta a punta con baja opacidad (`rgba(207, 199, 184, 0.22)`). `.hud-fill` se ilumina en ámbar (`--accent`) según el progreso real del scroll.
- Los nodos recorridos (`.is-passed`) y el activo (`.is-active`) quedan en naranja; el activo rota a rombo.
- Al hacer hover o enfocar un nodo, `.hud-label` aparece en `Newsreader` itálica, sin borde, caja ni fondo.
- Al hacer clic, `scrollPacer.glideTo` desliza el recorrido hasta la pieza elegida.

## 4. Cursor e interacción 3D

- El escenario (`.stage`) mantiene `cursor: default` en el espacio vacío.
- `stage.hitTestClient(clientX, clientY)` consulta una vecindad de `3×3` celdas sobre la grilla activa. Sólo sobre el cuerpo del modelo se activa `.is-hover-model` (`cursor: grab`) y se habilita la rotación por arrastre.
- En pantallas táctiles, un filtro direccional preserva el scroll vertical y sólo rota ante gestos horizontales.

## 5. Iluminación de estudio y materiales

Cada artefacto tiene un rig de tres luces direccionales (`keyDir`, `fillDir`, `rimDir`), luz hemisférica (`hemiSky`, `hemiGround`), término especular Blinn-Phong con Fresnel en bordes y oclusión ambiental (`aplicarOclusionProfundidad`).

- **El libro quemado**: tapas, lomo y hojas curvadas con paso de página continuo, combustión celular cuantizada en 8 tonos cálidos y cenizas en suspensión.
- **La silueta**: campo de distancia firmada simétrico con transición morfológica de glifos y levitación sub-píxel por GPU (`--float-y`).
- **Las tijeras**: hojas metálicas articuladas, corte de cinta cinematográfica con caída aerodinámica y aleteo. Su encuadre se redujo un 20% respecto del resto de las piezas.
- **La televisión**: gabinete de madera, marco crema biselado (`#ece4d6`), frente grafito (`#4c4740`), perillas cromadas, diales VHF/UHF, parlante, carcasa trasera con ventilación y estática cuantizada.
- **Los pájaros**: jaula centrada en `[0.65, 0.44]` cuyos barrotes se abren y caen mientras una bandada de 16 aves sale de pantalla.
- **El vuelo**: avión de transporte bimotor con hélices en rotación, giro de fuselaje y apertura de rampa trasera.

## 6. Tipografía, paleta y colofón editorial

| Token o rol | Valor | Uso |
|---|---|---|
| `--bg` | `#060607` | Fondo general |
| `--ink` | `#e4e1da` | Texto principal |
| `--ink-2` | `#8d909b` | Atribuciones y metadatos, con contraste WCAG AA |
| `--paper` | `#cfc7b8` | Glifos de los artefactos y enlaces en créditos |
| `--accent` | `#d99b26` | Foco, filetes de autor, línea y nodos del HUD |
| `--hairline` | `#2a2d36` | Filetes divisorios de 1px en el colofón |
| `--poem-font` | `'Cormorant Garamond', 'EB Garamond', 'Newsreader', Georgia, serif` | Poemas y citas del colofón |
| `Newsreader` | `300 / 400`, óptico | Narrativas (`33px`), títulos, etiquetas del HUD y metadatos |
| `Sligoil Micro` | `14px` (`10px` en `< 720px`) | Trama ASCII de los seis artefactos |

Cormorant Garamond se carga desde Google Fonts. Sin conexión, el navegador cae a `EB Garamond`, `Newsreader` o `Georgia`; el contenido sigue legible porque el corpus está horneado en `index.html`.

El colofón (`#credits`) usa una grilla editorial de dos columnas (`max-width: 960px`) con título centrado, filetes `--hairline`, el verso completo en itálica a la izquierda y la ficha bibliográfica verificada con enlace a la fuente primaria y encuadre legal (art. 10, Ley 11.723) a la derecha. En el colofón se desactiva el tope de velocidad de scroll y se oculta el HUD lateral.
