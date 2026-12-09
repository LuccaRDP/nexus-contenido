"""Portada estilo sticker: persona recortada con borde blanco + título de marca + garabatos.
Uso: python3 portada_sticker.py <recorte.png> <captura_pantalla.jpg> <salida.png>"""
import sys, base64, io, asyncio
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance, ImageOps
from scipy import ndimage
from playwright.async_api import async_playwright
CUT, SHOT, OUT = sys.argv[1:4]
def sticker(path, borde=16):
    im = Image.open(path).convert('RGBA')
    a = np.array(im.getchannel('A')) > 128
    lab, n = ndimage.label(a); keep = lab == (np.argmax(np.bincount(lab.ravel())[1:]) + 1)  # solo la silueta principal
    rgb = ImageEnhance.Brightness(im.convert('RGB')).enhance(1.18)
    body = rgb.convert('RGBA'); body.putalpha(Image.fromarray((keep * 255).astype('uint8')))
    grown = ndimage.binary_dilation(keep, iterations=borde)
    out = Image.new('RGBA', im.size, (0, 0, 0, 0))
    white = Image.new('RGBA', im.size, (255, 255, 255, 255)); white.putalpha(Image.fromarray((grown * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1)))
    out.alpha_composite(white); out.alpha_composite(body)
    return out.crop(out.getbbox())
def uri(im, fmt='PNG'):
    b = io.BytesIO(); im.save(b, fmt); return f'data:image/{fmt.lower()};base64,' + base64.b64encode(b.getvalue()).decode()
st = sticker(CUT)
shot = Image.open(SHOT).convert('RGB'); shot = ImageOps.fit(shot.crop((0, 260, 960, 800)), (520, 400), centering=(0.4, 0.5))
LOGO = '<svg width="54" height="54" viewBox="0 0 100 100" fill="none"><polygon points="50,5 89,27.5 89,72.5 50,95 11,72.5 11,27.5" fill="#161A1F" stroke="#E8B04B" stroke-width="3" stroke-linejoin="round"/><polygon points="50,15 80.3,32.5 80.3,67.5 50,85 19.7,67.5 19.7,32.5" stroke="#3A414B" stroke-width="1.5" stroke-linejoin="round"/><path d="M37 65 V35 L63 65 V35" stroke="#F4F5F7" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="37" cy="35" r="5" fill="#E8B04B" stroke="#161A1F" stroke-width="2"/><circle cx="63" cy="65" r="5" fill="#E8B04B" stroke="#161A1F" stroke-width="2"/></svg>'
H = f'''<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0}}body{{width:1080px;height:1350px;position:relative;overflow:hidden;background:radial-gradient(ellipse at 50% 35%,#232A33 0%,#111418 70%);font-family:Inter;color:#F4F5F7}}
.brand{{position:absolute;top:60px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:12px;font-family:'Barlow Condensed';font-weight:700;font-size:34px;letter-spacing:.2em}}
.t1{{position:absolute;top:150px;left:0;right:0;text-align:center;font-family:'Barlow Condensed';font-weight:700;font-size:120px;line-height:1;color:#F4F5F7}}
.t2{{position:absolute;top:268px;left:0;right:0;text-align:center;font-family:'Barlow Condensed';font-weight:600;font-size:62px;color:#C9CED6}}
.box{{position:absolute;top:345px;left:50%;transform:translateX(-50%);border:5px solid #E8B04B;padding:2px 34px 8px;font-family:'Barlow Condensed';font-weight:700;font-size:150px;line-height:1;color:#E8B04B;letter-spacing:.04em}}
.shot{{position:absolute;left:-40px;top:610px;width:520px;height:400px;border:12px solid #fff;border-radius:34px;overflow:hidden;transform:rotate(-8deg);box-shadow:0 20px 50px rgba(0,0,0,.5)}}
.shot img{{width:100%;height:100%;display:block}}
.me{{position:absolute;right:-24px;bottom:-24px;height:840px;filter:drop-shadow(0 18px 30px rgba(0,0,0,.45))}}
svg.d{{position:absolute;overflow:visible}}
</style></head><body>
<div class="brand">{LOGO}NEXUS</div>
<div class="t1">Conocé</div><div class="t2">lo que es</div><div class="box">NEXUS</div>
<svg class="d" style="left:80px;top:330px" width="170" height="120"><path d="M10 100 C 40 20, 110 10, 160 40" stroke="#F4F5F7" stroke-width="4" stroke-dasharray="10 10" fill="none" stroke-linecap="round"/><circle cx="160" cy="40" r="7" fill="#F4F5F7"/></svg>
<svg class="d" style="right:90px;top:180px" width="90" height="90"><path d="M45 45 m0 -6 a6 6 0 1 1 -6 6 a12 12 0 1 1 12 12 a18 18 0 1 1 -18 -18 a26 26 0 1 1 26 26" stroke="#E8B04B" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M80 8 l10 -8 M88 22 l12 -4" stroke="#E8B04B" stroke-width="5" stroke-linecap="round"/></svg>
<svg class="d" style="right:40px;top:470px" width="90" height="90"><path d="M45 45 m0 -6 a6 6 0 1 1 -6 6 a12 12 0 1 1 12 12 a18 18 0 1 1 -18 -18 a26 26 0 1 1 26 26" stroke="#F4F5F7" stroke-width="5" fill="none" stroke-linecap="round"/></svg>
<div class="shot"><img src="{uri(shot, 'JPEG')}"></div>
<img class="me" src="{uri(st)}">
<svg class="d" style="left:70px;bottom:120px" width="200" height="120"><path d="M10 20 q 25 -25 50 0 t 50 0 t 50 0 M10 60 q 25 -25 50 0 t 50 0 t 50 0" stroke="#E8B04B" stroke-width="6" fill="none" stroke-linecap="round"/></svg>
</body></html>'''
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1350}); await pg.set_content(H); await pg.wait_for_timeout(400)
        await pg.screenshot(path=OUT); await b.close()
asyncio.run(main())
