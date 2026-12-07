"""Reel estilo 'caso real': fotos de época (B/N, zoom lento) + placas Nexus animadas. 1080x1920, 30 fps.
Uso como módulo: render_fotos(ESCENAS, salida_mp4, musica_wav, trabajo)
Cada escena: (duracion, html, [tiempos de aparición de cada .st]). Para foto usar foto_html(dataurl, texto_html, tag)."""
import asyncio, os, subprocess, json, base64, io
from PIL import Image, ImageOps, ImageEnhance
from playwright.async_api import async_playwright
FPS = 30
LOGO='<svg width="{s}" height="{s}" viewBox="0 0 100 100" fill="none"><polygon points="50,5 89,27.5 89,72.5 50,95 11,72.5 11,27.5" fill="#161A1F" stroke="#E8B04B" stroke-width="3" stroke-linejoin="round"/><polygon points="50,15 80.3,32.5 80.3,67.5 50,85 19.7,67.5 19.7,32.5" stroke="#3A414B" stroke-width="1.5" stroke-linejoin="round"/><path d="M37 65 V35 L63 65 V35" stroke="#F4F5F7" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="37" cy="35" r="5" fill="#E8B04B" stroke="#161A1F" stroke-width="2"/><circle cx="63" cy="65" r="5" fill="#E8B04B" stroke="#161A1F" stroke-width="2"/></svg>'
def foto(path, w=1080, h=820):
    im = ImageEnhance.Contrast(Image.open(path).convert('L')).enhance(1.12).convert('RGB')
    im = ImageOps.fit(im, (w, h), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, 'JPEG', quality=90)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
CSS='''<style>html,body{margin:0}body{width:1080px;height:1920px;overflow:hidden;background:#111418;font-family:Inter;color:#F4F5F7;position:relative}
.wm{position:absolute;top:150px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:14px;font-family:'Barlow Condensed';font-weight:700;font-size:36px;letter-spacing:.22em;z-index:5}
.sc{position:absolute;inset:0;opacity:0}
.phw{position:absolute;left:0;top:250px;width:1080px;height:820px;overflow:hidden}
.ph{width:100%;height:100%;background-size:cover;background-position:center;transform-origin:50% 50%}
.fade{position:absolute;left:0;right:0;top:760px;height:330px;background:linear-gradient(to bottom,rgba(17,20,24,0),#111418 90%)}
.tag{position:absolute;top:290px;left:80px;background:rgba(17,20,24,.75);border:2px solid #E8B04B;font-size:28px;font-weight:600;letter-spacing:.14em;padding:12px 24px;border-radius:999px}
.low{position:absolute;left:80px;right:80px;top:1040px;display:flex;flex-direction:column;gap:26px}
.cen{position:absolute;left:80px;right:80px;top:280px;bottom:480px;display:flex;flex-direction:column;justify-content:center;gap:28px}
.t{font-family:'Barlow Condensed';font-weight:700;font-size:104px;line-height:.98}.am{color:#E8B04B}
.p{font-size:44px;line-height:1.38;color:#C9CED6}.p strong{color:#F4F5F7}
.lab{font-size:32px;font-weight:600;letter-spacing:.18em;color:#E8B04B}
.pill{display:flex;gap:20px;align-items:center;background:#E8B04B;color:#111418;border-radius:999px;padding:24px 36px;font-size:40px;font-weight:600}
.box{background:#1E232A;border:2px solid #3A414B;border-radius:24px;padding:28px 34px;font-size:40px;line-height:1.35}
.cta{align-self:flex-start;background:#E8B04B;color:#111418;font-weight:700;font-size:50px;padding:28px 46px;border-radius:999px}
.st{opacity:0}
</style>'''
def foto_html(img, texto, tag=''):
    tg = f'<div class="tag st">{tag}</div>' if tag else ''
    return f'<div class="phw"><div class="ph" style="background-image:url({img})"></div></div><div class="fade"></div>{tg}<div class="low">{texto}</div>'
def placa_html(cuerpo): return f'<div class="cen">{cuerpo}</div>'
def render_fotos(escenas, out_mp4, musica, trabajo):
    tl = []; t0 = 0
    for d, h, ts in escenas: tl.append([t0, t0 + d, ts]); t0 += d
    sc = ''.join(f'<div class="sc" id="s{i}">{h}</div>' for i, (d, h, ts) in enumerate(escenas))
    js = '''const cl=x=>Math.max(0,Math.min(1,x)),e=x=>1-Math.pow(1-cl(x),3);const TL=%s;
window.setT=function(t){TL.forEach((s,i)=>{const el=document.getElementById('s'+i);const last=i==TL.length-1;
el.style.opacity=Math.min(e((t-s[0])/.35),last?1:1-e((t-s[1]+.3)/.3));
const ph=el.querySelector('.ph');if(ph)ph.style.transform=`scale(${1+0.08*cl((t-s[0])/(s[1]-s[0]))})`;
el.querySelectorAll('.st').forEach((c,k)=>{const a=s[0]+(s[2][k]??0);const p=e((t-a)/.4);c.style.opacity=p;c.style.transform=`translateY(${(1-p)*30}px)`});});};''' % json.dumps(tl)
    html = f'<!doctype html><html><head><meta charset="utf-8">{CSS}</head><body><div class="wm">{LOGO.format(s=56)}NEXUS</div>{sc}<script>{js}</script></body></html>'
    fr = os.path.join(trabajo, 'frames'); os.makedirs(fr, exist_ok=True)
    for f in os.listdir(fr): os.remove(os.path.join(fr, f))
    async def go():
        async with async_playwright() as pw:
            b = await pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
            pg = await b.new_page(viewport={'width':1080,'height':1920})
            await pg.set_content(html); await pg.wait_for_timeout(600)
            for i in range(int(t0 * FPS)):
                await pg.evaluate(f'setT({i/FPS})')
                await pg.screenshot(path=f'{fr}/f{i:04d}.jpg', type='jpeg', quality=90)
            await b.close()
    asyncio.run(go())
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',f'{fr}/f%04d.jpg','-i',musica,
        '-filter_complex',f'[1:a]volume=0.8,afade=t=out:st={t0-2}:d=2,loudnorm=I=-16[a]','-map','0:v','-map','[a]',
        '-c:v','libx264','-preset','veryfast','-crf','23','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-shortest','-movflags','+faststart',out_mp4], check=True)
    return t0
