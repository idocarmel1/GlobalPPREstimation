import hashlib,json,urllib.request,zipfile,io
from pathlib import Path
from datetime import datetime,timezone

run=Path(__file__).resolve().parents[1]
dst=run/'inputs'/'ices_repository'
urls=[
('public_subfolders',"https://www.ices.dk/community/_api/web/GetFolderByServerRelativeUrl('/community/Documents/Expert%20Groups/WGSAM')/Folders",'wgsam_public_folders.json'),
('north_sea_keyrun_outputs','https://www.ices.dk/community/Documents/Expert%20Groups/WGSAM/EwE-NS_KeyRun%202015%20Outputs.zip','EwE-NS_KeyRun_2015_Outputs.zip'),
]
qa=[]
for name,url,filename in urls:
    rec={'name':name,'url':url,'retrieved_utc':datetime.now(timezone.utc).isoformat()}
    try:
        req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0','Accept':'application/json;odata=verbose' if name=='public_subfolders' else '*/*'})
        with urllib.request.urlopen(req,timeout=35) as response:
            data=response.read()
            rec.update(status=response.status,final_url=response.url,content_type=response.headers.get('Content-Type'),bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),path='inputs/ices_repository/'+filename)
        (dst/filename).write_bytes(data)
        if name=='public_subfolders':
            parsed=json.loads(data)
            rec['folders']=[{k:item.get(k) for k in ['Name','ServerRelativeUrl','ItemCount']} for item in parsed.get('d',{}).get('results',[])]
        else:
            with zipfile.ZipFile(io.BytesIO(data)) as archive:
                rec['members']=[{'name':item.filename,'bytes':item.file_size} for item in archive.infolist()]
                rec['database_members']=[item.filename for item in archive.infolist() if item.filename.lower().endswith(('.eweaccdb','.ewemdb','.accdb','.mdb'))]
                rec['member_count']=len(rec['members'])
    except Exception as exc:
        rec['error']=str(exc)
    qa.append(rec)
    print(json.dumps({k:v for k,v in rec.items() if k!='members'},ensure_ascii=False),flush=True)
(run/'qa'/'ices_output_checks.json').write_text(json.dumps(qa,indent=2,ensure_ascii=False),encoding='utf-8')
