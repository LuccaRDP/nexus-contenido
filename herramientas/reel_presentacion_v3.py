"""Presentación de Lucca v3: fotos tal cual (sin oscurecer ni difuminar), texto que se escribe en un recuadro,
sonido de teclado suave tipo notebook. Uso: python3 reel_presentacion_v3.py <uploads> <video_tienda> <video_selfie> <salida.mp4> <trabajo>"""
import sys, os, subprocess, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
U, VID, SELF, OUT, W = sys.argv[1:6]
os.makedirs(W, exist_ok=True)
FPS, SW, SH = 30, 1080, 1920
CY, CH = 240, 1440
AMB, TXT, BG = (232, 176, 75), (244, 245, 247), (17, 20, 24)
MONO = next(p for p in ['/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf'] if os.path.exists(p))
FT = ImageFont.truetype(MONO, 46)
FB = ImageFont.truetype(os.path.expanduser('~/.fonts/BarlowCondensed-Bold.ttf'), 40)
FI = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf', 46)
L56 = Image.open(os.path.join(W, 'logo56.png')).convert('RGBA')
L200 = Image.open(os.path.join(W, 'logo200.png')).convert('RGBA')

def foto(n):  # foto entera 3:4, sin retoques
    return Image.open(os.path.join(U, n)).convert('RGB').resize((SW, CH), Image.LANCZOS)
P = {'jardin': foto('9066a6c7-image.jpg'), 'codigo': foto('3754398c-image.jpg'),
     'mano': foto('f8151a01-image.jpg'), 'tienda': foto('fbacdd62-image.jpg')}

def frames(src, ss, speed, d, sub):
    f = os.path.join(W, sub); os.makedirs(f, exist_ok=True)
    if not os.listdir(f):
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-ss', str(ss), '-i', src, '-t', str(d / speed + 1),
                        '-vf', f'setpts={1/speed}*PTS,fps=30', f'{f}/%04d.jpg'], check=True)
    return [os.path.join(f, x) for x in sorted(os.listdir(f))]
VT = frames(VID, 1, 1.6, 12, 'vt')
VS = frames(SELF, 5.1, 0.65, 6, 'vs')

TXTS = [
 ('jardin', 'Hola, soy Lucca, y este es el primer video que hago para la publicidad de lo que será mi agencia de desarrollo de software.', ['Lucca,']),
 ('video', 'Te doy un pantallazo para que me conozcas un poco más.', []),
 ('codigo', 'Soy Lucca y soy programador: me dedico al desarrollo de software.', ['programador:']),
 ('mano', 'Pero no solo eso: también analizo problemas y gestiono lo que son los negocios de mis clientes,', ['analizo', 'problemas']),
 ('tienda', 'para poder diseñarles, de la forma más profesional, las herramientas que los ayudan a mejorar su negocio día a día.', ['herramientas']),
 ('selfie', 'Seguime y enterate más del paso a paso del desarrollo web.', ['Seguime']),
]
# ritmo humano: rápido dentro de la palabra, pausa entre palabras, más pausa en comas y puntos
random.seed(7)
ESC = []
for bg, txt, hl in TXTS:
    t = 0.45; ts = []
    for k, ch in enumerate(txt):
        ts.append(t)
        if ch == ' ': t += random.uniform(0.10, 0.17)
        elif ch in ',:': t += random.uniform(0.28, 0.38)
        elif ch == '.': t += 0.45
        else: t += random.uniform(0.045, 0.085)
    ESC.append([round(t + 1.4, 2), bg, txt, hl, ts])
ESC.append([3.0, 'fin', '', [], []])
TOTAL = sum(e[0] for e in ESC)

def wrap(text, maxw=930):
    words, lines, cur = text.split(' '), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if FT.getlength(t) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def base(bg, lt):
    im = Image.new('RGB', (SW, SH), BG)
    if bg in P: im.paste(P[bg], (0, CY))
    elif bg == 'video':
        fr = Image.open(VT[min(int(lt * FPS), len(VT) - 1)]).convert('RGB')
        fr = fr.resize((SW, int(fr.height * SW / fr.width)), Image.LANCZOS)
        if fr.height > CH:  # video vertical: recorte central 3:4 como las fotos
            y0 = (fr.height - CH) // 2; fr = fr.crop((0, y0, SW, y0 + CH)); im.paste(fr, (0, CY))
        else: im.paste(fr, (0, CY + (CH - fr.height) // 2))
    elif bg == 'selfie':
        im = Image.open(VS[min(int(lt * FPS), len(VS) - 1)]).convert('RGB').resize((SW, SH), Image.LANCZOS)
    return im

def frame(t):
    acc = 0
    for i, (d, bg, txt, hl, ts) in enumerate(ESC):
        if t < acc + d or i == len(ESC) - 1: break
        acc += d
    lt = t - acc
    if bg == 'fin':
        im = Image.new('RGB', (SW, SH), BG); dr = ImageDraw.Draw(im)
        im.paste(L200, (SW // 2 - 100, 700), L200)
        for txt_, y, f, c in [('Nexus · Diseñamos tu software', 950, FT, TXT), ('Seguime · @nexus_tuc', 1030, FI, AMB)]:
            dr.text(((SW - f.getlength(txt_)) // 2, y), txt_, font=f, fill=c)
        return im
    im = base(bg, lt)
    if lt < 0.2 and i > 0:  # fundido corto entre fotos
        prev = ESC[i - 1]; pim = base(prev[1], prev[0] - 0.01) if prev[1] != 'fin' else im
        im = Image.blend(pim, im, lt / 0.2)
    # marca arriba (sobre la franja oscura)
    if bg != 'selfie':
        im.paste(L56, (SW // 2 - 90, 150), L56); ImageDraw.Draw(im).text((SW // 2 - 22, 156), 'NEXUS', font=FB, fill=TXT)
    # recuadro con el texto que se escribe
    n = sum(1 for x in ts if x <= lt)
    lines = wrap(txt); lh = 60; pad = 30
    bw = int(max(FT.getlength(l) for l in lines)) + pad * 2 + 30; bh = len(lines) * lh + pad * 2 - 8
    bx = 60; by = 1160 if bg == 'selfie' else 270
    ov = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.rounded_rectangle((bx, by, bx + bw, by + bh), 24, fill=(17, 20, 24, 215))
    im = Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB'); dr = ImageDraw.Draw(im)
    rem = n; y = by + pad - 4; cx, cy_ = bx + pad, y
    for ln in lines:
        if rem <= 0: break
        part = ln[:rem]; x = bx + pad
        for wd in part.split(' '):
            full = next((h for h in hl if h.startswith(wd) and len(wd) > 1), None)
            dr.text((x, y), wd, font=FT, fill=AMB if full else TXT); x += FT.getlength(wd + ' ')
        cx, cy_ = x - FT.getlength(' '), y
        rem -= len(ln) + 1; y += lh
    if n < len(txt) or int(t * 2) % 2 == 0:
        dr.rectangle((cx + 4, cy_ + 6, cx + 26, cy_ + 54), fill=AMB)
    return im

# ---- sonido de teclado suave (notebook): tic corto agudo + liberación más suave ----
SR = 44100; aud = np.zeros(int((TOTAL + 1) * SR)); rng = np.random.default_rng(11)
BP = butter(2, [2200, 7500], 'band', fs=SR, output='sos'); BP2 = butter(2, [900, 2600], 'band', fs=SR, output='sos')
def tecla(space=False):
    n = int(SR * 0.03); tt = np.arange(n) / SR
    tic = sosfilt(BP, rng.standard_normal(n)) * np.exp(-tt / 0.0035) * 0.9
    cuerpo = sosfilt(BP2, rng.standard_normal(n)) * np.exp(-tt / (0.009 if space else 0.006)) * (0.55 if space else 0.35)
    return (tic + cuerpo) * rng.uniform(0.55, 1.0)
acc = 0
for d, bg, txt, hl, ts in ESC:
    for ch, x in zip(txt, ts):
        a = int((acc + x) * SR); k = tecla(ch == ' '); aud[a:a + len(k)] += k
        r = a + int(SR * rng.uniform(0.06, 0.09)); k2 = tecla() * 0.3; aud[r:r + len(k2)] += k2  # tecla que vuelve
    acc += d
tail = np.exp(-np.arange(int(SR * 0.05)) / (SR * 0.012)) * rng.standard_normal(int(SR * 0.05)) * 0.08
aud = np.convolve(aud, np.r_[1.0, tail])[:len(aud)]
aud = aud / (np.abs(aud).max() + 1e-9) * 0.35
WAV = os.path.join(W, 'teclado.wav'); wavfile.write(WAV, SR, (aud * 32767).astype(np.int16))

p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{SW}x{SH}', '-r', str(FPS), '-i', '-', '-i', WAV,
                      '-map', '0:v', '-map', '1:a', '-c:a', 'aac', '-b:a', '96k', '-shortest', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '30',
                      '-pix_fmt', 'yuv420p', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
acc = 0; chk = set()
for e in ESC: chk.add(int((acc + e[0] - 0.5) * FPS)); acc += e[0]
for k in range(int(TOTAL * FPS)):
    im = frame(k / FPS)
    if k in chk: im.resize((360, 640)).save(os.path.join(W, f'chk_{k:04d}.jpg'))
    p.stdin.write(im.tobytes())
p.stdin.close(); p.wait(); print('ok', round(TOTAL, 1))
