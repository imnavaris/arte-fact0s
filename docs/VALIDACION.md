---
type: registro
---

# VALIDACIÓN: arte/fact0s

Criterios de cierre de la obra y forma de medirlos. Los comandos se ejecutan desde la carpeta del proyecto con el servidor en el puerto `8022` (`python servidor.py`). Las herramientas usadas están en `tools/`, existen sólo en la máquina de desarrollo y no se versionan.

Resultados medidos el 09/12/2026.

## Automáticos

| # | Criterio | Cómo se mide | Comando | Resultado |
|---|---|---|---|---|
| V1 | La obra se recorre entera: umbral, seis piezas en orden y cierre | Recorrido con scroll real; se lee la pieza activa, su estado y `--glow` | `node tools/cdp.mjs scroll all` | 6 piezas en orden, `frames: 446`, `CONSOLA: limpia` |
| V2 | Sin JavaScript el texto sigue en el DOM | Se deshabilita la ejecución de scripts y se cuentan piezas y caracteres visibles | `node tools/verify-nojs.mjs` | `piezas: 6`, `textoVisible: [229, 182, 183, 194, 144, 134]`, sin escenario |
| V3 | Costo por cuadro y geometría optimizada | FPS en scroll continuo, conversión y raster | `node tools/perf.mjs` | `convertMs: 0.2-0.3`, `renderMs: 3.2-3.4`, `fpsDuringScroll: 60-60.1`, `peorCuadroMs: 17.4-23.8` |
| V4 | Invariantes estáticos de ejes, ventana de estado y LUTs | Lectura de `src/geometria.js`, `src/principal.js` y `src/escena-glifos.js` | `node tools/checks.mjs` | `OK all checks passed` |
| V5 | Las seis narrativas caben en dos líneas | Altura del elemento `.narrativa` en navegador con emulación de escritorio | Sonda CDP | `83px` por pieza, es decir dos líneas de `41.58px` a `33px` |
| V6 | La narrativa se revela verso por verso | Opacidad de cada `.narr-line` en dos posiciones de scroll | Sonda CDP | En `scrollY = 600`: `[0.27, 0]`. En `900`: `[0.948, 0.444]` |
| V7 | La pista de arranque desaparece al scrollear | Estado de `.inter-scroll` antes y después del primer scroll | Sonda CDP | Visible en `scrollY = 0`, oculta en `100`, no vuelve al regresar |
| V8 | Movimiento sinusoidal y brillo constante | Muestreo de la transformación y opacidad de `::before` durante 4s | Sonda CDP | `y` de `-6` a `+6`, opacidad `1` en todos los fotogramas |
| V9 | Tijeras sin solape con HUD y narrativa | Caja de glifos no vacíos comparada con `#hud-progress` y `.narrativa` | Sonda CDP | Sin solape con el HUD en `p = 0.25`, `0.5` y `0.75`; modelo un 20% menor |

## Corpus

| # | Criterio | Cómo se lee | Estado |
|---|---|---|---|
| C1 | Seis citas reales y pertinentes a cada artefacto | `assets/texts/texts.json`, campo `status` | Las seis en `verified` |
| C2 | Cada cita con autor, obra, año, fuente y encuadre legal | Campos `author`, `work`, `year`, `source`, `license` y `#credits` | Completos en las seis |
| C3 | Cada cita respeta sus saltos de verso originales | Campo `excerpt` | Las seis conservan `\n` |
| C4 | Narrativa definitiva en dos líneas por artefacto | Campo `narrativa` y span `.narr-line` en el DOM | Las seis con texto definitivo y dos líneas |

## Notas

- `docs/` está versionado. `tools/` no lo está, así que una copia limpia del repositorio no puede repetir estas mediciones.
- Los números de esta tabla corresponden a la fecha indicada. Si el código cambia, volver a medir antes de actualizarlos.
