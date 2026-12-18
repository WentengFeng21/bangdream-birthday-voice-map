import asyncio, sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':1500,'height':1020}, device_scale_factor=1)
        errs=[]
        pg.on('console', lambda m: errs.append(m.type+': '+m.text) if m.type in ('error','warning') else None)
        pg.on('pageerror', lambda e: errs.append('PAGEERROR: '+str(e)))
        await pg.goto('file:///Users/kaede/WorkBuddy/2026-12-16-00-48-43/deliverables/%E8%A7%92%E8%89%B2%E7%94%9F%E6%97%A5%E7%A5%9D%E7%A6%8F%E5%85%B3%E7%B3%BB%E4%BA%91%E5%9B%BE.html')
        await pg.wait_for_timeout(4500)
        await pg.screenshot(path='media/frames_test/shot_top.png')
        info=await pg.evaluate("(()=>{const n=[...document.querySelectorAll('.node')].map(g=>{const r=g.getBoundingClientRect();return {id:g.dataset.id,x:Math.round(r.x),y:Math.round(r.y),w:Math.round(r.width)}});return {nodes:n.slice(0,5), stats:document.getElementById('stats').innerText, panel:document.getElementById('panel').innerText.slice(0,300)}})()")
        print(info)
        print('ERRORS',errs[:10])
        await b.close()
asyncio.run(main())
