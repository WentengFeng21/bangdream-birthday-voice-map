import json, subprocess, time
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
def get(url):
    r=subprocess.run(["curl","-sS","-m","25","-A",UA,"-H","Referer: https://www.bilibili.com/",url],capture_output=True,text=True)
    try: return json.loads(r.stdout)
    except Exception as e: return {"_raw":r.stdout[:300],"_err":str(e)}
meta=json.load(open('data/videos_meta.json'))
for m in meta:
    rc=[]
    for pn in (1,2,3):
        rep=get(f"https://api.bilibili.com/x/v2/reply?type=1&oid={m['aid']}&sort=2&ps=20&pn={pn}")
        if rep.get('code')!=0:
            print(m['bvid'],'ERR',rep.get('code'),rep.get('message')); break
        replies=(rep.get('data') or {}).get('replies') or []
        for r in replies:
            rc.append({"user":r['member']['uname'],"mid":r['member']['mid'],"like":r['like'],"msg":r['content']['message'],"ctime":r['ctime']})
            for sub in (r.get('replies') or []):
                rc.append({"user":sub['member']['uname'],"mid":sub['member']['mid'],"like":sub['like'],"msg":sub['content']['message'],"ctime":sub['ctime'],"sub":True})
        total=(rep.get('data') or {}).get('page',{}).get('count',0)
        if pn*20>=total: break
        time.sleep(0.5)
    m['replies']=rc; m['reply_count']=total
    print(m['bvid'], m['title'], 'replies:',len(rc))
    for r in rc[:6]:
        print('   -',r['user'],r['like'],'|',r['msg'][:150].replace('\n',' / '))
    time.sleep(0.5)
json.dump(meta,open('data/videos_meta.json','w'),ensure_ascii=False,indent=1)
