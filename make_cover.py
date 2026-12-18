# -*- coding: utf-8 -*-
import os
ROOT = os.path.dirname(os.path.abspath(__file__))
HTML = r'''<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><style>
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#05070f}
.cover{position:relative;width:1200px;height:1500px;overflow:hidden;color:#f2f5ff;
  font-family:"SF Pro Display","PingFang SC","Hiragino Sans GB","Noto Sans SC","Microsoft YaHei",sans-serif;
  -webkit-font-smoothing:antialiased;display:flex;flex-direction:column;align-items:center;justify-content:center;
  background:
    radial-gradient(760px 620px at 18% 16%,rgba(255,122,162,.30),transparent 62%),
    radial-gradient(820px 700px at 86% 22%,rgba(88,130,255,.28),transparent 64%),
    radial-gradient(760px 640px at 50% 92%,rgba(170,110,255,.26),transparent 62%),
    radial-gradient(520px 420px at 12% 86%,rgba(88,224,194,.16),transparent 64%),
    linear-gradient(160deg,#0d122b 0%,#070a18 54%,#0a0d20 100%);}
.grid{position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.08) 1.1px,transparent 1.2px);background-size:30px 30px;
  -webkit-mask-image:radial-gradient(80% 68% at 50% 46%,#000 10%,transparent 76%);mask-image:radial-gradient(80% 68% at 50% 46%,#000 10%,transparent 76%)}
.ring{position:absolute;border-radius:50%;border:1px solid rgba(255,255,255,.07)}
.noise{position:absolute;inset:0;opacity:.05;mix-blend-mode:overlay;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='160' height='160'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/></filter><rect width='100%25' height='100%25' filter='url(%23n)'/></svg>")}
.bokeh{position:absolute;border-radius:50%;filter:blur(2px);opacity:.75}
.wrap{position:relative;z-index:2;text-align:center;padding:0 60px;width:100%}
.kicker{display:inline-flex;align-items:center;gap:12px;font-size:19px;font-weight:800;letter-spacing:.26em;color:#b6c3e8;
  font-family:"SF Pro Display","Avenir Next",sans-serif;padding:11px 24px;border-radius:999px;border:1px solid rgba(255,255,255,.14);background:rgba(255,255,255,.05);margin-bottom:46px}
.kicker i{width:10px;height:10px;border-radius:50%;background:linear-gradient(135deg,#ff8fb1,#8f7dff);box-shadow:0 0 14px rgba(255,143,177,.9)}
.brand{font-family:"SF Pro Display","Avenir Next","Helvetica Neue",sans-serif;font-style:italic;font-weight:900;letter-spacing:-.02em;
  font-size:112px;line-height:1;white-space:nowrap;
  background:linear-gradient(96deg,#ff8fb1 0%,#ffb35c 30%,#ffe47a 46%,#58e0c2 64%,#6a8dff 84%,#b07cff 100%);
  -webkit-background-clip:text;background-clip:text;color:transparent;
  filter:drop-shadow(0 0 34px rgba(255,143,177,.28)) drop-shadow(0 10px 30px rgba(0,0,0,.35));}
.spark{display:inline-block;vertical-align:top;margin-top:-6px;margin-left:8px;font-size:74px;
  background:linear-gradient(180deg,#fff3b0,#ffb35c);-webkit-background-clip:text;background-clip:text;color:transparent;
  transform:rotate(10deg);filter:drop-shadow(0 0 18px rgba(255,214,120,.55))}
.q{font-size:124px;font-weight:900;line-height:1.18;letter-spacing:.01em;margin-top:34px;white-space:nowrap}
.q .l1{display:block;color:#f4f7ff;text-shadow:0 6px 30px rgba(0,0,0,.4)}
.q .l2{display:block;margin-top:6px;
  background:linear-gradient(94deg,#ff7aa2 0%,#ff9f6b 34%,#ffd76a 55%,#5ee6c8 78%,#7d9bff 100%);
  -webkit-background-clip:text;background-clip:text;color:transparent;
  filter:drop-shadow(0 0 30px rgba(255,122,162,.28))}
.q .bang{background:linear-gradient(180deg,#ffffff,#9fb4ff);-webkit-background-clip:text;background-clip:text;color:transparent;font-family:"SF Pro Display",sans-serif;letter-spacing:-.24em}
.sub{margin-top:44px;font-size:24px;letter-spacing:.22em;color:#aab7dc;font-weight:700}
.sub b{color:#fff;font-weight:800}
.line{margin:34px auto 0;width:170px;height:4px;border-radius:4px;background:linear-gradient(90deg,#ff8fb1,#ffcf5c,#58e0c2,#8f8bff);
  box-shadow:0 0 22px rgba(255,143,177,.5)}
.dots{position:absolute;left:0;right:0;bottom:74px;display:flex;justify-content:center;gap:14px;z-index:2}
.dots span{width:14px;height:14px;border-radius:50%}
.foot{position:absolute;left:0;right:0;bottom:42px;text-align:center;font-size:13px;letter-spacing:.2em;color:#5f6d95;z-index:2}
</style></head><body><div class="cover">
  <div class="grid"></div>
  <div class="ring" style="width:780px;height:780px;top:-320px;left:-260px"></div>
  <div class="ring" style="width:980px;height:980px;bottom:-460px;right:-360px"></div>
  <div class="ring" style="width:520px;height:520px;bottom:60px;left:-240px"></div>
  <div class="noise"></div>
  <!-- bokeh confetti -->
  <div class="bokeh" style="width:16px;height:16px;background:#ff8fb1;top:210px;left:150px;box-shadow:0 0 22px #ff8fb1"></div>
  <div class="bokeh" style="width:10px;height:10px;background:#ffcf5c;top:330px;left:1010px;box-shadow:0 0 18px #ffcf5c"></div>
  <div class="bokeh" style="width:12px;height:12px;background:#58e0c2;top:520px;left:120px;box-shadow:0 0 18px #58e0c2"></div>
  <div class="bokeh" style="width:18px;height:18px;background:#8f8bff;top:640px;left:1060px;box-shadow:0 0 24px #8f8bff"></div>
  <div class="bokeh" style="width:8px;height:8px;background:#ffe47a;top:940px;left:170px;box-shadow:0 0 16px #ffe47a"></div>
  <div class="bokeh" style="width:14px;height:14px;background:#ff7a59;top:1080px;left:980px;box-shadow:0 0 20px #ff7a59"></div>
  <div class="bokeh" style="width:9px;height:9px;background:#6a8dff;top:1180px;left:260px;box-shadow:0 0 16px #6a8dff"></div>
  <div class="bokeh" style="width:11px;height:11px;background:#a3e635;top:270px;left:760px;box-shadow:0 0 16px #a3e635"></div>
  <div class="wrap">
    <div class="kicker"><i></i>BIRTHDAY VOICE NETWORK · 2026</div>
    <div class="brand">BanG Dream!<span class="spark">✦</span></div>
    <div class="q">
      <span class="l1">谁是生日祝福</span>
      <span class="l2">臭dd<span class="bang">？！</span></span>
    </div>
    <div class="line"></div>
    <div class="sub"><b>8</b> 支乐队 · <b>40</b> 位角色 · <b>461</b> 条生日祝福语音</div>
  </div>
  <div class="dots">
    <span style="background:#ff8fb1;box-shadow:0 0 12px #ff8fb1"></span>
    <span style="background:#ff7a59;box-shadow:0 0 12px #ff7a59"></span>
    <span style="background:#6a8dff;box-shadow:0 0 12px #6a8dff"></span>
    <span style="background:#ffcf5c;box-shadow:0 0 12px #ffcf5c"></span>
    <span style="background:#58e0c2;box-shadow:0 0 12px #58e0c2"></span>
    <span style="background:#4fc3f7;box-shadow:0 0 12px #4fc3f7"></span>
    <span style="background:#b07cff;box-shadow:0 0 12px #b07cff"></span>
    <span style="background:#a3e635;box-shadow:0 0 12px #a3e635"></span>
  </div>
  <div class="foot">BANGBANG DREAM! · 生日祝福语音关系图 · 数据盘点</div>
</div></body></html>'''
os.makedirs(os.path.join(ROOT, 'share_src'), exist_ok=True)
open(os.path.join(ROOT, 'share_src', '00_cover.html'), 'w', encoding='utf-8').write(HTML)
from playwright.sync_api import sync_playwright
OUT = os.path.join(ROOT, 'deliverables', '分享图')
os.makedirs(OUT, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': 1200, 'height': 1500}, device_scale_factor=2)
    pg.goto('file://' + os.path.join(ROOT, 'share_src', '00_cover.html'))
    pg.wait_for_timeout(400)
    info = pg.evaluate("""(()=>{const els=[...document.querySelectorAll('.brand,.q,.q .l1,.q .l2,.sub,.kicker')];return {docW:document.documentElement.scrollWidth,docH:document.documentElement.scrollHeight,boxes:els.map(e=>{const r=e.getBoundingClientRect();return [e.className,Math.round(r.left),Math.round(r.right),Math.round(r.top),Math.round(r.bottom),e.scrollWidth,e.clientWidth]})}})()""")
    pg.screenshot(path=os.path.join(OUT, '00_封面.png'))
    print(info)
    b.close()
