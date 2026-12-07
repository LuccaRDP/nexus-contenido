"""Carrusel 'El método Toyota para tu stock' (serie Lo que hacen las grandes). Uso: python3 ... <salida>"""
import asyncio, sys, os
from playwright.async_api import async_playwright
OUT = sys.argv[1]; NAME = '2026-12-08_carrusel_grandes-toyota-kanban'
LOGO='<svg width="{s}" height="{s}" viewBox="0 0 100 100" fill="none"><polygon points="50,5 89,27.5 89,72.5 50,95 11,72.5 11,27.5" fill="#161A1F" stroke="#E8B04B" stroke-width="3" stroke-linejoin="round"/><polygon points="50,15 80.3,32.5 80.3,67.5 50,85 19.7,67.5 19.7,32.5" stroke="#3A414B" stroke-width="1.5" stroke-linejoin="round"/><path d="M37 65 V35 L63 65 V35" stroke="#F4F5F7" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="37" cy="35" r="5" fill="#E8B04B" stroke="#161A1F" stroke-width="2"/><circle cx="63" cy="65" r="5" fill="#E8B04B" stroke="#161A1F" stroke-width="2"/></svg>'
CSS='''<style>*{box-sizing:border-box}body{margin:0}
.s{width:1080px;height:1350px;padding:80px 120px;background:#111418;color:#F4F5F7;font-family:Inter,sans-serif;display:flex;flex-direction:column;justify-content:space-between}
.top{display:flex;justify-content:space-between;align-items:center}.brand{display:flex;align-items:center;gap:16px;font-family:'Barlow Condensed';font-weight:700;font-size:34px;letter-spacing:.2em}
.n{font-size:28px;font-weight:600;color:#9AA3AE}.foot{display:flex;justify-content:space-between;font-size:28px;color:#9AA3AE}.foot b{color:#E8B04B;font-weight:600}
.lab{font-size:30px;font-weight:600;letter-spacing:.16em;color:#E8B04B}
.big{font-family:'Barlow Condensed';font-weight:700;font-size:150px;line-height:.92}.am{color:#E8B04B}
.mt{font-family:'Barlow Condensed';font-weight:700;font-size:112px;line-height:.95}
.sub{font-size:44px;line-height:1.38;color:#C9CED6}.sub strong{color:#F4F5F7}
.num{font-family:'Barlow Condensed';font-weight:700;font-size:220px;line-height:.8;color:#2A3038}
.ex{display:flex;gap:26px;align-items:center;background:#1E232A;border-radius:28px;padding:34px 40px;font-size:40px;line-height:1.3}
.ex .bar{width:8px;align-self:stretch;border-radius:4px;background:#E8B04B;flex-shrink:0}
.kb{display:flex;gap:20px}.kc{flex:1;background:#F4F1E8;color:#1E232A;border-radius:14px;padding:22px;font-family:'Barlow Condensed';font-weight:700;font-size:40px;line-height:1.05;transform:rotate(-2deg);box-shadow:0 18px 40px rgba(0,0,0,.45)}
.kc small{display:block;font-family:Inter;font-weight:600;font-size:22px;color:#6B7280;margin-top:8px}
.rec{display:flex;flex-direction:column;gap:16px}.ri{display:flex;gap:24px;align-items:center;background:#1E232A;border:2px solid #3A414B;border-radius:22px;padding:22px 30px;font-size:40px}
.ri b{font-family:'Barlow Condensed';font-size:62px;color:#E8B04B;min-width:44px}
.cta{align-self:flex-start;background:#E8B04B;color:#111418;font-weight:700;font-size:42px;padding:26px 42px;border-radius:999px}
</style>'''
T=9
def wrap(n,body,foot='Deslizá →'):
    return f'{CSS}<div class="s"><div class="top"><div class="brand">{LOGO.format(s=56)}NEXUS</div><div class="n">{n}/{T}</div></div>{body}<div class="foot"><span>@nexus_tuc</span><b>{foot}</b></div></div>'
def paso(n,k,t,d,ex):
    return wrap(n,f'<div style="display:flex;flex-direction:column;gap:40px"><div style="display:flex;align-items:flex-end;gap:24px"><div class="num">{k}</div><div class="lab" style="padding-bottom:20px">PASO {k} DE 5</div></div><div class="mt">{t}</div><div class="sub">{d}</div>{ex}</div>')
def ej(t): return f'<div class="ex"><div class="bar"></div><div>{t}</div></div>'
S=[
 wrap(1,'<div style="display:flex;flex-direction:column;gap:44px"><div class="lab">LO QUE HACEN LAS GRANDES · TOYOTA</div><div class="big">El método <span class="am">Toyota</span> para tu stock</div><div class="sub">Cómo armar tu propio kanban en 5 pasos, <strong>sin tener una fábrica</strong>.</div></div>'),
 wrap(2,'<div style="display:flex;flex-direction:column;gap:46px"><div class="mt">Quedarte sin stock te cuesta <span class="am">ventas</span>.</div><div class="mt">Tener de más te deja la <span class="am">plata parada</span>.</div><div class="sub">Toyota resolvió las dos cosas con <strong>una tarjeta</strong>.</div><div class="kb"><div class="kc">Tornillo M8<small>reponer: 200 u.</small></div><div class="kc" style="transform:rotate(1.5deg)">Junta 40 mm<small>reponer: 50 u.</small></div><div class="kc">Filtro A2<small>reponer: 12 u.</small></div></div></div>'),
 paso(3,1,'Elegí tus 20 productos clave','Los que más vendés o los que nunca pueden faltar.',ej('Empezá por ahí, <strong style="color:#E8B04B">no por todo el depósito</strong>.')),
 paso(4,2,'Poné un punto de pedido','La cantidad en la que hay que reponer.',ej('Ejemplo: quedan <strong style="color:#E8B04B">10 cajas</strong> → se pide.')),
 paso(5,3,'Que la señal se vea','Una tarjeta, una etiqueta de color o un aviso en el celu.',ej('Que la vea <strong style="color:#E8B04B">cualquiera del equipo</strong>, no solo vos.')),
 paso(6,4,'Reponé lo que se vendió','Ni más ni menos. Si salieron 30, entran 30.',ej('Así el stock <strong style="color:#E8B04B">no crece sin control</strong>.')),
 paso(7,5,'Revisá cada mes','Si un producto toca siempre el mínimo, subí el punto de pedido.',ej('Si no se mueve, <strong style="color:#E8B04B">bajalo</strong>.')),
 wrap(8,'<div style="display:flex;flex-direction:column;gap:34px"><div class="lab">GUARDÁ ESTA</div><div class="mt">Tu kanban en 5 pasos</div><div class="rec"><div class="ri"><b>1</b>Elegí tus 20 productos clave</div><div class="ri"><b>2</b>Poné un punto de pedido</div><div class="ri"><b>3</b>Que la señal se vea</div><div class="ri"><b>4</b>Reponé lo que se vendió</div><div class="ri"><b>5</b>Revisá cada mes</div></div></div>'),
 wrap(9,f'<div style="display:flex;flex-direction:column;gap:44px">{LOGO.format(s=140)}<div class="big" style="font-size:120px">Con un sistema, la tarjeta es <span class="am">automática</span>.</div><div class="sub">Descuenta cada venta y te avisa <strong>antes</strong> de quedarte sin nada.</div><div class="cta">Comentá SISTEMA</div></div>','Nexus · Potenciamos tu negocio'),
]
async def main():
    d=os.path.join(OUT,NAME); os.makedirs(d,exist_ok=True)
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,h in enumerate(S,1):
            await pg.set_content('<!doctype html><html><head><meta charset="utf-8"></head><body>'+h+'</body></html>'); await pg.wait_for_timeout(250)
            if await pg.evaluate('document.querySelector(".s").scrollHeight>1350'): print('OVERFLOW',i)
            await pg.screenshot(path=f'{d}/{NAME}_{i:02d}.png')
        await b.close()
asyncio.run(main())
