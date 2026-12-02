import asyncio
from playwright.async_api import async_playwright
LOGO='<svg width="{s}" height="{s}" viewBox="0 0 100 100" fill="none"><polygon points="50,5 89,27.5 89,72.5 50,95 11,72.5 11,27.5" fill="#161A1F" stroke="#E8B04B" stroke-width="3" stroke-linejoin="round"/><polygon points="50,15 80.3,32.5 80.3,67.5 50,85 19.7,67.5 19.7,32.5" stroke="#3A414B" stroke-width="1.5" stroke-linejoin="round"/><path d="M37 65 V35 L63 65 V35" stroke="#F4F5F7" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="37" cy="35" r="5" fill="#E8B04B" stroke="#161A1F" stroke-width="2"/><circle cx="63" cy="65" r="5" fill="#E8B04B" stroke="#161A1F" stroke-width="2"/></svg>'
CSS='''<style>*{box-sizing:border-box}body{margin:0}
.s{width:1080px;height:1350px;padding:80px 88px;background:#111418;color:#F4F5F7;font-family:Inter,sans-serif;display:flex;flex-direction:column;justify-content:space-between}
.top{display:flex;justify-content:space-between;align-items:center}.brand{display:flex;align-items:center;gap:16px;font-family:'Barlow Condensed';font-weight:700;font-size:34px;letter-spacing:.2em}
.n{font-size:26px;font-weight:600;color:#9AA3AE}.foot{display:flex;justify-content:space-between;font-size:26px;color:#9AA3AE}.foot b{color:#E8B04B;font-weight:600}
.lab{font-size:30px;font-weight:600;letter-spacing:.16em;color:#E8B04B}
.q{font-family:'Barlow Condensed';font-weight:700;font-size:112px;line-height:.95;color:#9AA3AE}
.ans{display:flex;gap:28px;align-items:flex-start;background:#1E232A;border-radius:28px;padding:44px}
.bar{width:8px;align-self:stretch;border-radius:4px;background:#E8B04B;flex-shrink:0}
.ra{font-size:26px;font-weight:600;letter-spacing:.16em;color:#E8B04B;margin-bottom:14px}
.at{font-size:44px;line-height:1.35}.at strong{color:#E8B04B;font-weight:600}
.big{font-family:'Barlow Condensed';font-weight:700;font-size:150px;line-height:.92}.am{color:#E8B04B}
.sub{font-size:44px;line-height:1.38;color:#C9CED6}
.cta{align-self:flex-start;background:#E8B04B;color:#111418;font-weight:700;font-size:40px;padding:26px 40px;border-radius:999px}
.chk{display:flex;flex-direction:column;gap:26px}.ci{display:flex;gap:26px;align-items:flex-start;font-size:44px;line-height:1.3}
.box{width:52px;height:52px;border-radius:12px;border:4px solid #E8B04B;flex-shrink:0;display:flex;align-items:center;justify-content:center;color:#E8B04B;font-size:36px;font-weight:700;margin-top:2px}
.mt{font-family:'Barlow Condensed';font-weight:700;font-size:118px;line-height:.95}.num{font-family:'Barlow Condensed';font-weight:700;font-size:200px;line-height:.8;color:#2A3038}
.hub{display:flex;flex-wrap:wrap;gap:16px}.pill{background:#1E232A;border:2px solid #3A414B;border-radius:999px;padding:14px 28px;font-size:34px}
</style>'''
def wrap(n,body,foot='Deslizá →'):
    return f'{CSS}<div class="s"><div class="top"><div class="brand">{LOGO.format(s=56)}NEXUS</div><div class="n">{n:02d}/09</div></div>{body}<div class="foot"><span>@nexus_tuc</span><b>{foot}</b></div></div>'

def modelo(n,k,t,d,s):
    return wrap(n,f'<div style="display:flex;flex-direction:column;gap:40px"><div style="display:flex;align-items:flex-end;gap:24px"><div class="num">0{k}</div><div class="lab" style="padding-bottom:18px">MODELO DE VENTA</div></div><div class="mt">{t}</div><div class="sub">{d}</div><div class="ans"><div class="bar"></div><div><div class="ra">CÓMO TE AYUDA UN SISTEMA</div><div class="at">{s}</div></div></div></div>')
def ck(t): return f'<div class="ci"><div class="box">✓</div><div>{t}</div></div>'
slides=[
 wrap(1,'<div style="display:flex;flex-direction:column;gap:44px"><div style="width:120px;height:10px;background:#E8B04B"></div><div class="big">¿Sentís que tu negocio se está <span class="am">estancando?</span></div><div class="sub">Muchas veces no es falta de ganas ni de clientes. Es que vendés <strong style="color:#F4F5F7">de una sola forma</strong>.</div></div>'),
 wrap(2,'<div style="display:flex;flex-direction:column;gap:48px"><div class="lab">SEÑALES DE ESTANCAMIENTO</div><div class="mt">¿Te pasa alguna de estas?</div><div class="chk">'+ck('Vendés más o menos lo mismo hace meses.')+ck('Solo vendés si el cliente viene o te escribe.')+ck('Respondés todo a mano, uno por uno.')+ck('No sabés qué producto te deja más ganancia.')+'</div></div>'),
 wrap(3,'<div style="display:flex;flex-direction:column;gap:44px"><div class="lab">LA SALIDA</div><div class="big" style="font-size:130px">Es hora de sumar <span class="am">más modelos de venta</span></div><div class="sub">Mismo negocio, mismos productos o servicios, pero <strong style="color:#F4F5F7">más caminos para que te compren</strong>. Te mostramos 4.</div></div>'),
 modelo(4,1,'Tu tienda abierta las 24 horas','Un catálogo online donde el cliente ve precios, stock y arma su pedido, aunque sean las 2 de la mañana.','El pedido te llega <strong>ya armado a tu WhatsApp</strong> y el stock queda reservado hasta que paga.'),
 modelo(5,2,'Vender por mensajes sin vivir pegado al celu','Instagram y WhatsApp son tu vidriera. El problema es contestar lo mismo 30 veces por día.','<strong>Respuestas automáticas</strong> para precios, pagos, envíos y horarios. Vos solo cerrás la venta.'),
 modelo(6,3,'Mayoristas y revendedores','Otros negocios que venden lo tuyo. Venden más volumen y te abren mercados a los que vos no llegás.','<strong>Precio mayorista automático</strong> por cantidad, y pedidos separados de los minoristas.'),
 modelo(7,4,'Clientes que vuelven','Venderle de nuevo a alguien que ya te compró es mucho más fácil que conseguir un cliente nuevo.','Guarda tu <strong>lista de clientes</strong> y te ayuda a avisarles de promos, novedades o su próximo turno.'),
 wrap(8,'<div style="display:flex;flex-direction:column;gap:44px"><div class="lab">EL PROBLEMA</div><div class="mt">Más canales sin orden = <span class="am">más caos</span></div><div class="sub">Pedidos en 3 apps, stock en un cuaderno, clientes en el chat. Ahí es donde un sistema hace la diferencia: <strong style="color:#F4F5F7">todo en un solo lugar</strong>.</div><div class="hub"><span class="pill">Pedidos</span><span class="pill">Stock</span><span class="pill">Clientes</span><span class="pill">Ventas del mes</span><span class="pill">Turnos</span></div></div>'),
 wrap(9,f'<div style="display:flex;flex-direction:column;gap:44px">{LOGO.format(s=140)}<div class="big" style="font-size:124px">No hace falta trabajar más. Hace falta <span class="am">vender mejor</span>.</div><div class="sub">Analizamos tu negocio y te decimos qué modelo de venta te conviene sumar primero.</div><div class="cta">Comentá SISTEMA y te escribimos</div></div>','Nexus · Diseñamos tu software'),
]
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,h in enumerate(slides,1):
            await pg.set_content('<!doctype html><html><head><meta charset="utf-8"></head><body>'+h+'</body></html>'); await pg.wait_for_timeout(250)
            await pg.screenshot(path=f'/home/claude/out/nexus-carrusel-estancado-{i:02d}.png')
        await b.close()
asyncio.run(main())
