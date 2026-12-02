import asyncio,base64
from playwright.async_api import async_playwright
def b64(p): return 'data:image/png;base64,'+base64.b64encode(open(p,'rb').read()).decode()
LOGO='<svg width="{s}" height="{s}" viewBox="0 0 100 100" fill="none"><polygon points="50,5 89,27.5 89,72.5 50,95 11,72.5 11,27.5" fill="#161A1F" stroke="#E8B04B" stroke-width="3" stroke-linejoin="round"/><polygon points="50,15 80.3,32.5 80.3,67.5 50,85 19.7,67.5 19.7,32.5" stroke="#3A414B" stroke-width="1.5" stroke-linejoin="round"/><path d="M37 65 V35 L63 65 V35" stroke="#F4F5F7" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="37" cy="35" r="5" fill="#E8B04B" stroke="#161A1F" stroke-width="2"/><circle cx="63" cy="65" r="5" fill="#E8B04B" stroke="#161A1F" stroke-width="2"/></svg>'
H=f'''<style>html,body{{margin:0}}body{{width:1080px;height:1920px;background:radial-gradient(ellipse at 50% 62%,#232A33 0%,#111418 62%);font-family:Inter;color:#F4F5F7;position:relative;overflow:hidden}}
.wm{{position:absolute;top:270px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:14px;font-family:'Barlow Condensed';font-weight:700;font-size:38px;letter-spacing:.22em}}
.t{{position:absolute;top:360px;left:70px;right:70px;text-align:center;font-family:'Barlow Condensed';font-weight:700;font-size:140px;line-height:.92}}
.am{{color:#E8B04B}}
.ph{{position:absolute;width:380px;height:682px;border-radius:44px;border:10px solid #2A3038;overflow:hidden;box-shadow:0 40px 80px rgba(0,0,0,.55);background:#fff}}
.ph img{{width:100%;display:block}}
.l{{left:120px;top:850px;transform:rotate(-6deg)}}.r{{right:120px;top:830px;transform:rotate(6deg)}}
.tag{{position:absolute;font-weight:700;font-size:30px;letter-spacing:.12em;padding:12px 24px;border-radius:999px}}
.tc{{left:140px;top:800px;background:#E8B04B;color:#111418;transform:rotate(-6deg)}}.td{{right:140px;top:780px;background:#F4F5F7;color:#111418;transform:rotate(6deg)}}
.wa{{position:absolute;left:50%;top:1170px;transform:translateX(-50%);width:132px;height:132px;border-radius:50%;background:#25D366;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 14px #111418,0 20px 40px rgba(0,0,0,.5)}}
.b{{position:absolute;bottom:260px;left:0;right:0;text-align:center;font-size:46px;font-weight:600}}
.b span{{background:#1C2128;border:2px solid #E8B04B;padding:18px 34px;border-radius:999px}}</style>
<div class="wm">{LOGO.format(s=60)}NEXUS</div>
<div class="t">¿Tu negocio vende por <span class="am">WhatsApp?</span></div>
<div class="tag tc">CLIENTE</div><div class="tag td">DUEÑO</div>
<div class="ph l"><img src="{b64('s3.png')}"></div><div class="ph r"><img src="{b64('s5.png')}"></div>
<div class="wa"><svg width="74" height="74" viewBox="0 0 24 24" fill="#fff"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.4 0 .5l-.3.5-.4.4c-.1.1-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.7-.1l1.9.9c.3.1.5.2.5.3.1.2.1.7-.1 1.1z"/></svg></div>
<div class="b"><span>Paso a paso · <span style="border:0;padding:0;background:none;color:#E8B04B">cómo funciona</span></span></div>'''
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.set_content('<!doctype html><html><head><meta charset="utf-8"></head><body>'+H+'</body></html>');await pg.wait_for_timeout(400)
        await pg.screenshot(path='/home/claude/out/nexus-portada-reel-omega.png');await b.close()
asyncio.run(main())
