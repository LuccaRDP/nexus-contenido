"""Placa de cierre del carrusel notas-nexus (diseño de marca). Uso: python3 cierre_notas_nexus.py <salida.png> "<frase>" "<resaltado>" "<bajada>" "<cta>" """
import sys, asyncio
from playwright.async_api import async_playwright
OUT, FRASE, AMB, SUB, CTA = sys.argv[1:6]
LOGO='<svg width="170" height="170" viewBox="0 0 100 100" fill="none"><polygon points="50,5 89,27.5 89,72.5 50,95 11,72.5 11,27.5" fill="#161A1F" stroke="#E8B04B" stroke-width="3" stroke-linejoin="round"/><polygon points="50,15 80.3,32.5 80.3,67.5 50,85 19.7,67.5 19.7,32.5" stroke="#3A414B" stroke-width="1.5" stroke-linejoin="round"/><path d="M37 65 V35 L63 65 V35" stroke="#F4F5F7" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="37" cy="35" r="5" fill="#E8B04B" stroke="#161A1F" stroke-width="2"/><circle cx="63" cy="65" r="5" fill="#E8B04B" stroke="#161A1F" stroke-width="2"/></svg>'
H=f'''<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0}}body{{width:1080px;height:1350px;background:radial-gradient(ellipse at 50% 40%,#1D232B 0%,#111418 70%);color:#F4F5F7;font-family:Inter;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:46px;padding:0 110px;box-sizing:border-box}}
.h{{font-family:'Barlow Condensed';font-weight:700;font-size:118px;line-height:.95}}.am{{color:#E8B04B;display:block}}
.p{{font-size:40px;line-height:1.4;color:#C9CED6}}
.cta{{background:#E8B04B;color:#111418;font-weight:700;font-size:40px;padding:26px 46px;border-radius:999px}}
.f{{position:absolute;bottom:60px;font-size:28px;color:#9AA3AE;letter-spacing:.06em}}
</style></head><body>{LOGO}<div class="h">{FRASE}<span class="am">{AMB}</span></div><div class="p">{SUB}</div><div class="cta">{CTA}</div><div class="f">NEXUS · @nexus_tuc</div></body></html>'''
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1080,'height':1350}); await pg.set_content(H); await pg.wait_for_timeout(300)
        await pg.screenshot(path=OUT); await b.close()
asyncio.run(main())
