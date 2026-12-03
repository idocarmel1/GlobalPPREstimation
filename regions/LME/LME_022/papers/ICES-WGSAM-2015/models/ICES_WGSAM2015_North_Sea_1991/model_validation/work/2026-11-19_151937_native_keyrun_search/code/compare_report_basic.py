"""Read-only comparison of existing source-evidence cells; not a native DB audit."""
import csv,json,hashlib
from pathlib import Path
from decimal import Decimal

run=Path(__file__).resolve().parents[1]
model=run.parents[2]
src=model/'extracted_tables/evidence/report_basic_comparison.csv'
rows=list(csv.DictReader(src.open(encoding='utf-8-sig')))
results=[]
stats={}
for row in rows:
    item=dict(row)
    status='not_comparable_missing_or_non_numeric'
    try:
        printed=Decimal(row['printed_literal_current'])
        port=Decimal(row['port_import_literal'])
        if not printed.is_finite() or not port.is_finite():
            raise ValueError('Nonfinite source value')
        unit=Decimal(10)**printed.as_tuple().exponent
        item['report_last_digit_unit']=str(unit)
        item['port_minus_report']=str(port-printed)
        if port==printed:
            status='exact_numeric_equality'
        elif abs(port-printed)<=unit/2:
            status='compatible_with_nearest_rounding'
        elif printed<=port<printed+unit:
            status='outside_nearest_rounding_but_compatible_with_positive_truncation'
        else:
            status='outside_both_display_intervals'
    except (ValueError,ArithmeticError):
        pass
    item['display_precision_check']=status
    stats.setdefault(row['field'],{}).setdefault(status,0)
    stats[row['field']][status]+=1
    results.append(item)

out=run/'outputs'
out.mkdir(exist_ok=True)
fields=list(rows[0])+['report_last_digit_unit','port_minus_report','display_precision_check']
with (out/'basic_parameters_report_comparison.csv').open('w',newline='',encoding='utf-8-sig') as f:
    writer=csv.DictWriter(f,fieldnames=fields)
    writer.writeheader()
    writer.writerows(results)
summary={
    'comparison_basis':'Rpath port versus current, unbracketed values in ICES WGSAM 2015 report Table 2.1. Native accepted database not recovered.',
    'source_evidence':str(src.relative_to(model)),
    'source_evidence_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),
    'canonical_model_sha256':hashlib.sha256((model/'model.json').read_bytes()).hexdigest(),
    'rows':len(rows),
    'field_counts':stats,
    'limitations':[
        'Nearest rounding and positive truncation are sensitivity checks, not established report formatting rules.',
        'An interval match does not establish identical native inputs or model versions.',
        'Outside both intervals is a candidate discrepancy, not by itself a biological importance classification.',
        'Missing report cells remain missing; deposited estimated port values are not substituted into report cells.',
        'HorseMackerel PB is internally inconsistent: Table 2.1 gives 0.9, whereas the report prose on printed p.110 describes Z=0.58.',
        'Native diet, stanza, fleet, Ecosim fitting/forcing and vulnerability tables have not been compared database-to-database.',
    ],
    'outside_both_display_intervals':[r for r in results if r['display_precision_check']=='outside_both_display_intervals'],
}
(out/'basic_parameters_report_comparison.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'rows':len(rows),'field_counts':stats,'outside_both_count':len(summary['outside_both_display_intervals'])},indent=2))
