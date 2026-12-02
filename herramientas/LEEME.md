# Herramientas de Nexus

Plantillas para generar el contenido de @nexus_tuc. Son ejemplos funcionales: se copian y se cambian los textos.

## Marca
- Fondo #111418, tarjetas #1E232A, bordes #3A414B, texto #F4F5F7, gris #9AA3AE / #C9CED6, ámbar #E8B04B.
- Títulos: Barlow Condensed Bold. Texto: Inter.
- Logo: hexágono con la N (SVG dentro de cada script, variable LOGO).
- Formatos: carrusel 1080x1350, reel y portada 1080x1920 (lo importante dentro de y 240–1680 para el recorte 3:4).

## Requisitos
- Python con playwright, Pillow, numpy, scipy. Chrome en /usr/bin/google-chrome. ffmpeg.
- Fuente Barlow Condensed: bajarla de raw.githubusercontent.com/google/fonts/main/ofl/barlowcondensed/ a ~/.fonts y `fc-cache -f`.

## Scripts
- `carrusel_ejemplo_estancado.py`, `carrusel_ejemplo_dudas.py`: carruseles (slides con wrap(), tarjetas, checklist, cierre con CTA).
- `portada_reel_ejemplo.py`: portada de reel.
- `titulos_reel_ejemplo.py`: textos sobre video (PNG transparentes) y placa final.
- `musica_112bpm.py`, `musica_house_122bpm.py`: música original. Variables de entorno DUR, INTRO, OUT.
- `grabacion_pantalla_common.py`: grabar pantallas de demos con Playwright (CDP screencast).

Mezcla de voz + música usada en los reels: voz con highpass y compresor, música a 0.22 con sidechaincompress, loudnorm I=-14.
