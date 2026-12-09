# arte/fact0s

Una experiencia web interactiva y narrativa de lectura sobre la última dictadura cívico-militar argentina.

A través del scroll, seis objetos tridimensionales se revelan esculpidos en arte ASCII sobre un fondo dinámico de siluetas: un libro consumido por las llamas, una silueta que se desvanece, tijeras de censura, un televisor de tubo que cobra estática, pájaros que escapan de su jaula y un avión con la compuerta de carga abierta. Cada artefacto acompaña su narrativa y fragmentos literarios y documentales de Juan Gelman, Rodolfo Walsh, María Elena Walsh, Paco Urondo y Néstor Perlongher.

## Cómo iniciar

```sh
python servidor.py
```

Luego abrir [http://localhost:8022](http://localhost:8022) en el navegador.

El puerto se puede cambiar con `python servidor.py --port 8023`. El corpus está horneado en `index.html`, así que también sirve cualquier servidor estático, por ejemplo `python -m http.server 8022`. Para regenerar el HTML después de editar `assets/texts/texts.json`:

```sh
python servidor.py --bake
```

## Navegación

- **Entrar**: abre el poema inicial de Juan Gelman. Un chevron bajo el autor invita a scrollear y desaparece al primer movimiento.
- **Scroll**: recorre las seis piezas en orden. Cada narrativa se revela línea por línea y el poema de cada artefacto aparece en negro entre modelo y modelo.
- **HUD lateral**: los nodos a la derecha muestran el progreso y llevan a cada pieza al hacer clic.
- **Rotación**: arrastrar sobre el cuerpo del modelo. También funciona con `Shift` y las flechas del teclado.

## Desarrollo

`vendor/` está incluido en el repositorio, por lo que no hace falta `npm` para ver la obra. `npm run build` reconstruye esos bundles con `compilar.mjs`. Las herramientas de verificación viven sólo en la máquina de desarrollo y no se versionan.
