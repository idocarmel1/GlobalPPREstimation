from inventory import *
import gzip,re,urllib.parse,xml.etree.ElementTree as ET,zipfile
import numpy as np,pandas as pd
from tools.scientific_helpers.sppr.audited_runtime import decode_lossless
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def load(p):return decode_lossless(json.loads(gzip.decompress(p.read_bytes())))
def main():
 inv=read(STUDY/'evidence/current_inventory.json');rows=read(STUDY/'results/experiments.json');parents=read(STUDY/'evidence/parent_execution.json');floor=[];conservation=[]
 for parent in parents:
  unit=parent['unit_id'];home=STUDY/'evidence'/unit;state=load(home/'effective_parent.json.gz');state=decode_lossless(state) if state.get('type') else state
  parts=read(home/'partitions.json');p=state['p'];before=state.get('M0_before_floor');source_ee=state.get('source_EE');effective=state['M0'];threshold=state.get('ee_threshold',parent['configuration'].get('constructor',{}).get('ee_threshold',.1));replacement=state.get('ee_floor',.1)
  for part in parts:
   f=home/(part['experiment']+'_flows.json.gz')
   if f.exists():
    flow=load(f);H=flow['H'];g=flow['groups'];original=state['_groups_df'];B=H.dot(original.biomass)
    np.testing.assert_allclose(g.biomass,B,rtol=1e-12,atol=1e-12)
    regular=g.index[g.trophic_info=='Regular'];np.testing.assert_allclose(g.loc[regular,'pb']*g.loc[regular,'biomass'],g.loc[regular,'p'],rtol=1e-12,atol=1e-12);np.testing.assert_allclose(g.loc[regular,'qb']*g.loc[regular,'biomass'],g.loc[regular,'q'],rtol=1e-12,atol=1e-12)
    checks=flow['conservation'];assert max(checks.values())<1e-8
    conservation.append({'experiment':part['experiment'],'biomass_and_rates':'pass','maximum_flow_error':max(checks.values()),'self_link_flow':float(sum(flow['diet'].loc[i,i]*g.loc[i,'q'] for i in regular))})
   if before is None or source_ee is None:continue
   for b in part['blocks']:
    if len(b)<2:continue
    P=float(p.loc[b].sum());mb=before.loc[b];se=source_ee.loc[b];ee=1-float(mb.sum())/P if P>0 else np.nan
    known=P>0 and np.isfinite(mb).all() and (mb>=0).all() and np.isfinite(se).all() and ((se>=0)&(se<=1)).all() and 0<=ee<=1
    # Counterfactual bookkeeping only, never run through a calculator.
    after=P*(1-(max(ee,replacement) if ee<threshold else ee)) if known else None
    floor.append({'experiment':part['experiment'],'members':b,'effective_M0_floor_before_merge':float(effective.loc[b].sum()),'hypothetical_M0_floor_after_merge':after,'difference_after_minus_before':after-float(effective.loc[b].sum()) if after is not None else None,'threshold':threshold,'replacement_EE':replacement,'status':'algebraic counterfactual only; not executed or adopted' if known else 'unavailable source eligibility','rule':'pool completed pre-floor M0 and production; then threshold with all constituent source EE valid'})
 dump(STUDY/'results/floor_order_bookkeeping.json',floor);dump(STUDY/'evidence/additional_conservation.json',conservation)
 # Current article XML explicitly names juvenile/adult stanzas and Table 1
 # supports membership. Preserve table row spans as source XML, plus readable cells.
 source=ROOT/'regions/LME/LME_037/papers/LME037-Bacalso-2026/sources/recovered_sources_20260928';article=source/'Bacalso2023_fmars_1099400.xml';root=ET.parse(article).getroot()
 tables=[]
 for table in root.iter('table-wrap'):
  text=' '.join(table.itertext())
  if 'Functional groups and representative taxa' in text:
   tables.append({'id':table.get('id'),'text':re.sub(r'\s+',' ',text),'xml':ET.tostring(table,encoding='unicode')})
 statements=[re.sub(r'\s+',' ',' '.join(el.itertext())) for el in root.iter('p') if 'split into juvenile and adult' in ' '.join(el.itertext())]
 docx=source/'Bacalso2023_DataSheet_1.docx';x=ET.fromstring(zipfile.ZipFile(docx).read('word/document.xml'));ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'};tablesdoc=[]
 for tab in x.findall('.//w:body/w:tbl',ns)[:2]:tablesdoc.append([[''.join(z.text or '' for z in c.findall('.//w:t',ns)) for c in row.findall('w:tc',ns)] for row in tab.findall('w:tr',ns)])
 dump(STUDY/'evidence/visayan_membership_sources.json',{'article':article.relative_to(ROOT).as_posix(),'article_sha256':sha(article),'source_supplement':docx.relative_to(ROOT).as_posix(),'supplement_sha256':sha(docx),'article_table_1':tables,'stage_definition_paragraphs':statements,'supplement_parameter_tables':tablesdoc,'protocol_clarification':'The frozen protocol used three small-pelagic stage pairs. Later article verification also explicitly confirms pelagic-predator juvenile/adult stanzas. The supplement shows different diet exemplars, which does not negate their stage definition. That fourth pair was not added after ratios were inspected. Scads are a source-defined multi-taxon assemblage, not Decapterus alone. This clarifies source interpretation without changing partitions.'})
 # Check local HTML links, excluding anchors and remote URLs.
 broken=[]
 for f in (STUDY/'results').glob('*.html'):
  for raw in re.findall(r'(?:href|src)="([^"]+)"',f.read_text(encoding='utf-8')):
   u=urllib.parse.urlsplit(raw)
   if u.scheme or not u.path:continue
   target=(f.parent/urllib.parse.unquote(u.path)).resolve()
   if not target.exists():broken.append({'file':f.name,'link':raw})
 unchanged=all(sha(ROOT/r['model_path'])==r['model_sha256'] and sha(ROOT/r['report_path'])==r['report_sha256'] for r in inv['pairs']);assert unchanged
 assert sha(ROOT/'Project.xlsx')==inv['project_sha256']
 verify={'status':'pass' if not broken else 'broken links','broken_links':broken,'canonical_models_and_signed_reports_unchanged':unchanged,'Project_xlsx_unchanged':True,'successful_merge_count':sum(r['status']=='pass' and r['type']!='identity' for r in rows),'unavailable_merge_count':sum(r['status']!='pass' and r['type']!='identity' for r in rows),'additional_flow_checks':len(conservation),'floor_order_counterfactual_groups':len(floor),'code_sha256':{p.name:sha(p) for p in (STUDY/'code').glob('*.py')},'figure_visual_review':'ratio_vs_intensity.png and ratio_by_type.png inspected; labels, reference lines, points and failure strip readable','scientific_repair_performed':False}
 dump(STUDY/'evidence/final_verification.json',verify)
 dump(STUDY/'evidence/artifact_manifest.json',{'files':[{'path':p.relative_to(STUDY).as_posix(),'sha256':sha(p),'bytes':p.stat().st_size} for p in STUDY.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.name!='artifact_manifest.json']})
 print(json.dumps(verify,indent=2))
if __name__=='__main__':main()
