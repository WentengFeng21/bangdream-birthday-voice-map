import json, subprocess, urllib.parse, re, time, sys
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
def search(kw,page=1,order='totalrank'):
    url="https://api.bilibili.com/x/web-interface/search/type?search_type=video&keyword="+urllib.parse.quote(kw)+f"&page={page}&order={order}"
    r=subprocess.run(["curl","-sS","-m","25","-A",UA,"-b","data/cookies.txt","-H","Referer: https://search.bilibili.com/",url],capture_output=True,text=True)
    try: return json.loads(r.stdout)
    except: return {"_raw":r.stdout[:200]}
names=sys.argv[1:]
out={}
for n in names:
    seen={}
    for kw in [f"{n} 2026 生日 祝福语音",f"{n} 2026 生日语音",f"邦邦 {n} 2026 生日 全员"]:
        d=search(kw)
        if d.get('code')!=0:
            print('ERR',kw,d.get('code'),d.get('message'),flush=True); time.sleep(4); continue
        for it in (d.get('data') or {}).get('result') or []:
            t=re.sub('<.*?>','',it.get('title',''))
            if '2026' in t or '2026' in (it.get('description','') or ''):
                seen[it['bvid']]={"title":t,"author":it.get('author'),"pubdate":it.get('pubdate'),"play":it.get('play'),"desc":(it.get('description') or '')[:200]}
        time.sleep(1.5)
    out[n]=seen
    print('###',n,len(seen),flush=True)
    for bv,v in sorted(seen.items(),key=lambda x:-x[1]['play'])[:12]:
        print(f"   {bv} | {v['author']} | {v['pubdate']} | {v['play']} | {v['title']}",flush=True)
json.dump(out,open(f'data/search2_{"_".join(names)[:20]}.json','w'),ensure_ascii=False,indent=1)
