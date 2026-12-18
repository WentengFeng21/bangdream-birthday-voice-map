import json, subprocess, urllib.parse, hashlib, time, re
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
TAB=[46,47,18,2,53,8,23,32,15,50,10,31,58,3,45,35,27,43,5,49,33,9,42,19,29,28,14,39,12,38,41,13,37,48,7,16,24,55,40,61,26,17,0,1,60,51,30,4,22,25,54,21,56,59,6,63,57,62,11,36,20,34,44,52]
class Bili:
    def __init__(self):
        self.cookie_file='data/cookies.txt'
        self.req('https://www.bilibili.com/')
        d=self.get('https://api.bilibili.com/x/web-interface/nav')
        w=d['data']['wbi_img']
        self.img=w['img_url'].split('/')[-1].split('.')[0]
        self.sub=w['sub_url'].split('/')[-1].split('.')[0]
        raw=self.img+self.sub
        self.mixin=''.join(raw[i] for i in TAB)[:32]
    def curl(self,url):
        return subprocess.run(["curl","-sS","-m","25","-A",UA,"-b",self.cookie_file,"-c",self.cookie_file,"-H","Referer: https://www.bilibili.com/","-H","Origin: https://www.bilibili.com",url],capture_output=True,text=True).stdout
    def req(self,url): self.curl(url)
    def get(self,url):
        t=self.curl(url)
        try: return json.loads(t)
        except: return {"_raw":t[:300]}
    def sign(self,params):
        params=dict(params); params['wts']=int(time.time())
        q='&'.join(f"{k}={urllib.parse.quote(str(params[k]),safe='')}" for k in sorted(params))
        params['w_rid']=hashlib.md5((q+self.mixin).encode()).hexdigest()
        return '&'.join(f"{k}={urllib.parse.quote(str(params[k]),safe='')}" for k in sorted(params))
if __name__=='__main__':
    b=Bili()
    print('mixin',b.mixin)
    d=b.get("https://api.bilibili.com/x/space/wbi/arc/search?"+b.sign({"mid":662911694,"pn":1,"ps":50,"order":"pubdate"}))
    print(d.get('code'),d.get('message'))
    dd=d.get('data') or {}
    print((dd.get('page') or {}))
    for v in ((dd.get('list') or {}).get('vlist') or []):
        print(v['bvid'],v['created'],v['play'],v['title'])
