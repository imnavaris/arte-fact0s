---
type: registro
---

# HANDOFF: arte/fact0s

Estado actual en `main`, verificado sobre `python servidor.py` (puerto `8022` por defecto) y sincronizado con `origin/main`.

## Arquitectura vigente

1. **Modelos en español**: `src/modelos/libro.js` (`crearLibro`), `silueta.js` (`crearSilueta`), `tijeras.js` (`crearTijeras`), `tv.js` (`crearTelevision`), `pajaros.js` (`crearPajaros`), `vuelo.js` (`crearVuelo`) y `compartido.js`. El código no tiene comentarios de sección: los nombres descriptivos cumplen esa función. Las tijeras usan un factor de encuadre `0.8`.
2. **Archivos y API en español**: `src/principal.js`, `geometria.js`, `escena-glifos.js`, `iluminacion.js`, `desplazamiento.js`, `fondo.js`, `maquina-escribir.js`, `disolucion.js`, `servidor.py`, `compilar.mjs` y `estilos.css`. Las clases y funciones públicas también están en español (`EscenaGlifos`, `PacerDesplazamiento`, `ControlDesplazamientoSuave`, `MaquinaEscribir`, `Disolucion`, `aPoligonosGlifo`, `crearFondo`).
3. **Narrativas definitivas**: cada una ocupa exactamente dos líneas a `33px` y se revela verso por verso con desfase de `0.08`.
   - libro: `el peligro que madura en los libros / sabían que eso los haría libres`
   - silueta: `una figura descansa en su sitio / alguien la piensa y llora`
   - tijeras: `y… ¡corten! / le darían al mundo lo que fue robado`
   - tv: `la revolución no se televisó / porque la lucha no fue estática`
   - pájaros: `los pájaros tomaron el cielo por sorpresa / por ser presas de esas jaulas`
   - vuelo: `sus voces viajan en las olas / su piel habita en la memoria`
4. **Pista de arranque**: `.inter-scroll` es un chevron de 22px bajo el autor del poema inicial. Flota de forma sinusoidal con 21 fotogramas clave en 4s, opacidad constante `0.9`, y desaparece al primer scroll. Con `prefers-reduced-motion` queda fijo.
5. **Barra de recorrido**: `#hud-progress` centrada a la derecha, sin números, línea base visible, progreso en ámbar, nodos recorridos en naranja, título flotante sin caja al hover y viaje con `scrollPacer.glideTo` al clic.
6. **Corpus**: las seis citas conservan sus saltos de verso originales, autor, obra, año, fuente verificada y encuadre legal (art. 10, Ley 11.723). `python servidor.py --bake` persistió narrativas, citas y créditos en `index.html`.
7. **Herramientas**: `tools/` existe sólo en la máquina de desarrollo. Está excluido de Git, así que un clone limpio no incluye los scripts de verificación.

## Verificación ejecutada el 09/12/2026

- `python servidor.py --bake`: salida 0.
- `node tools/checks.mjs`: salida 0, `OK all checks passed`.
- `node tools/cdp.mjs scroll all`: salida 0, `frames: 446`, `CONSOLA: limpia`, seis piezas en orden.
- `node tools/verify-nojs.mjs`: salida 0, `piezas: 6`, `textoVisible: [229, 182, 183, 194, 144, 134]`, sin escenario.
- `node tools/perf.mjs`: salida 0, `convertMs: 0.2-0.3`, `renderMs: 3.2-3.4`, `fpsDuringScroll: 60-60.1`, `peorCuadroMs: 17.4-23.8`.
- Medición de narrativas en navegador: las seis miden `83px` de alto, es decir dos líneas de `41.58px`.
