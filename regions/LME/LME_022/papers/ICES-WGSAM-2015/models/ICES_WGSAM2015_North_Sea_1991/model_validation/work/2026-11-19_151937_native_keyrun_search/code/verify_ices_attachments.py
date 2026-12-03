import hashlib,json,urllib.request,urllib.parse
from pathlib import Path
from datetime import datetime,timezone

run=Path(__file__).resolve().parents[1]
dst=run/'inputs'/'ices_repository'
qa=[]
urls=[
('official_report','https://ndownloader.figshare.com/files/33392375','WGSAM_2015_Full_report_official.pdf'),
('public_folder_listing',"https://www.ices.dk/community/_api/web/GetFolderByServerRelativeUrl('/community/Documents/Expert%20Groups/WGSAM')/Files",'wgsam_public_files.json'),
]
for name,url,filename in urls:
    rec={'name':name,'url':url,'retrieved_utc':datetime.now(timezone.utc).isoformat()}
    try:
        req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0','Accept':'application/json;odata=verbose' if name=='public_folder_listing' else 'application/pdf'})
        with urllib.request.urlopen(req,timeout=35) as response:
            data=response.read()
            rec.update(status=response.status,final_url=response.url,content_type=response.headers.get('Content-Type'),bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),md5=hashlib.md5(data).hexdigest(),path='inputs/ices_repository/'+filename)
        (dst/filename).write_bytes(data)
        if name=='public_folder_listing':
            parsed=json.loads(data)
            rec['files']=[{k:item.get(k) for k in ['Name','ServerRelativeUrl','Length','TimeLastModified']} for item in parsed.get('d',{}).get('results',[])]
    except Exception as exc:
        rec['error']=str(exc)
    qa.append(rec)
    print(json.dumps(rec,ensure_ascii=False),flush=True)
(run/'qa'/'ices_attachment_checks.json').write_text(json.dumps(qa,indent=2,ensure_ascii=False),encoding='utf-8')
