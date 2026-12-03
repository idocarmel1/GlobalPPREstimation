"""Read-only scientific inputs; exact literal ratios against rounded ICES Table 2.1."""
from pathlib import Path
from decimal import Decimal, localcontext
from fractions import Fraction
import csv, hashlib, json, re

ROOT=Path.cwd()
MODEL=ROOT/'regions/LME/LME_022/papers/ICES-WGSAM-2015/models/ICES_WGSAM2015_North_Sea_1991'
RUN=MODEL/'model_validation/work/2026-11-19_151937_native_keyrun_search'
SOURCE=MODEL/'extracted_tables/evidence/report_basic_comparison.csv'
NAMES='''Baleen whales
Toothed whales
Seals
Surface-feeding seabirds
Juvenile sharks
Spurdog
Large piscivorous sharks
Small sharks
Juvenile rays
Starry ray + others
Thornback & Spotted ray
Skate + cuckoo ray
Cod (juvenile 0–2)
Cod (adult)
Whiting (juvenile 0–1)
Whiting (adult)
Haddock (juvenile 0–1)
Haddock (adult)
Saithe (juvenile 0–3)
Saithe (adult)
Hake
Blue whiting
Norway pout
Other gadoids (large)
Other gadoids (small)
Monkfish
Gurnards
Herring (juvenile 0–1)
Herring (adult)
Sprat
Mackerel
Horse mackerel
Sandeels
Plaice
Dab
Long-rough dab
Flounder
Sole
Lemon sole
Witch
Turbot
Megrim
Halibut
Dragonets
Catfish (Wolffish)
Large demersal fish
Small demersal fish
Miscellaneous filterfeeding pelagic fish
Squid & cuttlefish
Fish larvae
Carnivorous zooplankton
Herbivorous & Omnivorous zooplankton (copepods)
Gelatinous zooplankton
Large crabs
Nephrops
Epifaunal macrobenthos (mobile grazers)
Infaunal macrobenthos
Shrimp
Small mobile epifauna (swarming crustaceans)
Small infauna (polychaetes)
Sessile epifauna
Meiofauna
Benthic microflora (incl Bacteria protozoa))
Planktonic microflora (incl Bacteria protozoa)
Diving seabirds
Phytoplankton
Detritus - DOM - water column
Detritus - POM - sediment
Discards'''.splitlines()
assert len(NAMES)==69
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def dec(v):
    if v is None or str(v).strip() in ('','.', '-9999'): return None
    return Decimal(str(v))
def text(v):
    if v is None:return None
    if isinstance(v, Fraction):
        with localcontext() as ctx:
            ctx.prec=40
            return str(Decimal(v.numerator)/Decimal(v.denominator))
    return str(v)
def ratio(a,b):return Fraction(a)/Fraction(b) if a is not None and b is not None and b>0 else None
def rounding_interval(literal):
    v=dec(literal)
    if v is None:return None
    half=Decimal(5).scaleb(v.as_tuple().exponent-1)
    return max(Decimal(0),v-half),v+half
def truncation_interval(literal):
    v=dec(literal)
    return (v,v+Decimal(1).scaleb(v.as_tuple().exponent)) if v is not None else None
def classification(v,bounds):
    if v is None or bounds is None:return None
    return 'inside_conservative_printed_precision_interval' if bounds[0]<=v<=bounds[1] else 'outside_conservative_printed_precision_interval'
def pct(delta,base):return Fraction(delta)*100/Fraction(base) if delta is not None and base else None

before=json.loads((RUN/'qa/group_ge_protected_before.json').read_text(encoding='utf-8'))
assert all(sha(ROOT/x['path'])==x['sha256'] for x in before),'Protected input changed before comparison'
model=json.loads((MODEL/'model.json').read_text(encoding='utf-8-sig'))
groups={int(x['group_seq']):x for x in model['group']}
assert set(groups)==set(range(1,70))
with SOURCE.open(encoding='utf-8-sig',newline='') as f: table=list(csv.DictReader(f))
cells={(int(x['source_group']),x['field']):x for x in table}
assert len(cells)==276
pages=json.loads((RUN/'inputs/group_ge_source_pages.json').read_text(encoding='utf-8'))
coordinate_checks=[]
for (seq,field),cell in cells.items():
    if field not in ('pb','qb','ee'):continue
    words=pages[cell['pdf_page']]['words']
    rects=[list(map(float,s.strip().split(','))) for s in cell['bbox_points'].split(';') if s.strip() and s.strip()!='merged row verified visually']
    selected=[w for w in words if any(a-0.1 <=(w['x0']+w['x1'])/2<=c+0.1 and b-0.1<=(w['top']+w['bottom'])/2<=d+0.1 for a,b,c,d in rects)]
    selected.sort(key=lambda w:(round(w['top'],1),w['x0']))
    raw=' '.join(w['text'] for w in selected)
    current=raw.split('(')[0].strip()
    expected=cell['printed_literal_current'] or '.'
    ok=(current==expected)
    coordinate_checks.append({'source_group':seq,'field':field,'expected_current':expected,'extracted_bbox_text':raw,'passed':ok,'pdf_page':int(cell['pdf_page']),'bbox_points':cell['bbox_points']})
failed=[x for x in coordinate_checks if not x['passed']]
(RUN/'qa/group_ge_coordinate_checks.json').write_text(json.dumps(coordinate_checks,ensure_ascii=False,indent=2),encoding='utf-8')
if failed:raise AssertionError(f'Coordinate extraction disagreement: {failed}')

rows=[]
for seq in range(1,70):
    g=groups[seq]; pbc=cells[seq,'pb']; qbc=cells[seq,'qb']; eec=cells[seq,'ee']
    consumer=g['pp']=='0'
    ppb,pqb=dec(g['pb']),dec(g['qb'])
    rpb,rqb=dec(pbc['printed_literal_current']),dec(qbc['printed_literal_current'])
    port=ratio(ppb,pqb) if consumer else None
    report=ratio(rpb,rqb) if consumer else None
    pbi,qbi=rounding_interval(pbc['printed_literal_current']),rounding_interval(qbc['printed_literal_current'])
    pbt,qbt=truncation_interval(pbc['printed_literal_current']),truncation_interval(qbc['printed_literal_current'])
    ri=(ratio(pbi[0],qbi[1]),ratio(pbi[1],qbi[0])) if consumer and pbi and qbi and qbi[0]>0 else None
    ti=(ratio(pbt[0],qbt[1]),ratio(pbt[1],qbt[0])) if consumer and pbt and qbt and qbt[0]>0 else None
    delta=port-report if port is not None and report is not None else None
    why='calculated' if report is not None else ('not_applicable_producer' if g['pp']=='1' else 'not_applicable_detritus' if g['pp']=='2' else 'unavailable_report_QB_dot')
    notes=[]
    if not consumer:notes.append('Consumer P/Q is not applicable. Missing Q/B remains missing; GE is not zero.')
    if consumer and report is None:notes.append('Published Q/B is a dot (unreported). Port retained Q/B does not recover the native database value.')
    if seq==48:notes.append('Name cell extends across the biomass column. Visual review confirms P/B 4 and Q/B 10.19 under their headers; biomass is unavailable.')
    if seq==59:notes.append('Printed group name continues from p.108 to p.109; numeric cells are on p.108.')
    if seq==63:notes.append('Printed name contains a doubled closing parenthesis, preserved in normalized source label. Consumer in canonical model.')
    if seq==64:notes.append('Microflora is a consumer in the canonical model; do not classify it as phytoplankton.')
    if eec['printed_literal_current']=='0.00':notes.append('EE is printed 0.00; a rounded printed zero, not proof of exact native EE zero. EE is not used to calculate GE.')
    if seq==13:notes.append('Canonical Q/B is near the bracketed previous value 8.01, not the current 4.96. Only current value is used for the comparator.')
    if seq==14:notes.append('Canonical Q/B equals the bracketed previous value 3.5, not the current 2.17. Only current value is used for the comparator.')
    if seq==17:notes.append('Q/B 7.6850816535747395 is 0.0000816535747395 above the conservative nearest-rounding upper bound 7.685. This alone does not establish a substantive model-version change.')
    if seq==32:notes.append('Canonical P/B 0.58 differs from current table 0.9 and previous bracketed 1.2; no cause is inferred.')
    if seq==56:notes.append('P/B differs beyond a half-unit at the last printed decimal but is compatible with truncation. Report GE unavailable because Q/B is unreported. Do not infer a substantive change from this table alone.')
    row={'source_group':seq,'report_group_name':NAMES[seq-1],'port_group_name':g['group_name'],'group_type':'consumer' if consumer else 'producer' if g['pp']=='1' else 'detritus',
         'port_PB_literal':g['pb'],'report_current_PB_literal':pbc['printed_literal_current'] or '.', 'PB_delta_port_minus_report':text(ppb-rpb) if ppb is not None and rpb is not None else None,
         'PB_delta_percent_of_report':text(pct(ppb-rpb,rpb)) if ppb is not None and rpb is not None else None,'PB_rounding_comparison':classification(ppb,pbi),
         'PB_compatible_with_truncation':pbt[0]<=ppb<=pbt[1] if pbt and ppb is not None else None,
         'port_QB_literal':g['qb'],'report_current_QB_literal':qbc['printed_literal_current'] or '.', 'QB_delta_port_minus_report':text(pqb-rqb) if pqb is not None and rqb is not None else None,
         'QB_delta_percent_of_report':text(pct(pqb-rqb,rqb)) if pqb is not None and rqb is not None else None,'QB_rounding_comparison':classification(pqb,qbi),
         'QB_compatible_with_truncation':qbt[0]<=pqb<=qbt[1] if qbt and pqb is not None else None,
         'port_GE':text(port),'report_GE_from_rounded_table':text(report),'GE_delta_port_minus_report':text(delta),'GE_delta_percent_of_report':text(delta/report*100) if delta is not None and report else None,
         'port_GE_exact_fraction':str(port) if port is not None else None,'report_GE_exact_fraction':str(report) if report is not None else None,
         'report_GE_status':why,'port_GE_status':'calculated' if port is not None else why,
         'report_GE_rounding_lower':text(ri[0]) if ri else None,'report_GE_rounding_upper':text(ri[1]) if ri else None,
         'port_GE_within_report_rounding_envelope':ri[0]<=port<=ri[1] if ri and port is not None else None,
         'report_GE_truncation_lower':text(ti[0]) if ti else None,'report_GE_truncation_upper':text(ti[1]) if ti else None,
         'port_GE_within_report_truncation_envelope':ti[0]<=port<=ti[1] if ti and port is not None else None,
         'port_GE_below_0_01':port<Fraction(1,100) if port is not None else None,'report_GE_below_0_01':report<Fraction(1,100) if report is not None else None,
         'report_low_GE_robust_to_rounding':ri[1]<Fraction(1,100) if ri and report<Fraction(1,100) else None,
         'report_low_GE_robust_to_truncation':ti[1]<Fraction(1,100) if ti and report<Fraction(1,100) else None,
         'report_previous_PB_literal_not_used':pbc['printed_previous_bracket'] or None,'report_previous_QB_literal_not_used':qbc['printed_previous_bracket'] or None,
         'port_PB_role_from_extraction':pbc['port_parameter_role'],'port_QB_role_from_extraction':qbc['port_parameter_role'],
         'report_EE_literal_context_only':eec['printed_literal_current'] or '.', 'report_EE_printed_zero':eec['printed_literal_current']=='0.00',
         'source_locator':f"ICES WGSAM 2015 Table 2.1, printed p.{pbc['printed_page']} (PDF page {pbc['pdf_page']}), group {seq}",
         'report_PB_bbox_points':pbc['bbox_points'],'report_QB_bbox_points':qbc['bbox_points'],'name_identity_review':'visual_match_by_printed_group_number; dehyphenated_line_wraps',
         'notes':' '.join(notes)}
    rows.append(row)

comparable=[r for r in rows if r['report_GE_from_rounded_table'] is not None]
different=[r for r in comparable if Fraction(r['port_GE_exact_fraction'])!=Fraction(r['report_GE_exact_fraction'])]
summary={
 'source_group_count':len(rows),'consumer_count':sum(r['group_type']=='consumer' for r in rows),'port_GE_available_count':sum(r['port_GE'] is not None for r in rows),'report_GE_available_count':len(comparable),
 'report_GE_unavailable_consumer_groups':[r['source_group'] for r in rows if r['group_type']=='consumer' and r['report_GE_from_rounded_table'] is None],
 'not_applicable_groups':[r['source_group'] for r in rows if r['group_type']!='consumer'],
 'exactly_equal_GE_comparable_count':len(comparable)-len(different),'any_exact_literal_GE_difference_groups':[r['source_group'] for r in different],
 'GE_difference_at_least_1_percent_groups':[r['source_group'] for r in different if abs(Decimal(r['GE_delta_percent_of_report']))>=1],
 'port_GE_outside_conservative_report_rounding_envelope_groups':[r['source_group'] for r in comparable if r['port_GE_within_report_rounding_envelope'] is False],
 'PB_outside_conservative_printed_precision_groups':[r['source_group'] for r in rows if r['PB_rounding_comparison']=='outside_conservative_printed_precision_interval'],
 'QB_outside_conservative_printed_precision_groups':[r['source_group'] for r in rows if r['QB_rounding_comparison']=='outside_conservative_printed_precision_interval'],
 'PB_not_explained_by_nearest_rounding_or_truncation_groups':[r['source_group'] for r in rows if r['PB_rounding_comparison']=='outside_conservative_printed_precision_interval' and r['PB_compatible_with_truncation'] is False],
 'QB_not_explained_by_nearest_rounding_or_truncation_groups':[r['source_group'] for r in rows if r['QB_rounding_comparison']=='outside_conservative_printed_precision_interval' and r['QB_compatible_with_truncation'] is False],
 'port_low_GE_groups':[r['source_group'] for r in rows if r['port_GE_below_0_01']],
 'report_low_GE_groups':[r['source_group'] for r in rows if r['report_GE_below_0_01']],
 'all_report_low_GE_classifications_robust_to_rounding':all(r['report_low_GE_robust_to_rounding'] for r in rows if r['report_GE_below_0_01']),
 'all_report_low_GE_classifications_robust_to_truncation':all(r['report_low_GE_robust_to_truncation'] for r in rows if r['report_GE_below_0_01']),
 'printed_EE_zero_groups_context_only':[r['source_group'] for r in rows if r['report_EE_printed_zero']],
 'printed_PB_QB_zero_cells':[(int(r['source_group']),r['field']) for r in table if r['field'] in ('pb','qb') and dec(r['printed_literal_current'])==0],
 'source_page_visual_review':[108,109,110,111],'coordinate_cells_checked':len(coordinate_checks),'merged_cell_alignment_visually_checked_groups':[48],'coordinate_checks_passed':not failed
}
payload={
 'title':'Group gross growth efficiency: canonical Rpath port versus rounded ICES 2015 Table 2.1',
 'model_id':'ICES_WGSAM2015_North_Sea_1991','comparator_role':'rounded_published_table_not_recovered_native_database','native_database_recovered':False,
 'method':{'GE':'P/Q = (P/B)/(Q/B), dimensionless. P/B and Q/B have the same inverse-time units.',
 'arithmetic':'Inputs parsed as exact decimal literals. GE ratios and deltas calculated with exact rational arithmetic; decimal strings displayed to 40 significant digits. Exact rational GE fields are authoritative for reproducibility. Exact literal differences do not establish biological differences.',
 'current_previous':'Only unbracketed current Table 2.1 values used. Bracketed previous-key-run values retained as context, never substituted.',
 'missingness':'Dots or empty published cells remain unavailable. Canonical -9999 sentinel remains literal and is not divided. Producers and detritus are N/A, not zero.',
 'rounding_sensitivity':'Assumption only: each positive printed literal represents a nonnegative value within half a unit of its last displayed digit; bounds include both endpoints conservatively. Integer literals therefore get +/-0.5. This is a sensitivity envelope, not a statistical confidence interval or evidence of how the table was rounded. GE envelope is PB_low/QB_high to PB_high/QB_low. No hidden digits are recovered.',
 'truncation_sensitivity':'Alternative display assumption only: each nonnegative printed literal could be truncated from a value between itself and one unit of its last displayed digit higher. Both endpoints included conservatively. Report GE bounds use the same independent numerator/denominator envelope. Truncation-compatible discrepancies cannot establish substantive parameter changes from this table alone.',
 'notable_threshold':'At least 1% absolute GE difference relative to rounded-table GE is used only to make a concise summary; every exact difference is retained.',
 'source_review':'All four table pages visually inspected. Existing coordinate extraction reused and independently checked against PDF words for all 207 PB/QB/EE cells. This includes all 138 PB/QB cells. Group48 merged-cell alignment additionally checked visually. Group names visually matched by printed group number, with line-break hyphenation removed.',
 'scope':'No loader, SPPR, model balancing or engine calls. No scientific inputs, canonical files, reports, mappings, selections or workbooks edited.'},
 'source_identities':json.loads((RUN/'inputs/group_ge_source_identities.json').read_text(encoding='utf-8')),
 'summary':summary,'groups':rows}
out_json=RUN/'outputs/group_GE_report_comparison.json'
out_csv=RUN/'outputs/group_GE_report_comparison.csv'
out_json.write_text(json.dumps(payload,ensure_ascii=False,indent=2),encoding='utf-8')
with out_csv.open('w',encoding='utf-8-sig',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
reopened=json.loads(out_json.read_text(encoding='utf-8'))
with out_csv.open(encoding='utf-8-sig',newline='') as f:csv_rows=list(csv.DictReader(f))
assert [int(r['source_group']) for r in csv_rows]==list(range(1,70))
assert len(reopened['groups'])==len(csv_rows)==69
decimal_crosschecks=0
with localcontext() as ctx:
    ctx.prec=60
    for r in reopened['groups']:
        for role,pb_key,qb_key,ge_key in [('port','port_PB_literal','port_QB_literal','port_GE'),('report','report_current_PB_literal','report_current_QB_literal','report_GE_from_rounded_table')]:
            if r[ge_key] is None:continue
            independently_computed=Decimal(r[pb_key])/Decimal(r[qb_key])
            assert abs(independently_computed-Decimal(r[ge_key]))<Decimal('1e-39')
            assert csv_rows[r['source_group']-1][ge_key]==r[ge_key]
            decimal_crosschecks+=1
after=[{'path':x['path'],'sha256':sha(ROOT/x['path']),'bytes':(ROOT/x['path']).stat().st_size} for x in before]
assert before==after,'Protected inputs changed'
qa={'protected_before':before,'protected_after':after,'protected_unchanged':before==after,'all_69_groups_present':len(rows)==69,'all_65_consumers_retained':sum(r['group_type']=='consumer' for r in rows)==65,'coordinate_checks_passed':not failed,'manual_visual_review':'All table rows on PDF108-111 reviewed; group48 merged name/biomass cell and group59 continuation explicitly retained. No ambiguous PB/QB cell remains.','reopened_csv_json_agree':True,'independent_60_digit_decimal_GE_crosschecks':decimal_crosschecks, 'outputs':[{'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p),'bytes':p.stat().st_size} for p in [out_json,out_csv]],'engine_calls':0,'canonical_or_workbook_writes':0}
(RUN/'qa/group_GE_comparison_qa.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(summary,indent=2))
print('NOTABLE',json.dumps([{k:r[k] for k in ('source_group','port_group_name','port_GE','report_GE_from_rounded_table','GE_delta_percent_of_report')} for r in different if abs(Decimal(r['GE_delta_percent_of_report']))>=1],indent=2))
