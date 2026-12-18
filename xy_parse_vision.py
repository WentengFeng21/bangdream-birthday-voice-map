import json, glob, os
from PIL import Image, ImageDraw
V=json.load(open('data/xy_vision.json'))
def parse(items, W, H):
    reg=[it for it in items if it['x1']<=1100 and it['y0']>=int(H*0.50) and it['y1']<=H and it['conf']>=0.2]
    reg.sort(key=lambda x:((x['y0']+x['y1'])/2, x['x0']))
    lines=[]
    for f in reg:
        yc=(f['y0']+f['y1'])/2; placed=False
        for ln in lines:
            if abs(yc-ln['yc'])<=19:
                ln['frags'].append(f); ln['yc']=(ln['yc']*len(ln['frags'])+yc)/(len(ln['frags'])+1); placed=True; break
        if not placed: lines.append({'yc':yc,'frags':[f]})
    lines.sort(key=lambda l:l['yc'])
    out=[]
    for ln in lines:
        fr=sorted(ln['frags'],key=lambda x:x['x0'])
        out.append(''.join(f['text'] for f in fr))
    name=''; dlg=out
    if out and len(out[0])<=10 and len(out)>1:
        name=out[0]; dlg=out[1:]
    elif len(out)==1:
        if len(out[0])<=10: name=out[0]; dlg=[]
        else: dlg=out
    return name, dlg, [round(l['yc']) for l in lines]
outall={}
for f in sorted(glob.glob('data/xy_slides_BV*.json')):
    bv=os.path.basename(f)[10:-5]
    sl=json.load(open(f))['slides']
    res=[]
    for s in sl:
        b,e=s['b'],s['e']
        trials=[]
        for fi in sorted(set([e,max(b,e-1),max(b,e-2),max(b,e-3)])):
            p=f'media/xy_frames/{bv}/f_{fi+1:03d}.jpg'
            its=V.get(p,[])
            name,dlg,ys=parse(its,1920,888)
            trials.append({'fi':fi,'frame':f'f_{fi+1:03d}.jpg','name':name,'dlg':dlg,'total':sum(len(x) for x in dlg)})
        best=sorted(trials,key=lambda t:((1 if t['name'] else 0)*1 + (1 if t['dlg'] else 0)*2, t['total'], t['fi']))[-1]
        if not best['name'] and not best['dlg']: continue
        res.append({'idx':len(res)+1,'b':b,'e':e,'frame':best['frame'],'name':best['name'],'dlg':best['dlg'],
                    'trials':[{'frame':t['frame'],'name':t['name'],'dlg':t['dlg']} for t in trials]})
    outall[bv]=res
    json.dump(res,open(f'data/xy2_{bv}.json','w'),ensure_ascii=False,indent=1)
    # name+dialog sheet crop per slide (for verification when needed)
    rows=len(res); RH=250; RW=920
    sheet=Image.new('RGB',(RW+56,rows*RH+10),'white'); dr=ImageDraw.Draw(sheet)
    for i,s in enumerate(res):
        im=Image.open(f'media/xy_frames/{bv}/{s["frame"]}')
        crop=im.crop((260,585,1120,835)).resize((RW,int(250*RW/860)))
        sheet.paste(crop,(52,i*RH+2)); dr.text((6,i*RH+110),f"#{s['idx']}",fill='black')
    os.makedirs('data/xy_review',exist_ok=True); sheet.save(f'data/xy_review/{bv}.jpg',quality=88)
    print(bv,len(res))
