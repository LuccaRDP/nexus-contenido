import asyncio
TAP_JS = """([x,y])=>{const d=document.createElement('div');d.style.cssText=`position:fixed;left:${x-22}px;top:${y-22}px;width:44px;height:44px;border-radius:50%;background:rgba(232,176,75,.55);border:3px solid #E8B04B;z-index:2147483647;pointer-events:none;transition:transform .5s ease,opacity .5s ease;transform:scale(.6)`;document.body.appendChild(d);requestAnimationFrame(()=>{d.style.transform='scale(1.3)';d.style.opacity='0'});setTimeout(()=>d.remove(),700)}"""
async def tap(pg, loc, wait=550):
    await loc.scroll_into_view_if_needed()
    await pg.wait_for_timeout(250)
    bb = await loc.bounding_box()
    x, y = bb['x']+bb['width']/2, bb['y']+bb['height']/2
    await pg.evaluate(TAP_JS, [x, y])
    await pg.wait_for_timeout(300)
    await loc.click()
    await pg.wait_for_timeout(wait)
async def smooth_scroll(pg, dy, steps=25, pause=16):
    for _ in range(steps):
        await pg.mouse.wheel(0, dy/steps)
        await pg.wait_for_timeout(pause)
async def slow_type(pg, loc, text, delay=55):
    await loc.click(); await loc.press_sequentially(text, delay=delay)

import base64, os, json
class Recorder:
    """Graba la pantalla con el protocolo de Chrome a resolución de dispositivo."""
    def __init__(self, pg, ctx, outdir, w=780, h=1400):
        self.pg, self.ctx, self.outdir, self.w, self.h = pg, ctx, outdir, w, h
        os.makedirs(outdir, exist_ok=True); self.frames=[]; self.n=0
    async def start(self):
        self.cdp = await self.ctx.new_cdp_session(self.pg)
        async def on_frame(p):
            self.n += 1
            path=f"{self.outdir}/f{self.n:05d}.jpg"
            with open(path,'wb') as f: f.write(base64.b64decode(p['data']))
            self.frames.append((path, p['metadata']['timestamp']))
            try: await self.cdp.send('Page.screencastFrameAck', {'sessionId': p['sessionId']})
            except Exception: pass
        self.cdp.on('Page.screencastFrame', lambda p: asyncio.ensure_future(on_frame(p)))
        await self.cdp.send('Page.startScreencast', {'format':'jpeg','quality':92,'maxWidth':self.w,'maxHeight':self.h,'everyNthFrame':1})
    async def stop(self):
        await self.pg.wait_for_timeout(300)
        await self.cdp.send('Page.stopScreencast')
        await self.pg.wait_for_timeout(300)
        fr = sorted(self.frames, key=lambda x: x[1])
        lines=[]
        for i,(p,t) in enumerate(fr):
            d = (fr[i+1][1]-t) if i+1<len(fr) else 0.5
            lines.append(f"file '{p}'\nduration {max(d,0.001):.4f}")
        lines.append(f"file '{fr[-1][0]}'")
        open(f"{self.outdir}/list.txt",'w').write("\n".join(lines))
        return f"{self.outdir}/list.txt"
async def scroll_by(pg, dy, ms=700):
    await pg.evaluate("([dy,ms])=>new Promise(r=>{const s=window.scrollY,t0=performance.now();function f(t){const k=Math.min(1,(t-t0)/ms);const e=k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2;window.scrollTo(0,s+dy*e);if(k<1)requestAnimationFrame(f);else r()}requestAnimationFrame(f)})", [dy, ms])
async def scroll_to_el(pg, loc, offset=120, ms=700):
    bb = await loc.bounding_box()
    await scroll_by(pg, bb['y']-offset, ms)
