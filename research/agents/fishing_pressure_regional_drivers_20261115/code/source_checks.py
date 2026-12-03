"""Targeted source/mapping checks and temporal accounting, without input changes."""
from analyze import *
import sys,ast
sys.path.insert(0,str(ROOT))
from tools.project_core.workbooks.workbooks import read_book, records

def main():
    evidence=read_json(OUT/'diagnostic_evidence.json'); edges=read_json(OUT/'diet_pathways.json')
    totals=read_json(OUT/'period_totals.json'); taxa=read_json(OUT/'taxon_contributions.json')
    groupcon=read_json(OUT/'group_contributions.json')
    params=read_json(OUT/'group_parameters.json'); source_rows=[]; mapped=[]; temporal=[]; support=[]; hashes=[]; engines=[]
    for uid in IDS:
        mp=ROOT/evidence[uid]['model']['source'];model=read_json(mp.with_name('model.json'))
        flags=(evidence[uid]['model'].get('calculation_provenance') or {}).get('effective_loader_flags')
        if not flags:
            row=next(r for r in evidence[uid]['method_coverage'] if r['method']==TE)
            flags=read_json(mp.parent/'results/diagnostics'/row['evidence'])['context']['flags']
        engine=mp.parent/flags['engine_sources']['PPRCalculator.py']; expected=flags['engine_source_hashes']['PPRCalculator.py']
        assert sha(engine)==expected
        code=engine.read_text(encoding='utf-8');tree=ast.parse(code)
        funcs=[{'name':n.name,'line':n.lineno,'end_line':n.end_lineno} for n in ast.walk(tree)
               if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) and n.name in ['get_TE','get_TL','SPPR_1995','SPPR_new','_build_det_BC']]
        engines.append({'unit_id':uid,'engine_path':engine.relative_to(ROOT).as_posix(),'sha256':expected,'methods':funcs,
                        'has_ee_floor_api':'def apply_ee_floor(' in code,'constructor':flags['constructor'],'diagnostics':flags['diagnostics']})
        nm={int(g['group_seq']):g['group_name'] for g in model['group']}
        for g in model['group']:
            row={'unit_id':uid,**{k:g.get(k) for k in ['group_seq','group_name','biomass','pb','qb','ee','biomass_accum','diet_imp','gs','taxon_descr']}}
            source_rows.append(row)
        # Check the diet edges actually used by the saved matrix against canonical cells.
        for consumer,preys in ({'LME_003':{'Sharks':['Porpoises','Sea Lions','Harbor seals','Adult N. Ele. Seal','Sharks'],'Porpoises':['Sharks']},
                                'LME_038':{'Lg. dem. pred (A)':['Marine mammals','SAF','Lg. dem. pred. (J)','Small demersals','Lg. dem. pred (A)']},
                                'LME_022':{'Mackerel':['Sandeels','CarnivorousZooplankton'],'AduCod':['Dab']}}[uid]).items():
            g=next(g for g in model['group'] if g['group_name']==consumer)
            diet=g['diet_descr']['diet'];diet=diet if isinstance(diet,list) else [diet]
            byprey={nm[int(c['prey_seq'])]:float(c['proportion']) for c in diet}
            for prey in preys:
                er=next(e for e in edges if e['unit_id']==uid and e['method']==TE and e['consumer']==consumer and e['prey']==prey)
                assert math.isclose(byprey[prey],er['diet_fraction_recovered'],rel_tol=1e-12,abs_tol=1e-12)
                hashes.append({'unit_id':uid,'consumer':consumer,'prey':prey,'canonical_diet':byprey[prey],
                               'saved_runtime_diet':er['diet_fraction_recovered'],'source':mp.with_name('model.json').relative_to(ROOT).as_posix()})
        wp=ROOT/'regions/LME'/uid/(uid+'.xlsx');b=read_book(wp,sheets=['PPR'])
        allmaps=[{'unit_id':uid,**r} for r in records(b,'PPR','Matching')]
        mapped.extend(allmaps)
        for period in ['1988-1991','2002-2005','2015-2018']:
            rs={r['method']:r for r in totals if r['unit_id']==uid and r['period']==period}
            tr=[r for r in taxa if r['unit_id']==uid and r['period']==period and r['comparison']==SIMPLE+'_minus_'+BASE]
            missing=[r for r in tr if not r[SIMPLE+'_supported']]
            support.append({'unit_id':uid,'period':period,'simple_missing_included_catch_t':sum(r['included_catch_t'] for r in missing),
                            'simple_support_effect_tC':-sum(r[BASE+'_ppr_tC'] for r in missing),
                            'simple_TL_effect_on_supported_tC':sum(r['delta_tC'] for r in tr if r[SIMPLE+'_supported']),
                            'simple_total_delta_tC':rs[SIMPLE]['mean_ppr_tC']-rs[BASE]['mean_ppr_tC']})
            for method in METHODS:
                first=next(r for r in totals if r['unit_id']==uid and r['period']=='1988-1991' and r['method']==method)
                now=rs[method]; catch_factor=now['mean_catch_t']/first['mean_catch_t']
                ppr_factor=now['mean_ppr_tC']/first['mean_ppr_tC'];npp_factor=now['mean_npp_tC']/first['mean_npp_tC']
                temporal.append({'unit_id':uid,'period':period,'method':method,'mean_catch_t':now['mean_catch_t'],
                                 'catch_weighted_sppr_per_included_tonne':9*now['mean_ppr_tC']/now['mean_catch_t'],
                                 'catch_quantity_factor_vs_1988':catch_factor,'catch_mix_coefficient_factor_vs_1988':ppr_factor/catch_factor,
                                 'ppr_factor_vs_1988':ppr_factor,'npp_factor_vs_1988':npp_factor,'pressure_factor_vs_1988':ppr_factor/npp_factor})
    # Author primary source: rows are prey, columns predators. Check 6 decisive cells.
    author=ROOT/'regions/LME/LME_003/papers/CAL-2016/sources/author_archive_extracted/CalCurFoodWebModelECOMOD-master/Koehn.et.al.2016_dietmatrix.csv'
    with author.open(encoding='utf-8-sig',newline='') as f: rows=list(csv.reader(f))
    head=rows[0];tab={r[0]:r for r in rows[1:]}
    checks=[]
    for predator,prey,value in [('Sharks*','Porpoises',.015),('Sharks*','Sea Lions',.020),('Sharks*','Harbor seals',.005),
                               ('Sharks*','ADULT Northern Elephant Seals ',.030),('Sharks*','Sharks*',.012),('Porpoises','Sharks*',.001)]:
        got=float(tab[prey][head.index(predator)]);assert got==value
        checks.append({'predator':predator,'prey':prey,'source_value':got,'expected_and_saved_value':value,'equal':True})
    pdf=ROOT/'regions/LME/LME_038/papers/BUCHARY-1991/sources/ubc_1999-0254.pdf.pdf'
    # Source-cell visual check is recorded explicitly, not claimed as automatic OCR.
    import pypdfium2 as pdfium
    (STUDY/'evidence').mkdir(exist_ok=True)
    doc=pdfium.PdfDocument(str(pdf));doc[80].render(scale=2,rotation=90).to_pil().save(STUDY/'evidence/java_diet_pdf_page_81.png')
    save('primary_source_checks',{'california':{'path':author.relative_to(ROOT).as_posix(),'sha256':sha(author),'checks':checks},
                                'indonesia':{'path':pdf.relative_to(ROOT).as_posix(),'sha256':sha(pdf),'pdf_page':81,'printed_page':72,'table':'3.10',
                                             'method':'Visual inspection of rendered primary page; targeted cells only',
                                             'checks':[{'predator_column':26,'prey_row':27,'printed_value':.001,'canonical_value':.001,'saved_runtime_value':.001},
                                                       {'predator_column':26,'prey_row':8,'printed_value':.124,'canonical_value':.124},
                                                       {'predator_column':26,'prey_row':26,'printed_value':.001,'canonical_value':.001}],
                                             'limitation':'This confirms three targeted cells, not whole-matrix fidelity or ecological accuracy.'}})
    for name,data in [('canonical_group_inputs',source_rows),('all_mapping_evidence',mapped),('canonical_diet_checks',hashes),
                      ('temporal_factors',temporal),('simple_chain_support_split',support)]:save(name,data);csvout(name,data)
    # Retain reviewed prose as dated evidence, without relying on stale notes for readiness.
    chronology={uid:{k:evidence[uid]['model']['researcher_review'].get(k) for k in ['status','researcher_name','review_date','report_path','report_sha256','model_sha256','sections']} for uid in IDS}
    save('signed_review_evidence',chronology)
    save('executed_engine_equations',engines)
    print('Source diet checks:',len(hashes),'primary author cells:',len(checks),'mapping rows:',len(mapped),'temporal rows:',len(temporal))

if __name__=='__main__':main()
