---
type: registro
---

# AGENTS.md: arte/fact0s

Reglas de trabajo del repositorio. Autoridad: `usuario-en-sesión` > este archivo > `DESIGN.md` > `PLAN.md`.

El vault tiene su propio `AGENTS.md`; este archivo sólo aplica a la carpeta del proyecto.

## Qué es esta obra

Seis artefactos (`libro`, `silueta`, `tijeras`, `tv`, `pajaros`, `vuelo`) sobre la última dictadura cívico-militar argentina, renderizados como cuerpos tipográficos ASCII en tiempo real. Es un dispositivo de lectura y memoria: el texto literario y documental verificable en `assets/texts/texts.json` es la única fuente de verdad. `python servidor.py --bake` persiste las citas, las narrativas y los créditos en `index.html`, de modo que todo el contenido existe sin JavaScript ni servidor especial.

## Cómo se abre

```sh
python servidor.py
# http://localhost:8022
```

El servidor también acepta `--port`, `--bake` y `--dev`. Para hosting estático alcanza cualquier servidor de archivos, por ejemplo `python -m http.server 8022`, porque `index.html` ya está horneado.

No requiere `npm` para visualizar: `vendor/` está commiteado. `npm run build` sólo reconstruye `vendor/` con `node compilar.mjs`.

## Stack

| Capa | Qué | Dónde |
|---|---|---|
| Geometría | Three.js como biblioteca de geometría pura, sin renderer WebGL | `vendor/three.js` |
| Raster | glyphcss: `Polygon[]` a texto en un `<pre>` del DOM | `vendor/glyphcss.js` |
| Puente | Three.js `BufferGeometry` a `Polygon[]` con color papel monocromo | `src/geometria.js` |
| Iluminación | Rigs de tres luces por pieza y oclusión ambiental en profundidad | `src/iluminacion.js` |
| Escena | Escena glyphcss, esculpido del poema, estática CRT, hit-test y encuadre multi-estado | `src/escena-glifos.js` |
| Scroll | `PacerDesplazamiento` y `ControlDesplazamientoSuave`, con viaje fluido desde el HUD | `src/desplazamiento.js` |
| Modelos | Seis artefactos procedurales en español | `src/modelos/*.js` |
| Servidor | Python stdlib: estático, inyección con escape HTML del corpus, `--bake` y `--dev` | `servidor.py` |

## Mapa de archivos

```
index.html                  documento con loader, citas pre-horneadas, HUD e importmap
estilos.css                 sistema visual completo, tokens, tipografía, parallax, HUD, colofón
DESIGN.md                   decisiones de diseño, tipografía, parallax, HUD e interacción
PLAN.md                     historial de etapas completadas y criterios de verificación
HANDOFF.md                  estado actual verificado y métricas en vivo
AGENTS.md                   este archivo
LICENSE.md                  licencias de código, tipografía y derecho de cita
servidor.py                 servidor local e inyector de corpus
compilar.mjs                empaquetador esbuild para vendor/
src/principal.js            bootstrap: fuentes, corpus, seis piezas, parallax, interpoemas, HUD, teclado y arrastre
src/geometria.js            conversor Three.js a Polygon[] con clampPaperColor WCAG AA
src/iluminacion.js          iluminación de estudio monocroma cálida y oclusión ambiental
src/escena-glifos.js        escena glyphcss, grilla, esculpido, encuadre multi-estado y hitTestClient
src/desplazamiento.js       PacerDesplazamiento y ControlDesplazamientoSuave
src/fondo.js                fondo vivo de siluetas en canvas por tiles sucios
src/maquina-escribir.js     máquina de escribir acoplada al scroll
src/disolucion.js           disolución de títulos
src/modelos/compartido.js   constructores Three.js, levitación y flujo de versos
src/modelos/libro.js        El libro quemado (crearLibro)
src/modelos/silueta.js      La silueta (crearSilueta)
src/modelos/tijeras.js      Las tijeras (crearTijeras)
src/modelos/tv.js           La televisión (crearTelevision)
src/modelos/pajaros.js      Los pájaros (crearPajaros)
src/modelos/vuelo.js        El vuelo (crearVuelo)
assets/texts/texts.json     corpus de citas y narrativas (fuente de verdad del texto)
assets/fonts/               Sligoil Micro, Paper Mono y Newsreader
vendor/                     bundles commiteados: three.js y glyphcss.js
docs/                       criterios de validación e índice del vault
```

## Reglas duras

1. **Cursor contextual**: el escenario tiene `cursor: default` y sólo cambia a `grab` (`grabbing` al arrastrar) cuando `stage.hitTestClient(clientX, clientY)` detecta el puntero sobre los glifos del modelo 3D.
2. **Transición limpia modelo, poema, modelo**: al terminar la animación de cada pieza, el modelo asciende hasta salir por completo de la pantalla (`translate3d` sobre `.glyph-scene`) antes del fade-out a negro. Luego aparece el poema en `#interpoema` con su autor. Para pasar al siguiente modelo, el poema hace fade-out con parallax sin borrar su texto, y recién cuando termina ingresa el modelo siguiente.
3. **Narrativa en dos líneas**: los textos `.narrativa` usan `clamp(26px, 2.3vw, 33px)`. Cada verso se revela por separado con un desfase de `0.08` en el progreso de la pieza, asciende con parallax y sale por el borde superior sin fade-out de opacidad.
4. **Barra de recorrido lateral (`#hud-progress`)**: centrada verticalmente a la derecha, sin numeración. Muestra la línea base con baja opacidad, ilumina el progreso real en ámbar, marca en naranja los nodos recorridos, despliega el título flotante sin contenedor al hacer hover y viaja con `scrollPacer.glideTo` al hacer clic.
5. **Cero extrapolación en el corpus**: cada cita en `assets/texts/texts.json` respeta los saltos de verso originales (`\n`) y registra autor, obra, año, fuente primaria verificada y encuadre legal (art. 10, Ley 11.723).
6. **Nombres en español y sin comentarios decorativos**: archivos, funciones, clases, constantes y variables significativas llevan nombres descriptivos en español. Las variables matemáticas de una letra se conservan donde son convencionales. El código no lleva comentarios de sección: los nombres ya explican el bloque.
7. **Pista de arranque**: el chevron `.inter-scroll` late bajo el poema inicial y desaparece en cuanto empieza el scroll. Con `prefers-reduced-motion` queda fijo.

## Comandos

```sh
python servidor.py --bake        # hornea citas, narrativas y créditos en index.html
python servidor.py               # sirve en :8022
node compilar.mjs                # reconstruye vendor/ desde npm
```

Las herramientas de verificación (`checks.mjs`, `cdp.mjs`, `verify-nojs.mjs`, `perf.mjs`) viven sólo en la máquina de desarrollo, están excluidas de Git y no forman parte de un clone limpio.
