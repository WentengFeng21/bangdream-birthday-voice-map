import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1500,'height':1020})
        logs=[]
        pg.on('console', lambda m: logs.append(m.text))
        pg.on('pageerror', lambda e: logs.append('ERR '+str(e)))
        await pg.goto('file:///Users/kaede/WorkBuddy/2026-12-16-00-48-43/deliverables/%E8%A7%92%E8%89%B2%E7%94%9F%E6%97%A5%E7%A5%9D%E7%A6%8F%E5%85%B3%E7%B3%BB%E4%BA%91%E5%9B%BE.html')
        await pg.wait_for_timeout(3000)
        await pg.evaluate("""()=>{['pointerdown','pointermove','pointerup','click','mousedown','mouseup'].forEach(t=>document.getElementById('graph').addEventListener(t,e=>console.log(t, e.target.tagName, e.target.getAttribute&&e.target.getAttribute('class')),true));}""")
        box=await pg.evaluate("""()=>{const c=document.querySelector('g.node[data-id="户山香澄"] circle.core'); const r=c.getBoundingClientRect(); return {x:r.x+r.width/2,y:r.y+r.height/2,w:r.width};}""")
        print('circle bbox',box)
        await pg.mouse.click(box['x'], box['y'])
        await pg.wait_for_timeout(500)
        print('\n'.join(logs[-20:]))
        print('PANEL:', (await pg.evaluate("document.getElementById('panel').innerText"))[:120].replace('\n',' | '))
        await b.close()
asyncio.run(main())
