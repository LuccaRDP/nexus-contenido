"""Diseño "notas-nexus": foto real + nota estilo app de Notas (blanca, chica, proporcionada) + logo Nexus.
Formato carrusel 1080x1350. Uso:
  python3 notas_nexus.py <foto> <salida.png> --titulo "..." (--texto "..." | --items "a|b|c") [--y 120] [--ancho 700] [--x centro|izq|der]"""
import argparse, base64, io, asyncio
from PIL import Image, ImageOps
from playwright.async_api import async_playwright
ap = argparse.ArgumentParser()
ap.add_argument('foto'); ap.add_argument('salida')
ap.add_argument('--titulo', required=True); ap.add_argument('--texto', default=''); ap.add_argument('--items', default='')
ap.add_argument('--y', type=int, default=120); ap.add_argument('--ancho', type=int, default=620); ap.add_argument('--x', default='centro')
ap.add_argument('--escala', type=float, default=1.0, help='achica o agranda toda la nota (ej. 0.8)')
ap.add_argument('--cy', type=float, default=0.5, help='punto vertical del recorte (0 arriba, 1 abajo)')
a = ap.parse_args()
im = ImageOps.exif_transpose(Image.open(a.foto)).convert('RGB')
im = ImageOps.fit(im, (1080, 1350), Image.LANCZOS, centering=(0.5, a.cy))
b = io.BytesIO(); im.save(b, 'JPEG', quality=93); FOTO = 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
LOGO = '<svg width="44" height="44" viewBox="0 0 100 100" fill="none"><polygon points="50,5 89,27.5 89,72.5 50,95 11,72.5 11,27.5" fill="#161A1F" stroke="#E8B04B" stroke-width="3" stroke-linejoin="round"/><polygon points="50,15 80.3,32.5 80.3,67.5 50,85 19.7,67.5 19.7,32.5" stroke="#3A414B" stroke-width="1.5" stroke-linejoin="round"/><path d="M37 65 V35 L63 65 V35" stroke="#F4F5F7" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="37" cy="35" r="5" fill="#E8B04B" stroke="#161A1F" stroke-width="2"/><circle cx="63" cy="65" r="5" fill="#E8B04B" stroke="#161A1F" stroke-width="2"/></svg>'
_w = a.ancho * a.escala  # con zoom, top/left también se escalan: se compensan
left = {'centro': f'{(1080 - _w) / 2 / a.escala}px', 'izq': f'{70 / a.escala}px', 'der': f'{(1080 - _w - 70) / a.escala}px'}[a.x]
cuerpo = ''
if a.texto: cuerpo = f'<div class="tx">{a.texto}</div>'
if a.items:
    def it(t):  # "x:" tildado, "o:" sin tildar, sin prefijo = sin tildar
        on = t.startswith('x:'); t = t[2:] if t[:2] in ('x:', 'o:') else t
        return f'<div class="it"><span class="ck{" on" if on else ""}">{"✓" if on else ""}</span><span>{t}</span></div>'
    cuerpo = '<div class="ls">' + ''.join(it(t) for t in a.items.split('|')) + '</div>'
H = f'''<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0}}body{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:Inter,-apple-system,sans-serif}}
.bg{{position:absolute;inset:0;background:url({FOTO}) center/cover}}
.nota{{position:absolute;top:{a.y / a.escala}px;left:{left};width:{a.ancho}px;box-sizing:border-box;background:rgba(255,255,255,.97);border-radius:26px;padding:24px 30px 28px;box-shadow:0 14px 40px rgba(0,0,0,.22);zoom:{a.escala}}}
.hd{{display:flex;justify-content:space-between;font-size:21px;font-weight:500;color:#D9A13E;margin-bottom:12px}}
.tt{{font-size:33px;font-weight:700;color:#1C1C1E;margin-bottom:10px;line-height:1.15}}
.tx{{font-size:23px;line-height:1.42;color:#3C3C43}}
.ls{{display:flex;flex-direction:column;gap:12px}}.it{{display:flex;gap:16px;align-items:flex-start;font-size:23px;line-height:1.35;color:#3C3C43}}
.ck{{width:26px;height:26px;border-radius:50%;border:2.5px solid #C7C7CC;flex-shrink:0;margin-top:2px;box-sizing:border-box;display:flex;align-items:center;justify-content:center;font-size:17px;font-weight:800;color:#fff}}.ck.on{{background:#E8B04B;border-color:#E8B04B}}
mark{{background:#FBEBD0;color:#D48A1E;border-radius:6px;padding:0 4px}}
.firma{{position:absolute;left:50%;transform:translateX(-50%);bottom:40px;display:flex;align-items:center;gap:12px;color:#fff;font-weight:600;font-size:25px;background:rgba(17,20,24,.55);padding:8px 22px 8px 10px;border-radius:999px;backdrop-filter:blur(6px)}}
.firma svg{{filter:drop-shadow(0 2px 6px rgba(0,0,0,.4))}}
</style></head><body><div class="bg"></div>
<div class="nota"><div class="hd"><span>‹ Notas</span><span>Listo</span></div><div class="tt">{a.titulo}</div>{cuerpo}</div>
<div class="firma">{LOGO}<span>@nexus_tuc</span></div></body></html>'''
async def main():
    async with async_playwright() as pw:
        br = await pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await br.new_page(viewport={'width': 1080, 'height': 1350})
        await pg.set_content(H); await pg.wait_for_timeout(300)
        await pg.screenshot(path=a.salida); await br.close()
asyncio.run(main())
