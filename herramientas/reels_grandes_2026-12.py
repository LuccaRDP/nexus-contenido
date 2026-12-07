"""Serie 'Lo que hacen las grandes': Toyota (kanban) y Ritz-Carlton (memoria de clientes).
Uso: python3 reels_grandes_2026-12.py <trabajo> <musica_toyota.wav> <musica_ritz.wav>"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_escenas import render, LOGO
W, M1, M2 = sys.argv[1], sys.argv[2], sys.argv[3]
R = os.path.dirname(os.path.abspath(__file__)) + '/../reels/'
def cierre(frase):
    return (5.0, f'<div class="st">{LOGO.format(s=170)}</div><div class="h2 st">{frase}</div><div class="cta st">Comentá SISTEMA</div><div class="p st" style="font-size:40px">@nexus_tuc · Tucumán</div>', [0,.3,1.0,1.3])
TOYOTA = [
 (4.2, '<div class="year st">1950</div><div class="h st">Toyota estaba al borde de la <span class="am">quiebra</span>.</div>', [0,.4]),
 (5.0, '<div class="p st">Para salir, un ingeniero llamado <strong>Taiichi Ohno</strong> copió una idea de un lugar inesperado:</div><div class="h st">los <span class="am">supermercados</span> de Estados Unidos.</div>', [0,1.6]),
 (5.5, '<div class="lab st">LA IDEA</div><div class="h2 st">En el súper, la góndola se repone <span class="am">cuando el cliente se lleva algo</span>.</div><div class="p st">No antes. No de más. Justo lo que falta.</div>', [0,.3,2.6]),
 (5.5, '<div class="lab st">ASÍ NACIÓ EL KANBAN</div><div class="h2 st">Una tarjeta que avisa <span class="am">qué falta</span> y <span class="am">cuándo reponer</span>.</div><div class="p st">Menos plata parada en stock. Cero “se nos terminó”.</div>', [0,.3,2.4]),
 (6.0, '<div class="lab st">¿Y EN TU NEGOCIO?</div><div class="card st"><b>?</b>¿Sabés qué se está por terminar hoy?</div><div class="card st"><b>?</b>¿Cuánta mercadería tenés parada sin moverse?</div><div class="card st"><b>?</b>¿Quién avisa cuando falta algo?</div>', [0,.4,1.6,2.8]),
 (5.0, '<div class="h2 st">Un sistema es tu <span class="am">tarjeta kanban</span>.</div><div class="p st">Descuenta el stock con cada venta y te avisa <strong>antes</strong> de quedarte sin nada.</div>', [0,1.2]),
 cierre('Lo que funciona en Toyota, <span class="am">a la medida de tu negocio</span>.'),
]
RITZ = [
 (5.0, '<div class="lab st">HOTELES RITZ-CARLTON</div><div class="h2 st">Cualquier empleado puede gastar hasta <span class="am">2.000 dólares</span> para resolver el problema de un huésped.</div><div class="p st">Sin pedirle permiso a nadie.</div>', [0,.3,2.8]),
 (5.0, '<div class="h st">Pero el secreto <span class="am">no es la plata</span>.</div><div class="p st">Es que se acuerdan de todo.</div>', [0,1.4]),
 (5.5, '<div class="lab st">EJEMPLO</div><div class="h2 st">Si una vez pediste una almohada extra…</div><div class="h2 st"><span class="am">la próxima vez ya está</span> en tu cama.</div>', [0,.3,2.2]),
 (5.0, '<div class="lab st">ESO TIENE NOMBRE</div><div class="h st">CRM</div><div class="p st">Una <strong>memoria de cada cliente</strong>: qué compró, qué le gusta, cuándo volver a escribirle.</div>', [0,.3,1.2]),
 (6.0, '<div class="lab st">¿Y EN TU NEGOCIO?</div><div class="card st"><b>?</b>¿Te acordás qué compró cada cliente?</div><div class="card st"><b>?</b>¿Cuándo fue la última vez que le escribiste?</div><div class="card st"><b>?</b>Si vos no estás, ¿tu empleado lo sabe?</div>', [0,.4,1.6,2.8]),
 (5.0, '<div class="h2 st">No necesitás ser un hotel de lujo.</div><div class="h2 st">Necesitás que tu negocio <span class="am">recuerde a sus clientes</span>.</div>', [0,1.4]),
 cierre('El trato del Ritz, <span class="am">a la medida de tu negocio</span>.'),
]
d1 = render(TOYOTA, R+'2026-12-08_reel_grandes-toyota-kanban.mp4', M1, W+'/t')
d2 = render(RITZ, R+'2026-12-12_reel_grandes-ritz-carlton-clientes.mp4', M2, W+'/r')
print('ok', d1, d2)
