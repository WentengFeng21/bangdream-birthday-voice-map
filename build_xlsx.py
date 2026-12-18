# -*- coding: utf-8 -*-
import json, time
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
import missing_data as MD, dataset_source as DS, dataset_xy as XYS
from collections import defaultdict

rows=json.load(open('data/final.json')); web=json.load(open('data/web_data.json'))
stats=web['stats']; pairs=web['pairs']; chars={c['name']:c for c in web['chars']}
meta={m['bvid']:m for m in json.load(open('data/videos_meta.json'))}
extra=json.load(open('data/extra_meta.json'))
meta['BV1xhJB6NEJJ']={'title':'[Bang Dream!]2026国服白金燐子生日全员祝福语音','pubdate':'2026-10-17'}
meta['BV1TCKE6EEsb']={'title':'[Bang Dream!]国服2026朝日六花生日全员祝福语音','pubdate':'2026-07-17'}
PUB={'BV1xhJB6NEJJ':'2026-10-17','BV1TCKE6EEsb':'2026-07-17'}
def bkey(n): m,d=chars[n]['birthday'].split('/'); return (int(m),int(d))
nonself=sum(1 for r in rows if not r['self']); selfn=sum(1 for r in rows if r['self'])
nbi=sum(1 for p in pairs if p['bi']); ndir=nonself-1
in_tot=sum(s['in'] for s in stats.values()); out_tot=sum(s['out'] for s in stats.values())

BAND_COLOR_HEX={"Poppin'Party":"E0568A","Afterglow":"D9542B","Roselia":"3F5FE0","Hello, Happy World!":"B58500","Pastel*Palettes":"0E9C86","Morfonica":"0B86C4","RAISE A SUILEN":"7B4FD6","MyGO!!!!!":"4F8F12"}
HDR_FILL=PatternFill('solid', fgColor='1B2440'); HDR_FONT=Font(color='FFFFFF', bold=True, size=10.5, name='Microsoft YaHei')
BODY_FONT=Font(size=10, name='Microsoft YaHei', color='202430'); DIM_FONT=Font(size=9.5, name='Microsoft YaHei', color='6B7590')
TITLE_FONT=Font(size=16, bold=True, name='Microsoft YaHei', color='1B2440'); SUB_FONT=Font(size=10.5, name='Microsoft YaHei', color='4A5575')
thin=Side(style='thin', color='D9DEEA'); BORDER=Border(left=thin,right=thin,top=thin,bottom=thin)
ALT_FILL=PatternFill('solid', fgColor='F6F8FC'); SELF_FILL=PatternFill('solid', fgColor='FFF1F5')
BAND_ORDER=["Poppin'Party","Afterglow","Roselia","Hello, Happy World!","Pastel*Palettes","Morfonica","RAISE A SUILEN","MyGO!!!!!"]
def style_header(ws,row,ncol,h=26):
    for c in range(1,ncol+1):
        cell=ws.cell(row=row,column=c); cell.fill=HDR_FILL; cell.font=HDR_FONT; cell.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True); cell.border=BORDER
    ws.row_dimensions[row].height=h
def widths(ws,ws_widths):
    for i,w in enumerate(ws_widths,1): ws.column_dimensions[get_column_letter(i)].width=w

wb=Workbook()
# ---------- 1 说明与统计 ----------
ws=wb.active; ws.title='说明与统计'; ws.sheet_view.showGridLines=False
ws['B2']='BanG Dream! 角色生日祝福语音整理（40 角色全量覆盖）'; ws['B2'].font=TITLE_FONT
ws['B3']='数据快照：2026-12-16 ｜ 来源：青青叶摩卡 23 期（《合集·生日》21 + 合集外 2）+ 小鹰天狼 16 期（含丸山彩 2025 替代 1 期）= 39 期'; ws['B3'].font=SUB_FONT
kpis=[(len(rows),'语音条目（他人 %d + 本人 %d）'%(nonself,selfn)),('40/40','寿星生日视频全覆盖'),(39,'来源视频（39 期）'),(f'{in_tot}={out_tot}','收到 = 送出（条）'),(len(pairs),'无向关系连线'),(nbi,'双向互祝对数'),(0,'寿星侧缺失（位）')]
r=5
ws.cell(row=r,column=2,value='核心数字').font=Font(size=12,bold=True,name='Microsoft YaHei',color='1B2440'); r+=1
for i,(n,d) in enumerate(kpis):
    c=2+i
    cell=ws.cell(row=r,column=c,value=n); cell.font=Font(size=16 if isinstance(n,int) else 13,bold=True,name='Microsoft YaHei',color='C2185B' if i%2==0 else '3949AB'); cell.alignment=Alignment(horizontal='center',vertical='center')
    cell2=ws.cell(row=r+1,column=c,value=d); cell2.font=Font(size=8.5,name='Microsoft YaHei',color='4A5575'); cell2.alignment=Alignment(horizontal='center',vertical='top',wrap_text=True)
    cell2.fill=PatternFill('solid',fgColor='F4F6FB'); cell2.border=BORDER
ws.row_dimensions[r+1].height=44
notes=[
 ('口径说明','① 语音内容转录自视频画面中的简体中文游戏字幕（UP 主版本），非日文听写。青青叶摩卡为竖屏立绘卡片；小鹰天狼为 1920×888 横屏游戏资料页截图（Apple Vision OCR + 名牌拼图逐条目视核对）。'),
 ('','② 关系定义：A 在 B 的生日视频中送出祝福语音 ⇒ A→B；任一方向存在即连一条无向线；A→B 与 B→A 同时存在记为「双向互祝」。寿星本人在自己生日视频里的台词不计入关系。'),
 ('','③ 奥泽美咲与米歇尔为同一角色（米歇尔是美咲的玩偶熊艺名），合并为一个节点；其生日视频中「米歇尔」的台词按寿星本人处理。'),
 ('','④ 范围：《BanG Dream! 少女乐团派对》国服生日语音所覆盖的八支乐队 40 名角色；梦限大MewType、millsage、一家Dumb Rock! 等其他企划/乐队不纳入。'),
 ('','⑤ 全覆盖：40/40 寿星均有生日祝福语音来源（39 位为 2026 国服；丸山彩为 2025-12-27 发布的 2025 替代，因快照日 2026-12-16 时其 2026 年生日 12/27 尚未到来）。寿星侧缺失 0 位。'),
 ('','⑥ 平衡性：收到合计 %d 条 = 送出合计 %d 条。个体收送不要求逐人相等（每期邀请的祝福阵容不同，如仓田真白收 8 送 14、高松灯收 7 送 5），逐人数字见「角色统计」。'%(in_tot,out_tot)),
 ('','⑦ 特殊计数：要乐奈期千早爱音有 2 条连续语音，条目计 2、关系（爱音→乐奈）计 1；因此有向关系 %d 条，比他人祝福条目 %d 少 1。冰川双子合期 1 期（BV1VDAGzmEVN），含纱夜 11 条、日菜 10 条祝福（另各有 1 条本人语音）。'%(ndir,nonself)),
 ('','⑧ 生日修正：按 2026 视频发布日核对，仓田真白 2/19、桐谷透子 12/16 已更正。'),
]
r+=3
ws.cell(row=r,column=2,value='口径与说明').font=Font(size=12,bold=True,name='Microsoft YaHei',color='1B2440'); r+=1
for k,v in notes:
    if k: ws.cell(row=r,column=2,value=k).font=Font(size=10,bold=True,name='Microsoft YaHei',color='1B2440')
    c=ws.cell(row=r,column=3,value=v); c.font=BODY_FONT; c.alignment=Alignment(wrap_text=True,vertical='top')
    ws.merge_cells(start_row=r,start_column=3,end_row=r,end_column=10); ws.row_dimensions[r].height=32 if len(v)<70 else 44
    r+=1
widths(ws,[2.5,10,12,12,12,12,12,12,12,12])

# ---------- 2 祝福明细 ----------
ws=wb.create_sheet('祝福明细'); ws.sheet_view.showGridLines=False
heads=['序号','寿星','寿星乐队','生日','祝福者','祝福者乐队','是否寿星本人','语音互动内容（画面字幕）','来源视频标题','BV号','来源归属','年份/版本','视频内时间点','来源链接（带时间点）']
for i,h in enumerate(heads,1): ws.cell(row=1,column=i,value=h)
style_header(ws,1,len(heads))
order=sorted({r['recipient'] for r in rows}, key=bkey)
rr=2; idx=0
for nm in order:
    for r in rows:
        if r['recipient']!=nm: continue
        idx+=1
        tag='合集内' if r['in_collection'] else ('合集外补充' if r['source_group']=='青青叶摩卡' else ('2025替代' if r['year']=='2025替代' else '小鹰天狼补充'))
        vals=[idx,r['recipient'],r['recipient_band'],chars[r['recipient']]['birthday'],r['speaker'],r['speaker_band'],'是' if r['self'] else '否',r['content'],r['title'],r['bvid'],tag,r['year'],r['timestamp'],r['url']]
        for c,v in enumerate(vals,1):
            cell=ws.cell(row=rr,column=c,value=v); cell.font=BODY_FONT; cell.border=BORDER
            cell.alignment=Alignment(vertical='center',wrap_text=(c in (8,9)),horizontal='center' if c in (1,3,4,6,7,10,11,12,13) else 'left')
            if rr%2==0 and not r['self']: cell.fill=ALT_FILL
            if r['self']: cell.fill=SELF_FILL
        ws.cell(row=rr,column=14).hyperlink=r['url']; ws.cell(row=rr,column=14).font=Font(size=10,name='Microsoft YaHei',color='1A56DB',underline='single')
        for col,b in ((3,r['recipient_band']),(6,r['speaker_band'])):
            ws.cell(row=rr,column=col).font=Font(size=10,name='Microsoft YaHei',color=BAND_COLOR_HEX[b])
        if tag in ('合集外补充','小鹰天狼补充','2025替代'):
            ws.cell(row=rr,column=11).font=Font(size=9.5,name='Microsoft YaHei',color='B45309',bold=True)
        rr+=1
widths(ws,[5.5,10.5,14,6,11.5,14,8,58,44,12.5,13,10,9.5,38]); ws.freeze_panes='C2'; ws.auto_filter.ref=f'A1:N{rr-1}'

# ---------- 3 角色统计 ----------
ws=wb.create_sheet('角色统计'); ws.sheet_view.showGridLines=False
heads=['角色','别名/艺名','乐队','生日','生日语音已收录','收到祝福(条)','送出祝福(条)','收-送差','双向互祝对象数','关系对象总数','生日视频来源','其生日视频中的祝福者（按视频顺序；不含本人）']
for i,h in enumerate(heads,1): ws.cell(row=1,column=i,value=h)
style_header(ws,1,len(heads))
src_type={}
for r in rows:
    t='2026 国服（青青叶摩卡）' if r['source_group']=='青青叶摩卡' else ('2025 替代（小鹰天狼）' if r['year']=='2025替代' else '2026 国服（小鹰天狼）')
    src_type[r['recipient']]=t
rr=2
for b in BAND_ORDER:
    for nm in [c for c in chars if chars[c]['band']==b]:
        s=stats[nm]; c=chars[nm]
        givers='、'.join(r['speaker'] for r in rows if r['recipient']==nm and not r['self'])
        vals=[nm,c['alias'],b,c['birthday'],'是' if s['hasBirthdayVideo'] else '否',s['in'],s['out'],s['in']-s['out'],s['bi'],s['partners'],src_type.get(nm,''),givers]
        for col,v in enumerate(vals,1):
            cell=ws.cell(row=rr,column=col,value=v); cell.font=BODY_FONT; cell.border=BORDER
            cell.alignment=Alignment(vertical='center',wrap_text=(col==12),horizontal='center' if 3<=col<=11 else 'left')
            if rr%2==0: cell.fill=ALT_FILL
            if col==3: cell.font=Font(size=10,name='Microsoft YaHei',color=BAND_COLOR_HEX[b],bold=True)
        rr+=1
widths(ws,[10.5,10,15,6,10,9.5,9.5,8,10,9.5,21,70]); ws.freeze_panes='B2'; ws.auto_filter.ref=f'A1:L{rr-1}'

# ---------- 4 双向关系 ----------
ws=wb.create_sheet('双向关系'); ws.sheet_view.showGridLines=False
heads=['序号','角色 A','A 的乐队','角色 B','B 的乐队','A→B：语音互动内容','A→B：来源','B→A：语音互动内容','B→A：来源']
for i,h in enumerate(heads,1): ws.cell(row=1,column=i,value=h)
style_header(ws,1,len(heads))
D=defaultdict(list)
for r in rows:
    if not r['self']: D[(r['speaker'],r['recipient'])].append(r)
bis=[p for p in pairs if p['bi']]; bis.sort(key=lambda p:(bkey(p['a']),bkey(p['b'])))
rr=2
for i,p in enumerate(bis,1):
    d1=D[(p['a'],p['b'])][0]; d2=D[(p['b'],p['a'])][0]
    vals=[i,p['a'],chars[p['a']]['band'],p['b'],chars[p['b']]['band'],d1['content'],f"{d1['bvid']} · {d1['timestamp']}",d2['content'],f"{d2['bvid']} · {d2['timestamp']}"]
    for col,v in enumerate(vals,1):
        cell=ws.cell(row=rr,column=col,value=v); cell.font=BODY_FONT; cell.border=BORDER
        cell.alignment=Alignment(vertical='center',wrap_text=(col in (6,8)),horizontal='center' if col in (1,3,5,7,9) else 'left')
        if rr%2==0: cell.fill=ALT_FILL
    ws.cell(row=rr,column=7).hyperlink=d1['url']; ws.cell(row=rr,column=9).hyperlink=d2['url']
    for col in (7,9): ws.cell(row=rr,column=col).font=Font(size=10,name='Microsoft YaHei',color='1A56DB',underline='single')
    rr+=1
widths(ws,[5.5,10.5,14,10.5,14,50,15,50,15]); ws.freeze_panes='C2'; ws.auto_filter.ref=f'A1:I{rr-1}'

# ---------- 5 缺失与覆盖 ----------
ws=wb.create_sheet('缺失与覆盖'); ws.sheet_view.showGridLines=False
ws['B2']='缺失清单与覆盖核对'; ws['B2'].font=TITLE_FONT
ws['B3']='寿星侧缺失：0 位（40/40 全覆盖）。40 位角色也都在生日视频中作为祝福者出现；收到合计 %d = 送出合计 %d 条。'%(in_tot,out_tot); ws['B3'].font=SUB_FONT
r=5
ws.cell(row=r,column=2,value='核对项').font=Font(bold=True,size=10,name='Microsoft YaHei',color='FFFFFF'); ws.cell(row=r,column=2).fill=HDR_FILL
for col,h in enumerate(['核对项','数值','说明'],2): 
    c=ws.cell(row=r,column=col,value=h); c.fill=HDR_FILL; c.font=HDR_FONT; c.border=BORDER; c.alignment=Alignment(horizontal='center')
checks=[('生日视频覆盖寿星','40 / 40','39 期视频：青青叶摩卡 23 + 小鹰天狼 16；双子合期；丸山彩为 2025 替代'),('他人祝福语音条目',nonself,'另有寿星本人语音 %d 条，合计 %d 条'%(selfn,len(rows))),('收到合计 = 送出合计',f'{in_tot} = {out_tot}','每条祝福同时计入收到与送出，总量必然相等'),('有向关系 A→B',ndir,'爱音→乐奈有 2 条语音，按 1 条关系计'),('无向连线',len(pairs),'任一方向存在即连线'),('双向互祝',nbi,'A→B 且 B→A 同时存在'),('寿星侧缺失',0,'无')]
r+=1
for name,val,note in checks:
    ws.cell(row=r,column=2,value=name).font=BODY_FONT; ws.cell(row=r,column=3,value=val).font=BODY_FONT; ws.cell(row=r,column=4,value=note).font=BODY_FONT
    for col in (2,3,4): ws.cell(row=r,column=col).border=BORDER; ws.cell(row=r,column=col).alignment=Alignment(wrap_text=(col==4),vertical='center',horizontal='center' if col==3 else 'left')
    r+=1
r+=2
ws.cell(row=r,column=2,value='2025 年替代来源（1 位）').font=Font(bold=True,size=11,name='Microsoft YaHei',color='B45309'); r+=1
for col,h in enumerate(['角色','乐队','生日','视频标题','BV号','祝福条数','说明'],2):
    c=ws.cell(row=r,column=col,value=h); c.fill=HDR_FILL; c.font=HDR_FONT; c.border=BORDER; c.alignment=Alignment(horizontal='center')
r+=1
for x in MD.FALLBACK:
    vals=[x['name'],x['band'],x['birthday'],x['title'],x['bv'],x['n'],x['note']]
    for k,v in enumerate(vals,2):
        c=ws.cell(row=r,column=k,value=v); c.font=BODY_FONT; c.border=BORDER; c.alignment=Alignment(wrap_text=(k==8),vertical='center',horizontal='center' if k in (2,3,4,6,7) else 'left')
    ws.cell(row=r,column=6).hyperlink=f"https://www.bilibili.com/video/{x['bv']}"; ws.cell(row=r,column=6).font=Font(size=10,name='Microsoft YaHei',color='1A56DB',underline='single')
    r+=1
r+=2
ws.cell(row=r,column=2,value='由小鹰天狼补齐的 2026 年生日语音（16 位；横屏资料页截图版式）').font=Font(bold=True,size=11,name='Microsoft YaHei',color='1B2440'); r+=1
for col,h in enumerate(['角色','乐队','生日','视频标题','BV号','祝福条数(不含本人)','来源类型'],2):
    c=ws.cell(row=r,column=col,value=h); c.fill=HDR_FILL; c.font=HDR_FONT; c.border=BORDER; c.alignment=Alignment(horizontal='center')
r+=1
for x in MD.RESOLVED:
    vals=[x['name'],x['band'],x['birthday'],x['title'],x['bv'],x['n'],'小鹰天狼 · 2026 国服']
    for k,v in enumerate(vals,2):
        c=ws.cell(row=r,column=k,value=v); c.font=BODY_FONT; c.border=BORDER; c.alignment=Alignment(vertical='center',horizontal='center' if k in (2,3,4,6,7) else 'left')
    ws.cell(row=r,column=6).hyperlink=f"https://www.bilibili.com/video/{x['bv']}"; ws.cell(row=r,column=6).font=Font(size=10,name='Microsoft YaHei',color='1A56DB',underline='single')
    r+=1
widths(ws,[2.5,15,12,14,40,13,11,45])
r+=2
ws.cell(row=r,column=2,value=MD.SCOPE_NOTE).font=DIM_FONT

# ---------- 6 来源视频 ----------
ws=wb.create_sheet('来源视频'); ws.sheet_view.showGridLines=False
heads=['序号','寿星','乐队','生日','视频标题','BV号','发布日期','UP主/系列','祝福条数(不含本人)','含本人总条数','链接']
for i,h in enumerate(heads,1): ws.cell(row=1,column=i,value=h)
style_header(ws,1,len(heads))
srcs=[]
for bv in list(DS.VIDEOS.keys())+list(XYS.VIDEOS.keys()):
    rs=[r for r in rows if r['bvid']==bv]; rec=[]
    for r in rs:
        if r['recipient'] not in rec: rec.append(r['recipient'])
    n=sum(1 for r in rs if not r['self'])
    if bv in PUB: pub=PUB[bv]
    elif bv in extra: pub=time.strftime('%Y-%m-%d',time.localtime(extra[bv]['pubdate']))
    else: pub=time.strftime('%Y-%m-%d',time.localtime(meta[bv]['pubdate']))
    if bv in XYS.VIDEOS:
        group='小鹰天狼 · '+'2025替代' if bv=='BV14xBqByE1o' else '小鹰天狼 · 2026国服'
    else:
        group='青青叶摩卡 · '+'合集内' if DS.VIDEOS[bv]['in_collection'] else '青青叶摩卡 · 合集外补充'
    srcs.append({'recips':rec,'names':' & '.join(rec),'band':' / '.join(dict.fromkeys(chars[x]['band'] for x in rec)),'bday':chars[rec[0]]['birthday'],'title':rs[0]['title'],'bvid':bv,'pub':pub,'group':group,'n':n,'tot':len(rs)})
srcs.sort(key=lambda s:(bkey(s['recips'][0]),s['bvid']))
rr=2
for i,s in enumerate(srcs,1):
    vals=[i,s['names'],s['band'],s['bday'],s['title'],s['bvid'],s['pub'],s['group'],s['n'],s['tot'],f"https://www.bilibili.com/video/{s['bvid']}"]
    for col,v in enumerate(vals,1):
        cell=ws.cell(row=rr,column=col,value=v); cell.font=BODY_FONT; cell.border=BORDER
        cell.alignment=Alignment(vertical='center',wrap_text=(col==5),horizontal='center' if col in (1,3,4,6,7,8,9,10) else 'left')
        if rr%2==0: cell.fill=ALT_FILL
    ws.cell(row=rr,column=11).hyperlink=vals[10]; ws.cell(row=rr,column=11).font=Font(size=10,name='Microsoft YaHei',color='1A56DB',underline='single')
    if '2025' in s['group'] or '合集外' in s['group'] or '小鹰天狼' in s['group']:
        ws.cell(row=rr,column=8).fill=PatternFill('solid',fgColor='FFF6E0' if '2025' not in s['group'] else 'FDE8E8'); ws.cell(row=rr,column=8).font=Font(size=9.5,bold=True,name='Microsoft YaHei',color='B45309' if '2025' not in s['group'] else 'B91C1C')
    rr+=1
widths(ws,[5.5,12,22,6,44,12.5,11.5,24,12,11,40]); ws.freeze_panes='C2'; ws.auto_filter.ref=f'A1:K{rr-1}'

wb.save('deliverables/角色生日祝福语音数据.xlsx')
print('xlsx saved', len(srcs),'sources')
