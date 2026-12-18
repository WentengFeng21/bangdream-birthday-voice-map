import json, re, time, sys
from bsearch import search
names=["花园多惠","牛込里美","宇田川巴","羽泽鸫","冰川纱夜","白金燐子","濑田薰","丸山彩","冰川日菜","白鹭千圣","仓田真白","桐谷透子","八潮瑠唯","和奏瑞依","鳰原令王那","珠手知由","高松灯","要乐奈","丰川祥子","若叶睦","三角初华","八幡海铃","祐天寺若麦","朝日六花"]
extra={"花园多惠":["多惠","たえ"],"牛込里美":["里美","りみ"],"宇田川巴":["宇田川巴","巴"],"羽泽鸫":["鸫","つぐみ"],"冰川纱夜":["纱夜","さよ"],"白金燐子":["燐子","りんこ"],"濑田薰":["薰","kaoru"],"丸山彩":["丸山彩"],"冰川日菜":["日菜"],"白鹭千圣":["千圣"],"仓田真白":["真白","ましろ"],"桐谷透子":["透子","とうこ"],"八潮瑠唯":["瑠唯","るい"],"和奏瑞依":["和奏瑞依","Layer","layer","レイヤ"],"鳰原令王那":["Pareo","pareo","令王那"],"珠手知由":["珠手知由","CHU2","chu2","チュチュ"],"高松灯":["高松灯"],"要乐奈":["要乐奈","乐奈","らな"],"丰川祥子":["祥子","さきこ"],"若叶睦":["若叶睦","睦"],"三角初华":["初华","ういか"],"八幡海铃":["海铃","うみこ"],"祐天寺若麦":["若麦","にゃむ"],"朝日六花":["朝日六花","六花","ろっか"]}
allres={}
for n in names:
    kws=[f"BangDream 2026 {n} 生日", f"{n} 生日 全员祝福语音", f"邦邦 {n} 生日语音 2026"]
    seen={}
    for kw in kws:
        d=search(kw)
        for it in (d.get('data') or {}).get('result') or []:
            title=re.sub('<.*?>','',it.get('title',''))
            if re.search(r'生日|生贺|誕生日|祝福', title):
                seen[it['bvid']]={"title":title,"author":it.get('author'),"pubdate":it.get('pubdate'),"play":it.get('play'),"dur":it.get('duration')}
        time.sleep(0.8)
    allres[n]=seen
    print('###',n,len(seen))
    for bv,v in sorted(seen.items(),key=lambda x:-x[1]['play']):
        print(f"  {bv} | {v['author']} | {v['pubdate']} | play={v['play']} | {v['title']}")
json.dump(allres,open('data/search_missing.json','w'),ensure_ascii=False,indent=1)
