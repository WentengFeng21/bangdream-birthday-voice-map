import os, sys, json
from playwright.sync_api import sync_playwright
ROOT='/Users/kaede/WorkBuddy/2026-12-16-00-48-43'
SRC=os.path.join(ROOT,'share_src'); OUT=os.path.join(ROOT,'deliverables','分享图')
os.makedirs(OUT,exist_ok=True)
names={'01_magnet_vs_sea':'01_万磁王榜_vs_海王榜.png','02_social_vs_introvert':'02_社交榜_vs_内向榜.png','03_vocal_vs_band':'03_主唱社交力_vs_乐队平均社交力.png','04_most_vs_least':'04_各团最社牛_vs_最内向.png'}
with sync_playwright() as p:
    b=p.chromium.launch()
    pg=b.new_page(viewport={'width':1200,'height':1500},device_scale_factor=2)
    for k,fn in names.items():
        pg.goto('file://'+os.path.join(SRC,k+'.html'))
        pg.wait_for_timeout(400)
        info=pg.evaluate("""(()=>{
          const d=document.documentElement;
          const poster=document.querySelector('.poster');
          const over=[...document.querySelectorAll('.panel,.row,.fnote,h1,header,.top,.sub')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.className+':'+e.scrollWidth+'>'+e.clientWidth);
          const rows=[...document.querySelectorAll('.rows')].map(r=>({sw:r.scrollWidth,cw:r.clientWidth,sh:r.scrollHeight,ch:r.clientHeight}));
          const panels=[...document.querySelectorAll('.panel')].map(r=>({sh:r.scrollHeight,ch:r.clientHeight}));
          return {docW:d.scrollWidth, docH:d.scrollHeight, poster:[poster.scrollWidth,poster.scrollHeight], over, rows, panels};
        })()""")
        pg.screenshot(path=os.path.join(OUT,fn),full_page=False)
        print(k, json.dumps(info,ensure_ascii=False)[:600])
    b.close()
