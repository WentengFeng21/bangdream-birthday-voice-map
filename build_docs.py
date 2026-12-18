# -*- coding: utf-8 -*-
import json, time, html
import missing_data as MD
import dataset_source as DS
import dataset_xy as XYS

rows=json.load(open('data/final.json'))
web=json.load(open('data/web_data.json'))
chars={c['name']:c for c in web['chars']}
pairs=web['pairs']; stats=web['stats']
BAND_COLOR={"Poppin'Party":"#ff8fb1","Afterglow":"#ff7a59","Roselia":"#6a8dff","Hello, Happy World!":"#ffcf5c","Pastel*Palettes":"#58e0c2","Morfonica":"#4fc3f7","RAISE A SUILEN":"#b07cff","MyGO!!!!!":"#a3e635"}
BDATE={c['name']:c['birthday'] for c in web['chars']}
def bkey(n): m,d=BDATE[n].split('/'); return (int(m),int(d))
def esc(s): return html.escape(str(s), quote=True)

meta={m['bvid']:m for m in json.load(open('data/videos_meta.json'))}
extra=json.load(open('data/extra_meta.json'))
meta['BV1xhJB6NEJJ']={'title':'[Bang Dream!]2026国服白金燐子生日全员祝福语音','pubdate':'2026-10-17'}
meta['BV1TCKE6EEsb']={'title':'[Bang Dream!]国服2026朝日六花生日全员祝福语音','pubdate':'2026-07-17'}
PUB={'BV1xhJB6NEJJ':'2026-10-17','BV1TCKE6EEsb':'2026-07-17'}

stats_all={
 'rows':len(rows),
 'self':sum(1 for r in rows if r['self']),
 'greet':sum(1 for r in rows if not r['self']),
 'dir':sum(1 for r in rows if not r['self']) - 1,  # 千早爱音→要乐奈 有2条语音（1条关系）
 'pairs':len(pairs),
 'bi':sum(1 for p in pairs if p['bi']),
 'chars':len(chars),
 'recips':len({r['recipient'] for r in rows}),
}
stats_all['in_total']=sum(s['in'] for s in stats.values()); stats_all['out_total']=sum(s['out'] for s in stats.values())

# ---------- sources ----------
srcs=[]
for bv in list(DS.VIDEOS.keys())+list(XYS.VIDEOS.keys()):
    v=(DS.VIDEOS if bv in DS.VIDEOS else XYS.VIDEOS)[bv]
    rs=[r for r in rows if r['bvid']==bv]
    recips=[]
    for r in rs:
        if r['recipient'] not in recips: recips.append(r['recipient'])
    n=sum(1 for r in rs if not r['self']); tot=len(rs)
    if bv in PUB: pub=PUB[bv]
    elif bv in extra: pub=time.strftime('%Y-%m-%d',time.localtime(extra[bv]['pubdate']))
    else: pub=time.strftime('%Y-%m-%d',time.localtime(meta[bv]['pubdate']))
    if bv in XYS.VIDEOS:
        group='小鹰天狼'; series='2025替代' if bv=='BV14xBqByE1o' else '大家的祝福'
    else:
        group='青青叶摩卡'; series='合集内' if v['in_collection'] else '合集外补充'
    srcs.append({"bvid":bv,"recips":recips,"names":' & '.join(recips),"band":' / '.join(dict.fromkeys(chars[x]['band'] for x in recips)),
                 "bday":BDATE[recips[0]],"pub":pub,"n":n,"tot":tot,"title":rs[0]['title'],"group":group,"series":series})
srcs.sort(key=lambda s:(bkey(s['recips'][0]), s['bvid']))

# ---------- missing / coverage html ----------
res_rows=''.join(f'<tr><td><b>{esc(x["name"])}</b></td><td>{esc(x["band"])}</td><td class="mono">{x["birthday"]}</td><td><a href="https://www.bilibili.com/video/{x["bv"]}" target="_blank" rel="noopener">{esc(x["title"])}</a></td><td class="mono">{x["bv"]}</td><td class="mono">{x["n"]}</td></tr>' for x in MD.RESOLVED)
fb_rows=''.join(f'<tr><td><b>{esc(x["name"])}</b></td><td>{esc(x["band"])}</td><td class="mono">{x["birthday"]}</td><td><a href="https://www.bilibili.com/video/{x["bv"]}" target="_blank" rel="noopener">{esc(x["title"])}</a></td><td class="mono">{x["bv"]}</td><td class="mono">{x["n"]}</td><td>{esc(x["note"])}</td></tr>' for x in MD.FALLBACK)
missing_html=f'''<h2>缺失清单 · 覆盖率核对</h2>
<p><b>寿星侧缺失：0 位。</b>40 名角色的生日祝福语音已全部覆盖（39 期视频：青青叶摩卡 23 期 + 小鹰天狼 16 期；其中冰川纱夜、冰川日菜合期 1 期；丸山彩使用 2025-12-27 视频替代）。40 位角色也都以祝福者身份出现在他人的生日视频中，云图无孤立节点。</p>
<div class="tablewrap"><table><thead><tr><th>核对项</th><th>数值</th><th>说明</th></tr></thead><tbody>
<tr><td>生日视频覆盖寿星</td><td class="mono">40 / 40</td><td>39 期视频，双子合期；丸山彩为 2025 替代</td></tr>
<tr><td>他人祝福语音条目</td><td class="mono">{stats_all['greet']}</td><td>另有寿星本人语音 {stats_all['self']} 条，合计 {stats_all['rows']} 条</td></tr>
<tr><td>收到祝福合计 = 送出祝福合计</td><td class="mono">{stats_all['in_total']} = {stats_all['out_total']}</td><td>每条他人祝福同时计入「某角色收到」与「某角色送出」，总量必然相等</td></tr>
<tr><td>有向关系 A→B</td><td class="mono">{stats_all['dir']}</td><td>千早爱音→要乐奈有 2 条语音条目，按 1 条关系计</td></tr>
<tr><td>无向连线</td><td class="mono">{stats_all['pairs']}</td><td>任一方向存在即连线</td></tr>
<tr><td>双向互祝</td><td class="mono">{stats_all['bi']} 对</td><td>A→B 与 B→A 同时存在；云图中以亮色带箭头粗线显示</td></tr>
</tbody></table></div>

<h3>2025 年替代来源（1 位）</h3>
<p class="tier-desc">丸山彩生日为 12/27；快照日 2026-12-16 时 2026 年生日尚未到来，因此按“2026 没有的用 2025 年”的口径，采用小鹰天狼 2025-12-27 发布的生诞祭语音。数据与云图中标注为「2025替代」，待 2026-12-27 后可替换为 2026 版。</p>
<div class="tablewrap"><table><thead><tr><th>角色</th><th>乐队</th><th>生日</th><th>视频标题</th><th>BV号</th><th>祝福条数</th><th>说明</th></tr></thead><tbody>{fb_rows}</tbody></table></div>

<h3>由小鹰天狼补齐的 2026 年生日语音（16 位）</h3>
<p class="tier-desc">均为 1920×888 横屏游戏资料页截图版式（左侧角色 + 粉红名牌 + 对话框）。已用 Apple Vision OCR 抽取名牌与台词，并对每一期的名牌拼图逐条目视核对祝福者；对话文本按画面字幕人工校正。原先列为“线索待补/未查到”的 17 位角色至此全部转为已纳入。</p>
<div class="tablewrap"><table><thead><tr><th>角色</th><th>乐队</th><th>生日</th><th>视频标题</th><th>BV号</th><th>祝福条数(不含本人)</th></tr></thead><tbody>{res_rows}</tbody></table></div>

<h3>缺失清单</h3>
<div class="empty-note" style="color:#c6d0ea;border-style:solid;background:rgba(88,224,194,.07);border-color:rgba(88,224,194,.25)">本轮统计范围内没有“查不到”的寿星：40 位角色均已有生日祝福语音来源（39 位 2026 + 1 位 2025 替代）。梦限大 MewType、millsage、一家 Dumb Rock! 等其他企划/乐队不在统计范围内。</div>
<h3>个体「收到 / 送出」数量差异说明</h3>
<ul>
<li>全局：收到 {stats_all['in_total']} 条 = 送出 {stats_all['out_total']} 条，完全一致。</li>
<li>个体：收到与送出并不要求逐人相等——每一期视频邀请的祝福者阵容不同（例如 仓田真白 收到 8 条、送出 14 条；高松灯 收到 7 条、送出 5 条）。差异反映的是“谁被邀请录制”，不是漏收；逐人数字见 Excel「角色统计」与云图右侧面板。</li>
<li>双子视频 BV1VDAGzmEVN 中，羽泽鸫、今井莉莎、弦卷心各有两条语音，分别祝纱夜与日菜：按画面字幕中的称呼与关系判定归属（Roselia 成员与「纱夜/纱夜同学」→ 纱夜；日菜/小日菜 → 日菜；「天文社」→ 日菜；「冰川同学」为 Roselia 同团称呼 → 纱夜）。</li>
<li>要乐奈视频中千早爱音有两条连续语音（庙会寒暄 + 抹茶蛋糕祝福），均作为 爱音→乐奈 的语音条目保留，关系只计一条。</li>
<li>丸山彩的视频为 2025 年版本（2025-12-27 收录），其余 39 位为 2026 年国服版本。</li>
</ul>'''

# ---------- sources html ----------
n_xx=sum(1 for s in srcs if s['group']=='青青叶摩卡'); n_xy=sum(1 for s in srcs if s['group']=='小鹰天狼')
src_rows=''.join(f'''<tr><td class="mono">{i}</td><td><b>{esc(s['names'])}</b></td><td>{esc(s['band'])}</td><td class="mono">{s['bday']}</td><td><a href="https://www.bilibili.com/video/{s['bvid']}" target="_blank" rel="noopener">{esc(s['title'])}</a></td><td class="mono">{s['bvid']}</td><td class="mono">{s['pub']}</td><td>{esc(s['group'])} · {esc(s['series'])}</td><td class="mono">{s['n']}{'（含本人 '+str(s['tot'])+'）' if s['tot']!=s['n']+1 else ''}</td></tr>''' for i,s in enumerate(srcs,1))
sources_html=f'''<h2>来源视频清单（39 期，覆盖 40 位寿星）</h2>
<p>主来源为 UP 主「青青叶摩卡」《合集·生日》（<a href="https://space.bilibili.com/662911694/lists?sid=8438469" target="_blank" rel="noopener">sid=8438469</a>，21 期）及其合集外同一 UP 主同日系列 2 期；其余 16 期由 UP 主「小鹰天狼」的国服生日成员祝福语音（“大家的祝福”系列，横屏资料页截图版式）补齐，其中丸山彩为 2025-12-27 的 2025 年替代版本。合计 {len(srcs)} 期：青青叶摩卡 {n_xx} 期 + 小鹰天狼 {n_xy} 期。</p>
<div class="tablewrap"><table><thead><tr><th>#</th><th>寿星</th><th>乐队</th><th>生日</th><th>视频标题</th><th>BV号</th><th>发布日期</th><th>来源 / 归属</th><th>祝福条数(不含本人)</th></tr></thead><tbody>{src_rows}</tbody></table></div>
<p class="tier-desc">说明：祝福条数不含寿星本人语音；括号内为含本人语音的总条数（仅双子合期标注，23 条 = 21 条他人祝福 + 2 条寿星本人）。</p>'''

# ---------- method ----------
method_html=f'''<h2>方法与口径</h2>
<h3>1. 语料构成</h3>
<ul>
<li><b>青青叶摩卡（23 期）</b>：竖屏立绘卡片，粉红名牌 + 中文台词逐字出现。1080P 下载 → 2fps 抽帧 → 帧间差分切卡片 → RapidOCR 提取点名与台词 → 名牌拼图逐条目视核对 → 可疑台词放大复核。</li>
<li><b>小鹰天狼（16 期）</b>：1920×888 横屏游戏资料页截图，左下为粉红名牌 + 对话框。同样 2fps 抽帧并切卡片，改用 Apple Vision（zh-Hans）识别名牌与台词；每期生成名牌放大拼图目视核对祝福者；对话文本对照画面人工校正。</li>
<li><b>丸山彩替代</b>：2026-12-16 快照日 2026 年生日尚未到，使用小鹰天狼 2025-12-27 发布版本（BV14xBqByE1o），数据中标记「2025替代」。</li>
</ul>
<h3>2. 关系口径</h3>
<ul>
<li>A 在 B 的生日视频中送出祝福语音 ⇒ 有向关系 A→B；寿星本人在自己生日视频中的台词不计入关系。</li>
<li>任一方向存在即画一条无向连线（{stats_all['pairs']} 组）；A→B 与 B→A 同时存在记为双向互祝（{stats_all['bi']} 对），云图中以亮色带箭头粗线显示。</li>
<li>节点 40 名角色（八支乐队 × 5）；节点大小随关系对象数量增大；奥泽美咲与米歇尔合并为一个节点（米歇尔为美咲的玩偶熊艺名，其生日视频中「米歇尔」的台词按寿星本人处理）。</li>
<li>同一祝福者在同一期视频里有多条语音（要乐奈期千早爱音 2 条）时，语音条目计 2 条、关系计 1 条。</li>
</ul>
<h3>3. 覆盖与核对</h3>
<ul>
<li>寿星侧：40/40 角色已有生日祝福来源（39 位 2026 + 丸山彩 2025 替代），缺失 0。</li>
<li>祝福者侧：40/40 角色均在他人或自己生日视频中出现；收到合计 {stats_all['in_total']} 条 = 送出合计 {stats_all['out_total']} 条。</li>
<li>逐人“收到/送出”不要求相等：每期嘉宾阵容不同，差异不代表遗漏；名单与数字见「角色统计」表。</li>
</ul>
<h3>4. 局限</h3>
<ul>
<li>台词文本转录自视频画面中的简体中文字幕，非日文原声听写；标点、语气词、少量昵称（如 PAREPARE、噜♪）按画面尽量保留，仍可能与游戏原文有细微差异。</li>
<li>小鹰天狼横屏截图为 1080P 压缩源；极少数边缘文字（如被屏幕道具遮挡的字）已按画面可见内容转录。</li>
<li>丸山彩为 2025 年语音；待 2026-12-27 后可补 2026 版。</li>
</ul>'''

# ---------- all rows html ----------
def rowtr(i,r):
    nm = f'<b>{esc(r["recipient"])}</b>'
    who = esc(r['speaker'])+(' <span style="color:#ffd0df;font-size:10.5px">本人</span>' if r['self'] else '')
    tag = '合集内' if r['in_collection'] else ('合集外补充' if r['source_group']=='青青叶摩卡' else ('2025替代' if r['year']=='2025替代' else '小鹰天狼补充'))
    return f'<tr><td class="mono">{i}</td><td>{nm}</td><td><i class="dot" style="background:{BAND_COLOR[r["recipient_band"]]};margin-right:5px"></i>{who}</td><td>{esc(r["content"])}</td><td class="mono"><a href="{r["url"]}" target="_blank" rel="noopener">{r["bvid"]} · {r["timestamp"]}</a></td><td>{tag}</td></tr>'
order_names=sorted({r['recipient'] for r in rows}, key=bkey)
all_rows=f'<h2>全部祝福明细（{len(rows)} 条）</h2><p class="tier-desc">按寿星生日顺序排列；时间点为视频内画面出现时间（约数），点击可跳转 B 站对应时间。</p><div class="tablewrap" style="max-height:620px;overflow:auto"><table><thead><tr><th>#</th><th>寿星</th><th>祝福者</th><th style="min-width:340px">语音互动内容（画面字幕）</th><th>来源（BV · 时间点）</th><th>归属</th></tr></thead><tbody>'
i=0
for nm in order_names:
    for r in rows:
        if r['recipient']==nm:
            i+=1; all_rows+=rowtr(i,r)
all_rows+='</tbody></table></div>'

# ---------- write html ----------
tpl=open('web_template.html').read()
out=(tpl.replace('__MISSING__',missing_html).replace('__SOURCES__',sources_html).replace('__METHOD__',method_html).replace('__ALLROWS__',all_rows)
     .replace('__DATA__',json.dumps(web,ensure_ascii=False)))
open('deliverables/角色生日祝福关系云图.html','w').write(out)
print('html chars',len(out))

# ---------- markdown ----------
L=[]
L.append('# BanG Dream! 角色生日祝福语音整理 · 数据来源与缺失清单\n')
L.append('> 快照时间：2026-12-16 · 配套文件：`角色生日祝福关系云图.html`（交互云图）、`角色生日祝福语音数据.xlsx`（明细/统计/双向/缺失/来源）\n')
L.append('## 一、结果速览\n')
L.append(f"- 纳入视频：**{len(srcs)} 期**（青青叶摩卡 23 期 + 小鹰天狼 16 期；其中冰川双子合期 1 期）")
L.append(f"- 覆盖寿星：**40 / 40** 位角色（39 位 2026 年国服 + 丸山彩 2025 年替代）；**寿星侧缺失 0 位**")
L.append(f"- 语音条目：**{stats_all['rows']} 条**（他人祝福 {stats_all['greet']} 条 + 寿星本人 {stats_all['self']} 条）；千早爱音→要乐奈有 2 条语音")
L.append(f"- 角色节点：**{stats_all['chars']} 位**（八支乐队 × 5），全部有连线；收到合计 **{stats_all['in_total']}** = 送出合计 **{stats_all['out_total']}**")
L.append(f"- 有向关系：**{stats_all['dir']} 条**；无向连线：**{stats_all['pairs']} 组**；其中双向互祝：**{stats_all['bi']} 对**\n")
L.append('## 二、数据口径\n')
L.append(f"1. {MD.SCOPE_NOTE}")
L.append('2. 「寿星—祝福者—语音互动内容—来源链接」逐条记录；语音内容转录自视频画面中的简体中文游戏字幕，不是日文听写。')
L.append('3. 关系定义：A 在 B 的生日视频中送出祝福语音 ⇒ A → B；寿星本人在自己生日视频里的台词不计入关系。双向 = A→B 且 B→A。')
L.append('4. 奥泽美咲与米歇尔为同一角色（米歇尔为美咲的玩偶熊艺名），合并为一个节点；其生日视频中「米歇尔」的台词按寿星本人处理。')
L.append('5. 丸山彩：2026 年生日 12/27 在快照日尚未到来，按“2026 没有的用 2025 年”的口径使用小鹰天狼 2025-12-27 视频（标记「2025替代」）。\n')
L.append('## 三、覆盖率核对\n')
L.append('| 核对项 | 数值 | 说明 |')
L.append('|---|---:|---|')
L.append(f"| 生日视频覆盖寿星 | 40 / 40 | 39 期视频，双子合期；丸山彩为 2025 替代 |")
L.append(f"| 他人祝福语音条目 | {stats_all['greet']} | 另有寿星本人语音 {stats_all['self']} 条，合计 {stats_all['rows']} 条 |")
L.append(f"| 收到合计 = 送出合计 | {stats_all['in_total']} = {stats_all['out_total']} | 每条祝福同时计入收到与送出 |")
L.append(f"| 有向关系 A→B | {stats_all['dir']} | 爱音→乐奈 2 条语音按 1 条关系 |")
L.append(f"| 无向连线 | {stats_all['pairs']} | 任一方向存在即连线 |")
L.append(f"| 双向互祝 | {stats_all['bi']} 对 | A→B 且 B→A |")
L.append('\n> 个体“收到/送出”不要求逐人相等：每期邀请的祝福者阵容不同（如仓田真白收到 8 条、送出 14 条；高松灯收到 7 条、送出 5 条）。全局收送总量相等；逐人数字见 xlsx「角色统计」。\n')
L.append('## 四、来源视频清单（39 期）\n')
L.append('青青叶摩卡《合集·生日》：<https://space.bilibili.com/662911694/lists?sid=8438469>（21 期，sid=8438469）；另含同一 UP 主合集外 2 期。小鹰天狼 16 期（含丸山彩 2025 替代 1 期）。\n')
L.append('| # | 寿星 | 乐队 | 生日 | 视频标题 | BV号 | 发布日期 | 来源/归属 | 祝福条数(不含本人) |')
L.append('|---:|---|---|---|---|---|---|---|---:|')
for i,s in enumerate(srcs,1):
    extra_note=f"（含本人 {s['tot']}）" if s['tot']!=s['n']+1 else ''
    L.append(f"| {i} | {s['names']} | {s['band']} | {s['bday']} | [{s['title']}](https://www.bilibili.com/video/{s['bvid']}) | {s['bvid']} | {s['pub']} | {s['group']} · {s['series']} | {s['n']}{extra_note} |")
L.append('\n> 带时间点的逐条来源见 xlsx「祝福明细」与 HTML 云图右侧面板。\n')
L.append('## 五、缺失清单与补齐记录\n')
L.append('### 寿星侧缺失：0 位\n')
L.append('40 名角色均已有生日祝福语音来源，40 位角色也都作为祝福者出现，无孤立节点。原先 2026 年缺的 17 位（花园多惠、羽泽鸫、宇田川巴、冰川纱夜、冰川日菜、白鹭千圣、濑田薰、仓田真白、桐谷透子、八潮瑠唯、鳰原令王那、珠手知由、高松灯、要乐奈、牛込里美、和奏瑞依、丸山彩）已全部补齐：其中 16 位使用 2026 年国服视频，丸山彩使用 2025 年替代。\n')
L.append('### 2025 年替代来源（1 位）\n')
L.append('| 角色 | 乐队 | 生日 | 视频 | BV号 | 祝福条数 | 说明 |')
L.append('|---|---|---|---|---|---:|---|')
for x in MD.FALLBACK:
    L.append(f"| {x['name']} | {x['band']} | {x['birthday']} | [{x['title']}](https://www.bilibili.com/video/{x['bv']}) | {x['bv']} | {x['n']} | {x['note']} |")
L.append('\n### 由小鹰天狼补齐的 2026 年生日语音（16 位）\n')
L.append('| 角色 | 乐队 | 生日 | 视频 | BV号 | 祝福条数(不含本人) |')
L.append('|---|---|---|---|---|---:|')
for x in MD.RESOLVED:
    L.append(f"| {x['name']} | {x['band']} | {x['birthday']} | [{x['title']}](https://www.bilibili.com/video/{x['bv']}) | {x['bv']} | {x['n']} |")
L.append('\n### 说明\n')
L.append('- **双子合期**：BV1VDAGzmEVN 中，羽泽鸫、今井莉莎、弦卷心各有两条语音分别祝纱夜与日菜，按画面称呼与设定归属（Roselia 成员与「纱夜/纱夜同学」→ 纱夜；日菜/小日菜 → 日菜；「天文社」→ 日菜；「冰川同学」为 Roselia 同团称呼 → 纱夜）。')
L.append('- **乐奈期双条**：千早爱音连续两条语音（庙会寒暄 + 抹茶蛋糕祝福）均保留为 爱音→乐奈 的语音条目，关系计一条。')
L.append('- **范围外**：梦限大 MewType（仲町あられ 8/16、宫永のの 4/17、峰月律 2/7、藤都子 9/19、千石由乃 11/4）以及 millsage、一家 Dumb Rock! 等其他企划/乐队不纳入统计。')
L.append('- **生日修正**：按 2026 视频发布日核对，仓田真白生日为 2/19（非 2/16）、桐谷透子为 12/16（非 1/8），已更正。\n')
L.append('## 六、方法与复核\n')
L.append('- 青青叶摩卡（23 期）：1080P 下载 → 2fps 抽帧 → 帧间差分切人物卡片 → RapidOCR 提问名牌与台词 → 名牌拼图逐期目视核对 → 40 余条可疑/截断台词裁切放大核对。')
L.append('- 小鹰天狼（16 期，1920×888 横屏资料页截图）：2fps 抽帧 → 帧间差分切卡片 → Apple Vision（zh-Hans）识别名牌+台词 → 名牌放大拼图逐期目视核对祝福者 → 对话文本对照原画面校正。')
L.append('- 原始与中间材料：`data/final.json`、`data/web_data.json`、`data/slides3_*.json`、`data/xy2_*.json`、名牌核对图 `data/name_sheets2/`、`data/xy_verify/`。')
open('deliverables/数据来源与缺失清单.md','w').write('\n'.join(L)+'\n')
print('md lines',len(L))
