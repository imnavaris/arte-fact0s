---
type: registro
---

# arte/fact0s

Obra interactiva de net art y tipografía 3D que reconstruye seis objetos emblemáticos de la última dictadura cívico-militar argentina vinculados a textos literarios y testimoniales del período.

## Arquitectura y tecnología

- **Frontend**: módulos ES de JavaScript, Three.js como biblioteca de geometría, glyphcss para rasterizar polígonos como texto, CSS para el sistema visual.
- **Distribución**: servidor estándar de Python (`servidor.py`) con pre-renderizado estático mediante `--bake`. El HTML horneado funciona en cualquier servidor de archivos.
- **Verificación**: las herramientas de chequeo viven sólo en la máquina de desarrollo y están excluidas de Git. No hay dependencias de producción nuevas: los bundles de `vendor/` están versionados.

## Notas de diseño y procedencia

Los seis artefactos son representaciones procedurales orientadas a la experiencia estética y reflexiva, no levantamientos técnicos de los objetos reales. Las citas literarias e históricas incluidas en el corpus (`assets/texts/texts.json`) se reproducen bajo el amparo del derecho de cita (art. 10 de la Ley 11.723 de la República Argentina) con fines educativos, culturales y de memoria histórica. Cada cita conserva sus saltos de verso originales y registra autor, obra, año, fuente consultada y encuadre legal.

## Licenciamiento

Este repositorio y su código fuente se distribuyen bajo los términos de la licencia MIT. Los textos, las fuentes tipográficas y los derechos de terceros conservan los términos de sus respectivos autores y herederos.
