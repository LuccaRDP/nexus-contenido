"""Motor de reels por escenas (1080x1920, 30 fps). Cada escena es HTML con elementos .st que aparecen en orden.
Uso desde otro script:  from reel_escenas import render;  render(ESCENAS, salida_mp4, musica_wav, trabajo)
ESCENAS = [(duracion_seg, html, [tiempos_de_aparicion_de_cada_.st]), ...]"""
import asyncio, os, subprocess, json
from playwright.async_api import async_playwright
FPS = 30
LOGO='<svg width="{s}" height="{s}" viewBox="0 0 100 100" fill="none"><polygon points="50,5 89,27.5 89,72.5 50,95 11,72.5 11,27.5" fill="#161A1F" stroke="#E8B04B" stroke-width="3" stroke-linejoin="round"/><polygon points="50,15 80.3,32.5 80.3,67.5 50,85 19.7,67.5 19.7,32.5" stroke="#3A414B" stroke-width="1.5" stroke-linejoin="round"/><path d="M37 65 V35 L63 65 V35" stroke="#F4F5F7" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="37" cy="35" r="5" fill="#E8B04B" stroke="#161A1F" stroke-width="2"/><circle cx="63" cy="65" r="5" fill="#E8B04B" stroke="#161A1F" stroke-width="2"/></svg>'
CSS='''<style>html,body{margin:0}body{width:1080px;height:1920px;overflow:hidden;background:radial-gradient(ellipse at 50% 55%,#1D232B 0%,#111418 65%);font-family:Inter;color:#F4F5F7;position:relative}
.wm{position:absolute;top:150px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:14px;font-family:'Barlow Condensed';font-weight:700;font-size:36px;letter-spacing:.22em}
.serie{position:absolute;top:222px;left:0;right:0;text-align:center;font-size:28px;font-weight:600;letter-spacing:.16em;color:#9AA3AE}
.sc{position:absolute;left:80px;right:80px;top:300px;bottom:280px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;gap:34px;opacity:0}
.st{opacity:0}
.h{font-family:'Barlow Condensed';font-weight:700;font-size:140px;line-height:.92}.h2{font-family:'Barlow Condensed';font-weight:700;font-size:112px;line-height:.95}
.am{color:#E8B04B}.g{color:#9AA3AE}.p{font-size:50px;line-height:1.35;color:#C9CED6}.p strong{color:#F4F5F7}
.lab{font-size:34px;font-weight:600;letter-spacing:.18em;color:#E8B04B}
.year{font-family:'Barlow Condensed';font-weight:700;font-size:260px;line-height:.8;color:#2A3038}
.card{background:#1E232A;border:2px solid #3A414B;border-radius:30px;padding:34px 40px;width:100%;box-sizing:border-box;text-align:left;font-size:46px;line-height:1.3;display:flex;gap:26px;align-items:center}
.card b{font-family:'Barlow Condensed';font-size:70px;color:#E8B04B;min-width:60px}
.cta{background:#E8B04B;color:#111418;font-weight:700;font-size:54px;padding:30px 50px;border-radius:999px}
.box{background:#E8B04B;color:#111418;border-radius:30px;padding:36px 40px;width:100%;box-sizing:border-box}
.box .k{font-size:32px;font-weight:700;letter-spacing:.14em}.box .v{font-family:'Barlow Condensed';font-weight:700;font-size:96px;line-height:1}
</style>'''
def pagina(escenas, serie):
    sc = ''.join(f'<div class="sc" id="s{i}">{h}</div>' for i,(d,h,ts) in enumerate(escenas))
    tl = []; t0 = 0
    for d,h,ts in escenas: tl.append([t0, t0+d, ts]); t0 += d
    js = '''const cl=x=>Math.max(0,Math.min(1,x)),e=x=>1-Math.pow(1-cl(x),3);const TL=%s;
window.setT=function(t){TL.forEach((s,i)=>{const el=document.getElementById('s'+i);const last=i==TL.length-1;
const o=Math.min(e((t-s[0])/.35),last?1:1-e((t-s[1]+.3)/.3));el.style.opacity=o;el.style.transform=`translateY(${(1-e((t-s[0])/.5))*50}px)`;
el.querySelectorAll('.st').forEach((c,k)=>{const a=s[0]+(s[2][k]??0);const p=e((t-a)/.4);c.style.opacity=p;c.style.transform=`translateY(${(1-p)*30}px)`});});};''' % json.dumps(tl)
    return f'<!doctype html><html><head><meta charset="utf-8">{CSS}</head><body><div class="wm">{LOGO.format(s=56)}NEXUS</div><div class="serie">{serie}</div>{sc}<script>{js}</script></body></html>', t0
def render(escenas, out_mp4, musica, trabajo, serie='LO QUE HACEN LAS GRANDES'):
    html, dur = pagina(escenas, serie)
    fr = os.path.join(trabajo, 'frames'); os.makedirs(fr, exist_ok=True)
    for f in os.listdir(fr): os.remove(os.path.join(fr, f))
    async def go():
        async with async_playwright() as pw:
            b = await pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
            pg = await b.new_page(viewport={'width':1080,'height':1920})
            await pg.set_content(html); await pg.wait_for_timeout(500)
            for i in range(int(dur*FPS)):
                await pg.evaluate(f'setT({i/FPS})')
                await pg.screenshot(path=f'{fr}/f{i:04d}.jpg', type='jpeg', quality=92)
            await b.close()
    asyncio.run(go())
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',f'{fr}/f%04d.jpg','-i',musica,
        '-filter_complex',f'[1:a]volume=0.8,afade=t=out:st={dur-2}:d=2,loudnorm=I=-16[a]','-map','0:v','-map','[a]',
        '-c:v','libx264','-preset','veryfast','-crf','23','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-shortest','-movflags','+faststart',out_mp4],check=True)
    return dur
