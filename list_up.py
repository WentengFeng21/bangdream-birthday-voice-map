import json,subprocess,time,sys,re
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
mid=sys.argv[1]; name=sys.argv[2]
def get(url):
    r=subprocess.run(["curl","-sS","-m","25","-A",UA,"-b","data/cookies.txt","-H","Referer: https://space.bilibili.com/%s/video"%mid,url],capture_output=True,text=True)
    try: return json.loads(r.stdout)
    except: return {"_raw":r.stdout[:200]}
allv=[]; pn=1
while pn<=12:
    d=get(f"https://api.bilibili.com/x/space/arc/search?mid={mid}&pn={pn}&ps=50&order=pubdate")
    if d.get('code')!=0:
        print('ERR',pn,d.get('code'),d.get('message'),flush=True); time.sleep(8); pn+=0 if d.get('code')==-799 else 0
        if d.get('code') in (-412,): break
        time.sleep(6); continue
    vl=((d.get('data') or {}).get('list') or {}).get('vlist') or []
    total=((d.get('data') or {}).get('page') or {}).get('count')
    print('page',pn,'n',len(vl),'total',total,flush=True)
    for v in vl:
        allv.append({"bvid":v['bvid'],"title":v['title'],"pub":v['created'],"play":v['play'],"dur":v['length'],"desc":v.get('description','')})
    if len(vl)<50: break
    pn+=1; time.sleep(2.5)
    if total and len(allv)>=total: break
json.dump(allv,open(f'data/up_{name}.json','w'),ensure_ascii=False,indent=1)
print('TOTAL',len(allv))
for v in allv:
    if re.search(r'生日|生贺|祝福|誕生|生诞|生誕|全员|大家', v['title']):
        print(v['bvid'],time.strftime('%Y-%m-%d',time.localtime(v['pub'])),v['dur'],v['play'],v['title'])
