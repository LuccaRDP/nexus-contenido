"""Carrusel Toyota v2 (estilo caso real con fotos de época + placas Nexus). Uso: python3 ... <carpeta_fotos> <salida>"""
import asyncio, sys, os, base64, io
from PIL import Image, ImageOps, ImageEnhance
from playwright.async_api import async_playwright
FOT, OUT = sys.argv[1], sys.argv[2]
NAME = '2026-12-07_carrusel_grandes-toyota-caso-real'
def foto(f):
    im = Image.open(os.path.join(FOT, f)).convert('L')
    im = ImageEnhance.Contrast(im).enhance(1.12)
    im = ImageOps.fit(im.convert('RGB'), (1080, 760), Image.LANCZOS, centering=(0.5, 0.5))
    b = io.BytesIO(); im.save(b, 'JPEG', quality=92)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
LOGO='<svg width="{s}" height="{s}" viewBox="0 0 100 100" fill="none"><polygon points="50,5 89,27.5 89,72.5 50,95 11,72.5 11,27.5" fill="#161A1F" stroke="#E8B04B" stroke-width="3" stroke-linejoin="round"/><polygon points="50,15 80.3,32.5 80.3,67.5 50,85 19.7,67.5 19.7,32.5" stroke="#3A414B" stroke-width="1.5" stroke-linejoin="round"/><path d="M37 65 V35 L63 65 V35" stroke="#F4F5F7" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="37" cy="35" r="5" fill="#E8B04B" stroke="#161A1F" stroke-width="2"/><circle cx="63" cy="65" r="5" fill="#E8B04B" stroke="#161A1F" stroke-width="2"/></svg>'
CSS='''<style>*{box-sizing:border-box}body{margin:0}
.s{width:1080px;height:1350px;position:relative;overflow:hidden;background:#111418;color:#F4F5F7;font-family:Inter,sans-serif}
.ph{position:absolute;left:0;top:0;width:1080px;height:760px;background-size:cover;background-position:center}
.fade{position:absolute;left:0;right:0;top:420px;height:360px;background:linear-gradient(to bottom,rgba(17,20,24,0),#111418 92%)}
.tag{position:absolute;top:70px;left:80px;background:rgba(17,20,24,.75);border:2px solid #E8B04B;color:#F4F5F7;font-size:26px;font-weight:600;letter-spacing:.14em;padding:12px 24px;border-radius:999px}
.low{position:absolute;left:80px;right:80px;bottom:150px;display:flex;flex-direction:column;gap:26px}
.t{font-family:'Barlow Condensed';font-weight:700;font-size:96px;line-height:.98}.am{color:#E8B04B}
.p{font-size:38px;line-height:1.4;color:#C9CED6}.p strong{color:#F4F5F7}
.foot{position:absolute;left:80px;right:80px;bottom:60px;display:flex;justify-content:space-between;align-items:center;font-size:26px;color:#9AA3AE}
.brand{display:flex;align-items:center;gap:12px;font-family:'Barlow Condensed';font-weight:700;font-size:30px;letter-spacing:.2em;color:#F4F5F7}
.dots{display:flex;gap:8px}.dots i{width:10px;height:10px;border-radius:5px;background:#3A414B}.dots i.on{background:#E8B04B;width:26px}
.in{position:absolute;left:80px;right:80px;top:120px;bottom:150px;display:flex;flex-direction:column;justify-content:center;gap:30px}
.lab{font-size:28px;font-weight:600;letter-spacing:.18em;color:#E8B04B}
.h{font-family:'Barlow Condensed';font-weight:700;font-size:84px;line-height:1}
.pill{display:flex;gap:20px;align-items:center;background:#E8B04B;color:#111418;border-radius:999px;padding:22px 34px;font-size:36px;font-weight:600}
.pill b{display:inline-flex;align-items:center;justify-content:center;width:50px;height:50px;border-radius:50%;background:#111418;color:#E8B04B;font-size:26px;flex-shrink:0}
.box{display:flex;gap:20px;align-items:flex-start;background:#1E232A;border:2px solid #3A414B;border-radius:24px;padding:30px 34px;font-size:36px;line-height:1.35}
.box .ar{color:#E8B04B;font-weight:700}
.cta{align-self:flex-start;background:#E8B04B;color:#111418;font-weight:700;font-size:40px;padding:24px 40px;border-radius:999px}
</style>'''
T = 7
def foot(n, right='Deslizá →'):
    d = ''.join(f'<i class="{"on" if i==n else ""}"></i>' for i in range(1, T+1))
    return f'<div class="foot"><div class="brand">{LOGO.format(s=44)}NEXUS</div><div class="dots">{d}</div><span style="color:#E8B04B;font-weight:600">{right}</span></div>'
def ph(n, img, body, tag=''):
    tg = f'<div class="tag">{tag}</div>' if tag else ''
    return f'{CSS}<div class="s"><div class="ph" style="background-image:url({img})"></div><div class="fade"></div>{tg}<div class="low">{body}</div>{foot(n)}</div>'
def pl(n, body, right='Deslizá →'):
    return f'{CSS}<div class="s"><div class="in">{body}</div>{foot(n, right)}</div>'
def pill(t, k=''): return f'<div class="pill">{f"<b>{k}</b>" if k else ""}{t}</div>'
S = [
 ph(1, foto('b42b85fd-image.png'), '<div class="t"><span class="am">Toyota</span> casi quiebra en 1950.</div><div class="p">Lo que la salvó salió de un lugar inesperado: <strong>un supermercado</strong>.</div>', 'CASO REAL · TOYOTA'),
 ph(2, foto('04689582-image.png'), '<div class="t">No compró más máquinas.<br><span class="am">Cambió cómo reponía.</span></div><div class="p">La idea fue de un ingeniero, <strong>Taiichi Ohno</strong>, mirando las góndolas de los supermercados de Estados Unidos.</div>'),
 pl(3, '<div class="lab">QUÉ HIZO</div><div class="h">En el súper, la góndola se repone <span class="am">cuando alguien se lleva algo</span>.</div>' + pill('Cada pieza tiene una tarjeta.') + pill('Cuando se usa, la tarjeta avisa.') + pill('Se repone solo lo que salió.') + '<div class="box"><span class="ar">→</span><div>Ni de más, ni de menos. Así nació el <strong style="color:#E8B04B">kanban</strong>.</div></div>'),
 ph(4, foto('f1e6be2f-image.png'), '<div class="t">Décadas después, festejaba <span class="am">10 millones</span> de autos.</div><div class="p">El kanban sigue siendo una de las bases de su forma de trabajar.</div>'),
 pl(5, '<div class="lab">EN TU NEGOCIO</div><div class="h">Tu kanban en <span class="am">5 pasos</span>:</div>' + pill('Elegí tus 20 productos clave.', '01') + pill('Poné un punto de pedido.', '02') + pill('Que la señal la vea todo el equipo.', '03') + pill('Reponé solo lo que se vendió.', '04') + pill('Revisá los números cada mes.', '05') + '<div class="box"><span class="ar">→</span><div>Menos plata parada en stock. <strong style="color:#E8B04B">Cero "se nos terminó"</strong>.</div></div>'),
 ph(6, foto('bc65d6a0-image.png'), '<div class="t">Cuando cada uno ve qué falta, <span class="am">el negocio deja de depender de vos.</span></div>'),
 pl(7, f'<div>{LOGO.format(s=150)}</div><div class="h" style="font-size:96px">Con un sistema, la tarjeta es <span class="am">automática</span>.</div><div class="p" style="font-size:40px">Descuenta cada venta y te avisa <strong>antes</strong> de quedarte sin nada.</div><div class="cta">Comentá SISTEMA</div>', '@nexus_tuc'),
]
async def main():
    d = os.path.join(OUT, NAME); os.makedirs(d, exist_ok=True)
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width':1080,'height':1350})
        for i, h in enumerate(S, 1):
            await pg.set_content('<!doctype html><html><head><meta charset="utf-8"></head><body>'+h+'</body></html>'); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'{d}/{NAME}_{i:02d}.png')
        await b.close()
asyncio.run(main())
