import asyncio
from playwright.async_api import async_playwright
URL='file:///Users/kaede/WorkBuddy/2026-12-16-00-48-43/deliverables/%E8%A7%92%E8%89%B2%E7%94%9F%E6%97%A5%E7%A5%9D%E7%A6%8F%E5%85%B3%E7%B3%BB%E4%BA%91%E5%9B%BE.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1500,'height':1020})
        logs=[]; pg.on('pageerror', lambda e: logs.append('ERR '+str(e)))
        await pg.goto(URL); await pg.wait_for_timeout(3200)
        # 1 missing-birthday character 高松灯
        await pg.evaluate("document.querySelector('g.node[data-id=\"高松灯\"] circle.core').dispatchEvent(new MouseEvent('click',{bubbles:true}))")
        await pg.wait_for_timeout(400)
        print('== 高松灯 panel ==\n', (await pg.evaluate("document.getElementById('panel').innerText"))[:520].replace('\n',' | '))
        await pg.screenshot(path='media/frames_test/shot_tomori.png')
        # 2 no-data 丰川祥子
        await pg.evaluate("document.querySelector('g.node[data-id=\"丰川祥子\"] circle.core').dispatchEvent(new MouseEvent('click',{bubbles:true}))")
        await pg.wait_for_timeout(400)
        print('== 祥子 panel ==\n', (await pg.evaluate("document.getElementById('panel').innerText"))[:330].replace('\n',' | '))
        # close
        await pg.click('#pclose'); await pg.wait_for_timeout(200)
        # 3 onlyBi
        await pg.check('#onlyBi'); await pg.wait_for_timeout(300)
        await pg.screenshot(path='media/frames_test/shot_onlybi.png')
        await pg.uncheck('#onlyBi')
        # 4 band chip Morfonica
        await pg.click('.chip[data-band="Morfonica"]'); await pg.wait_for_timeout(300)
        await pg.screenshot(path='media/frames_test/shot_morfonica.png')
        await pg.click('.chip[data-band="Morfonica"]')
        # 5 search
        await pg.fill('#search','LOCK'); await pg.wait_for_timeout(250)
        print('suggest:', (await pg.evaluate("document.getElementById('suggest').innerText")).replace('\n',' / '))
        await pg.press('#search','Enter'); await pg.wait_for_timeout(350)
        print('after search:', (await pg.evaluate("document.getElementById('panel').innerText"))[:180].replace('\n',' | '))
        # 6 tabs
        await pg.click('.tab[data-t="t-missing"]'); await pg.wait_for_timeout(200)
        await pg.locator('#t-missing').scroll_into_view_if_needed(); await pg.wait_for_timeout(200)
        await pg.screenshot(path='media/frames_test/shot_missing.png')
        await pg.click('.tab[data-t="t-sources"]'); await pg.wait_for_timeout(200)
        await pg.screenshot(path='media/frames_test/shot_sources.png')
        await pg.click('.tab[data-t="t-method"]'); await pg.wait_for_timeout(200)
        await pg.screenshot(path='media/frames_test/shot_method.png')
        print('LOGS',logs)
        await b.close()
asyncio.run(main())
