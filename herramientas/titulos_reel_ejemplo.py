import asyncio
from playwright.async_api import async_playwright
LOGO='<svg width="{s}" height="{s}" viewBox="0 0 100 100" fill="none"><polygon points="50,5 89,27.5 89,72.5 50,95 11,72.5 11,27.5" fill="#161A1F" stroke="#E8B04B" stroke-width="3" stroke-linejoin="round"/><polygon points="50,15 80.3,32.5 80.3,67.5 50,85 19.7,67.5 19.7,32.5" stroke="#3A414B" stroke-width="1.5" stroke-linejoin="round"/><path d="M37 65 V35 L63 65 V35" stroke="#F4F5F7" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="37" cy="35" r="5" fill="#E8B04B" stroke="#161A1F" stroke-width="2"/><circle cx="63" cy="65" r="5" fill="#E8B04B" stroke="#161A1F" stroke-width="2"/></svg>'
CSS='''<style>html,body{margin:0;background:transparent}body{width:1080px;height:1920px;position:relative;font-family:Inter,sans-serif;color:#F4F5F7;overflow:hidden}
.grad{position:absolute;left:0;right:0;bottom:0;height:860px;background:linear-gradient(to top,rgba(17,20,24,.92),rgba(17,20,24,.6) 55%,rgba(17,20,24,0))}
.box{position:absolute;left:80px;right:80px;bottom:300px;display:flex;flex-direction:column;gap:18px}
.k{align-self:flex-start;background:#E8B04B;color:#111418;font-weight:700;font-size:30px;letter-spacing:.14em;padding:10px 22px;border-radius:999px}
.t{font-family:'Barlow Condensed';font-weight:700;font-size:118px;line-height:.95;text-shadow:0 4px 18px rgba(0,0,0,.45)}
.s{font-size:44px;line-height:1.3;color:#E6E8EB;text-shadow:0 2px 10px rgba(0,0,0,.5)}.am{color:#E8B04B}
.wm{position:absolute;top:70px;left:70px;display:flex;align-items:center;gap:14px;font-family:'Barlow Condensed';font-weight:700;font-size:36px;letter-spacing:.2em;text-shadow:0 2px 8px rgba(0,0,0,.5)}
.full{position:absolute;inset:0;background:#111418;display:flex;flex-direction:column;justify-content:center;padding:0 90px;gap:40px}
.big{font-family:'Barlow Condensed';font-weight:700;font-size:130px;line-height:.95}.sub{font-size:46px;line-height:1.35;color:#C9CED6}
.cta{align-self:flex-start;background:#E8B04B;color:#111418;font-weight:700;font-size:42px;padding:24px 38px;border-radius:999px}
</style>'''
WM=f'<div class="wm">{LOGO.format(s=54)}NEXUS</div>'
def lower(k,t,s=''):
    kk=f'<div class="k">{k}</div>' if k else ''
    ss=f'<div class="s">{s}</div>' if s else ''
    return f'{CSS}<div class="grad"></div>{WM}<div class="box">{kk}<div class="t">{t}</div>{ss}</div>'
P={
 't1':lower('HOLA 👋'.replace(' 👋',''),'Soy Lucca','Desarrollador de software'),
 't2':lower('','+ Técnico <span class="am">electromecánico</span>','Con título, y formado entre máquinas y tableros'),
 't3':lower('','Del <span class="am">taller</span> al código'),
 't4':lower('LO QUE HAGO','Sistemas a <span class="am">medida</span>','Para comercios, emprendimientos, pymes e industrias'),
 't5':lower('','Analizo tu negocio <span class="am">por dentro</span>','y desarrollo el sistema que necesita'),
 't6':lower('','¿Hablamos?','Escribime por mensaje directo · @nexus_tuc'),
 'end':f'{CSS}<div class="full">{LOGO.format(s=150)}<div class="big">Del taller <span class="am">al código.</span></div><div class="sub">Lucca · Desarrollador de software y técnico electromecánico</div><div class="cta">Escribinos · @nexus_tuc</div></div>',
}
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1080,'height':1920})
        for k,h in P.items():
            await pg.set_content('<!doctype html><html><head><meta charset="utf-8"></head><body>'+h+'</body></html>'); await pg.wait_for_timeout(250)
            await pg.screenshot(path=f'/home/claude/reelp/ov/{k}.png', omit_background=(k!='end'))
        await b.close()
asyncio.run(main())
