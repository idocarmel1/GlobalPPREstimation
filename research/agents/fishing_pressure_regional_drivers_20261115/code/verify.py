"""Verify reconciliation, input preservation and report links before delivery."""
from analyze import *
from html.parser import HTMLParser
from urllib.parse import unquote
import sys

class Links(HTMLParser):
    def __init__(self):super().__init__();self.links=[];self.ids=set()
    def handle_starttag(self,tag,attrs):
        at=dict(attrs)
        if at.get('id'):self.ids.add(at['id'])
        for key in ['href','src']:
            if key in at:self.links.append(at[key])

def main():
    identity=read_json(OUT/'identity_checks.json')
    for row in identity['checks']:
        assert row['equal'],row
        if 'current_sha256' in row:assert sha(ROOT/row['path'])==row['current_sha256'],row['path']
    assert sha(ROOT/'interactive_map/trends.html')==identity['figure_html_sha256']
    for r in read_json(OUT/'matrix_audit.json'):
        for f in r['files']:assert sha(ROOT/f['path'])==f['sha256'],f['path']
        assert r['saved_sum_relative_error']<1e-11 and r['equation_max_abs_residual']<1e-6
    primary=read_json(OUT/'primary_source_checks.json')
    for r in primary.values():assert sha(ROOT/r['path'])==r['sha256']
    for r in read_json(OUT/'executed_engine_equations.json'):assert sha(ROOT/r['engine_path'])==r['sha256']
    annual=read_json(OUT/'annual_reproduction.json');assert len(annual)==144
    assert max(r['relative_error'] for r in annual)<1e-11
    params=read_json(OUT/'group_parameters.json');assert len(params)*3==579
    rec=read_json(OUT/'reconciliation.json');assert len(rec)==45
    for r in rec:
        assert math.isclose(r['displayed_delta_tC'],r['group_delta_tC']+r['rounding_residual_tC'],rel_tol=1e-11,abs_tol=1e-6)
        assert math.isclose(r['displayed_delta_tC'],r['taxon_delta_tC'],rel_tol=1e-11,abs_tol=1e-6)
        assert math.isclose(r['group_delta_tC'],r['positive_group_delta_tC']+r['negative_group_delta_tC'],rel_tol=1e-11,abs_tol=1e-6)
    frozen=read_json(STUDY/'inputs/figure_references.json');periods=frozen['periods']
    cohort={r['unit_id'] for r in periods};assert len(cohort)==16
    ordering={}
    for start,end in PERIODS:
        per=f'{start}-{end}';down=[]
        for uid in cohort:
            rr={r['method']:r['ratio'] for r in periods if r['unit_id']==uid and r['period']==per}
            if rr[TE]<rr[BASE]:down.append(uid)
        assert down==['LME_022'],down;ordering[per]={'TE_above_baseline':15,'below_baseline':down}
    html=(STUDY/'report.html').read_text(encoding='utf-8');parser=Links();parser.feed(html)
    checked=[]
    for url in parser.links:
        if url.startswith(('https://','http://','data:')):continue
        path,_,anchor=url.partition('#')
        if not path:assert anchor in parser.ids,url
        else:
            target=(STUDY/unquote(path)).resolve()
            if target!=(OUT/'final_verification.json').resolve():assert target.exists(),url
        checked.append(url)
    # Source-support arithmetic must equal the full simple-minus-baseline result.
    for r in read_json(OUT/'simple_chain_support_split.json'):
        assert math.isclose(r['simple_support_effect_tC']+r['simple_TL_effect_on_supported_tC'],r['simple_total_delta_tC'],rel_tol=1e-11,abs_tol=1e-6)
    result={'status':'PASS','annual_values':144,'period_values':36,'group_coefficients':579,'decompositions':45,
            'matrices':6,'local_report_links_checked':len(checked),'all16_ordering':ordering,
            'max_annual_relative_error':max(r['relative_error'] for r in annual),
            'preservation':'All consumed regional/model/review/workbook, direct-return and primary-source identities still match; published trends HTML unchanged.',
            'visual_qa':'Waterfall PNG and primary thesis table visually inspected. In-app browser could not access the loopback report URL; HTML links and all table states are tested separately.',
            'python':sys.version}
    save('final_verification',result)
    assert (OUT/'final_verification.json').exists()
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()
