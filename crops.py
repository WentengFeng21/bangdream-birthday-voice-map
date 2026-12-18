import json, sys, os
from PIL import Image, ImageDraw
# usage: crops.py outname bv:idx bv:idx ...
out=sys.argv[1]
items=[]
for spec in sys.argv[2:]:
    bv,idx=spec.split(':'); idx=int(idx)
    sl=json.load(open(f'data/slides3_{bv}.json'))
    s=[x for x in sl if x['idx']==idx][0]
    band=s['band']
    im=Image.open(f'media/frames/{bv}/{s["frame"]}')
    W=im.width
    top=max(0,band[0]-30); bot=min(im.height,band[1]+230)
    crop=im.crop((0,top,min(W,1000),bot))
    scale=900/crop.width
    crop=crop.resize((900,int(crop.height*scale)))
    items.append((f"{bv} #{idx} frame {s['frame']} band {band}",crop))
H=sum(c.height+26 for _,c in items)+6
sheet=Image.new('RGB',(900,H),'white'); dr=ImageDraw.Draw(sheet); y=0
for label,c in items:
    dr.text((6,y+6),label,fill='black'); y+=24
    sheet.paste(c,(0,y)); y+=c.height+2
sheet.save(out,quality=88); print(out,sheet.size)
