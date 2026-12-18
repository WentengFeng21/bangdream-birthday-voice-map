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
    for kw in [f"{n} 生日语音 2025",f"{n} 2025 生日 祝福语音",f"{n} 2026 生日语音",f"{n} 生日 全员祝福"]:
        for pg in (1,2):
            d=search(kw,pg)
            if d.get('code')!=0:
                time.sleep(4); continue
            res=(d.get('data') or {}).get('result') or []
            for it in res:
                t=re.sub('<.*?>','',it.get('title',''))
                if re.search(r'生日|生贺|誕生日|祝福|生诞|生誕', t) and re.search(r'语音|祝福|祝贺|生快|生日快乐|全员|祝福语|生日会|生诞祭|生賀', t):
                    seen[it['bvid']]={"title":t,"author":it.get('author'),"pubdate":it.get('pubdate'),"play":it.get('play'),"dur":it.get('duration'),"desc":(it.get('description') or '')[:100]}
            time.sleep(1.0)
    out[n]=seen
    print('###',n,len(seen),flush=True)
    for bv,v in sorted(seen.items(),key=lambda x:-(x[1]['pubdate'] or 0))[:14]:
        ym=time.strftime('%Y-%m',time.localtime(v['pubdate'])) if v['pubdate'] else '?'
        print(f"   {bv} | {v['author']} | {ym} | play={v['play']} | {v['dur']} | {v['title']}",flush=True)
json.dump(out,open('data/search3_'+'_'.join(names)[:20]+'.json','w'),ensure_ascii=False,indent=1)
