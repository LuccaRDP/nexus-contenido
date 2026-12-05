"""Carruseles de la semana del 07/12/2026. Uso: python3 carruseles_2026-12-07.py <carpeta_salida>"""
import asyncio, sys, os
from playwright.async_api import async_playwright
OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
LOGO='<svg width="{s}" height="{s}" viewBox="0 0 100 100" fill="none"><polygon points="50,5 89,27.5 89,72.5 50,95 11,72.5 11,27.5" fill="#161A1F" stroke="#E8B04B" stroke-width="3" stroke-linejoin="round"/><polygon points="50,15 80.3,32.5 80.3,67.5 50,85 19.7,67.5 19.7,32.5" stroke="#3A414B" stroke-width="1.5" stroke-linejoin="round"/><path d="M37 65 V35 L63 65 V35" stroke="#F4F5F7" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="37" cy="35" r="5" fill="#E8B04B" stroke="#161A1F" stroke-width="2"/><circle cx="63" cy="65" r="5" fill="#E8B04B" stroke="#161A1F" stroke-width="2"/></svg>'
CSS='''<style>*{box-sizing:border-box}body{margin:0}
.s{width:1080px;height:1350px;padding:80px 88px;background:#111418;color:#F4F5F7;font-family:Inter,sans-serif;display:flex;flex-direction:column;justify-content:space-between}
.top{display:flex;justify-content:space-between;align-items:center}.brand{display:flex;align-items:center;gap:16px;font-family:'Barlow Condensed';font-weight:700;font-size:34px;letter-spacing:.2em}
.n{font-size:26px;font-weight:600;color:#9AA3AE}.foot{display:flex;justify-content:space-between;font-size:26px;color:#9AA3AE}.foot b{color:#E8B04B;font-weight:600}
.lab{font-size:30px;font-weight:600;letter-spacing:.16em;color:#E8B04B}
.ans{display:flex;gap:28px;align-items:flex-start;background:#1E232A;border-radius:28px;padding:40px 44px}
.bar{width:8px;align-self:stretch;border-radius:4px;background:#E8B04B;flex-shrink:0}
.ra{font-size:26px;font-weight:600;letter-spacing:.16em;color:#E8B04B;margin-bottom:14px}
.at{font-size:40px;line-height:1.35}.at strong{color:#E8B04B;font-weight:600}
.big{font-family:'Barlow Condensed';font-weight:700;font-size:150px;line-height:.92}.am{color:#E8B04B}
.sub{font-size:42px;line-height:1.38;color:#C9CED6}.sub strong{color:#F4F5F7}
.cta{align-self:flex-start;background:#E8B04B;color:#111418;font-weight:700;font-size:40px;padding:26px 40px;border-radius:999px}
.mt{font-family:'Barlow Condensed';font-weight:700;font-size:108px;line-height:.95}.num{font-family:'Barlow Condensed';font-weight:700;font-size:200px;line-height:.8;color:#2A3038}
.x{display:flex;gap:22px;align-items:flex-start;font-size:40px;line-height:1.35;color:#C9CED6}
.xi{width:48px;height:48px;border-radius:50%;background:#3A2326;color:#E06C6C;flex-shrink:0;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:30px;margin-top:2px}
.row{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid #2A3038;padding:20px 0;font-size:42px}.row b{font-family:'Barlow Condensed';font-size:72px;color:#F4F5F7}
.tl{display:flex;gap:14px}.dot{flex:1;height:12px;border-radius:6px;background:#2A3038}.dot.on{background:#E8B04B}
</style>'''
def wrap(n,tot,body,foot='Deslizá →'):
    return f'{CSS}<div class="s"><div class="top"><div class="brand">{LOGO.format(s=56)}NEXUS</div><div class="n">{n:02d}/{tot:02d}</div></div>{body}<div class="foot"><span>@nexus_tuc</span><b>{foot}</b></div></div>'

# ---------- Carrusel 1: errores que cuestan plata (8 slides) ----------
T1=8
def error(n,k,t,sintoma,arreglo):
    return wrap(n,T1,f'<div style="display:flex;flex-direction:column;gap:38px"><div style="display:flex;align-items:flex-end;gap:24px"><div class="num">0{k}</div><div class="lab" style="padding-bottom:18px">ERROR</div></div><div class="mt">{t}</div><div class="x"><div class="xi">✕</div><div>{sintoma}</div></div><div class="ans"><div class="bar"></div><div><div class="ra">CÓMO SE ARREGLA</div><div class="at">{arreglo}</div></div></div></div>')
c1=[
 wrap(1,T1,'<div style="display:flex;flex-direction:column;gap:44px"><div style="width:120px;height:10px;background:#E8B04B"></div><div class="big">5 errores que te hacen <span class="am">perder plata</span> sin darte cuenta</div><div class="sub">No son errores de ganas. Son errores de <strong>orden</strong>. Y casi todos los negocios cometen al menos uno.</div></div>'),
 error(2,1,'Los pedidos viven en el chat','Un pedido queda abajo de 40 mensajes y nadie lo vuelve a ver.','Cada pedido entra a <strong>una lista con estado</strong>: nuevo, preparado, entregado. Nada se pierde.'),
 error(3,2,'Vender mucho y ganar poco','Sabés cuánto facturás, pero no qué producto o servicio te deja ganancia de verdad.','Registrar costo y precio de cada venta y ver la <strong>ganancia real por producto</strong> al final del mes.'),
 error(4,3,'El stock “de memoria”','Vendés algo que no tenés, o tenés mercadería parada hace meses sin saberlo.','Que el stock <strong>se descuente solo</strong> con cada venta y te avise cuando algo está por terminarse.'),
 error(5,4,'Todo pasa por el dueño','Si vos no estás, nadie sabe un precio, un turno ni qué falta comprar.','La información en <strong>un solo lugar</strong>, con usuarios para tu equipo. El negocio sigue aunque vos no atiendas.'),
 error(6,5,'Olvidarte de quien ya te compró','Gastás en conseguir clientes nuevos y nunca volvés a escribirle a los de siempre.','Una <strong>lista de clientes</strong> con lo que compraron, para avisarles de novedades en el momento justo.'),
 wrap(7,T1,'<div style="display:flex;flex-direction:column;gap:34px"><div class="lab">HACÉ LA CUENTA · EJEMPLO</div><div class="mt">Lo que se va por las grietas</div><div><div class="row"><span>2 pedidos perdidos por semana</span><b>× 4</b></div><div class="row"><span>Venta promedio</span><b>$ 15.000</b></div><div class="row" style="border:0"><span style="color:#E8B04B;font-weight:600">Plata que no entra por mes</span><b class="am" style="color:#E8B04B">$ 120.000</b></div></div><div class="sub">Y eso es <strong>un solo error</strong>. Poné tus números y fijate cuánto te da.</div></div>'),
 wrap(8,T1,f'<div style="display:flex;flex-direction:column;gap:44px">{LOGO.format(s=140)}<div class="big" style="font-size:124px">No es vender más. Es <span class="am">dejar de perder</span>.</div><div class="sub">Analizamos tu negocio, encontramos dónde se escapa la plata y desarrollamos el sistema que lo resuelve.</div><div class="cta">Comentá SISTEMA y te escribimos</div></div>','Nexus · Potenciamos tu negocio'),
]

# ---------- Carrusel 2: qué pasa después de firmar (9 slides) ----------
T2=9
def paso(n,k,t,d,vos):
    dots=''.join(f'<div class="dot{" on" if i<k else ""}"></div>' for i in range(7))
    return wrap(n,T2,f'<div style="display:flex;flex-direction:column;gap:38px"><div class="tl">{dots}</div><div style="display:flex;align-items:flex-end;gap:24px"><div class="num">0{k}</div><div class="lab" style="padding-bottom:18px">PASO {k} DE 7</div></div><div class="mt">{t}</div><div class="sub">{d}</div><div class="ans"><div class="bar"></div><div><div class="ra">QUÉ HACÉS VOS</div><div class="at">{vos}</div></div></div></div>')
c2=[
 wrap(1,T2,'<div style="display:flex;flex-direction:column;gap:44px"><div style="width:120px;height:10px;background:#E8B04B"></div><div class="big">Firmaste. <span class="am">¿Y ahora qué?</span></div><div class="sub">Así es por dentro un proyecto de software a medida, desde el contrato hasta que tu sistema está funcionando. <strong>Sin sorpresas.</strong></div></div>'),
 paso(2,1,'Conocemos tu negocio por dentro','Vamos a tu local, consultorio o planta y miramos cómo trabajás hoy: qué se anota, quién lo hace, dónde se traba.','Contarnos tu día a día. <strong>Nada técnico.</strong>'),
 paso(3,2,'Definimos qué entra y qué no','Armamos la lista de funciones, las prioridades y las etapas. Queda por escrito, así los dos sabemos qué se entrega.','Revisar y aprobar el <strong>alcance</strong>.'),
 paso(4,3,'Diseñamos las pantallas','Antes de programar, ves cómo va a quedar cada pantalla. Cambiar un dibujo es gratis; cambiar código, no.','Opinar sin filtro: <strong>¿así lo usarías?</strong>'),
 paso(5,4,'Desarrollamos por etapas','Programamos de a partes. Cada una o dos semanas te mostramos algo que ya funciona.','Probar cada avance y <strong>avisarnos qué ajustar</strong>.'),
 paso(6,5,'Probamos con tus datos reales','Cargamos tus productos, clientes o turnos y lo probamos como si fuera un día normal de trabajo.','Usarlo unos días <strong>en paralelo</strong> a como trabajás hoy.'),
 paso(7,6,'Lo ponemos en marcha y te capacitamos','Lo dejamos online y les enseñamos a vos y a tu equipo a usarlo, con una guía simple.','Hacer todas las <strong>preguntas</strong> que quieras.'),
 paso(8,7,'Acompañamos y mejoramos','Un sistema no se entrega y se abandona: corregimos, ajustamos y sumamos mejoras a medida que tu negocio crece.','Contarnos <strong>qué más necesitás</strong>.'),
 wrap(9,T2,f'<div style="display:flex;flex-direction:column;gap:44px">{LOGO.format(s=140)}<div class="big" style="font-size:124px">Un proyecto ordenado es un proyecto <span class="am">que se termina</span>.</div><div class="sub">El primer paso es una charla para entender tu negocio. Sin compromiso.</div><div class="cta">Comentá SISTEMA y te escribimos</div></div>','Nexus · Potenciamos tu negocio'),
]
SETS={'2026-12-09_carrusel_errores-que-cuestan-plata':c1,'2026-12-11_carrusel_despues-de-firmar':c2}
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1080,'height':1350})
        for name,slides in SETS.items():
            d=os.path.join(OUT,name); os.makedirs(d,exist_ok=True)
            for i,h in enumerate(slides,1):
                await pg.set_content('<!doctype html><html><head><meta charset="utf-8"></head><body>'+h+'</body></html>'); await pg.wait_for_timeout(250)
                ov=await pg.evaluate('document.querySelector(".s").scrollHeight>1350')
                if ov: print('OVERFLOW',name,i)
                await pg.screenshot(path=f'{d}/{name}_{i:02d}.png')
        await b.close()
asyncio.run(main())
