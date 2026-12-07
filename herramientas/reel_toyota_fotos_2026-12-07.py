"""Reel Toyota v2 con fotos de época. Uso: python3 ... <carpeta_fotos> <trabajo> <musica.wav> <salida.mp4>"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_fotos import render_fotos, foto, foto_html, placa_html, LOGO
F, W, M, OUT = sys.argv[1:5]
P = lambda n: foto(os.path.join(F, n))
E = [
 (4.2, foto_html(P('b42b85fd-image.png'), '<div class="t st"><span class="am">Toyota</span> casi quiebra en 1950.</div>', 'CASO REAL · TOYOTA'), [0, .2]),
 (4.3, foto_html(P('04689582-image.png'), '<div class="t st">La solución salió de un <span class="am">supermercado</span>.</div>'), [0]),
 (5.8, placa_html('<div class="lab st">QUÉ VIO TAIICHI OHNO</div><div class="t st" style="font-size:92px">La góndola se repone <span class="am">cuando alguien se lleva algo</span>.</div><div class="pill st">Ni antes.</div><div class="pill st">Ni de más.</div><div class="pill st">Justo lo que falta.</div>'), [0, .3, 2.0, 2.6, 3.2]),
 (4.8, foto_html(P('f1e6be2f-image.png'), '<div class="t st">Así nació el <span class="am">kanban</span>.</div><div class="p st">Una tarjeta que avisa qué falta y cuándo reponer.</div>'), [0, 1.2]),
 (5.6, placa_html('<div class="lab st">¿Y EN TU NEGOCIO?</div><div class="box st">¿Sabés qué se está por terminar hoy?</div><div class="box st">¿Cuánta mercadería tenés parada?</div><div class="box st">¿Quién avisa cuando falta algo?</div>'), [0, .4, 1.6, 2.8]),
 (4.6, foto_html(P('bc65d6a0-image.png'), '<div class="t st" style="font-size:92px">Un sistema es tu <span class="am">tarjeta kanban</span>.</div><div class="p st">Descuenta cada venta y te avisa <strong>antes</strong> de quedarte sin nada.</div>'), [0, 1.2]),
 (4.5, placa_html(f'<div class="st">{LOGO.format(s=170)}</div><div class="t st" style="font-size:96px">Lo que funciona en Toyota, <span class="am">a la medida de tu negocio</span>.</div><div class="cta st">Comentá SISTEMA</div>'), [0, .3, 1.1]),
]
print(render_fotos(E, OUT, M, W))
