"""Agrega una persona recortada con borde blanco (sticker) sobre una imagen existente, en 1080x1350.
Uso: python3 agregar_sticker.py <fondo> <recorte.png> <salida.png> [--alto 600] [--lado izq|der] [--espejo]"""
import argparse
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance, ImageOps
from scipy import ndimage
ap = argparse.ArgumentParser(); ap.add_argument('fondo'); ap.add_argument('recorte'); ap.add_argument('salida')
ap.add_argument('--alto', type=int, default=600); ap.add_argument('--lado', default='izq'); ap.add_argument('--espejo', action='store_true')
ap.add_argument('--logo', default='', help='PNG del logo Nexus: agrega una pastilla con logo + NEXUS arriba al centro')
ap.add_argument('--cy', type=float, default=0.5)
ap.add_argument('--corte_y', type=int, default=0, help='recorta el sticker en esta altura de la foto original; ese borde queda pegado al pie de la imagen')
a = ap.parse_args()
bg = ImageOps.fit(ImageOps.exif_transpose(Image.open(a.fondo)).convert('RGB'), (1080, 1350), Image.LANCZOS, centering=(0.5, a.cy)).convert('RGBA')
im = Image.open(a.recorte).convert('RGBA')
if a.corte_y: im = im.crop((0, 0, im.width, a.corte_y))
if a.espejo: im = ImageOps.mirror(im)
m = np.array(im.getchannel('A')) > 128
lab, n = ndimage.label(m); keep = lab == (np.argmax(np.bincount(lab.ravel())[1:]) + 1)
body = ImageEnhance.Brightness(im.convert('RGB')).enhance(1.18).convert('RGBA'); body.putalpha(Image.fromarray((keep * 255).astype('uint8')))
grown = ndimage.binary_dilation(keep, iterations=16)
st = Image.new('RGBA', im.size, (0, 0, 0, 0))
w = Image.new('RGBA', im.size, (255, 255, 255, 255)); w.putalpha(Image.fromarray((grown * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1)))
st.alpha_composite(w); st.alpha_composite(body); bb = st.getbbox(); st = st.crop((bb[0], bb[1], bb[2], im.height if a.corte_y else bb[3]))
st = st.resize((int(st.width * a.alto / st.height), a.alto), Image.LANCZOS)
# sombra suave
sh = Image.new('RGBA', st.size, (0, 0, 0, 0)); sh.putalpha(st.getchannel('A').point(lambda v: int(v * 0.45)).filter(ImageFilter.GaussianBlur(18)))
x = -20 if a.lado == 'izq' else 1080 - st.width + 20; y = 1350 - st.height + (0 if a.corte_y else 20)
bg.alpha_composite(sh, (x + 8, y + 14)); bg.alpha_composite(st, (x, y))
if a.logo:
    from PIL import ImageDraw, ImageFont
    import os
    lg = Image.open(a.logo).convert('RGBA').resize((64, 64), Image.LANCZOS)
    f = ImageFont.truetype(os.path.expanduser('~/.fonts/BarlowCondensed-Bold.ttf'), 46)
    tw = int(f.getlength('NEXUS') + 46 * 0.2 * 4); pw = 64 + 18 + tw + 56; ph = 88; px = (1080 - pw) // 2; py = 56
    pill = Image.new('RGBA', bg.size, (0, 0, 0, 0)); d = ImageDraw.Draw(pill)
    d.rounded_rectangle((px, py, px + pw, py + ph), 44, fill=(17, 20, 24, 200)); bg.alpha_composite(pill)
    bg.alpha_composite(lg, (px + 22, py + 12)); d = ImageDraw.Draw(bg); x = px + 22 + 64 + 16
    for ch in 'NEXUS': d.text((x, py + 16), ch, font=f, fill=(244, 245, 247)); x += f.getlength(ch) + 46 * 0.2
bg.convert('RGB').save(a.salida)
