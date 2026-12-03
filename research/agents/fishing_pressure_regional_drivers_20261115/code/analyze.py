"""Read-only decomposition of the frozen fishing-pressure figures. No solver runs."""
from pathlib import Path
from collections import defaultdict
import csv, gzip, hashlib, json, math, re
import openpyxl

STUDY = Path(__file__).resolve().parents[1]
ROOT = STUDY.parents[2]
FIG = ROOT.parent / 'Figures/fishing_pressure/v01'
OUT = STUDY / 'results'
OUT.mkdir(parents=True, exist_ok=True)
IDS = ['LME_022', 'LME_003', 'LME_038']
BASE, TE, GE, SIMPLE = METHODS = ['SPPR_1995_TE0.1', 'new_TE_EEfix', 'new_GE', 'simple trophic chain']
PAIRS = [(TE, BASE), (GE, BASE), (SIMPLE, BASE), (TE, GE), (TE, SIMPLE)]
PERIODS = [(1988, 1991), (2002, 2005), (2015, 2018)]
finite = lambda x: isinstance(x, (int, float)) and math.isfinite(x)
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
def read_json(p):
    return json.loads(gzip.decompress(p.read_bytes()) if p.suffix == '.gz' else p.read_text(encoding='utf-8'))
def save(name, data):
    (OUT / (name + '.json')).write_text(json.dumps(data, indent=2, ensure_ascii=False, allow_nan=False, default=str), encoding='utf-8')
def csvout(name, rows):
    if not rows: return
    with (OUT / (name + '.csv')).open('w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(dict.fromkeys(k for r in rows for k in r)))
        w.writeheader(); w.writerows(rows)
def sheet_records(w, sheet):
    it = w[sheet].iter_rows(values_only=True); head = next(it)
    return [dict(zip(head, row)) for row in it if any(x is not None for x in row)]

def main():
    refs=STUDY/'inputs/figure_references.json'
    if refs.exists():
        frozen=read_json(STUDY/'inputs/three_region_snapshot.json.gz');saved=read_json(refs)
        d={'units':{uid:x['unit'] for uid,x in frozen.items()},'years':frozen[IDS[0]]['years']}
        periods=saved['periods'];annual=saved['annual'];metadata=saved['metadata'];manifest=saved['manifest']
        snapshot_sha=saved['source_snapshot_sha256']
        if (FIG/'data/source_snapshot.json.gz').exists():assert sha(FIG/'data/source_snapshot.json.gz')==snapshot_sha
    else:
        d = read_json(FIG / 'data/source_snapshot.json.gz')
        periods = read_json(FIG / 'data/period_results.json')
        annual = read_json(FIG / 'data/annual_results.json')
        metadata = read_json(FIG / 'data/run_metadata.json')
        manifest = read_json(FIG / 'data/manifest.json')
        snapshot_sha=sha(FIG/'data/source_snapshot.json.gz')
        refs.parent.mkdir(exist_ok=True)
        refs.write_text(json.dumps({'periods':periods,'annual':[r for r in annual if r['unit_id'] in IDS],
                                   'metadata':{uid:metadata[uid] for uid in IDS},'manifest':manifest,
                                   'source_snapshot_sha256':snapshot_sha},indent=2,ensure_ascii=False),encoding='utf-8')
    current_html = (ROOT / 'interactive_map/trends.html').read_text(encoding='utf-8')
    match = re.search(r'(?:const|var|let) SERIES_DB\s*=\s*', current_html)
    current, _ = json.JSONDecoder().raw_decode(current_html[match.end():])
    identities = []; totals = []; groups_out = []; taxa_out = []; allocations_out = []
    params = []; diagnostics = {}; checks = []; snapshots = {}; annual_checks=[]
    for uid in IDS:
        u = d['units'][uid]; m = next(x for x in u['models'] if x['id'] == u['default_model'])
        gi = u['group_inputs']; gd = m['group_data']; excluded = set(m['display_ppr_excluded_group_ids'])
        mp = ROOT / m['source']; rev = m['researcher_review']; wp = ROOT / m['workbook']
        paths = [(wp, m['workbook_sha256']), (mp, metadata[uid]['source_sha256']),
                 (ROOT / rev['report_path'], rev['report_sha256']), (mp.with_name('model.json'), rev['model_sha256'])]
        for path, expected in paths:
            identities.append({'unit_id': uid, 'path': path.relative_to(ROOT).as_posix(), 'figure_sha256': expected,
                               'current_sha256': sha(path), 'equal': sha(path) == expected})
        identities.append({'unit_id': uid, 'path': 'interactive_map/trends.html unit payload',
                           'equal': u == current['units'].get(uid), 'current_default_model': current['units'].get(uid, {}).get('default_model')})
        w = openpyxl.load_workbook(mp, read_only=True, data_only=True)
        source = {r['group_name']: r for r in sheet_records(w, 'sppr_all')}
        diagnostics[uid] = {s: sheet_records(w, s) for s in ['model_health', 'method_coverage'] if s in w.sheetnames}
        diagnostics[uid]['sheets'] = [(s, w[s].max_row, w[s].max_column) for s in w.sheetnames]
        diagnostics[uid]['model'] = {k: m.get(k) for k in ['id', 'source', 'calculation_provenance', 'researcher_review', 'review_flags', 'review_note', 'display_ppr_excluded_group_ids']}
        w.close()
        snapshots[uid] = {'unit': u, 'years': d['years']}
        for j, g in enumerate(gd['groups']):
            r = {'unit_id': uid, **g, 'excluded': g['id'] in excluded}
            for method in METHODS[:-1]:
                value = gd['scopes']['all'][j][gd['methods'].index(method)]
                assert value == source[g['id']][method], (uid, g['id'], method)
                r[method] = value
            r['baseline_implied_tl'] = 1 + math.log10(r[BASE]) if finite(r[BASE]) and r[BASE] > 0 else None
            r['baseline_equals_saved_tl'] = math.isclose(r[BASE], 10 ** (g['tl'] - 1), rel_tol=1e-10) if finite(r[BASE]) and finite(g.get('tl')) else None
            params.append(r)
        matrix = gi.get('full_precision_catch') or gi['catch']
        sc = m['taxon_scopes']['all']
        for start, end in PERIODS:
            period = f'{start}-{end}'; yearidx = [gi['years'].index(y) for y in range(start, end + 1)]
            ref = {r['method']: r for r in periods if r['unit_id'] == uid and r['period'] == period}
            npp = ref[BASE]['mean_npp_tC']
            npp_values=[]; npp_years=[]
            for year in range(start,end+1):
                nppy=year if year>=1998 else min(y for y,v in zip(d['years'],u['npp']['ens_median_tC_yr']) if finite(v) and v>0)
                npp_years.append(nppy);npp_values.append(u['npp']['ens_median_tC_yr'][d['years'].index(nppy)])
            assert math.isclose(sum(npp_values)/4,npp,rel_tol=1e-13)
            taxvals = {}; groupvals = defaultdict(lambda: defaultdict(float)); groupcatch = defaultdict(float)
            grouptaxa = defaultdict(list); calc = defaultdict(float); rounding = defaultdict(float)
            yearly=defaultdict(float);supported=defaultdict(float)
            for i, taxon in enumerate(gi['taxa']):
                catch = sum(matrix[i][y] for y in yearidx) / len(yearidx)
                mappings = [(j, weight) for j, weight in gd['mappings'][i] if gd['groups'][j]['id'] not in excluded and weight != 0]
                frac = sum(weight for j, weight in mappings)
                row = {'unit_id': uid, 'period': period, 'taxon': taxon, 'raw_catch_t': catch, 'included_fraction': frac,
                       'included_catch_t': catch * frac, 'simple_sppr': gi['simple_sppr'][i],
                       'taxon_tl': 1 + math.log10(gi['simple_sppr'][i]) if finite(gi['simple_sppr'][i]) and gi['simple_sppr'][i] > 0 else None,
                       'mapping': '; '.join(f"{gd['groups'][j]['id']}:{weight:.12g}" for j, weight in mappings)}
                for method in METHODS:
                    eligible = finite(sc['values'][i][sc['methods'].index(method)]) and frac > 0
                    if method == SIMPLE:
                        rawcoef = gi['simple_sppr'][i] * frac if eligible and finite(gi['simple_sppr'][i]) else None
                        coef = rawcoef
                    else:
                        col = gd['methods'].index(method)
                        values = [(weight, gd['scopes']['all'][j][col]) for j, weight in mappings]
                        rawcoef = sum(weight * val for weight, val in values) if eligible and all(finite(val) for weight, val in values) else None
                        coef = math.floor(rawcoef * 1e6 + 0.5) / 1e6 if finite(rawcoef) else None
                    row[method + '_coef'] = coef
                    row[method + '_ppr_tC'] = catch * coef / 9 if finite(coef) else 0
                    row[method + '_supported'] = finite(coef)
                    calc[method] += row[method + '_ppr_tC']
                    if finite(coef):
                        supported[method]+=catch*frac
                        for y in yearidx:yearly[(method,gi['years'][y])]+=matrix[i][y]*coef/9
                    rounding[method] += catch * (coef - rawcoef) / 9 if finite(coef) else 0
                    for j, weight in mappings:
                        name = gd['groups'][j]['id']
                        gc = gi['simple_sppr'][i] if method == SIMPLE else gd['scopes']['all'][j][gd['methods'].index(method)]
                        value = catch * weight * gc / 9 if eligible and finite(gc) else 0
                        groupvals[name][method] += value
                for j, weight in mappings:
                    name = gd['groups'][j]['id']; groupcatch[name] += catch * weight
                    if catch > 0: grouptaxa[name].append((taxon, catch * weight))
                    ar = {'unit_id': uid, 'period': period, 'taxon': taxon, 'group': name, 'weight': weight, 'allocated_catch_t': catch * weight}
                    for method in METHODS:
                        gc = gi['simple_sppr'][i] if method == SIMPLE else gd['scopes']['all'][j][gd['methods'].index(method)]
                        ar[method + '_ppr_tC'] = catch * weight * gc / 9 if row[method + '_supported'] and finite(gc) else 0
                    for a, b in PAIRS: ar[a + '_minus_' + b + '_tC'] = ar[a + '_ppr_tC'] - ar[b + '_ppr_tC']
                    allocations_out.append(ar)
                taxvals[taxon] = row
            for method in METHODS:
                err = calc[method] - ref[method]['mean_ppr_tC']
                assert math.isclose(calc[method], ref[method]['mean_ppr_tC'], rel_tol=1e-11), (uid, period, method, err)
                assert math.isclose(sum(groupvals[g][method] for g in groupvals) + rounding[method], calc[method], rel_tol=1e-11)
                assert math.isclose(supported[method],ref[method]['mean_covered_catch_t'],rel_tol=1e-11)
                assert math.isclose(sum(r['included_catch_t'] for r in taxvals.values()),ref[method]['mean_catch_t'],rel_tol=1e-11)
                for offset,year in enumerate(range(start,end+1)):
                    ar=next(r for r in annual if r['unit_id']==uid and r['method']==method and r['year']==year)
                    val=yearly[(method,year)]
                    assert math.isclose(val,ar['ppr_tC'],rel_tol=1e-11)
                    assert ar['npp_tC']==npp_values[offset] and ar['npp_source_year']==npp_years[offset]
                    annual_checks.append({'unit_id':uid,'method':method,'year':year,'ppr_tC':val,'reference_ppr_tC':ar['ppr_tC'],
                                          'relative_error':abs(val-ar['ppr_tC'])/max(abs(ar['ppr_tC']),1),'npp_tC':npp_values[offset],
                                          'npp_source_year':npp_years[offset]})
                totals.append({**ref[method], 'independent_mean_ppr_tC': calc[method], 'error_tC': err, 'taxon_rounding_tC': rounding[method]})
            for a, b in PAIRS:
                delta = calc[a] - calc[b]; label = a + '_minus_' + b
                gr = [{'unit_id': uid, 'period': period, 'comparison': label, 'group': g, 'allocated_catch_t': groupcatch[g],
                       'comparison_ppr_tC': groupvals[g][a], 'reference_ppr_tC': groupvals[g][b],
                       'delta_tC': groupvals[g][a] - groupvals[g][b], 'delta_percentage_points': 100 * (groupvals[g][a] - groupvals[g][b]) / npp,
                       'largest_catch_taxa': '; '.join(f'{t}:{v:.6g}' for t,v in sorted(grouptaxa[g], key=lambda x: x[1], reverse=True)[:6])} for g in groupvals]
                tr = [{**r, 'comparison': label, 'delta_tC': r[a + '_ppr_tC'] - r[b + '_ppr_tC'],
                       'delta_percentage_points': 100 * (r[a + '_ppr_tC'] - r[b + '_ppr_tC']) / npp} for r in taxvals.values()]
                for rows, destination in [(gr, groups_out), (tr, taxa_out)]:
                    rows.sort(key=lambda r: abs(r['delta_tC']), reverse=True)
                    gross = sum(abs(r['delta_tC']) for r in rows); cumulative = 0
                    for rank, r in enumerate(rows, 1):
                        cumulative += abs(r['delta_tC']); r.update(rank_abs=rank, share_of_net_delta=r['delta_tC']/delta if delta else None,
                                                                   share_of_absolute_delta=abs(r['delta_tC'])/gross if gross else 0,
                                                                   cumulative_absolute_share=cumulative/gross if gross else 0)
                        destination.append(r)
                residual = rounding[a] - rounding[b]
                checks.append({'unit_id': uid, 'period': period, 'comparison': label, 'displayed_delta_tC': delta,
                               'group_delta_tC': sum(r['delta_tC'] for r in gr), 'rounding_residual_tC': residual,
                               'taxon_delta_tC': sum(r['delta_tC'] for r in tr),
                               'positive_group_delta_tC': sum(max(r['delta_tC'], 0) for r in gr),
                               'negative_group_delta_tC': sum(min(r['delta_tC'], 0) for r in gr)})
                assert math.isclose(sum(r['delta_tC'] for r in gr)+residual, delta, abs_tol=1e-6, rel_tol=1e-11)
                assert math.isclose(sum(r['delta_tC'] for r in tr), delta, abs_tol=1e-6, rel_tol=1e-11)
    for name, rows in [('period_totals',totals),('group_contributions',groups_out),('taxon_contributions',taxa_out),
                       ('taxon_group_allocations',allocations_out),('group_parameters',params),('reconciliation',checks)]:
        csvout(name,rows); save(name,rows)
    save('diagnostic_evidence', diagnostics)
    save('annual_reproduction',annual_checks);csvout('annual_reproduction',annual_checks)
    save('identity_checks', {'checks': identities, 'figure_html_sha256': manifest['source_html_sha256'],
                            'current_html_sha256': sha(ROOT/'interactive_map/trends.html'),
                            'source_snapshot_sha256': snapshot_sha})
    (STUDY/'inputs').mkdir(exist_ok=True)
    if not (STUDY/'inputs/three_region_snapshot.json.gz').exists():
        with gzip.open(STUDY/'inputs/three_region_snapshot.json.gz','wt',encoding='utf-8') as f: json.dump(snapshots,f,ensure_ascii=False)
    print(json.dumps({'identities_equal':all(r['equal'] for r in identities), 'totals':len(totals),
                      'max_error_tC':max(abs(r['error_tC']) for r in totals),'reconciliations':len(checks)},indent=2))
    for uid in IDS:
        print('\n',uid)
        for period in ['1988-1991','2002-2005','2015-2018']:
            print(period)
            for rows, key in [(groups_out,'group'),(taxa_out,'taxon')]:
                for r in [x for x in rows if x['unit_id']==uid and x['period']==period and x['comparison']==TE+'_minus_'+BASE][:6]:
                    print(key,r[key],round(r['delta_tC']/1e6,5),round(100*r['share_of_net_delta'],2))

if __name__ == '__main__': main()
