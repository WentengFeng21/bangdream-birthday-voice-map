# -*- coding: utf-8 -*-
import json, os, re, time
import dataset_source as DS
import dataset_xy as XYS

meta={m['bvid']:m for m in json.load(open('data/videos_meta.json'))}
extra=json.load(open('data/extra_meta.json'))
meta['BV1xhJB6NEJJ']={'title':'[Bang Dream!]2026国服白金燐子生日全员祝福语音','pubdate':'2026-10-17'}
meta['BV1TCKE6EEsb']={'title':'[Bang Dream!]国服2026朝日六花生日全员祝福语音','pubdate':'2026-07-17'}

BANDS = {
 "户山香澄":"Poppin'Party","花园多惠":"Poppin'Party","牛込里美":"Poppin'Party","山吹沙绫":"Poppin'Party","市谷有咲":"Poppin'Party",
 "美竹兰":"Afterglow","青叶摩卡":"Afterglow","上原绯玛丽":"Afterglow","宇田川巴":"Afterglow","羽泽鸫":"Afterglow",
 "凑友希那":"Roselia","冰川纱夜":"Roselia","今井莉莎":"Roselia","宇田川亚子":"Roselia","白金燐子":"Roselia",
 "弦卷心":"Hello, Happy World!","濑田薰":"Hello, Happy World!","北泽育美":"Hello, Happy World!","松原花音":"Hello, Happy World!","奥泽美咲":"Hello, Happy World!",
 "丸山彩":"Pastel*Palettes","冰川日菜":"Pastel*Palettes","白鹭千圣":"Pastel*Palettes","大和麻弥":"Pastel*Palettes","若宫伊芙":"Pastel*Palettes",
 "仓田真白":"Morfonica","桐谷透子":"Morfonica","广町七深":"Morfonica","二叶筑紫":"Morfonica","八潮瑠唯":"Morfonica",
 "和奏瑞依":"RAISE A SUILEN","朝日六花":"RAISE A SUILEN","佐藤益木":"RAISE A SUILEN","鳰原令王那":"RAISE A SUILEN","珠手知由":"RAISE A SUILEN",
 "高松灯":"MyGO!!!!!","千早爱音":"MyGO!!!!!","要乐奈":"MyGO!!!!!","长崎素世":"MyGO!!!!!","椎名立希":"MyGO!!!!!",
}
ALIAS = {"和奏瑞依":"LAYER","朝日六花":"LOCK","佐藤益木":"MASKING","鳰原令王那":"PAREO","珠手知由":"CHU²","奥泽美咲":"米歇尔"}
ALLV={**DS.VIDEOS, **XYS.VIDEOS}

def src_note(bv):
    if bv in DS.VIDEOS:
        return "UP主“青青叶摩卡”《合集·生日》" if DS.VIDEOS[bv]['in_collection'] else "UP主“青青叶摩卡”合集外同日系列投稿（补充）"
    if bv=='BV14xBqByE1o':
        return "UP主“小鹰天狼”丸山彩生誕祭纪念语音（仅简中服，2025-12-27，替代2026）"
    return "UP主“小鹰天狼”国服生日成员祝福语音（横屏资料页截图版式，补充）"

rows=[]; bad=[]
for bv,v in ALLV.items():
    slp=f'data/slides3_{bv}.json' if bv in DS.VIDEOS else f'data/xy2_{bv}.json'
    sl={s['idx']:s for s in json.load(open(slp))}
    for it in v['items']:
        spk,text,idxs=it[0],it[1],it[2]
        recip=it[3] if len(it)>3 else v['recipient']
        for k in idxs:
            if k not in sl or (not sl[k].get('lines') and not sl[k].get('dlg')):
                bad.append((bv,k,sl.get(k,{}).get('name'),sl.get(k,{}).get('dlg')))
        t=(sl[idxs[0]]['frame'] if False else 0)
        if bv in DS.VIDEOS:
            fr=sl[idxs[0]]['best_frame']; t=(fr-1)/2.0
        else:
            fr=int(sl[idxs[0]]['frame'].split('_')[1].split('.')[0]); t=(fr-1)/2.0
        title=meta[bv]['title'] if bv in meta else extra[bv]['title']
        rows.append({
          "recipient":recip,"recipient_band":BANDS[recip],
          "speaker":spk,"speaker_band":BANDS[spk],
          "self": spk==recip,"content":text,
          "slide":",".join(str(i) for i in idxs),"timestamp":f"{int(t//60):02d}:{int(t%60):02d}",
          "bvid":bv,"title":title,"url":f"https://www.bilibili.com/video/{bv}?t={int(t)}",
          "in_collection": bool(v.get('in_collection')),
          "source_group":"青青叶摩卡" if bv in DS.VIDEOS else "小鹰天狼",
          "year":"2025替代" if bv=='BV14xBqByE1o' else "2026",
          "source_note": src_note(bv),
        })
print('rows',len(rows),'bad',bad)
json.dump(rows,open('data/final.json','w'),ensure_ascii=False,indent=1)

chars=list(BANDS.keys())
speakers=sorted({r['speaker'] for r in rows},key=chars.index)
recips=sorted({r['recipient'] for r in rows},key=chars.index)
print('寿星数',len(recips),'祝福者角色数',len(speakers),'出现角色总数',len(set(speakers)|set(recips)))
print('未收到过祝福的:',[c for c in chars if c not in recips])
print('未送出过祝福的:',[c for c in chars if c not in speakers])
