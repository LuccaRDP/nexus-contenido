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
</style>'''
def wrap(n,body,foot='Deslizá →'):
    return f'{CSS}<div class="s"><div class="top"><div class="brand">{LOGO.format(s=56)}NEXUS</div><div class="n">{n:02d}/08</div></div>{body}<div class="foot"><span>@nexus_tuc</span><b>{foot}</b></div></div>'
def duda(n,k,q,a):
    return wrap(n,f'<div style="display:flex;flex-direction:column;gap:44px"><div class="lab">DUDA {k}</div><div class="q">“{q}”</div><div class="ans"><div class="bar"></div><div><div class="ra">LA RESPUESTA</div><div class="at">{a}</div></div></div></div>')
slides=[
 wrap(1,'<div style="display:flex;flex-direction:column;gap:44px"><div style="width:120px;height:10px;background:#E8B04B"></div><div class="big">¿Dudás si <span class="am">invertir</span> en un sistema para tu negocio?</div><div class="sub">Estas son las 6 dudas que más escuchamos, con una respuesta honesta para cada una.</div></div>'),
 duda(2,1,'Es muy caro.','Caro es lo que <strong>perdés sin darte cuenta</strong>: el pedido que respondiste tarde, el turno que se olvidó, el producto que no sabías que faltaba. Si el sistema te evita perder 2 ventas por semana, hacé la cuenta de un mes.'),
 duda(3,2,'Mi negocio es muy chico.','Justamente por eso. En un negocio chico <strong>cada hora vale más</strong>, y casi siempre el dueño hace todo. Un sistema hace el trabajo que hoy no tenés a quién delegar.'),
 duda(4,3,'Me arreglo con Excel y WhatsApp.','Te arreglás… <strong>hasta que crecés</strong>. El Excel no te avisa cuando falta stock, no reserva un pedido y no le responde a nadie a las 11 de la noche.'),
 duda(5,4,'No me llevo bien con la tecnología.','No hace falta. Lo diseñamos <strong>a la medida de cómo ya trabajás</strong>, con pantallas simples, y te enseñamos a usarlo. Si sabés usar WhatsApp, sabés usar tu sistema.'),
 duda(6,5,'¿Y si no me sirve?','Por eso <strong>primero analizamos tu negocio</strong>. Si no encontramos un problema real que resolver, te lo decimos. Y lo entregamos por etapas: ves cómo funciona antes de seguir.'),
 duda(7,6,'Lo dejo para más adelante.','Cada mes sin ordenar tu negocio es un mes de <strong>pedidos, turnos y horas que se pierden</strong>. Y empezar no cuesta nada: es una charla.'),
 wrap(8,f'<div style="display:flex;flex-direction:column;gap:44px">{LOGO.format(s=140)}<div class="big" style="font-size:128px">Un sistema no es un gasto. Es lo que hace <span class="am">crecer</span> tu negocio.</div><div class="sub">Analizamos cómo trabajás y te proponemos solo lo que te sirve.</div><div class="cta">Comentá SISTEMA y te escribimos</div></div>','Nexus · Diseñamos tu software'),
]
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,h in enumerate(slides,1):
            await pg.set_content('<!doctype html><html><head><meta charset="utf-8"></head><body>'+h+'</body></html>'); await pg.wait_for_timeout(250)
            await pg.screenshot(path=f'/home/claude/out/nexus-carrusel-dudas-{i:02d}.png')
        await b.close()
asyncio.run(main())
