from pathlib import Path
import urllib.request,json,hashlib,datetime
RUN=Path(__file__).resolve().parents[1]
OUT=RUN/'inputs/ices_repository';OUT.mkdir(parents=True,exist_ok=True)
urls={
 'report_figshare_record':'https://api.figshare.com/v2/articles/18614894',
 'wgsam_page':'https://www.ices.dk/community/groups/Pages/WGSAM.aspx',
}
results=[]
for name,url in urls.items():
 row={'name':name,'requested_url':url,'retrieved_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
 try:
  req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
  with urllib.request.urlopen(req,timeout=40) as r:
   raw=r.read();row.update(status=r.status,final_url=r.url,bytes=len(raw),content_type=r.headers.get('Content-Type'))
  dest=OUT/(name+('.json' if name.endswith('record') else '.html'));dest.write_bytes(raw)
  row.update(path=str(dest.relative_to(RUN)).replace('\\','/'),sha256=hashlib.sha256(raw).hexdigest())
  if name.endswith('record'):
   data=json.loads(raw);print(json.dumps({k:data.get(k) for k in ['id','title','doi','description','files','related_materials','references','url','url_public_html']},ensure_ascii=False,indent=2))
  else:
   from html.parser import HTMLParser
   class Links(HTMLParser):
    def handle_starttag(self,tag,attrs):
     if tag=='a':
      d=dict(attrs);u=d.get('href','')
      if any(s in u.lower() for s in ['2015','ewe','ecopath','keyrun','key-run','key run']):print(u)
   Links().feed(raw.decode('utf8','replace'))
 except Exception as e:row['error']=repr(e)
 results.append(row)
(RUN/'qa').mkdir(exist_ok=True)
(RUN/'qa/ices_repository_search.json').write_text(json.dumps(results,indent=2),encoding='utf8')
print(json.dumps(results,indent=2))
