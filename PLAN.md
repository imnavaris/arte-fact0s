---
type: registro
---

# PLAN: arte/fact0s

Registro de etapas ejecutadas y verificadas de la obra.

Catálogo vigente (`src/modelos/`): `libro`, `silueta`, `tijeras`, `tv`, `pajaros`, `vuelo`.

## [x] Etapa 0. Base y empaquetado local

- [x] Empaquetar `three` y `glyphcss` en `vendor/` con `compilar.mjs`
- [x] Declarar importmap local en `index.html` sin depender de `npm` para correr
- [x] Publicar `Sligoil Micro`, `Paper Mono` y `Newsreader` en `assets/fonts/`

## [x] Etapa 1. Pipeline geométrico y tipográfico

- [x] Conversor Three.js a `Polygon[]` con mapeo `(x, -z, y)` en `src/geometria.js`
- [x] Iluminación de estudio por pieza y oclusión ambiental en `src/iluminacion.js`
- [x] Escena glyphcss, esculpido continuo de versos y `fitMultiState` en `src/escena-glifos.js`
- [x] Pre-horneado estático del corpus en `index.html` con `python servidor.py --bake`

## [x] Etapa 2. Los seis artefactos en español

- [x] `crearLibro`: libro articulado con hojas en movimiento, fuego celular y cenizas
- [x] `crearSilueta`: campo SDF simétrico con transición morfológica y levitación GPU
- [x] `crearTijeras`: tijeras articuladas, corte de película y encuadre reducido un 20%
- [x] `crearTelevision`: CRT con gabinete, perillas, diales, ventilación y estática cuantizada
- [x] `crearPajaros`: jaula que se abre y bandada de 16 aves que sale de pantalla
- [x] `crearVuelo`: avión bimotor con hélices y rampa trasera

## [x] Etapa 3. Narrativa, parallax, interpoemas y HUD

- [x] Poema inicial de Juan Gelman al pulsar `Entrar`, con sus cinco versos originales
- [x] Pista de scroll con chevron flotante bajo el poema inicial, oculta al primer scroll
- [x] Parallax en tres planos con narrativa de dos líneas a `33px` y revelo verso por verso
- [x] Salida fluida del modelo antes del fundido y fade-out del poema sin borrar su texto
- [x] Barra lateral sin números, progreso continuo, nodos en naranja y viaje al clic
- [x] Cursor contextual sobre los glifos del modelo 3D
- [x] Diseño responsivo sin superposición modelo y texto

## [x] Etapa 4. Corpus y memoria

- [x] Seis citas verificadas con autor, obra, año, fuente y encuadre legal
- [x] Seis narrativas provisorias reemplazadas por textos definitivos de dos líneas
- [x] Colofón editorial con título centrado y fuentes originales verificadas

## [x] Etapa 5. Higiene y nombres

- [x] Herramientas de verificación movidas fuera del repositorio
- [x] Comentarios de sección eliminados según `antislop-code`
- [x] Archivos, funciones, clases y constantes renombrados al español
- [x] Documentación actualizada al estado vigente

## Cómo se verifica

Estos comandos usan herramientas locales que no están versionadas:

```sh
node tools/checks.mjs           # invariantes estáticos
node tools/cdp.mjs scroll all   # recorrido entero, consola limpia
node tools/verify-nojs.mjs      # seis piezas y texto sin JavaScript
node tools/perf.mjs             # conversión, raster y FPS en scroll
```
