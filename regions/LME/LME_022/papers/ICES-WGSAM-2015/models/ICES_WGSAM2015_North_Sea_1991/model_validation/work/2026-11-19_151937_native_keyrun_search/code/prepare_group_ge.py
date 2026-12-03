from pathlib import Path
import csv, hashlib, json
import pdfplumber

ROOT = Path.cwd()
MODEL = ROOT / 'regions/LME/LME_022/papers/ICES-WGSAM-2015/models/ICES_WGSAM2015_North_Sea_1991'
RUN = MODEL / 'model_validation/work/2026-11-19_151937_native_keyrun_search'
PDF = MODEL.parent.parent / 'sources/ICES_WGSAM_2015.pdf'
for sub in ('inputs','outputs','qa','code'):
    (RUN/sub).mkdir(parents=True,exist_ok=True)
protected = [MODEL/'model.json', ROOT/'regions/LME/LME_022/LME_022.xlsx', ROOT/'Project.xlsx', MODEL/'model_validation/validation.docx', MODEL/'model_validation/taxon_mapping.xlsx']
def ident(p):
    return {'path':p.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
baseline = RUN/'qa/group_ge_protected_before.json'
if not baseline.exists():
    baseline.write_text(json.dumps([ident(p) for p in protected],indent=2),encoding='utf-8')
with (MODEL/'extracted_tables/evidence/report_basic_comparison.csv').open(encoding='utf-8-sig',newline='') as f:
    rows=list(csv.DictReader(f))
doc=pdfplumber.open(PDF)
pages={}
for n in range(108,112):
    pg=doc.pages[n-1]
    pages[n]={'text':pg.extract_text(),'words':pg.extract_words()}
    dest=RUN/f'qa/ices_table2_1_pdf_page_{n}.png'
    if not dest.exists():
        pg.to_image(resolution=130).save(dest)
(RUN/'inputs/group_ge_source_pages.json').write_text(json.dumps(pages,indent=2,ensure_ascii=False),encoding='utf-8')
(RUN/'inputs/group_ge_source_identities.json').write_text(json.dumps([ident(PDF),ident(MODEL/'model.json'),ident(MODEL/'extracted_tables/evidence/report_basic_comparison.csv')],indent=2),encoding='utf-8')
m=json.loads((MODEL/'model.json').read_text(encoding='utf-8-sig'))
print(json.dumps({'groups':[(g['group_seq'],g['group_name'],g['pp'],g['pb'],g['qb']) for g in m['group']], 'rows':len(rows),'rendered_pages':list(pages)},indent=2))
