"""Portada del reel 'La cuenta que nadie hace' + 2 historias diseñadas. Uso: python3 ... <salida>"""
import asyncio,sys,os
from playwright.async_api import async_playwright
O=sys.argv[1]
LOGO='<svg width="{s}" height="{s}" viewBox="0 0 100 100" fill="none"><polygon points="50,5 89,27.5 89,72.5 50,95 11,72.5 11,27.5" fill="#161A1F" stroke="#E8B04B" stroke-width="3" stroke-linejoin="round"/><polygon points="50,15 80.3,32.5 80.3,67.5 50,85 19.7,67.5 19.7,32.5" stroke="#3A414B" stroke-width="1.5" stroke-linejoin="round"/><path d="M37 65 V35 L63 65 V35" stroke="#F4F5F7" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="37" cy="35" r="5" fill="#E8B04B" stroke="#161A1F" stroke-width="2"/><circle cx="63" cy="65" r="5" fill="#E8B04B" stroke="#161A1F" stroke-width="2"/></svg>'
B='''<style>html,body{margin:0}body{width:1080px;height:1920px;overflow:hidden;background:radial-gradient(ellipse at 50% 55%,#232A33 0%,#111418 65%);font-family:Inter;color:#F4F5F7;position:relative}
.wm{position:absolute;top:270px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:14px;font-family:'Barlow Condensed';font-weight:700;font-size:38px;letter-spacing:.22em}
.c{position:absolute;left:80px;right:80px;top:380px;bottom:300px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;gap:40px}
.h{font-family:'Barlow Condensed';font-weight:700;font-size:150px;line-height:.92}.am{color:#E8B04B}
.pill{background:#1C2128;border:2px solid #E8B04B;padding:18px 34px;border-radius:999px;font-size:44px;font-weight:600}
.big{font-family:'Barlow Condensed';font-weight:700;font-size:300px;line-height:.85;color:#E8B04B}
.p{font-size:50px;line-height:1.35;color:#C9CED6}
.poll{display:flex;flex-direction:column;gap:22px;width:100%}.op{background:#1E232A;border:3px solid #3A414B;border-radius:28px;padding:30px;font-size:48px;font-weight:600}
</style>'''
P={
'portadas/2026-12-10_portada_cuenta-que-nadie-hace.jpg':B+f'<div class="wm">{LOGO.format(s=60)}NEXUS</div><div class="c"><div class="pill">La cuenta que nadie hace</div><div class="h">¿Cuánto te cuesta contestar <span class="am">“¿precio?”</span></div><div class="big">39 h</div><div class="p">por mes. Mirá la cuenta.</div></div>',
'historias/2026-12-08_historia_encuesta-mensajes.png':B+f'<div class="wm">{LOGO.format(s=60)}NEXUS</div><div class="c"><div class="h" style="font-size:120px">¿Cuántas veces por día te preguntan <span class="am">el precio</span>?</div><div class="p">Respondé esta historia con un número. El viernes te contamos cuánto tiempo es eso por mes.</div><div class="pill" style="background:#E8B04B;color:#111418;border:0;font-weight:700">Respondé con un número 👇</div></div>',
'historias/2026-12-12_historia_dato-pedidos.png':B+f'<div class="wm">{LOGO.format(s=60)}NEXUS</div><div class="c"><div class="pill">Dato de la semana</div><div class="h" style="font-size:130px">2 pedidos perdidos por semana son <span class="am">8 al mes</span>.</div><div class="p">¿Sabés cuántos se te pierden a vos? Si no sabés, ese es el problema.</div><div class="pill" style="background:#E8B04B;color:#111418;border:0;font-weight:700">Escribinos · @nexus_tuc</div></div>',
}
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1080,'height':1920})
        for k,h in P.items():
            os.makedirs(os.path.dirname(os.path.join(O,k)),exist_ok=True)
            await pg.set_content('<!doctype html><html><head><meta charset="utf-8"></head><body>'+h+'</body></html>');await pg.wait_for_timeout(300)
            await pg.screenshot(path=os.path.join(O,k),**({'type':'jpeg','quality':90} if k.endswith('jpg') else {}))
        await b.close()
asyncio.run(main())
