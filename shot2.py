import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':1500,'height':1020})
        errs=[]
        pg.on('pageerror', lambda e: errs.append('PAGEERROR: '+str(e)))
        await pg.goto('file:///Users/kaede/WorkBuddy/2026-12-16-00-48-43/deliverables/%E8%A7%92%E8%89%B2%E7%94%9F%E6%97%A5%E7%A5%9D%E7%A6%8F%E5%85%B3%E7%B3%BB%E4%BA%91%E5%9B%BE.html')
        await pg.wait_for_timeout(3500)
        await pg.locator('g.node[data-id="户山香澄"] circle.core').click(force=True)
        await pg.wait_for_timeout(600)
        await pg.screenshot(path='media/frames_test/shot_sel.png')
        txt=await pg.evaluate("document.getElementById('panel').innerText")
        print(txt[:900])
        print('---ERR',errs)
        await b.close()
asyncio.run(main())
