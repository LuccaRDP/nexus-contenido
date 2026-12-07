"""Las 21 historias de la semana del 07/12/2026 (1080x1920, JPG). Uso: python3 historias_semana_2026-12-07.py <salida>
Contenido importante entre y=250 y y=1650 (zona segura de Instagram). Las de sticker dejan un hueco libre (.zona)."""
import asyncio, sys, os, base64
from playwright.async_api import async_playwright
O = sys.argv[1]
R = os.path.dirname(os.path.abspath(__file__)) + '/..'
def b64(p, mime='image/png'): return f'data:{mime};base64,' + base64.b64encode(open(os.path.join(R, p), 'rb').read()).decode()
LOGO='<svg width="{s}" height="{s}" viewBox="0 0 100 100" fill="none"><polygon points="50,5 89,27.5 89,72.5 50,95 11,72.5 11,27.5" fill="#161A1F" stroke="#E8B04B" stroke-width="3" stroke-linejoin="round"/><polygon points="50,15 80.3,32.5 80.3,67.5 50,85 19.7,67.5 19.7,32.5" stroke="#3A414B" stroke-width="1.5" stroke-linejoin="round"/><path d="M37 65 V35 L63 65 V35" stroke="#F4F5F7" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="37" cy="35" r="5" fill="#E8B04B" stroke="#161A1F" stroke-width="2"/><circle cx="63" cy="65" r="5" fill="#E8B04B" stroke="#161A1F" stroke-width="2"/></svg>'
CSS='''<style>html,body{margin:0}body{width:1080px;height:1920px;overflow:hidden;background:radial-gradient(ellipse at 50% 50%,#232A33 0%,#111418 66%);font-family:Inter;color:#F4F5F7;position:relative}
.wm{position:absolute;top:250px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:14px;font-family:'Barlow Condensed';font-weight:700;font-size:38px;letter-spacing:.22em}
.c{position:absolute;left:80px;right:80px;top:360px;bottom:270px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;gap:38px}
.h{font-family:'Barlow Condensed';font-weight:700;font-size:128px;line-height:.93}.h2{font-family:'Barlow Condensed';font-weight:700;font-size:104px;line-height:.95}
.am{color:#E8B04B}.p{font-size:46px;line-height:1.36;color:#C9CED6}.p strong{color:#F4F5F7}
.pill{background:#1C2128;border:2px solid #E8B04B;padding:16px 32px;border-radius:999px;font-size:38px;font-weight:600}
.cta{background:#E8B04B;color:#111418;font-weight:700;font-size:44px;padding:24px 42px;border-radius:999px}
.zona{width:100%;height:330px}.hint{font-size:40px;font-weight:600;color:#E8B04B}
.thumb{border-radius:28px;overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,.55);border:6px solid #2A3038}.thumb img{display:block;width:100%}
.list{display:flex;flex-direction:column;gap:20px;width:100%;text-align:left}.li{display:flex;gap:24px;align-items:center;background:#1E232A;border:2px solid #3A414B;border-radius:24px;padding:26px 30px;font-size:42px}
.li b{font-family:'Barlow Condensed';font-size:64px;color:#E8B04B;min-width:70px}
.tb{width:100%;border-collapse:collapse;font-size:46px}.tb td{padding:22px 10px;border-bottom:2px solid #2A3038}.tb td:last-child{text-align:right;font-family:'Barlow Condensed';font-weight:700;font-size:72px}
.paper{background:#F4F1E8;border-radius:24px;padding:50px 40px;width:100%;box-sizing:border-box;color:#1E232A;font-family:'Barlow Condensed';font-weight:600;transform:rotate(-1.5deg);box-shadow:0 30px 60px rgba(0,0,0,.5)}
.nodes{display:flex;justify-content:space-between;align-items:center}.nd{border:4px solid #1E232A;border-radius:14px;padding:18px 20px;font-size:44px}.ar{font-size:54px;color:#C0892E}
</style>'''
WM=f'<div class="wm">{LOGO.format(s=60)}NEXUS</div>'
def S(body): return CSS+WM+f'<div class="c">{body}</div>'
def zona(hint): return f'<div class="hint">{hint}</div><div class="zona"></div>'
c1 = b64('carruseles/2026-12-09_carrusel_errores-que-cuestan-plata/2026-12-09_carrusel_errores-que-cuestan-plata_01.png')
c2 = b64('carruseles/2026-12-11_carrusel_despues-de-firmar/2026-12-11_carrusel_despues-de-firmar_01.png')
rp = b64('portadas/2026-12-10_portada_cuenta-que-nadie-hace.jpg','image/jpeg')
H = {
# LUNES 7
'1_lunes_07/1_lun_semana-nueva': S('<div class="pill">Lunes · semana nueva</div><div class="h">Arrancamos la semana <span class="am">ordenando negocios</span> ☕</div><div class="list"><div class="li"><b>MIÉ</b>5 errores que te hacen perder plata</div><div class="li"><b>JUE</b>La cuenta que nadie hace</div><div class="li"><b>VIE</b>Cómo es un proyecto por dentro</div></div>'),
'1_lunes_07/2_lun_caja-preguntas': S('<div class="h2">¿Qué es lo que <span class="am">más tiempo</span> te come en tu negocio?</div><div class="p">Contanos. Con las respuestas armamos el contenido de las próximas semanas.</div>'+zona('Respondé acá 👇')),
'1_lunes_07/3_lun_quien-soy': S('<div style="opacity:.9">'+LOGO.format(s=170)+'</div><div class="h2">¿Todavía no <span class="am">nos conocés</span>?</div><div class="p">Soy <strong>Lucca</strong>: programador y técnico electromecánico. Analizo tu negocio y desarrollo <strong>el sistema que necesita</strong>.</div><div class="pill">Mirá el reel de presentación en el perfil 👆</div>'),
# MARTES 8
'2_martes_08/1_mar_encuesta-pedidos': S('<div class="h2">¿Dónde anotás <span class="am">tus pedidos</span>?</div><div class="p">Sin vergüenza, nadie te juzga 😅</div>'+zona('Votá 👇')),
'2_martes_08/2_mar_YA-PROGRAMADA-18h_respondé-un-numero': None,
'2_martes_08/3_mar_feriado': S('<div class="pill">Feriado ☀️</div><div class="h2">Pregunta para pensar con el mate</div><div class="h" style="font-size:112px">¿Qué tarea repetís <span class="am">todos los días</span> que podría hacerse sola?</div><div class="p">Esa tarea es el primer lugar donde un sistema te devuelve tiempo.</div>'),
# MIÉRCOLES 9
'3_miercoles_09/1_mie_nuevo-carrusel': S(f'<div class="pill">Nuevo en el perfil</div><div class="thumb" style="width:640px"><img src="{c1}"></div><div class="h2" style="font-size:84px">¿Cuál de los 5 errores <span class="am">te pasa a vos</span>?</div><div class="hint">Deslizá el carrusel en el perfil 👆</div>'),
'3_miercoles_09/2_mie_slider-errores': S('<div class="h2">¿Cuántos de los <span class="am">5 errores</span> cometés?</div><div class="p">Pedidos en el chat · ganancia a ciegas · stock de memoria · todo pasa por vos · clientes olvidados</div>'+zona('Mové el slider 👇')),
'3_miercoles_09/3_mie_detras-de-escena': S('<div class="pill">Detrás de escena</div><div class="h2">Así empieza un sistema: <span class="am">en papel</span></div><div class="paper"><div style="font-size:40px;margin-bottom:30px;color:#6B7280">cómo circula un pedido</div><div class="nodes"><div class="nd">Mensaje</div><div class="ar">→</div><div class="nd">Pedido</div><div class="ar">→</div><div class="nd">Stock</div></div><div style="text-align:center;font-size:54px;color:#C0892E;margin:16px 0">↓</div><div class="nodes" style="justify-content:center;gap:30px"><div class="nd">Cobro</div><div class="ar">→</div><div class="nd">Ganancia del mes</div></div></div><div class="p">Antes de programar, entendemos <strong>cómo trabaja tu negocio</strong>.</div>'),
# JUEVES 10
'4_jueves_10/1_jue_nuevo-reel': S(f'<div class="pill">Reel nuevo</div><div class="thumb" style="width:500px"><img src="{rp}"></div><div class="hint">Miralo en el perfil 👆</div>'),
'4_jueves_10/2_jue_busca-tu-numero': S('<div class="h2">Buscá <span class="am">tu número</span></div><div class="p">Mensajes repetidos por día → horas por mes (3 min cada uno, 26 días)</div><table class="tb"><tr><td>10 por día</td><td>13 h</td></tr><tr><td>20 por día</td><td>26 h</td></tr><tr><td>30 por día</td><td>39 h</td></tr><tr><td>40 por día</td><td class="am">52 h</td></tr><tr><td>60 por día</td><td class="am">78 h</td></tr></table>'),
'4_jueves_10/3_jue_hiciste-la-cuenta': S('<div class="h">¿Hiciste <span class="am">la cuenta</span> con tu negocio?</div><div class="p">Escribinos <strong>SISTEMA</strong> por mensaje directo y la hacemos juntos, con tus números reales.</div><div class="cta">Escribinos · @nexus_tuc</div>'),
# VIERNES 11
'5_viernes_11/1_vie_nuevo-carrusel': S(f'<div class="pill">Nuevo en el perfil</div><div class="thumb" style="width:640px"><img src="{c2}"></div><div class="h2" style="font-size:84px">Los <span class="am">7 pasos</span> de un proyecto a medida</div><div class="hint">Guardalo para cuando te toque 👆</div>'),
'5_viernes_11/2_vie_quiz-pasos': S('<div class="h2">¿Qué paso es el que <span class="am">más se saltean</span> en un proyecto?</div><div class="p">Adiviná. Mañana te contamos por qué importa tanto.</div>'+zona('Elegí 👇')),
'5_viernes_11/3_vie_del-taller-al-codigo': S('<div class="pill">Del taller al código</div><div class="h">Antes de programar, <span class="am">arreglaba máquinas</span>.</div><div class="p">Cuando una máquina falla no se adivina: se busca la causa. Con los negocios hago lo mismo, antes de escribir <strong>una sola línea de código</strong>.</div>'),
# SÁBADO 12
'6_sabado_13/1_sab_YA-PROGRAMADA-11h_dato-pedidos': None,
'6_sabado_12/2_sab_respuesta-quiz': S('<div class="pill">Respuesta del quiz</div><div class="h2">El paso que más se saltean: <span class="am">las pruebas</span></div><div class="p">Probar el sistema con <strong>tus datos reales</strong>, unos días en paralelo a como trabajás hoy, es lo que evita sorpresas el día que arrancás.</div><div class="p">Nosotros no lo salteamos nunca.</div>'),
'6_sabado_12/3_sab_finde': S('<div class="pill">Sábado en Yerba Buena 🌄</div><div class="h2">¿Vos también <span class="am">trabajás los sábados</span>?</div><div class="p">Si tu negocio no puede funcionar sin vos un sábado, hay algo para ordenar.</div>'+zona('Votá 👇')),
# DOMINGO 13
'7_domingo_13/1_dom_resumen': S('<div class="pill">Resumen de la semana</div><div class="h2">Por si te lo <span class="am">perdiste</span></div><div class="list"><div class="li"><b>01</b>5 errores que te hacen perder plata</div><div class="li"><b>02</b>39 horas por mes contestando lo mismo</div><div class="li"><b>03</b>Los 7 pasos de un proyecto a medida</div></div><div class="hint">Están todos en el perfil 👆</div>'),
'7_domingo_13/2_dom_encuesta-tema': S('<div class="h2">¿Qué querés ver <span class="am">la semana que viene</span>?</div><div class="p">Vos elegís el tema.</div>'+zona('Votá 👇')),
'7_domingo_13/3_dom_cta': S('<div>'+LOGO.format(s=180)+'</div><div class="h">¿Tenés un negocio y querés <span class="am">ordenarlo</span>?</div><div class="p">Analizamos cómo trabajás y te proponemos solo lo que te sirve.</div><div class="cta">Escribinos por mensaje directo</div><div class="p" style="font-size:38px">@nexus_tuc · Tucumán</div>'),
}
COPY = {'2_martes_08/2_mar_YA-PROGRAMADA-18h_respondé-un-numero':'historias/2026-12-08_historia_encuesta-mensajes.png',
        '6_sabado_13/1_sab_YA-PROGRAMADA-11h_dato-pedidos':'historias/2026-12-12_historia_dato-pedidos.png'}
async def main():
    from PIL import Image
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width':1080,'height':1920})
        for k, h in H.items():
            k2 = k.replace('6_sabado_13', '6_sabado_12')
            out = os.path.join(O, k2 + '.jpg'); os.makedirs(os.path.dirname(out), exist_ok=True)
            if h is None:
                Image.open(os.path.join(R, COPY[k])).convert('RGB').save(out, quality=90); continue
            await pg.set_content('<!doctype html><html><head><meta charset="utf-8"></head><body>'+h+'</body></html>'); await pg.wait_for_timeout(250)
            if await pg.evaluate('(()=>{const c=document.querySelector(".c");return c.scrollHeight>c.clientHeight+2})()'): print('OVERFLOW', k2)
            await pg.screenshot(path=out, type='jpeg', quality=90)
        await b.close()
asyncio.run(main())
