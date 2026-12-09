"""Agrega una persona recortada con borde blanco (sticker) sobre una imagen existente, en 1080x1350.
Uso: python3 agregar_sticker.py <fondo> <recorte.png> <salida.png> [--alto 600] [--lado izq|der] [--espejo]"""
import argparse
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance, ImageOps
from scipy import ndimage
ap = argparse.ArgumentParser(); ap.add_argument('fondo'); ap.add_argument('recorte'); ap.add_argument('salida')
ap.add_argument('--alto', type=int, default=600); ap.add_argument('--lado', default='izq'); ap.add_argument('--espejo', action='store_true')
ap.add_argument('--corte_y', type=int, default=0, help='recorta el sticker en esta altura de la foto original; ese borde queda pegado al pie de la imagen')
a = ap.parse_args()
bg = ImageOps.fit(Image.open(a.fondo).convert('RGB'), (1080, 1350), Image.LANCZOS).convert('RGBA')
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
bg.convert('RGB').save(a.salida)
