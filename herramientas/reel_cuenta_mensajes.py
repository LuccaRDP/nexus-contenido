"""Reel animado 'La cuenta que nadie hace' (1080x1920, 30 fps). Renderiza cuadros con Playwright y arma el MP4 con ffmpeg.
Uso: python3 reel_cuenta_mensajes.py <carpeta_trabajo> <salida.mp4> <musica.wav>"""
import asyncio, sys, os, subprocess
from playwright.async_api import async_playwright
WORK, OUTMP4, MUS = sys.argv[1], sys.argv[2], sys.argv[3]
FPS, DUR = 30, 33.0
LOGO='<svg width="{s}" height="{s}" viewBox="0 0 100 100" fill="none"><polygon points="50,5 89,27.5 89,72.5 50,95 11,72.5 11,27.5" fill="#161A1F" stroke="#E8B04B" stroke-width="3" stroke-linejoin="round"/><polygon points="50,15 80.3,32.5 80.3,67.5 50,85 19.7,67.5 19.7,32.5" stroke="#3A414B" stroke-width="1.5" stroke-linejoin="round"/><path d="M37 65 V35 L63 65 V35" stroke="#F4F5F7" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="37" cy="35" r="5" fill="#E8B04B" stroke="#161A1F" stroke-width="2"/><circle cx="63" cy="65" r="5" fill="#E8B04B" stroke="#161A1F" stroke-width="2"/></svg>'
BUBBLES=[('¿precio?',100,300),('¿tenés stock?',560,360),('hola, info',180,470),('¿hasta qué hora abren?',430,520),('¿hacen envíos?',90,1390),('¿precio? 🙏',640,1430),('¿aceptan transferencia?',150,1530),('¿sigue disponible?',520,1600)]
bub=''.join(f'<div class="bb" id="b{i}" style="left:{x}px;top:{y}px">{t}</div>' for i,(t,x,y) in enumerate(BUBBLES))
HTML=f'''<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0}}body{{width:1080px;height:1920px;overflow:hidden;background:radial-gradient(ellipse at 50% 55%,#1D232B 0%,#111418 65%);font-family:Inter;color:#F4F5F7;position:relative}}
.wm{{position:absolute;top:120px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:14px;font-family:'Barlow Condensed';font-weight:700;font-size:36px;letter-spacing:.22em}}
.sc{{z-index:1;position:absolute;left:80px;right:80px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;opacity:0}}
.h{{font-family:'Barlow Condensed';font-weight:700;font-size:150px;line-height:.92}}.h2{{font-family:'Barlow Condensed';font-weight:700;font-size:120px;line-height:.95}}
.am{{color:#E8B04B}}.g{{color:#9AA3AE}}
.p{{font-size:50px;line-height:1.35;color:#C9CED6;margin-top:34px}}
.lab{{font-size:34px;font-weight:600;letter-spacing:.18em;color:#E8B04B;margin-bottom:30px}}
.bb{{position:absolute;z-index:0;background:#1E232A;border:2px solid #3A414B;border-radius:34px 34px 34px 8px;padding:22px 34px;font-size:42px;white-space:nowrap;opacity:0}}
.eq{{display:flex;flex-direction:column;gap:22px;width:100%}}
.ln{{display:flex;justify-content:space-between;align-items:baseline;border-bottom:3px solid #2A3038;padding:16px 0;opacity:0}}
.ln span{{font-size:48px;color:#C9CED6;text-align:left}}.ln b{{font-family:'Barlow Condensed';font-size:110px}}
.res{{margin-top:36px;background:#E8B04B;color:#111418;border-radius:30px;padding:30px 40px;width:100%;box-sizing:border-box;opacity:0}}
.res .k{{font-size:34px;font-weight:700;letter-spacing:.14em}}.res .v{{font-family:'Barlow Condensed';font-weight:700;font-size:170px;line-height:.95}}
.week{{display:flex;gap:18px;margin-top:50px}}.day{{width:150px;height:260px;border-radius:22px;background:#1E232A;border:3px solid #3A414B;position:relative;overflow:hidden}}
.day i{{position:absolute;left:0;right:0;bottom:0;height:0;background:#E8B04B}}.dw{{display:flex;flex-direction:column;align-items:center;gap:14px}}.dw em{{font-style:normal;font-weight:700;font-size:40px;color:#9AA3AE}}
.cta{{background:#E8B04B;color:#111418;font-weight:700;font-size:54px;padding:30px 50px;border-radius:999px;margin-top:50px}}
</style></head><body>
<div class="wm">{LOGO.format(s=58)}NEXUS</div>
{bub}
<div class="sc" id="s0"><div class="h">¿Cuánto te cuesta contestar <span class="am">“¿precio?”</span></div><div class="p">todo el día?</div></div>
<div class="sc" id="s1"><div class="lab">LA CUENTA QUE NADIE HACE</div><div class="eq">
 <div class="ln" id="l0"><span>Mensajes repetidos<br>por día</span><b id="n0">0</b></div>
 <div class="ln" id="l1"><span>Minutos que te lleva<br>cada uno</span><b>× 3</b></div>
 <div class="ln" id="l2"><span>Días que trabajás<br>por mes</span><b>× 26</b></div></div>
 <div class="res" id="r0"><div class="k">TIEMPO POR MES</div><div class="v"><span id="n1">0</span> horas</div></div></div>
<div class="sc" id="s2"><div class="h2">Es una <span class="am">semana laboral</span> entera…</div><div class="week">{''.join(f'<div class="dw"><div class="day"><i id="d{k}"></i></div><em>{d}</em></div>' for k,d in enumerate('LMMJV'))}</div><div class="p">…respondiendo lo mismo.</div></div>
<div class="sc" id="s3"><div class="h2">Un sistema responde <span class="am">lo repetido</span>.</div><div class="h2" style="margin-top:30px">Vos <span class="am">cerrás la venta</span>.</div><div class="p">Precios, stock, horarios y medios de pago, contestados al instante. A cualquier hora.</div></div>
<div class="sc" id="s4">{LOGO.format(s=190)}<div class="h2" style="margin-top:40px">Analizamos tu negocio y desarrollamos <span class="am">el sistema que necesita</span>.</div><div class="cta">Comentá SISTEMA</div><div class="p" style="margin-top:30px">@nexus_tuc · Tucumán</div></div>
<script>
const cl=(x)=>Math.max(0,Math.min(1,x)), e=(x)=>1-Math.pow(1-cl(x),3);
function fade(t,a,b,f=.35){{return Math.min(e((t-a)/f), 1-e((t-b)/f))}}
function S(id,o,dy=0,sc=1){{const el=document.getElementById(id);el.style.opacity=o;el.style.transform=`translateY(${{dy}}px) scale(${{sc}})`}}
window.setT=function(t){{
 // escena 0: gancho con burbujas (0-5.2)
 for(let i=0;i<{len(BUBBLES)};i++){{const a=.15+i*.42;const o=fade(t,a,5.0,.25);S('b'+i,o*.9,(1-e((t-a)/.3))*40,.85+.15*e((t-a)/.3))}}
 S('s0',fade(t,.3,4.9),(1-e((t-.3)/.5))*60);
 // escena 1: la cuenta (5.2-17)
 const s1=fade(t,5.2,16.8);S('s1',s1);
 S('l0',e((t-5.6)/.4),(1-e((t-5.6)/.4))*30);document.getElementById('n0').textContent=Math.round(30*e((t-5.9)/1.6));
 S('l1',e((t-8.6)/.4),(1-e((t-8.6)/.4))*30);
 S('l2',e((t-10.6)/.4),(1-e((t-10.6)/.4))*30);
 S('r0',e((t-12.6)/.4),(1-e((t-12.6)/.4))*30);document.getElementById('n1').textContent=Math.round(39*e((t-12.8)/2.0));
 // escena 2: semana (17-22.6)
 S('s2',fade(t,17,22.4),(1-e((t-17)/.5))*50);
 for(let k=0;k<5;k++)document.getElementById('d'+k).style.height=(100*e((t-17.8-k*.55)/.5))+'%';
 // escena 3: solución (22.6-28)
 S('s3',fade(t,22.6,27.8),(1-e((t-22.6)/.5))*50);
 // escena 4: cierre (28-33)
 S('s4',fade(t,28,99),(1-e((t-28)/.5))*50,.94+.06*e((t-28)/.6));
}};
</script></body></html>'''
async def main():
    fr=os.path.join(WORK,'frames'); os.makedirs(fr,exist_ok=True)
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.set_content(HTML); await pg.wait_for_timeout(500)
        n=int(DUR*FPS)
        for i in range(n):
            await pg.evaluate(f'setT({i/FPS})')
            await pg.screenshot(path=f'{fr}/f{i:04d}.jpg',type='jpeg',quality=92)
        await b.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',f'{fr}/f%04d.jpg','-i',MUS,
        '-filter_complex','[1:a]volume=0.8,afade=t=out:st=31:d=2,loudnorm=I=-16[a]','-map','0:v','-map','[a]',
        '-c:v','libx264','-preset','veryfast','-crf','23','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-shortest','-movflags','+faststart',OUTMP4],check=True)
asyncio.run(main())
