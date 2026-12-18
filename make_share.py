# -*- coding: utf-8 -*-
"""Generate 4 shareable ranking posters from data/web_data.json."""
import json, os, html
from collections import defaultdict

ROOT = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(ROOT, 'data/web_data.json')))
chars, stats, bands, pairs, rows = D['chars'], D['stats'], D['bands'], D['pairs'], D['rows']

BAND_ORDER = [b['name'] for b in bands]
BAND_OF = {c['name']: c['band'] for c in chars}
ALIAS = {c['name']: c['alias'] for c in chars if c.get('alias')}
COLOR = {
    "Poppin'Party": "#ff8fb1", "Afterglow": "#ff7a59", "Roselia": "#6a8dff",
    "Hello, Happy World!": "#ffcf5c", "Pastel*Palettes": "#58e0c2", "Morfonica": "#4fc3f7",
    "RAISE A SUILEN": "#b07cff", "MyGO!!!!!": "#a3e635",
}
SHORT = {
    "Poppin'Party": "PPP", "Afterglow": "AG", "Roselia": "RSL", "Hello, Happy World!": "HHW",
    "Pastel*Palettes": "PSP", "Morfonica": "MFC", "RAISE A SUILEN": "RAS", "MyGO!!!!!": "MyGO",
}
SHORT_PILL = {
    "Poppin'Party": "PPP", "Afterglow": "Afterglow", "Roselia": "Roselia", "Hello, Happy World!": "HHW",
    "Pastel*Palettes": "PasPale", "Morfonica": "Morfonica", "RAISE A SUILEN": "RAS", "MyGO!!!!!": "MyGO",
}
VOCAL = ['户山香澄', '美竹兰', '凑友希那', '弦卷心', '丸山彩', '仓田真白', '和奏瑞依', '高松灯']

adj = defaultdict(set)
for p in pairs:
    adj[p['a']].add(p['b']); adj[p['b']].add(p['a'])
M = {}
for c, s in stats.items():
    ext = sorted(x for x in adj[c] if BAND_OF[x] != BAND_OF[c])
    nb = {BAND_OF[x] for x in adj[c]}
    extb = {BAND_OF[x] for x in ext}
    M[c] = dict(name=c, band=BAND_OF[c], alias=ALIAS.get(c, ''), inb=s['in'], out=s['out'],
                total=s['in'] + s['out'], bi=s['bi'], partners=s['partners'],
                nbands=len(nb), covered=set(nb), ext=len(ext), extbands=len(extb),
                extlist=ext, extset=extb)


def rgba(hexc, a):
    h = hexc.lstrip('#')
    return f"rgba({int(h[0:2],16)},{int(h[2:4],16)},{int(h[4:6],16)},{a})"


def social_key(c):
    m = M[c]
    return (m['ext'], m['total'], m['extbands'], m['bi'], m['partners'], m['out'])


def band_avg(name):
    ms = [m for b in bands if b['name'] == name for m in b['members']]
    return sum(M[c]['ext'] for c in ms) / len(ms)


# ---------- icon set ----------
ICONS = {
    'magnet': '<path d="M5 4h4v8a3 3 0 0 0 6 0V4h4v8a7 7 0 0 1-14 0z"/><path d="M5 8h4M15 8h4"/>',
    'send': '<path d="M21.5 3.5L10.8 14.2"/><path d="M21.5 3.5l-6.6 17-4.1-6.3-6.3-4.1z"/>',
    'network': '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/>',
    'moon': '<path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/>',
    'dot': '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="2.6" fill="currentColor" stroke="none"/>',
    'mic': '<rect x="9" y="2" width="6" height="11" rx="3"/><path d="M5 10a7 7 0 0 0 14 0"/><path d="M12 17v4M8 21h8"/>',
    'users': '<circle cx="9" cy="8" r="3.2"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><circle cx="17.5" cy="9" r="2.6"/><path d="M16.5 14.2a5.4 5.4 0 0 1 5 4.8"/>',
    'spark': '<path d="M11 3l1.8 5.2L18 10l-5.2 1.8L11 17l-1.8-5.2L4 10l5.2-1.8z"/><path d="M19 15l.7 2.1 2.1.7-2.1.7L19 20.6l-.7-2.1-2.1-.7 2.1-.7z"/>',
}


def icon(name):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>'


CSS = r"""
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#05070f}
:root{
  --txt:#f2f5ff; --dim:#9aa8cc; --faint:#6f7da4;
  --font:"SF Pro Display","PingFang SC","Hiragino Sans GB","Noto Sans SC","Microsoft YaHei",sans-serif;
  --num:"SF Pro Display","DIN Alternate","Avenir Next","Helvetica Neue",sans-serif;
}
.poster{
  position:relative;width:1200px;height:1500px;overflow:hidden;color:var(--txt);
  font-family:var(--font);-webkit-font-smoothing:antialiased;
  display:flex;flex-direction:column;padding:44px 56px 36px;
  background:
    radial-gradient(820px 560px at 4% -6%,rgba(255,122,162,.22),transparent 62%),
    radial-gradient(860px 640px at 98% 4%,rgba(92,130,255,.24),transparent 64%),
    radial-gradient(900px 620px at 46% 108%,rgba(150,105,255,.20),transparent 62%),
    linear-gradient(158deg,#0c1228 0%,#070a18 52%,#0a0d20 100%);
}
.bg-grid{position:absolute;inset:0;pointer-events:none;
  background-image:radial-gradient(rgba(255,255,255,.07) 1.1px,transparent 1.2px);
  background-size:30px 30px;
  -webkit-mask-image:radial-gradient(120% 90% at 50% 34%,#000 20%,transparent 78%);
  mask-image:radial-gradient(120% 90% at 50% 34%,#000 20%,transparent 78%);
}
.bg-noise{position:absolute;inset:0;pointer-events:none;opacity:.05;mix-blend-mode:overlay;
  background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='160' height='160'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/></filter><rect width='100%25' height='100%25' filter='url(%23n)'/></svg>");
}
.bg-ring{position:absolute;border-radius:50%;border:1px solid rgba(255,255,255,.055);pointer-events:none}
header{position:relative;z-index:2;flex:0 0 auto}
.top{display:flex;justify-content:space-between;align-items:center;margin-bottom:20px}
.kicker{display:flex;align-items:center;gap:10px;font-size:15px;letter-spacing:.24em;color:#a9b7e0;font-weight:700;font-family:var(--num)}
.kicker i{display:inline-block;width:9px;height:9px;border-radius:50%;background:linear-gradient(135deg,#ff8fb1,#8f7dff);box-shadow:0 0 12px rgba(255,143,177,.8)}
.pill{font-size:14px;letter-spacing:.08em;color:#cdd7f4;padding:8px 16px;border-radius:999px;
  background:rgba(255,255,255,.055);border:1px solid rgba(255,255,255,.11);font-weight:600;white-space:nowrap}
h1{font-size:88px;line-height:1.06;font-weight:900;letter-spacing:-.015em;white-space:nowrap;display:flex;align-items:baseline}
.grad{background:linear-gradient(94deg,var(--a) 0%,var(--b) 100%);-webkit-background-clip:text;background-clip:text;color:transparent;
  filter:drop-shadow(0 6px 26px rgba(0,0,0,.25))}
.vs{font-family:var(--num);font-style:italic;font-size:34px;font-weight:900;letter-spacing:.04em;margin:0 24px;
  background:linear-gradient(180deg,#ffffff,#a9b9e6);-webkit-background-clip:text;background-clip:text;color:transparent;
  transform:translateY(-10px);opacity:.95}
.sub{margin-top:14px;font-size:19px;color:#aab6d8;letter-spacing:.03em;display:flex;align-items:center;gap:10px}
.sub b{color:#e7ecff;font-weight:700}
.sub i{width:5px;height:5px;border-radius:50%;background:#59689a;display:inline-block}
main{position:relative;z-index:2;flex:1 1 auto;display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:24px;min-height:0}
.panel{position:relative;display:flex;flex-direction:column;min-height:0;border-radius:26px;padding:20px 20px 18px;
  background:linear-gradient(180deg,rgba(255,255,255,.062),rgba(255,255,255,.03));
  border:1px solid rgba(255,255,255,.10);
  box-shadow:0 18px 50px rgba(0,0,0,.28), inset 0 1px 0 rgba(255,255,255,.08);
  overflow:hidden;
}
.panel::before{content:"";position:absolute;top:-90px;right:-70px;width:300px;height:260px;border-radius:50%;
  background:radial-gradient(closest-side,var(--glow),transparent);pointer-events:none}
.phead{position:relative;display:flex;align-items:center;gap:14px;padding:0 2px 16px;border-bottom:1px solid rgba(255,255,255,.075);margin-bottom:12px}
.picon{flex:0 0 auto;width:52px;height:52px;border-radius:16px;display:flex;align-items:center;justify-content:center;color:#fff;
  background:linear-gradient(140deg,var(--acc),var(--acc2));
  box-shadow:0 8px 22px var(--shadow), inset 0 1px 0 rgba(255,255,255,.35)}
.picon svg{width:27px;height:27px}
.ptxt{min-width:0}
.ptitle{font-size:30px;font-weight:900;letter-spacing:.02em;line-height:1.15;display:flex;align-items:center;gap:10px;white-space:nowrap}
.psub{margin-top:6px;font-size:13.5px;color:var(--dim);letter-spacing:.03em;line-height:1.35}
.rows{position:relative;flex:1 1 auto;display:flex;flex-direction:column;justify-content:space-between;gap:6px;min-height:0}
.row{display:flex;align-items:center;gap:12px;padding:9px 12px 9px 10px;border-radius:15px;
  background:rgba(255,255,255,.032);border:1px solid rgba(255,255,255,.055);flex:0 0 auto}
.row.top1{background:linear-gradient(90deg,var(--t1) 0%,rgba(255,255,255,.045) 72%);border-color:var(--t1b)}
.row.top2{background:linear-gradient(90deg,var(--t2) 0%,rgba(255,255,255,.035) 62%);border-color:rgba(255,255,255,.12)}
.row.top3{background:linear-gradient(90deg,var(--t3) 0%,rgba(255,255,255,.03) 56%);border-color:rgba(255,255,255,.10)}
.rank{flex:0 0 auto;width:32px;height:32px;border-radius:11px;display:flex;align-items:center;justify-content:center;
  font-family:var(--num);font-size:16.5px;font-weight:800;font-variant-numeric:tabular-nums;color:#a9b6da;
  background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.07)}
.top1 .rank{background:linear-gradient(140deg,#ffe08a,#ffab3d);color:#2b1600;border-color:transparent;box-shadow:0 6px 16px rgba(255,171,61,.35)}
.top2 .rank{background:linear-gradient(140deg,#eef3ff,#a9b9dd);color:#17203a;border-color:transparent;box-shadow:0 6px 16px rgba(190,205,240,.22)}
.top3 .rank{background:linear-gradient(140deg,#ffc094,#e57a42);color:#2b1300;border-color:transparent;box-shadow:0 6px 16px rgba(229,122,66,.3)}
.rank.bandrank{background:var(--c1);color:var(--c);border-color:var(--c2)}
.rbody{flex:1 1 auto;min-width:0}
.line1{display:flex;align-items:center;gap:8px;min-width:0}
.nm{font-size:22px;font-weight:800;letter-spacing:.015em;line-height:1.25;white-space:nowrap}
.alias{font-family:var(--num);font-size:11px;font-weight:800;letter-spacing:.08em;color:#93a2cb;background:rgba(255,255,255,.07);
  padding:2px 6px;border-radius:6px;transform:translateY(-1px)}
.bpill{display:inline-flex;align-items:center;gap:5px;font-family:var(--num);font-size:10.5px;font-weight:700;letter-spacing:.05em;
  padding:2.5px 7px 2.5px 5px;border-radius:999px;background:rgba(255,255,255,.06);color:#d5def7;border:1px solid rgba(255,255,255,.08);white-space:nowrap}
.bpill i{width:6px;height:6px;border-radius:50%;background:var(--bc);box-shadow:0 0 8px var(--bc)}
.line1 .sp{flex:1}
.val{font-family:var(--num);font-size:27px;font-weight:800;letter-spacing:.01em;line-height:1;font-variant-numeric:tabular-nums;white-space:nowrap;color:var(--vc)}
.val small{font-size:12px;font-weight:700;color:var(--dim);margin-left:3px;letter-spacing:.03em}
.barwrap{margin-top:8px;height:10px;border-radius:6px;background:rgba(255,255,255,.06);overflow:hidden;box-shadow:inset 0 1px 2px rgba(0,0,0,.25)}
.bar{height:100%;border-radius:6px;background:linear-gradient(90deg,var(--bf1),var(--bf2));box-shadow:0 0 14px var(--bgl)}
.noteline{margin-top:7px;font-size:11.5px;color:#8e9cc2;letter-spacing:.03em;line-height:1.35;white-space:nowrap;font-variant-numeric:tabular-nums}
.noteline b{color:#c3cdea;font-weight:700}
/* dot matrix */
.dots{margin-top:8px;display:flex;gap:6px;align-items:center}
.dot{width:14px;height:14px;border-radius:50%;background:rgba(255,255,255,.065);border:1px solid rgba(255,255,255,.09)}
.dot.on{background:var(--dc);border-color:transparent;box-shadow:0 0 10px var(--dc)}
.dotlegend{margin-top:6px;display:flex;gap:12px;flex-wrap:wrap;font-size:10.5px;color:var(--faint);letter-spacing:.02em}
/* band tile */
.btile{flex:0 0 auto;width:46px;height:46px;border-radius:14px;display:flex;align-items:center;justify-content:center;
  font-family:var(--num);font-weight:900;font-size:13px;letter-spacing:.02em;color:var(--c);
  background:var(--c1);border:1px solid var(--c2);box-shadow:inset 0 1px 0 rgba(255,255,255,.12)}
.bname{font-size:22px;font-weight:800;letter-spacing:.015em;white-space:nowrap;line-height:1.25;display:flex;align-items:center;gap:8px}
footer{position:relative;z-index:2;flex:0 0 auto;display:flex;align-items:flex-end;justify-content:space-between;gap:24px;margin-top:16px;padding-top:14px;border-top:1px solid rgba(255,255,255,.075)}
.fnote{font-size:12px;line-height:1.68;color:#7e8cb4;letter-spacing:.025em;max-width:990px}
.fnote b{color:#a8b6dc;font-weight:700}
.fnote span{color:#5f6d95;margin:0 7px}
.fpage{font-family:var(--num);font-size:14px;font-weight:800;letter-spacing:.14em;color:#cbd6f6;padding:8px 15px;border-radius:11px;
  border:1px solid rgba(255,255,255,.14);background:rgba(255,255,255,.045);white-space:nowrap}
.fpage b{color:#fff;font-size:17px}
"""


def band_pill(band):
    c = COLOR[band]
    return f'<span class="bpill" style="--bc:{c}"><i></i>{SHORT_PILL[band]}</span>'


def name_html(c, alias=True):
    m = M[c]
    a = f'<span class="alias">{html.escape(m["alias"])}</span>' if (alias and m['alias']) else ''
    return f'<span class="nm">{html.escape(c)}</span>{a}'


def panel(title, sub, acc, acc2, ic, glow, rows_html, extra_after_rows=''):
    return f'''<section class="panel" style="--acc:{acc};--acc2:{acc2};--glow:{glow};--shadow:{rgba(acc2,.38)}">
  <div class="phead">
    <div class="picon">{icon(ic)}</div>
    <div class="ptxt"><div class="ptitle">{title}</div><div class="psub">{sub}</div></div>
  </div>
  <div class="rows">{rows_html}</div>
  {extra_after_rows}
</section>'''


def poster(idx, total, h1_html, sub_html, main_html, footer_html, gA, gB):
    return f'''<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><style>{CSS}</style></head>
<body><div class="poster" style="--a:{gA[0]};--b:{gA[1]}">
  <div class="bg-grid"></div><div class="bg-ring" style="width:620px;height:620px;top:-320px;left:-210px"></div>
  <div class="bg-ring" style="width:900px;height:900px;top:-420px;right:-380px"></div>
  <div class="bg-noise"></div>
  <header>
    <div class="top">
      <div class="kicker"><i></i>BANGBANG DREAM! · 生日祝福语音关系图 · 数据盘点</div>
      <div class="pill">8 支乐队 · 40 位角色 · 461 条祝福语音</div>
    </div>
    <h1>{h1_html}</h1>
    <div class="sub">{sub_html}</div>
  </header>
  <main style="--a:{gA[0]};--b:{gA[1]}">{main_html}</main>
  <footer><div class="fnote">{footer_html}</div><div class="fpage"><b>{idx:02d}</b> / {total:02d}</div></footer>
</div></body></html>'''


def row_classes(i):
    return ' top1' if i == 0 else (' top2' if i == 1 else (' top3' if i == 2 else ''))


def write(name, html_str):
    out = os.path.join(ROOT, 'share_src')
    os.makedirs(out, exist_ok=True)
    p = os.path.join(out, name)
    open(p, 'w', encoding='utf-8').write(html_str)
    return p


# ============================================================
# Poster 01  万磁王榜 VS 海王榜
# ============================================================
def build_p1():
    in_top = sorted(M, key=lambda c: (-M[c]['inb'], -M[c]['out'], c))[:12]
    out_top = sorted(M, key=lambda c: (-M[c]['out'], -M[c]['inb'], c))[:12]
    mx = 15

    def rows_in():
        out = []
        for i, c in enumerate(in_top):
            m = M[c]
            pct = m['inb'] / mx * 100
            out.append(f'''<div class="row{row_classes(i)}" style="--t1:rgba(255,143,177,.17);--t1b:rgba(255,143,177,.38);--t2:rgba(255,143,177,.08);--t3:rgba(255,143,177,.05);--vc:#ffd3e0;--bf1:#ff6f9f;--bf2:#ffb26b;--bgl:rgba(255,143,177,.35)">
  <div class="rank">{i+1}</div>
  <div class="rbody">
    <div class="line1">{name_html(c)}{band_pill(m['band'])}<span class="sp"></span><div class="val">{m['inb']}<small>条</small></div></div>
    <div class="barwrap"><div class="bar" style="width:{pct:.1f}%"></div></div>
  </div>
</div>''')
        return ''.join(out)

    def rows_out():
        out = []
        for i, c in enumerate(out_top):
            m = M[c]
            pct = m['out'] / mx * 100
            out.append(f'''<div class="row{row_classes(i)}" style="--t1:rgba(88,196,255,.17);--t1b:rgba(88,196,255,.4);--t2:rgba(88,196,255,.08);--t3:rgba(88,196,255,.05);--vc:#cfeaff;--bf1:#3fb8ff;--bf2:#8d86ff;--bgl:rgba(88,196,255,.35)">
  <div class="rank">{i+1}</div>
  <div class="rbody">
    <div class="line1">{name_html(c)}{band_pill(m['band'])}<span class="sp"></span><div class="val">{m['out']}<small>条</small></div></div>
    <div class="barwrap"><div class="bar" style="width:{pct:.1f}%"></div></div>
  </div>
</div>''')
        return ''.join(out)

    left = panel('万磁王榜', '收到别人送来的生日祝福语音最多 · TOP 12', '#ff8fb1', '#ff9a6b', 'magnet', 'rgba(255,143,177,.22)', rows_in())
    right = panel('海王榜', '送出给别人的生日祝福语音最多 · TOP 12', '#4fc3ff', '#8b86ff', 'send', 'rgba(79,195,255,.20)', rows_out())
    h1 = '<span class="grad" style="--a:#ff86ae;--b:#ffb35c">万磁王榜</span><span class="vs">VS</span><span class="grad" style="--a:#4fd2ff;--b:#8f8bff">海王榜</span>'
    sub = '<b>谁收得最多，谁送得最勤？</b><i></i>按生日祝福语音条数排出各 TOP 12<i></i>不含本人给自己送上的生日祝福'
    foot = ('<b>统计口径</b>：按非自我祝福语音条数计（同一人对同一位寿星的多条语音按条计）；同分按另一项数据降序排列（万磁王看送出数，海王看收到数）。<br>'
            '<b>数据来源</b>：Bilibili「青青叶摩卡」23 期（合集 21 期 + 站内补档 2 期）、「小鹰天狼」16 期，共 39 期；421 条互祝 + 40 条自祝语音。')
    return poster(1, 4, h1, sub, left + right, foot, ('#ff86ae', '#ffb35c'), ('#4fd2ff', '#8f8bff'))


# ============================================================
# Poster 02  社交榜 VS 内向榜
# ============================================================
def build_p2():
    left_l = sorted(M, key=lambda c: (-M[c]['nbands'], -M[c]['total'], -M[c]['bi'], -M[c]['out'], c))[:12]
    right_l = sorted(M, key=lambda c: (M[c]['nbands'], M[c]['total'], M[c]['bi'], M[c]['out'], c))[:13]
    assert all(M[c]['nbands'] == 7 for c in left_l)

    def dots_for(c):
        s = ''
        for b in BAND_ORDER:
            on = ' on' if b in M[c]['covered'] else ''
            s += f'<span class="dot{on}" style="--dc:{COLOR[b]}"></span>'
        return f'<div class="dots">{s}</div>'

    def rows(lst, mode):
        out = []
        for i, c in enumerate(lst):
            m = M[c]
            if mode == 'out':
                theme = '--t1:rgba(88,224,194,.17);--t1b:rgba(88,224,194,.4);--t2:rgba(88,224,194,.08);--t3:rgba(88,224,194,.05);--vc:#c9fff3'
            else:
                theme = '--t1:rgba(140,150,255,.18);--t1b:rgba(140,150,255,.4);--t2:rgba(140,150,255,.08);--t3:rgba(140,150,255,.05);--vc:#d9dcff'
            out.append(f'''<div class="row{row_classes(i)}" style="{theme}">
  <div class="rank">{i+1}</div>
  <div class="rbody">
    <div class="line1">{name_html(c)}{band_pill(m['band'])}<span class="sp"></span><div class="val">{m['nbands']}<small>/ 8 支</small></div></div>
    {dots_for(c)}
  </div>
</div>''')
        return ''.join(out)

    left = panel('社交榜', '祝福关系触达的乐队最多 · 12 人同为 7 支 · 按互动总数排序', '#58e0c2', '#3fb8ff', 'network', 'rgba(88,224,194,.20)', rows(left_l, 'out'))
    right = panel('内向榜', '祝福关系触达的乐队最少 · 同分按互动总数升序', '#9aa6ff', '#b07cff', 'dot', 'rgba(150,140,255,.20)', rows(right_l, 'in'))
    h1 = '<span class="grad" style="--a:#5cf0cf;--b:#4fc3f7">社交榜</span><span class="vs">VS</span><span class="grad" style="--a:#a8b4ff;--b:#c08bff">内向榜</span>'
    sub = '<b>祝福关系伸进了多少支乐队？</b><i></i>8 个圆点 = 8 支乐队，点亮代表与该乐队有人互送 / 收过祝福（含本团）'
    foot = ('<b>覆盖乐队</b>：收 + 送祝福对象所属乐队去重后计入（含本团，每人至少亮 3 点、最多亮 7 点，无人覆盖全部 8 支）。<b>排序</b>：覆盖数相同比互动总次数（收 + 送，社交榜降序 / 内向榜升序），再比双向对数、送出数。<br>'
            '<b>点色</b>：粉 PPP · 橙红 Afterglow · 蓝 Roselia · 黄 HHW · 青绿 PasPale · 天蓝 Morfonica · 紫 RAS · 黄绿 MyGO')
    return poster(2, 4, h1, sub, left + right, foot, ('#5cf0cf', '#4fc3f7'), ('#a8b4ff', '#c08bff'))


# ============================================================
# Poster 03  主唱社交力 VS 乐队平均社交力
# ============================================================
def build_p3():
    vs = sorted(VOCAL, key=lambda c: (-social_key(c)[0], -social_key(c)[1], -social_key(c)[2], -social_key(c)[3], c))
    bsort = sorted(BAND_ORDER, key=lambda b: -band_avg(b))
    mx = 13.0

    def vrows():
        out = []
        for i, c in enumerate(vs):
            m = M[c]
            bc = COLOR[m['band']]
            pct = m['ext'] / mx * 100
            out.append(f'''<div class="row{row_classes(i)}" style="--t1:rgba(255,143,177,.15);--t1b:rgba(255,143,177,.36);--t2:rgba(255,143,177,.07);--t3:rgba(255,143,177,.05);--vc:#ffe0ea;--bf1:{rgba(bc,.75)};--bf2:{bc};--bgl:{rgba(bc,.38)}">
  <div class="rank">{i+1}</div>
  <div class="rbody">
    <div class="line1">{name_html(c)}{band_pill(m['band'])}<span class="sp"></span><div class="val">{m['ext']}<small>人</small></div></div>
    <div class="barwrap"><div class="bar" style="width:{pct:.1f}%"></div></div>
    <div class="noteline">跨 <b>{m['extbands']}</b> 支外团<i> · </i>互动 <b>{m['total']}</b> 次（收 {m['inb']} / 送 {m['out']}）<i> · </i>双向 <b>{m['bi']}</b> 对</div>
  </div>
</div>'''.replace('<i> · </i>', '<span style="color:#4f5d85;margin:0 5px">·</span>'))
        return ''.join(out)

    def brows():
        out = []
        for i, b in enumerate(bsort):
            avg = band_avg(b)
            bc = COLOR[b]
            mem = [c for bb in bands if bb['name'] == b for c in bb['members']]
            top = max(mem, key=lambda c: social_key(c))
            tot = sum(M[c]['ext'] for c in mem)
            pct = avg / mx * 100
            out.append(f'''<div class="row{row_classes(i)}" style="--t1:{rgba(bc,.16)};--t1b:{rgba(bc,.4)};--t2:{rgba(bc,.07)};--t3:{rgba(bc,.045)};--vc:#f2f5ff;--bf1:{rgba(bc,.62)};--bf2:{bc};--bgl:{rgba(bc,.36)}">
  <div class="rank bandrank" style="--c:{bc};--c1:{rgba(bc,.18)};--c2:{rgba(bc,.45)}">{i+1}</div>
  <div class="rbody">
    <div class="line1"><span class="btile" style="--c:{bc};--c1:{rgba(bc,.16)};--c2:{rgba(bc,.45)};width:34px;height:24px;border-radius:7px;font-size:10px">{SHORT[b]}</span><span class="bname">{html.escape(b)}</span><span class="sp"></span><div class="val">{avg:.1f}<small>人</small></div></div>
    <div class="barwrap"><div class="bar" style="width:{pct:.1f}%"></div></div>
    <div class="noteline">队内最高 <b>{top}</b> {M[top]['ext']} 人<span style="color:#4f5d85;margin:0 5px">·</span>全队合计 <b>{tot}</b> 位跨团好友</div>
  </div>
</div>''')
        return ''.join(out)

    left = panel('主唱社交力排行', '8 支乐队主唱 · 按跨团好友数（去重人数）排序', '#ff8fb1', '#ff9a6b', 'mic', 'rgba(255,143,177,.20)', vrows())
    right = panel('乐队平均社交力排行', '全队 5 人跨团好友数的平均值 · 满值 13', '#4fc3ff', '#8b86ff', 'users', 'rgba(79,195,255,.20)', brows())
    h1 = '<span class="grad" style="--a:#ff86ae;--b:#ffb35c">主唱社交力</span><span class="vs">VS</span><span class="grad" style="--a:#4fd2ff;--b:#8f8bff">乐队平均社交力</span>'
    h1 = h1.replace('<h1>', '')
    sub = '<b>社交力 = 跨团好友数</b><i></i>在生日祝福关系里，本团以外、去重之后的好友人数（收到的 + 送出的合并去重）'
    foot = ('<b>主唱口径</b>：户山香澄（PPP）、美竹兰（Afterglow）、凑友希那（Roselia）、弦卷心（HHW）、丸山彩（PasPale）、仓田真白（Morfonica）、和奏瑞依（RAS）、高松灯（MyGO）。<br>'
            '<b>排序</b>：主唱榜同分依次比互动总次数（收 + 送）、覆盖外团数、双向对数；乐队均值 = 队内 5 人跨团好友数之和 ÷ 5。数据来自 39 期生日祝福视频、461 条语音。')
    h = poster(3, 4, h1, sub, left + right, foot, ('#ff86ae', '#ffb35c'), ('#4fd2ff', '#8f8bff'))
    return h.replace('h1{font-size:88px', 'h1{font-size:74px')


# ============================================================
# Poster 04  各团最会社交的人 VS 最内向的人
# ============================================================
def build_p4():
    mx = 13.0
    picks = {}
    for b in BAND_ORDER:
        mem = [c for bb in bands if bb['name'] == b for c in bb['members']]
        hi = sorted(mem, key=social_key, reverse=True)[0]
        lo = sorted(mem, key=social_key)[0]
        picks[b] = (hi, lo)

    def rows(which, mode):
        out = []
        for b in BAND_ORDER:
            c = picks[b][0 if mode == 'out' else 1]
            m = M[c]
            bc = COLOR[b]
            pct = m['ext'] / mx * 100
            if mode == 'out':
                th = f'--t1:{rgba(bc,.15)};--t1b:{rgba(bc,.38)};--t2:{rgba(bc,.06)};--t3:{rgba(bc,.04)};--vc:#fff0f5'
            else:
                th = f'--t1:{rgba(bc,.10)};--t1b:{rgba(bc,.26)};--t2:rgba(255,255,255,.035);--t3:rgba(255,255,255,.02);--vc:#dfe6ff'
            out.append(f'''<div class="row{row_classes(0) if False else ""}" style="{th}">
  <div class="btile" style="--c:{bc};--c1:{rgba(bc,.16)};--c2:{rgba(bc,.45)}">{SHORT[b]}</div>
  <div class="rbody">
    <div class="line1">{name_html(c)}<span class="sp"></span><div class="val">{m['ext']}<small>人</small></div></div>
    <div class="barwrap"><div class="bar" style="width:{pct:.1f}%;background:linear-gradient(90deg,{rgba(bc,.6)},{bc});box-shadow:0 0 12px {rgba(bc,.32)}"></div></div>
    <div class="noteline"><span style="color:#dbe3fb;font-weight:700">{html.escape(b)}</span><span style="color:#4f5d85;margin:0 6px">·</span>跨 <b>{m['extbands']}</b> 支外团<span style="color:#4f5d85;margin:0 6px">·</span>互动 <b>{m['total']}</b> 次（收 {m['inb']} / 送 {m['out']}）</div>
  </div>
</div>''')
        return ''.join(out)

    left = panel('每队最会社交的人', '队内跨团好友数最高 · 同分比互动总数', '#ff8fb1', '#ff9a6b', 'spark', 'rgba(255,143,177,.20)', rows(0, 'out'))
    right = panel('每队最内向的人', '队内跨团好友数最低 · 同分比互动总数（少者优先）', '#4fc3ff', '#8b86ff', 'moon', 'rgba(79,195,255,.18)', rows(0, 'in'))
    h1 = '<span class="grad" style="--a:#ff86ae;--b:#ffb35c">各团最会社交的人</span><span class="vs">VS</span><span class="grad" style="--a:#4fd2ff;--b:#8f8bff">最内向的人</span>'
    sub = '<b>8 支乐队，每团各评一位“社牛”和一位“宅”</b><i></i>同一套社交力口径（跨团好友数），取队内最高分与最低分'
    foot = ('<b>评选规则</b>：按跨团好友数取队内最高 / 最低；同分依次比较互动总次数（收 + 送，高者更外向、低者更内向）、覆盖外团数、双向对数。左右两侧条形使用同一刻度（0–13 人）。<br>'
            '<b>数据来源</b>：Bilibili 生日祝福语音合集 39 期（UP主「青青叶摩卡」23 期、「小鹰天狼」16 期，含 2025 年补录），8 支乐队 × 5 人 = 40 位角色，461 条语音全量统计。')
    h = poster(4, 4, h1, sub, left + right, foot, ('#ff86ae', '#ffb35c'), ('#4fd2ff', '#8f8bff'))
    return h.replace('h1{font-size:88px', 'h1{font-size:72px')


if __name__ == '__main__':
    files = {
        '01_magnet_vs_sea.png': build_p1(),
        '02_social_vs_introvert.png': build_p2(),
        '03_vocal_vs_band.png': build_p3(),
        '04_most_vs_least.png': build_p4(),
    }
    paths = []
    for fn, h in files.items():
        paths.append((fn, write(fn.replace('.png', '.html'), h)))
    print('\n'.join(p for _, p in paths))
