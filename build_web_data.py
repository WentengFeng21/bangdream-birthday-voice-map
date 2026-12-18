# -*- coding: utf-8 -*-
import json
from collections import defaultdict, OrderedDict
rows=json.load(open('data/final.json'))
BANDS = OrderedDict([
 ("Poppin'Party", ["户山香澄","花园多惠","牛込里美","山吹沙绫","市谷有咲"]),
 ("Afterglow", ["美竹兰","青叶摩卡","上原绯玛丽","宇田川巴","羽泽鸫"]),
 ("Roselia", ["凑友希那","冰川纱夜","今井莉莎","宇田川亚子","白金燐子"]),
 ("Hello, Happy World!", ["弦卷心","濑田薰","北泽育美","松原花音","奥泽美咲"]),
 ("Pastel*Palettes", ["丸山彩","冰川日菜","白鹭千圣","大和麻弥","若宫伊芙"]),
 ("Morfonica", ["仓田真白","桐谷透子","广町七深","二叶筑紫","八潮瑠唯"]),
 ("RAISE A SUILEN", ["和奏瑞依","朝日六花","佐藤益木","鳰原令王那","珠手知由"]),
 ("MyGO!!!!!", ["高松灯","千早爱音","要乐奈","长崎素世","椎名立希"]),
])
ALIAS={"和奏瑞依":"LAYER","朝日六花":"LOCK","佐藤益木":"MASKING","鳰原令王那":"PAREO","珠手知由":"CHU²","奥泽美咲":"米歇尔"}
BIRTH={"户山香澄":"7/14","花园多惠":"12/4","牛込里美":"3/23","山吹沙绫":"5/19","市谷有咲":"10/27",
"美竹兰":"4/10","青叶摩卡":"9/3","上原绯玛丽":"10/23","宇田川巴":"4/15","羽泽鸫":"1/7",
"凑友希那":"10/26","冰川纱夜":"3/20","今井莉莎":"8/25","宇田川亚子":"7/3","白金燐子":"10/17",
"弦卷心":"8/8","濑田薰":"2/28","北泽育美":"7/30","松原花音":"5/11","奥泽美咲":"10/1",
"丸山彩":"12/27","冰川日菜":"3/20","白鹭千圣":"4/6","大和麻弥":"11/3","若宫伊芙":"6/27",
"仓田真白":"2/19","桐谷透子":"12/16","广町七深":"6/16","二叶筑紫":"9/15","八潮瑠唯":"11/19",
"和奏瑞依":"1/13","朝日六花":"7/17","佐藤益木":"5/12","鳰原令王那":"3/25","珠手知由":"12/7",
"高松灯":"11/22","千早爱音":"9/8","要乐奈":"2/22","长崎素世":"5/27","椎名立希":"8/9",
"丰川祥子":"2/14","若叶睦":"1/14","三角初华":"6/26","八幡海铃":"4/7","祐天寺若麦":"6/1"}
band_of={c:b for b,cs in BANDS.items() for c in cs}
chars=[{"id":c,"name":c,"band":band_of[c],"birthday":BIRTH[c],"alias":ALIAS.get(c,"")} for cs in BANDS.values() for c in cs]
DIR=defaultdict(list)
for r in rows:
    if not r['self']:
        DIR[(r['speaker'],r['recipient'])].append({"content":r['content'],"url":r['url'],"time":r['timestamp'],"bvid":r['bvid'],"title":r['title'],"in_collection":r['in_collection']})
# undirected pairs
pairs=[]
seen=set()
for (a,b) in DIR:
    key=frozenset((a,b))
    if key in seen: continue
    seen.add(key)
    dirs=[]
    if (a,b) in DIR: dirs.append({"from":a,"to":b,"items":DIR[(a,b)]})
    if (b,a) in DIR: dirs.append({"from":b,"to":a,"items":DIR[(b,a)]})
    pairs.append({"a":b if a>b else a,"b":a if a>b else b,"dirs":dirs,"bi":len(dirs)==2})
# node degree
stat={}
for c in [x['id'] for x in chars]:
    inc=[r for r in rows if r['recipient']==c and not r['self']]
    out=[r for r in rows if r['speaker']==c and not r['self']]
    selfm=[r for r in rows if r['recipient']==c and r['self']]
    bi=sum(1 for p in pairs if p['bi'] and c in (p['a'],p['b']))
    partners=set()
    for r in inc: partners.add(r['speaker'])
    for r in out: partners.add(r['recipient'])
    stat[c]={"in":len(inc),"out":len(out),"bi":bi,"partners":len(partners),"hasSelf":bool(selfm),"hasBirthdayVideo":any(r['recipient']==c for r in rows)}
data={"bands":[{"name":b,"members":cs} for b,cs in BANDS.items()],"chars":chars,"pairs":pairs,"stats":stat,
      "rows":rows}
json.dump(data,open('data/web_data.json','w'),ensure_ascii=False)
print('chars',len(chars),'pairs',len(pairs),'bi',sum(p['bi'] for p in pairs),'directed',len(DIR),'rows',len(rows))
