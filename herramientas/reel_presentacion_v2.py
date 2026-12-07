"""Reel de presentación de Lucca: fotos tipo carrusel + clip de video + texto que se escribe solo (máquina de escribir). Sin audio.
Uso: python3 reel_presentacion_fotos.py <carpeta_uploads> <video.mp4> <salida.mp4> <trabajo>"""
import sys, os, subprocess, asyncio
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
U, VID, OUT, W, SELF = sys.argv[1:6]
os.makedirs(W, exist_ok=True)
FPS, SW, SH = 30, 1080, 1920
CW, CH, CY = 1080, 1440, 240
AMB, TXT = (232, 176, 75), (244, 245, 247)
MONO = next(p for p in ['/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf'] if os.path.exists(p))
F_TXT = ImageFont.truetype(MONO, 60)
F_BR = ImageFont.truetype(os.path.expanduser('~/.fonts/BarlowCondensed-Bold.ttf'), 40)

# ---- logo rasterizado una vez ----
LOGO_SVG = '<svg width="{s}" height="{s}" viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg"><polygon points="50,5 89,27.5 89,72.5 50,95 11,72.5 11,27.5" fill="#161A1F" stroke="#E8B04B" stroke-width="3" stroke-linejoin="round"/><polygon points="50,15 80.3,32.5 80.3,67.5 50,85 19.7,67.5 19.7,32.5" stroke="#3A414B" stroke-width="1.5" stroke-linejoin="round"/><path d="M37 65 V35 L63 65 V35" stroke="#F4F5F7" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="37" cy="35" r="5" fill="#E8B04B" stroke="#161A1F" stroke-width="2"/><circle cx="63" cy="65" r="5" fill="#E8B04B" stroke="#161A1F" stroke-width="2"/></svg>'
def logo(s):
    p = os.path.join(W, f'logo{s}.png')
    if not os.path.exists(p):
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
            pg = b.new_page(viewport={'width': s, 'height': s})
            pg.set_content(f'<html><body style="margin:0;background:transparent">{LOGO_SVG.format(s=s)}</body></html>')
            pg.screenshot(path=p, omit_background=True); b.close()
    return Image.open(p).convert('RGBA')
L56, L200 = logo(56), logo(200)

# ---- fotos: recorte vertical + difuminado de zonas privadas ----
def prep(name, blurs=(), cx=0.5):
    im = Image.open(os.path.join(U, name)).convert('RGB')
    for box in blurs:
        reg = im.crop(box).filter(ImageFilter.GaussianBlur(14)); im.paste(reg, box)
    im = im.resize((CW, CH), Image.LANCZOS)
    return ImageEnhance.Contrast(im).enhance(1.04)
NOTAS = (330, 900, 960, 1010)  # preguntas personales de la libreta
P = {
 'jardin':  prep('9066a6c7-image.jpg', [(330, 880, 960, 1000)]),
 'codigo':  prep('3754398c-image.jpg'),
 'mano':    prep('f8151a01-image.jpg', [(300, 1110, 960, 1280)], cx=0.6),
 'libreta': prep('addbed54-image.jpg', [(330, 830, 960, 940)]),
 'tienda':  prep('fbacdd62-image.jpg', [(330, 930, 960, 1060)]),
 'perfil':  prep('471eae03-image.jpg', [(410, 535, 640, 568)]),
}
GRAD = Image.new('L', (1, SH))
for y in range(SH):
    GRAD.putpixel((0, y), int(255 * min(1, max(0, (y - 860) / 420)) ** 1.0 * 0.93))
GRAD = GRAD.resize((SW, SH))
TOPG = Image.new('L', (1, SH))
for y in range(SH):
    TOPG.putpixel((0, y), int(150 * max(0, 1 - y / 360)))
TOPG = TOPG.resize((SW, SH))
DARK = Image.new('RGB', (SW, SH), (17, 20, 24))

# ---- clip de video: 2x más rápido, centrado con fondo difuminado ----
vf = os.path.join(W, 'v'); os.makedirs(vf, exist_ok=True)
if not os.listdir(vf):
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-ss', '1', '-t', '16', '-i', VID, '-vf', 'setpts=0.5*PTS,fps=30', f'{vf}/%04d.jpg'], check=True)
VFR = sorted(os.listdir(vf))
sf = os.path.join(W, 's'); os.makedirs(sf, exist_ok=True)
if not os.listdir(sf):
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-ss', '5.1', '-i', SELF, '-vf', 'setpts=1.6*PTS,fps=30,scale=1080:1920', f'{sf}/%04d.jpg'], check=True)
SFR = sorted(os.listdir(sf))
def selfie_bg(k):
    return Image.open(os.path.join(sf, SFR[min(k, len(SFR) - 1)])).convert('RGB')
def video_bg(k):
    fr = Image.open(os.path.join(vf, VFR[min(k, len(VFR) - 1)])).convert('RGB')
    bg = fr.resize((int(fr.width * SH / fr.height), SH)).crop((0, 0, SW, SH)).filter(ImageFilter.GaussianBlur(30))
    bg = ImageEnhance.Brightness(bg).enhance(0.55)
    fg = fr.resize((SW, int(fr.height * SW / fr.width)), Image.LANCZOS)
    bg.paste(fg, (0, 240 + (CH - fg.height) // 2 - 120)); return bg.crop((0, 0, CW, CH)) if False else bg

def wrap(text, maxw):
    words, lines, cur = text.split(' '), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if F_TXT.getlength(t) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

# (duración, fondo, texto, palabras a resaltar en ámbar)
ESC = [
 (0, 'jardin', 'Hola, soy Lucca.', ['Lucca.']),
 (0, 'codigo', 'Este es el primer video que hago para lo que va a ser mi agencia de desarrollo de software.', ['agencia']),
 (0, 'video', 'Te doy un pantallazo para que me conozcas un poco más.', ['pantallazo']),
 (0, 'mano', 'Soy programador y me dedico al desarrollo de software.', ['programador']),
 (0, 'libreta', 'Pero no solo eso: también analizo problemas y entiendo cómo se gestiona el negocio de cada cliente.', ['analizo', 'problemas']),
 (0, 'tienda', 'Así les diseño, de la forma más profesional, las herramientas que los ayudan a mejorar día a día.', ['herramientas']),
 (0, 'selfie', 'Seguime y enterate del paso a paso del desarrollo web.', ['Seguime']),
 (3.2, 'fin', 'Nexus · Diseñamos tu software', []),
]
CPS = 19
import random
random.seed(4)
SCHED = []  # por escena: tiempos (relativos) en que aparece cada caracter
for k, (d, bg, txt, hl) in enumerate(ESC):
    t = 0.35; ts = []
    for ch in txt:
        ts.append(t)
        t += random.uniform(0.75, 1.25) / CPS + (0.22 if ch in ',:' else 0.38 if ch in '.' else 0)
    SCHED.append(ts)
    if d == 0: ESC[k] = (round(t + 1.3, 2), bg, txt, hl)
CPS = 22  # caracteres por segundo

def frame(t):
    t0 = 0
    for i, (d, bg, txt, hl) in enumerate(ESC):
        if t < t0 + d or i == len(ESC) - 1: break
        t0 += d
    lt = t - t0
    if bg == 'fin':
        im = DARK.copy(); dr = ImageDraw.Draw(im)
        a = min(1, lt / 0.5)
        lg = L200.copy(); lg.putalpha(lg.getchannel('A').point(lambda v: int(v * a)))
        im.paste(lg, (SW // 2 - 100, 640), lg)
    else:
        if bg == 'video':
            im = video_bg(int(lt * FPS))
        elif bg == 'selfie':
            im = selfie_bg(int(lt * FPS))
        else:
            z = 1 + 0.06 * (lt / d)
            src = P[bg]; cw, ch = int(CW / z), int(CH / z)
            card = src.crop(((CW - cw) // 2, (CH - ch) // 2, (CW + cw) // 2, (CH + ch) // 2)).resize((CW, CH), Image.BILINEAR)
            im = DARK.copy(); im.paste(card, (0, CY))
            if lt < 0.25 and i > 0: im = Image.blend(DARK, im, lt / 0.25)
        im = Image.composite(DARK, im, GRAD); im = Image.composite(DARK, im, TOPG)
        dr = ImageDraw.Draw(im)
    # marca arriba
    im.paste(L56, (SW // 2 - 90, 150), L56); dr.text((SW // 2 - 22, 156), 'NEXUS', font=F_BR, fill=TXT)
    # texto que se escribe
    n = sum(1 for x in SCHED[i] if x <= lt)
    shown = txt[:n]
    lines = wrap(txt, 900); y = {1: 1180, 2: 1140, 3: 1090, 4: 1030}.get(len(lines), 980)
    if bg == 'fin': y = 920
    rem = len(shown); x0 = 90; last_x = None; y0 = y
    for ln in lines:
        if rem <= 0: break
        part = ln[:rem]; x = x0 if bg != 'fin' else (SW - F_TXT.getlength(ln)) // 2
        for wd in part.split(' '):
            col = AMB if any(wd and h.startswith(wd.rstrip('.,')) and len(wd) >= 2 and wd.rstrip('.,') == h.rstrip('.,')[:len(wd.rstrip('.,'))] for h in hl) else TXT
            dr.text((x, y), wd, font=F_TXT, fill=col); x += F_TXT.getlength(wd + ' ')
        last_x = x - F_TXT.getlength(' '); last_y = y
        rem -= len(ln) + 1; y += 82
    if last_x is None: last_x, last_y = (x0 if bg != 'fin' else SW // 2), y0
    if int(t * 2.2) % 2 == 0 or n < len(txt):
        dr.rectangle((last_x + 6, last_y + 6, last_x + 34, last_y + 68), fill=AMB)
    if bg == 'fin' and lt > 2.0:
        f2 = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf', 46)
        msg = 'Seguime · @nexus_tuc'
        dr.text(((SW - f2.getlength(msg)) // 2, 1080), msg, font=f2, fill=(201, 206, 214))
    return im

total = sum(e[0] for e in ESC)
CHK = set(); acc = 0
for e in ESC: acc += e[0]; CHK.add(int((acc - 0.4) * FPS))
# ---- sonido de teclado sincronizado ----
SR = 44100; aud = np.zeros(int(total * SR) + SR)
rng = np.random.default_rng(3)
def click(space=False):
    n = int(SR * (0.05 if space else 0.035)); tt = np.arange(n) / SR
    noise = rng.standard_normal(n)
    from scipy.signal import butter, sosfilt
    hp = sosfilt(butter(2, [1800, 6500] if not space else [500, 3000], 'band', fs=SR, output='sos'), noise)
    body = np.sin(2 * np.pi * (140 if space else rng.uniform(170, 230)) * tt)
    env = np.exp(-tt * (90 if space else 140))
    return (hp * 0.55 + body * 0.35) * env * rng.uniform(0.6, 1.0)
acc = 0
for k, (d, bg, txt, hl) in enumerate(ESC):
    for ch, x in zip(txt, SCHED[k]):
        c = click(ch == ' '); a = int((acc + x) * SR); aud[a:a + len(c)] += c
    acc += d
aud = aud / (np.abs(aud).max() + 1e-9) * 0.5
from scipy.io import wavfile
WAV = os.path.join(W, 'teclado.wav'); wavfile.write(WAV, SR, (aud * 32767).astype(np.int16))
p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{SW}x{SH}', '-r', str(FPS), '-i', '-', '-i', WAV,
                      '-map', '0:v', '-map', '1:a', '-c:a', 'aac', '-b:a', '96k', '-shortest', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
for k in range(int(total * FPS)):
    im = frame(k / FPS)
    if k in CHK:
        im.resize((360, 640)).save(os.path.join(W, f'chk_{k:04d}.jpg'))
    p.stdin.write(im.tobytes())
p.stdin.close(); p.wait(); print('ok', total)
