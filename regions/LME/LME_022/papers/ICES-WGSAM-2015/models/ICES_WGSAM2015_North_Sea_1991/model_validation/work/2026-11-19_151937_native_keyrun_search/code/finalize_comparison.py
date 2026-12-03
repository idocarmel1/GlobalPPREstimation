import hashlib,json,csv,zipfile
from xml.etree import ElementTree as ET
from pathlib import Path
from datetime import datetime,timezone

run=Path(__file__).resolve().parents[1]
root=run.parents[9]
assert (root/'Project.xlsx').is_file(), 'Project root was not resolved correctly'
ge=json.loads((run/'outputs/group_GE_report_comparison.json').read_text(encoding='utf-8'))
qa=json.loads((run/'qa/group_GE_comparison_qa.json').read_text(encoding='utf-8'))
basic=json.loads((run/'outputs/basic_parameters_report_comparison.json').read_text(encoding='utf-8'))
assert ge['native_database_recovered'] is False
assert ge['summary']['source_group_count']==69
assert ge['summary']['report_GE_available_count']==54
assert ge['summary']['exactly_equal_GE_comparable_count']==44
assert qa['protected_unchanged'] and qa['coordinate_checks_passed']
assert basic['rows']==276
protected=[]
for item in qa['protected_before']:
    path=root/item['path']
    current=hashlib.sha256(path.read_bytes()).hexdigest()
    unchanged=current==item['sha256']
    if path.name not in ['LME_022.xlsx','Project.xlsx']:
        assert unchanged,f'Scientific source or signed review changed: {path}'
    protected.append({'path':item['path'],'before_sha256':item['sha256'],'current_sha256':current,'unchanged':unchanged,'written_by_this_comparison':False})
ns={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
with zipfile.ZipFile(root/'regions/LME/LME_022/LME_022.xlsx') as archive:
    xml=ET.fromstring(archive.read('xl/worksheets/sheet1.xml'))
    selected_cell=xml.find(".//m:c[@r='B6']/m:is",ns)
    selected_model=''.join(selected_cell.itertext())
assert selected_model=='ICES_WGSAM2015_North_Sea_1991'
with (run/'outputs/group_GE_report_comparison.csv').open(encoding='utf-8-sig',newline='') as f:
    rows=list(csv.DictReader(f))
assert len(rows)==69 and len({r['source_group'] for r in rows})==69
files=[]
for directory in ['outputs','qa']:
    for path in sorted((run/directory).glob('*.json'))+sorted((run/directory).glob('*.csv')):
        if path.name=='comparison_summary.json':
            continue
        files.append({'path':str(path.relative_to(run)),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'bytes':path.stat().st_size})
summary={
    'created_at_utc':datetime.now(timezone.utc).isoformat(),
    'target_database':'Keyrun 2015_NorthSea1991_12Jan16.eweaccdb',
    'target_identification':'WGSAM 2015 Table 4.9 printed p.172 and file inventory printed p.196; NorthSea1991–2013 Key Run; Basic setup scenario; EwE 6.4.11414.',
    'native_database_recovered':False,
    'search_outcome':'No authenticated public download located within the documented bounded search. Cefas holding 2847 is authorization-restricted; its contents were not inspected.',
    'public_ices_evidence':{
        'report_record':'https://api.figshare.com/v2/articles/18614894',
        'report_doi':'https://doi.org/10.17895/ices.pub.5673',
        'attachment_count':1,
        'attachment_role':'PDF report only; official PDF binary download returned403, existing verified report mirror used for numerical comparison.',
        'wgsam_page':'https://www.ices.dk/community/groups/Pages/WGSAM.aspx',
        'public_wgsam_folder_files':3,
        'public_wgsam_subfolders':0,
        'northsea_output_zip_members':63,
        'northsea_output_zip_native_database_members':0,
        'northsea_output_zip_sha256':'087fe10b6d019f051e56e265e0c11a323b945f4e5fd8ec20b47f6fc850d2e607',
    },
    'comparison_basis':ge['comparator_role'],
    'GE_definition':'P/Q=(P/B)/(Q/B). This is group gross efficiency, not a GE-based PPR run.',
    'GE_summary':ge['summary'],
    'parameter_comparison_cells':276,
    'parameter_display_interpretation':'Ordinary nearest rounding and truncation are separate sensitivity assumptions; no formatting rule is asserted. Of 21 cells outside both intervals, 17 are deposited estimated EE values, so these are not 21 independently changed source inputs.',
    'main_findings':[
        'Cod port Q/B corresponds to previous values documented in report brackets: juvenile 8.011734205608454 versus current 4.96 (bracketed 8.01); adult 3.5 versus current 2.17 (bracketed 3.5). This establishes material non-equivalence to the published current parameterization.',
        'HorseMackerel port P/B 0.58 versus Table 2.1 P/B 0.9 yields a GE discrepancy, but report prose on printed p.110 separately gives Z=0.58; the exact native value remains unresolved.',
        'JuvHerring deposited EE is 0.9723237996650456 versus report 0.89; the existing source audit also identifies Herring K=0.46 versus report 0.42.',
        'All five researcher-excluded groups (1, 2, 3, 4, 65) have GE below 0.01 using both port and available report values.',
        'Native diet, detritus routing, multistanza, fleet, forcing, vulnerability and fitting tables cannot be certified database-to-database without the native file.',
    ],
    'preservation':{'selected_model_changed_by_this_comparison':False,'current_selected_model_id':selected_model,'selection_observed_at':'LME_022.xlsx Overview!B6','engine_or_SPPR_calls':0,'protected_files':protected,'map_or_trends_writes':0,'concurrent_workbook_note':'Regional and Project workbook hashes changed after the GE agent preservation check. This comparison wrote neither workbook. Final read-only check confirms the selected model remains ICES_WGSAM2015_North_Sea_1991; canonical model, signed report and taxon mapping remain unchanged.'},
    'artifacts':files,
}
(run/'outputs/comparison_summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'groups':len(rows),'report_GE_available':ge['summary']['report_GE_available_count'],'protected_files_verified':len(protected),'artifacts':len(files),'native_database_recovered':False},indent=2))
