"""Adapt the current workbooks to the original atlas data interfaces.

Compressed reference payloads supply immutable source context and alternative-model evidence.
Project.xlsx owns published annual totals and metadata. Current regional workbooks
own selected-model details; changed inputs never inherit old detail calculations.
"""
import copy,csv,gzip,json,math,html
from pathlib import Path
from collections import defaultdict
from tools.project_core.workbooks.workbooks import *
from tools.project_core.registry.discovery import project_root,region_directory,discover_regions,discover_models,resolve_model
from tools.project_core.calculations.regional import result_hash,inputs
from tools.project_core.validation.researcher_review import approved_review,review_display,table_rows,attach_payload_review
from zipfile import ZipFile

def add_group_catch(root,units):
    """Expose identity-bound saved catch; return consumed hashes for publication guards."""
    root=Path(root).resolve();consumed={};staged=[]
    def consume(path):
        path=path.resolve();digest=sha(path)
        if path in consumed and consumed[path]!=digest:raise ValueError('Model-catch source changed while reading: '+str(path))
        consumed[path]=digest
        return digest
    def bound(model,field,path,digest):
        declared=model.get(field)
        return bool(declared and model.get(field+'_sha256')==digest and (root/declared).resolve()==path.resolve())
    def number(value):
        try:value=float(value)
        except (TypeError,ValueError):return None
        return value if finite(value) else None
    def indexed(rows):
        result={}
        for row in rows:
            name=row.get('group_name')
            if not name:continue
            if name in result:raise ValueError('Duplicate model-catch source group: '+name)
            result[name]=number(row.get('catch'))
        return result
    def sheet_rows(book,name):
        if name not in book:return []
        rows=iter(book[name].values);headers=next(rows,())
        return [dict(zip(headers,row)) for row in rows if any(value is not None for value in row)]
    def evidence(path):
        return {'path':path.relative_to(root).as_posix(),'sha256':consume(path)}
    def native_carbon(book,model,native,source):
        provenance={row.get('field'):row.get('value') for row in sheet_rows(book,'Provenance')}
        rows=sheet_rows(book,'groups_df');names=[row.get('group_name') for row in rows]
        expected=[group['id'] for group in model['group_data']['groups']]
        if not (provenance.get('model_id')==model['id'] and provenance.get('model_sha256')==consume(native)
                and provenance.get('native_model_currency')=='tC/km2, peryear forflows'
                and len(names)==len(set(names)) and set(names)==set(expected)
                and all(row.get('flow_units')=='tC/km2/year' for row in rows)):
            return False
        native_values={}
        for scope in ['all','inner','PP']:
            scope_rows=sheet_rows(book,'native_C_'+scope)
            if not scope_rows:continue
            scope_names=[row.get('group_name') for row in scope_rows]
            if len(scope_names)!=len(set(scope_names)) or set(scope_names)!=set(expected):
                raise ValueError('Native carbon coefficient groups do not match: '+str(source))
            native_values[scope]={row['group_name']:{method:number(row.get(method)) for method in model['group_data'].get('methods',[])} for row in scope_rows}
        if not native_values:return False
        for group in model['group_data']['groups']:
            group['model_catch_sppr']={scope:values[group['id']] for scope,values in native_values.items()}
        model.update(model_catch_units='t C/km²/year',model_catch_carbon_factor=1,
                     model_catch_unit_basis={'status':'documented','coefficient_source':'native_C_all/inner/PP; regional SPPR columns are unchanged','sources':[evidence(native),evidence(source)]})
        return True
    def wet_density(model,native):
        # This retained extraction documents both mass currency and annual catch.
        # A generic Ecopath convention or a regional /9 formula is insufficient.
        report=native.parent/'extracted_tables/evidence/source/REPORT.md'
        profile=native.parent/'extracted_tables/evidence/source/MODEL_PROFILE.md'
        if not report.is_file() or not profile.is_file():return
        consume(report);consume(profile)
        report_text=report.read_text(encoding='utf-8');profile_text=profile.read_text(encoding='utf-8')
        if ('catches are t/km²/year' in report_text and 'Canonical B is interpreted as t wet weight/km²' in report_text
                and 'Biomass uses wet-weight densities.' in profile_text):
            model.update(model_catch_units='t wet weight/km²/year',model_catch_carbon_factor=1/9,
                         model_catch_unit_basis={'status':'documented','coefficient_source':'Saved wet-weight group SPPR','sources':[evidence(native),evidence(report),evidence(profile)]})
    for unit_id,unit in units.items():
        models=[model for model in unit.get('models',[]) if model.get('group_data')]
        if not models:continue
        region=region_directory(root,unit_id);regional=region/(unit_id+'.xlsx')
        settings={};current={};regional_hash=None
        if regional.is_file():
            regional_hash=consume(regional)
            with ZipFile(regional) as archive:
                settings={row.get('field'):row.get('value') for _,row in table_rows(archive,'Overview','Settings')[3]}
                current=indexed(row for _,row in table_rows(archive,'Selected model groups','Groups')[3])
        for original in models:
            model={**original,'group_data':{**original['group_data'],'groups':[dict(group) for group in original['group_data']['groups']]}}
            staged.append((original,model))
            model.update(model_catch_units=None,model_catch_carbon_factor=None,
                         model_catch_unit_basis={'status':'unavailable','reason':'Saved catch and coefficient currency have not been documented together for this model.'})
            for group in model['group_data']['groups']:
                group.pop('model_catch_sppr',None);group['model_catch']=None
            native=resolve_model(region,model['id']);source=native.parent/'sppr_source.xlsx'
            native_hash=consume(native)
            current_bound=(model['id']==settings.get('results_model_id') and regional_hash is not None and bound(model,'workbook',regional,regional_hash))
            if model.get('workbook') and (root/model['workbook']).resolve()==regional.resolve() and not current_bound:
                model['model_catch_unit_basis']['reason']='Regional catch identity does not match the embedded result model and workbook fingerprint.'
                continue
            values=current if current_bound else {}
            source_bound=False
            if source.is_file():
                source_hash=consume(source)
                source_bound=bound(model,'source',source,source_hash)
                # Selected regional payloads can predate a source-hash field.
                # The saved model manifest supplies that exact identity only
                # when it also matches the actual regional result model/hash.
                manifest=native.parent/'results/result_manifest.json'
                if current_bound and not source_bound and manifest.is_file():
                    consume(manifest);record=json.loads(manifest.read_text(encoding='utf-8'))
                    source_bound=(record.get('unit_id')==unit_id and record.get('model_id')==model['id']
                                  and record.get('canonical_model_sha256')==native_hash==settings.get('results_model_sha256')
                                  and record.get('coefficient_source_sha256')==source_hash)
                if source_bound:
                    book=openpyxl.load_workbook(source,read_only=True,data_only=False)
                    try:
                        if not current_bound:values=indexed(sheet_rows(book,'groups_df'))
                        native_carbon(book,model,native,source)
                    finally:book.close()
            if not current_bound and not source_bound:
                model['model_catch_unit_basis']['reason']='Saved catch source identity does not match the embedded coefficient payload.'
                continue
            if model['model_catch_carbon_factor'] is None:wet_density(model,native)
            for group in model['group_data']['groups']:
                group['model_catch']=values.get(group['id'])
    for path,digest in consumed.items():
        if not path.is_file() or sha(path)!=digest:raise ValueError('Model-catch source changed while reading: '+str(path))
    for original,model in staged:
        for field in ['model_catch_units','model_catch_carbon_factor','model_catch_unit_basis']:original[field]=model[field]
        for original_group,group in zip(original['group_data']['groups'],model['group_data']['groups']):
            original_group['model_catch']=group['model_catch'];original_group.pop('model_catch_sppr',None)
            if 'model_catch_sppr' in group:original_group['model_catch_sppr']=group['model_catch_sppr']
    return {str(path):digest for path,digest in consumed.items()}

def _parameter_number(value):
    if isinstance(value,bool):return None
    try:value=float(value)
    except (TypeError,ValueError):return None
    return value if math.isfinite(value) else None


def _group_efficiencies(source_rows,ledger_rows=()):
    """Keep source, completed and effective values distinct; never calculate a floor."""
    ledger={}
    for row in ledger_rows:
        name=row.get('group_name')
        if not name:continue
        if name in ledger:raise ValueError('Duplicate EE-floor ledger group: '+name)
        ledger[name]=row
    result={}
    for row in source_rows:
        name=row.get('group_name')
        if not name:continue
        if name in result:raise ValueError('Duplicate efficiency source group: '+name)
        saved=ledger.get(name,{})
        def value(field,fallback=None):
            return _parameter_number(saved.get(field,row.get(field,fallback)))
        ge=_parameter_number(row.get('ge'));ee=value('EE_effective',row.get('ee'))
        result[name]={'ge':ge,'ee':ee,'source_ee':value('source_EE',row.get('ee')),
            'source_m0':value('source_M0'),
            'ee_before_floor':value('EE_before_floor'),'m0_before_floor':value('M0_before_floor'),
            'm0_effective':value('M0_effective',row.get('M0',row.get('m0'))),
            'external_mortality_export':value('external_mortality_export'),
            'ee_floor_applied':saved.get('applied'),'ee_floor_reason':saved.get('reason'),
            'te':ge*ee if ge is not None and ee is not None else None}
    return result


def calculation_provenance(book):
    """Export recorded calculation settings, without inferring historical defaults."""
    settings=overview(book)
    raw=settings.get('effective_loader_flags')
    flags=json.loads(raw) if isinstance(raw,str) and raw else (raw or {})
    if not isinstance(flags,dict):raise ValueError('Effective loader flags must be an object')
    constructor=(flags.get('constructor') or {}) if 'constructor' in flags else flags
    runtime_policy=flags.get('runtime_policy') or {}
    effective={**constructor, **runtime_policy}
    summary={row.get('field'):row.get('value') for row in records(book,'Diagnostics','EE floor')}
    enabled=effective.get('use_ee_floor',settings.get('use_ee_floor',summary.get('use_ee_floor')))
    if settings.get('det_collapse_mode') is None and enabled is None:return None
    provenance={key:settings.get(key) for key in
        ['model_path','det_collapse_mode','sppr_configuration','sppr_constructor',
         'computational_input_sha256','canonical_source_sha256','sppr_engine_hashes',
         'diagnostic_manifest','production_eligible','missing_value_policy']}
    if raw:provenance['effective_loader_flags']=copy.deepcopy(flags)
    if enabled is not None:
        if not isinstance(enabled,bool):raise ValueError('Recorded use_ee_floor must be Boolean')
        threshold=effective.get('ee_floor',settings.get('ee_floor',summary.get('ee_floor')))
        provenance.update(use_ee_floor=enabled,ee_floor=_parameter_number(threshold))
        for key in ['assumption','affected_group_count','external_mortality_export_total','provenance']:
            if key in summary:provenance[key]=summary[key]
        for key in ['calculation_engine_upgrade','calculation_engine_sha256','calculation_engine_source']:
            if key in flags:provenance[key]=copy.deepcopy(flags[key])
            elif key in settings:provenance[key]=settings[key]
    if runtime_policy:
        provenance.update({key: copy.deepcopy(runtime_policy[key]) for key in
                           ('use_ge_floor', 'ge_floor', 'ee_threshold', 'seabirds')})
    return provenance


def add_group_efficiencies(root,units):
    """Expose stored source/effective GE/EE without recalculating model values."""
    for unit_id,unit in units.items():
        models=[m for m in unit.get('models',[]) if m.get('group_data')]
        if not models:continue
        regional=region_directory(root,unit_id)/(unit_id+'.xlsx')
        selected=None;current={}
        if regional.is_file():
            with ZipFile(regional) as archive:
                settings={r.get('field'):r.get('value') for _,r in table_rows(archive,'Overview','Settings')[3]}
                selected=settings.get('results_model_id') or settings.get('selected_model_id')
                try:ledger=[r for _,r in table_rows(archive,'Diagnostics','EE floor groups')[3]]
                except StopIteration:ledger=[]  # Historical workbooks may have no Diagnostics sheet.
                current=_group_efficiencies((r for _,r in table_rows(archive,'Selected model groups','Groups')[3]),
                                            ledger)
        for model in models:
            values=current if model['id']==selected else {}
            if model['id']!=selected:
                source=resolve_model(region_directory(root,unit_id),model['id']).parent/'sppr_source.xlsx'
                if source.is_file():
                    book=openpyxl.load_workbook(source,read_only=True,data_only=False)
                    try:
                        rows=iter(book['groups_df'].values);headers=next(rows)
                        values=_group_efficiencies(dict(zip(headers,row)) for row in rows)
                    finally:book.close()
            for group in model['group_data']['groups']:
                # Model-local snapshots already carry the ledger paired with
                # these coefficients; a source export cannot replace it.
                if model.get('calculation_provenance',{}).get('use_ee_floor') is not None and 'ee_before_floor' in group:
                    continue
                value=values.get(group['id'],{'ge':None,'ee':None})
                if value.get('ee_before_floor') is not None or value.get('external_mortality_export') is not None:
                    group.update(value)
                else:group.update({key:value.get(key) for key in ['ge','ee']})

def embedded(path,variable):
    text=Path(path).read_text(encoding='utf-8');start=text.index('const '+variable+'=')+len('const '+variable+'=')
    value,end=json.JSONDecoder().raw_decode(text[start:]);return value,text[:start]+'__PPR_DATA__'+text[start+end:]

def source_context(root):
    context=Path(root)/'common_reference_data/atlas_source_context'
    with gzip.open(context/'catalog.json.gz','rt',encoding='utf-8') as source:catalog=json.load(source)
    with gzip.open(context/'time_series.json.gz','rt',encoding='utf-8') as source:series=json.load(source)
    return catalog,series

def reconcile_paper_files(root,papers):
    """Refresh local availability without treating presence as model validation.

    Original files come from canonical sources/ folders. The paper manifest and
    current model JSON/notes are distinct navigation artifacts, not original
    source evidence. Exact-byte identity/retrieval assessments are retained;
    file presence never establishes scientific admission or researcher approval.
    """
    root=Path(root).resolve()
    model_extensions={'.json','.ewe','.ewemdb','.eweaccdb','.mdb','.accdb'}
    extensions={'.pdf','.doc','.docx','.xls','.xlsx','.zip','.csv','.tif','.tiff','.png','.jpg','.jpeg'}|model_extensions
    administrative={'metadata.json','retrieval.json','source-facts.json','accession_retrieval.json','supplement_retrieval_log.json'}
    # A paper folder may retain a different publication for source context.
    # Reviewed roles are bound to exact bytes; filename/PDF presence alone cannot
    # establish that a related publication is the missing focal article.
    source_paths=SourcePaths(root)
    role_path=root/'common_reference_data/provenance/paper_file_roles.json'
    reviewed_roles={}
    if role_path.is_file():
        role_data=json.loads(role_path.read_text(encoding='utf-8'))
        if role_data.get('schema_version')!=1:raise ValueError('Unknown reviewed paper-file role schema')
        for item in role_data['files']:
            resolved=source_paths.resolve(item['path'])
            if resolved is None:continue
            target=(root/resolved).resolve()
            if not target.is_relative_to(root) or target in reviewed_roles:raise ValueError('Invalid or duplicate reviewed source-file path')
            if item['role'] not in {'main','supplement','model','source','context'}:raise ValueError('Unknown reviewed source-file role')
            if not item.get('sha256') or not item.get('evidence'):raise ValueError('Reviewed source-file role lacks identity/evidence')
            reviewed_roles[target]=item
    fingerprints={}
    def fingerprint(path):
        if path not in fingerprints:fingerprints[path]=(sha(path),path.stat().st_size)
        return fingerprints[path]
    source_folders=defaultdict(list);paper_folders={};paper_models=defaultdict(list)
    for unit_id,workbook in discover_regions(root).items():
        region=workbook.parent
        for directory in sorted((region/'papers').glob('*')):
            if directory.is_symlink():raise ValueError('Paper path escapes canonical discovery: '+str(directory))
            if directory.is_dir():
                paper_folders[(unit_id,directory.name)]=directory.resolve()
                source_folders[directory.name].append(directory.resolve())
        for model in discover_models(region).values():
            if model.parent.parent.name=='models':paper_models[model.parent.parent.parent.resolve()].append(model)
    def originals(directory):
        sources=directory/'sources'
        if sources.is_symlink():raise ValueError('Paper source folder escapes canonical discovery: '+str(sources))
        if not sources.is_dir():return []
        result=[]
        for path in sorted(sources.iterdir()):
            if not path.is_file() or path.name in administrative or path.suffix.lower() not in extensions or not path.stat().st_size:continue
            if path.is_symlink() or not path.resolve().is_relative_to(directory):raise ValueError('Source path escapes canonical paper: '+str(path))
            result.append(path.resolve())
        return result
    for paper in papers:
        source_id=paper.get('source_article_id') or paper['article_id'].split('__')[0]
        region_directory(root,paper['unit_id']) # Validate the supplied region identity.
        folder=paper_folders.get((paper['unit_id'],source_id))
        candidate_folders=[folder] if folder else []
        if paper.get('article_dir'):
            declared=source_paths.resolve(paper['article_dir'])
            if declared is not None:
                declared=(root/declared).resolve()
                if not declared.is_relative_to(root):raise ValueError('Declared article folder is outside the repository')
                canonical=declared.parent if declared.name=='sources' else declared
                if canonical in paper_folders.values():candidate_folders.insert(0,canonical)
        # A single publication can support multiple regional entries. Reuse its
        # exact source ID when that region has no original files of its own.
        folders=[directory for directory in dict.fromkeys(candidate_folders) if originals(directory)]
        if not folders:folders=source_folders.get(source_id,[])
        discovered={}
        for directory in folders:
            for path in originals(directory):
                supplement=any(s in path.stem.lower() for s in ['mmc','supplement','supporting','appendix'])
                role='model' if path.suffix.lower() in model_extensions else 'supplement' if supplement else 'main' if path.suffix.lower()=='.pdf' else 'source'
                label=('Model source' if role=='model' else 'Supplement' if supplement else 'Paper' if role=='main' else 'Source file')+' '+path.suffix[1:].upper()
                discovered[path]=(role,label)
        for directory in dict.fromkeys(candidate_folders):
            manifest=directory/'source_manifest.json'
            if manifest.is_file() and manifest.stat().st_size:
                if manifest.is_symlink() or not manifest.resolve().is_relative_to(directory):raise ValueError('Source manifest escapes canonical paper: '+str(manifest))
                discovered[manifest.resolve()]=('metadata','Source manifest JSON')
            for model in paper_models[directory]:
                discovered[model.resolve()]=('model','Current model JSON: '+model.parent.name)
                notes=model.parent/'model_notes.md'
                if notes.is_file() and notes.stat().st_size:
                    if notes.is_symlink() or not notes.resolve().is_relative_to(model.parent):raise ValueError('Model notes escape canonical model: '+str(notes))
                    discovered[notes.resolve()]=('notes','Model notes: '+model.parent.name)
        found={}
        for record in paper.get('material_files',[]):
            path=(root/'interactive_map'/record['relative_path']).resolve()
            if path in discovered:
                current=dict(record);current_hash,current_size=fingerprint(path)
                changed=bool(record.get('sha256') and record['sha256']!=current_hash)
                unproven=record.get('status')=='downloaded_verified' and not record.get('sha256')
                if changed or unproven:
                    previous={k:record.get(k) for k in ['sha256','size_bytes','status','identity_status','validation']}
                    if record.get('prior_file_assessment'):previous['earlier_assessment']=record['prior_file_assessment']
                    current.update(prior_file_assessment=previous,status='local_file_present',identity_status='not_reassessed',
                                   validation='Current local bytes differ from, or cannot be tied to, the prior assessment; scientific identity not reassessed.')
                current.update(sha256=current_hash,size_bytes=current_size)
                current.setdefault('status','local_file_present')
                if discovered[path][0] in {'metadata','notes'} or (path.name=='model.json' and path.parent.parent.name=='models'):
                    current.update(role=discovered[path][0],file_label=discovered[path][1])
                found[path]=current
        for path,(role,label) in discovered.items():
            if path in found:continue
            current_hash,current_size=fingerprint(path)
            found[path]={'filename':path.name,'role':role,'file_label':label,
                         'status':'local_file_present','validation':'Local non-empty file; scientific identity and model loadability not reassessed.',
                         'sha256':current_hash,'size_bytes':current_size}
        material=[]
        for path,record in found.items():
            review=reviewed_roles.get(path)
            if review:
                if record['sha256']==review['sha256']:
                    record.update(role=review['role'],file_label=review['file_label'],
                                  role_evidence=review['evidence'])
                else:
                    record.update(role='source',file_label='Source file '+path.suffix[1:].upper(),
                                  identity_status='not_reassessed',status='local_file_present',
                                  validation='Source bytes changed since the reviewed file-role assessment; focal article identity is not established.')
                    record.pop('role_evidence',None)
            record.update({'relative_path':'../'+path.relative_to(root).as_posix(),'article_id':paper['article_id'],'unit_id':paper['unit_id']})
            material.append(record)
        paper['material_files']=material
        paper['downloaded_file_count']=len(material)
        paper['download_status']='local_files_available' if material else 'no_verified_file'
        paper['main_file_status']='local_file_present' if any(f.get('role')=='main' for f in material) else 'not_found'
        paper['supplement_status']='local_file_present' if any(f.get('role')=='supplement' for f in material) else 'not_found'
        paper['model_file_status']='local_file_present' if any(f.get('role')=='model' for f in material) else 'not_found'
        if material:
            if not paper.get('download_failure_reason') or paper['download_failure_reason'].startswith('No source file verified in this archive.'):
                paper['download_failure_reason']=''
            # The numeric quality score is a historical scientific assessment,
            # not something that can be recomputed from file existence alone.
            stale='E — no verified downloadable file'
            if stale in (paper.get('loadability_class') or ''):
                paper['loadability_class']='Local sources available; model loadability not reassessed'
            if stale in (paper.get('quality_rationale') or ''):
                paper['quality_rationale']='Historical score (not reassessed after local file discovery). '+paper.get('quality_rationale','').replace(stale+'. ','').replace(stale,'')

from tools.project_core.registry.paths import SourcePaths

def branch(record,treatment,basis):
    target=record if treatment=='method' else record.setdefault('unidentified_'+treatment,{})
    return target if basis=='landings' else target.setdefault('catch_bases',{}).setdefault(basis,{})

def fill_annual(data,template=None):
    result=copy.deepcopy(template or {})
    # Every supported branch is replaced by the current workbook values.
    for treatment in ['method','zero','simple']:
        for basis in ['landings','catch','discards']:
            target=branch(result,treatment,basis)
            for metric in ['ppr','catch','covered_catch']:target[metric]=[None]*70
            target['status']='unavailable'
            target.pop('sensitivity',None)
    for r in data:
        target=branch(result,r['unidentified'],r['catch_basis']);metric=r['metric'];values=[r.get(y) for y in YEARS]
        if metric in ['min_tC','max_tC']:
            if any(finite(v) for v in values):
                original=branch(template or {},r['unidentified'],r['catch_basis']).get('sensitivity',[])
                bands=target.setdefault('sensitivity',[copy.deepcopy(original[i]) if i<len(original) and original[i] else {} for i in range(70)])
                for i,v in enumerate(values):bands[i].update({metric:v,'status':'assessed' if finite(v) else 'not_assessed'})
        else:
            target[metric]=values
            if metric=='ppr':target['status']=r.get('status') or 'unavailable'
    return result

def detail_from_book(book,unit,model_id):
    taxa,catch,unidentified,simple=inputs(book)
    taxainfo={r['taxon']:r for r in records(book,'Catch','Catch')};tl={r['taxon']:r for r in records(book,'Classic PPR','Taxa')}
    affected={'classifier_version':'regional-workbook','rule_description':'Explicit unidentified classification retained in regional Catch.',
              'taxa':[{'name':t,'common_name':taxainfo[t].get('common_name'),'reason':'Regional Catch unidentified flag','reference_tl':tl.get(t,{}).get('tl'),'simple_sppr':simple.get(t)} for t in taxa if unidentified.get(t)],'catch_bases':{}}
    for basis in ['landings','catch','discards']:
        sums={}
        for field,selected in [('catch',[t for t in taxa if unidentified.get(t)]),('missing_simple_catch',[t for t in taxa if unidentified.get(t) and not finite(simple.get(t))])]:
            sums[field]=[math.fsum(catch[t,basis][i] for t in selected) if all(finite(catch.get((t,basis),[None]*70)[i]) for t in selected) else None for i in range(70)]
        if basis=='landings':affected.update(sums)
        else:affected['catch_bases'][basis]=sums
    inp={'years':YEARS,'taxa':taxa,'simple_sppr':[simple.get(t) for t in taxa],'unidentified':affected,'catch_basis_policy':'explicit regional workbook catch bases',
         **{basis:[catch.get((t,basis),[None]*70) for t in taxa] for basis in ['landings','catch','discards']}}
    inp['full_precision_catch']=inp['catch']
    groups=records(book,'Selected model groups','Groups');coeff=records(book,'Selected model groups','Group SPPR')
    methods=list(dict.fromkeys(r['method'] for r in coeff));group_names=[r['group_name'] for r in groups]
    indices={g:i for i,g in enumerate(group_names)};assign=defaultdict(list)
    for r in records(book,'PPR','Matching'):
        if r.get('group') in indices:assign[r['taxon']].append([indices[r['group']],r['weight']])
    values={(r['group'],r['scope'],r['method']):r['sppr'] for r in coeff}
    efficiencies=_group_efficiencies(groups,records(book,'Diagnostics','EE floor groups'))
    gd={'groups':[{'id':r['group_name'],'name':r['group_name'],'tl':r.get('tl'),
                  **efficiencies[r['group_name']],
                  'model_catch':r.get('catch') if finite(r.get('catch')) else None} for r in groups],
        'methods':methods,'scopes':{scope:[[values.get((g,scope,m)) for m in methods] for g in group_names] for scope in ['all','inner','PP']},
        'mappings':[assign[t] for t in taxa],'te_definition':'Stored GE × saved effective EE where recorded; source EE retained separately. No browser recalculation of model parameters.',
        'provenance':{'workbook':f'regions/{unit.split("_")[0]}/{unit}/{unit}.xlsx','groups_sheet':'Selected model groups','mapping_sheet':'PPR'}}
    statuses={(r['scope'],r['method']):r['status'] for r in records(book,'PPR','Annual') if r['metric']=='ppr' and r['catch_basis']=='landings' and r['unidentified']=='method'}
    tc={(r['taxon'],r['scope'],r['method']):r['sppr'] for r in records(book,'PPR','Taxon SPPR')}
    scopes={}
    for scope in ['all','inner','PP']:
        mm=methods+([SIMPLE] if scope=='all' else [])
        scopes[scope]={'methods':mm,'status':{m:('ok' if m==SIMPLE else statuses.get((scope,m),'unavailable')) for m in mm},
                       'values':[[simple.get(t) if m==SIMPLE else tc.get((t,scope,m)) for m in mm] for t in taxa]}
    health={}
    for r in records(book,'Diagnostics','model_health'):
        option=r.get('TE_option') or r.get('config_TE_option')
        if not option:continue
        health[option]={'b':r.get('divergence_b'),'rho_living':r.get('divergence_rho_living'),'status':r.get('status'),
            'b_converges':r.get('divergence_b_converges'),'living_converges':r.get('divergence_living_converges'),'balanced':r.get('model_input_is_model_balanced'),
            'config':{k[7:]:v for k,v in r.items() if k.startswith('config_')}}
    mc={r['method']:{k:r.get(k) for k in ['n_samples','n_accepted']} for r in records(book,'Diagnostics','mc_diagnostics')}
    # The atlas flag enables mapping/group controls; coefficient availability is
    # checked separately by each method. It is not scientific model approval.
    model={'id':model_id,'label':model_id.replace('_',' '),'verified':bool(any(assign.values())),'scopes':scopes,'group_data':gd,'health':health,'mc_diagnostics':mc}
    provenance=calculation_provenance(book)
    if provenance is not None:model['calculation_provenance']=provenance
    return inp,model

def review_flags(book):
    flags=[]
    for r in records(book,'Diagnostics','model_health'):
        option=r.get('TE_option') or r.get('config_TE_option') or 'SPPR';grade=r.get('status')
        if grade and grade!='OK':flags.append(f'{option}: {grade}')
        for field,label in [('model_input_is_model_balanced','strict input balance false'),('balance_is_balanced','strict SPPR balance false')]:
            if r.get(field) is False:flags.append(f'{option}: {label}')
    for r in records(book,'PPR','Annual'):
        status=str(r.get('status') or '')
        if r.get('metric')=='ppr' and status.startswith('provisional:'):flags.append(f"{r['method']}: {status}")
    o=overview(book)
    if not records(book,'Diagnostics','model_health'):flags.append('Diagnostic report not available in regional workbook; see retained model evidence')
    if o.get('production_eligible') is False:flags.append('Whole-region scientific validation pending')
    return list(dict.fromkeys(flags))

def verify_retained_unit(region,unit,network_unit,annual,npp):
    """Permit a scoped refresh only when retained results match central records."""
    selected=region.get('selected_model_id');identity=region['unit_id']
    models=[next((m for m in payload.get('models',[]) if m['id']==selected),None) for payload in [unit,network_unit]]
    if unit.get('default_model')!=selected or (selected and any(m is None or m.get('workbook_sha256')!=region['sha256'] for m in models)):
        raise ValueError(f'{identity}: scoped build cannot retain a different registered selection or workbook')
    for r in annual:
        target=unit.get('simple') if not r['model_id'] else next((m for m in unit['models'] if m['id']==r['model_id']),{}).get('scopes',{}).get(r['scope'],{}).get('methods',{}).get(r['method'])
        values=branch(target,r['unidentified'],r['catch_basis']) if target else None
        metric=r['metric']
        retained=[v.get(metric) for v in values.get('sensitivity',[{}]*70)] if values and metric in ['min_tC','max_tC'] else values.get(metric) if values else None
        if retained!=[r.get(y) for y in YEARS]:raise ValueError(f'{identity}: central annual values changed; include this region in the scoped build')
    if unit.get('npp')!=npp:raise ValueError(f'{identity}: NPP changed; include this region in the scoped build')

def candidate_result_models(root, metadata, current_book=None):
    """Read a candidate's current results without borrowing the default model."""
    model=(root/metadata['model_path']).resolve().parent
    snapshot=model/'results/regional_snapshot.xlsx'
    if not snapshot.is_file():return None
    if not snapshot.is_relative_to(root.resolve()):raise ValueError('Candidate snapshot is outside the project')
    manifest_path=model/'results/result_manifest.json'
    if not manifest_path.is_file():
        saved=read_book(snapshot)
        if not rows(saved,'Selected model groups','Group SPPR') and not rows(saved,'PPR','Annual'):
            return None  # Review-only group identity is not a result package.
        raise ValueError('Candidate numerical snapshot lacks its result manifest')
    manifest=json.loads(manifest_path.read_text(encoding='utf-8'))
    fingerprint=sha(snapshot)
    identity=(metadata['unit_id'],metadata['model_id'])
    if (manifest.get('unit_id'),manifest.get('model_id'))!=identity or manifest.get('snapshot_sha256')!=fingerprint:
        raise ValueError('Candidate snapshot identity or hash changed: '+metadata['model_id'])
    book=read_book(snapshot);settings=overview(book)
    if (settings.get('unit_id'),settings.get('results_model_id'))!=identity:
        raise ValueError('Candidate snapshot contains another calculation identity')
    canonical=sha(model/'model.json')
    if settings.get('results_model_sha256')!=canonical or manifest.get('canonical_model_sha256')!=canonical:
        raise ValueError('Candidate snapshot canonical model changed')
    if settings.get('calculation_input_sha256')!=input_hash(book) or settings.get('calculation_result_sha256')!=result_hash(book):
        raise ValueError('Candidate snapshot calculations are stale')
    if any(row.get('model_id')!=identity[1] for row in records(book,'PPR','Matching')+records(book,'Selected model groups','Group SPPR')):
        raise ValueError('Candidate snapshot model tables contain another model')
    from tools.project_core.calculations.coverage_candidates import candidate_arithmetic_state,independent_dependencies
    arithmetic_state=candidate_arithmetic_state(book)
    unavailable=arithmetic_state.get('pending_reason')
    if current_book is not None:
        current=independent_dependencies(current_book)
        if current!=independent_dependencies(book) or (
                arithmetic_state and arithmetic_state.get('current_dependencies')!=current):
            unavailable=unavailable or 'Candidate independent regional inputs changed; refresh candidate arithmetic before displaying annual results'
    detail,network=detail_from_book(book,identity[0],identity[1])
    source=model/'sppr_source.xlsx'
    if not source.is_file():source=model/'model.json'
    workbook=snapshot.relative_to(root).as_posix()
    network.update({'workbook':workbook,'workbook_sha256':fingerprint,'source':source.relative_to(root).as_posix(),'source_sha256':sha(source),
                    'review_flags':review_flags(book),'review_note':settings.get('source_note') or settings.get('calculation_status') or ''})
    network['group_data']['provenance']['workbook']=workbook
    if unavailable:
        # Keep the candidate and its source coefficients selectable, while no
        # browser path can calculate annual PPR from unreviewed allocations.
        network.update(verified=False,scopes={},arithmetic_unavailable_reason=unavailable,
                       review_note='Candidate arithmetic unavailable: '+unavailable)
        network['review_flags'].append('Candidate arithmetic unavailable: '+unavailable)
    annual_model={key:copy.deepcopy(value) for key,value in network.items() if key!='scopes'}
    annual_model['taxon_scopes']=copy.deepcopy(network['scopes']);annual_model['scopes']={}
    annual=[] if unavailable else records(book,'PPR','Annual')
    for scope,method in dict.fromkeys((row['scope'],row['method']) for row in annual):
        annual_model['scopes'].setdefault(scope,{'methods':{}})['methods'][method]=fill_annual(
            [row for row in annual if row['scope']==scope and row['method']==method])
    if sha(snapshot)!=fingerprint:raise ValueError('Candidate snapshot changed while building the map')
    return annual_model,network


def add_source_reviews(root, unit_id, metadata, payloads, current_book=None, consumed=None):
    """Keep candidate decisions selectable independently of the map default."""
    for (unit, model_id), row in metadata.items():
        if unit != unit_id or not row.get('researcher_review_summary'):
            continue
        if not row.get('researcher_review_status'):
            continue
        candidate=candidate_result_models(root,row,current_book) if row['researcher_review_status']=='Validated by researcher' else None
        if candidate and consumed is not None:
            consumed[root/candidate[0]['workbook']]=candidate[0]['workbook_sha256']
        review,pending=review_display(root,row,{})
        for index,payload in enumerate(payloads):
            matches=[m for m in payload['models'] if m['id']==model_id]
            if len(matches)>1:raise ValueError('Ambiguous reviewed model: '+model_id)
            if candidate:
                model=copy.deepcopy(candidate[index])
                payload['models']=[m for m in payload['models'] if m['id']!=model_id]+[model]
            elif not matches:
                # A changed source remains visible as a recorded decision,
                # but never inherits calculations or an active signoff.
                model={'id':model_id,'label':model_id,'verified':False,'scopes':{},'source':row['model_path']}
                payload['models'].append(model)
            else:model=matches[0]
            attach_payload_review(root,row,{},model,review,pending)

def datasets(workbook,only_units=None):
    root=workbook.parent
    if only_units:
        catalog,_=embedded(root/'interactive_map/index.html','DB')
        series,_=embedded(root/'interactive_map/trends.html','SERIES_DB')
    else:catalog,series=source_context(root)
    network=catalog.pop('network')
    for collection in ['regions','articles']:
        for r in catalog[collection]:
            for k in ['title','authors','region_name','recommendation','coverage_note','quality_rationale','geometry_note','geometry_method','search_notes','loadability_class','download_failure_reason']:
                if isinstance(r.get(k),str):r[k]=html.unescape(r[k])
            for f in r.get('material_files',[]):
                for k in ['filename','file_label']:
                    if isinstance(f.get(k),str):f[k]=html.unescape(f[k])
    project=read_book(workbook);region_rows=records(project,'Regions & status','Regions')
    if only_units and not set(only_units).issubset({r['unit_id'] for r in region_rows}):raise ValueError('Scoped build names an unregistered region')
    model_metadata={(r['unit_id'],r['model_id']):r for r in records(project,'Models & coverage','Models')}
    geometry=unchunks(rows(project,'Map geography','Geometry'));meta=unchunks(rows(project,'Definitions & build','Metadata'))
    for key,value in meta.items():
        if key in series:series[key]=value
    annual=defaultdict(list)
    for r in records(project,'Regional PPR','Annual'):annual[r['unit_id']].append(r)
    npp=defaultdict(dict);npp_meta=defaultdict(dict)
    for r in records(project,'Regional NPP','NPP'):npp[r['unit_id']][r['method']]=[r.get(y) for y in YEARS]
    for r in records(project,'Regional NPP','Provenance'):npp_meta[r['unit_id']][str(r['year'])]=json.loads(r['details'])
    oldregions={r['unit_id']:r for r in catalog['regions']};newregions=[];series_units={};network_units={};simple_units={};candidate_sources={}
    catalog['annual']={str(y):{} for y in YEARS}
    for region in region_rows:
        unit=region['unit_id'];path=root/region['workbook'];selected=region.get('selected_model_id')
        refresh=not only_units or unit in only_units
        if refresh and (not path.is_file() or sha(path)!=region['sha256']):raise ValueError(f'{unit}: regional workbook changed; update Project.xlsx before generating HTML')
        u=copy.deepcopy(series['units'].get(unit,{'models':[]}));nu=copy.deepcopy(network['units'].get(unit,{'models':[]}))
        # Frozen source context retains superseded candidates for provenance;
        # the current inventory controls which candidates remain selectable.
        for payload in (u,nu):
            payload['models']=[m for m in payload.get('models',[]) if (unit,m['id']) in model_metadata]
        u.update({'name':region['name'],'type':region['type'],'note':region.get('selection_rationale') or '', 'default_model':selected,'npp':npp[unit],'npp_metadata':npp_meta[unit]})
        source={'workbook':region['workbook']};u['sources']=source;nu['sources']=source;nu['note']=u['note']
        classic=[r for r in annual[unit] if not r['model_id'] and r['method']==SIMPLE]
        u['simple']=fill_annual(classic,u.get('simple'))
        sm=next((m for m in u['models'] if m['id']==selected),None);nm=next((m for m in nu['models'] if m['id']==selected),None)
        changed=refresh and not str(region.get('status','')).startswith('migrated saved results')
        if not refresh:
            verify_retained_unit(region,series['units'].get(unit,{}),network['units'].get(unit,{}),annual[unit],npp[unit])
        if refresh and (selected or changed or unit not in series['units']):
            book=read_book(path);o=validate_region(book,path)
            if o.get('calculation_result_sha256')!=result_hash(book):raise ValueError(f'{unit}: generated regional results are stale')
            if changed or selected and (sm is None or nm is None):
                detail,newmodel=detail_from_book(book,unit,selected)
                nu.update(detail);u['group_inputs']=detail;u['unidentified']=detail['unidentified']
                if selected:
                    nm=newmodel;sm={k:copy.deepcopy(v) for k,v in newmodel.items() if k!='scopes'};sm['taxon_scopes']=copy.deepcopy(newmodel['scopes']);sm['scopes']={}
                    nu['models']=[m for m in nu['models'] if m['id']!=selected]+[nm];u['models']=[m for m in u['models'] if m['id']!=selected]+[sm]
            print(f'Checked HTML detail inputs: {unit}',flush=True)
        if selected:
            selected_rows=[r for r in annual[unit] if r['model_id']==selected]
            if sm is None:sm={'id':selected,'label':selected,'verified':False,'scopes':{}};u['models'].append(sm)
            prior=sm.get('scopes',{});sm['scopes']={}
            for scope,method in dict.fromkeys((r['scope'],r['method']) for r in selected_rows):
                record=fill_annual([r for r in selected_rows if r['scope']==scope and r['method']==method],prior.get(scope,{}).get('methods',{}).get(method))
                sm['scopes'].setdefault(scope,{'methods':{}})['methods'][method]=record
            for model in [sm,nm]:
                if model is not None:
                    declared=o.get('model_path') if refresh else None
                    registered=model_metadata.get((unit,selected),{}).get('model_path')
                    native=(path.parent/str(declared) if declared else root/str(registered or resolve_model(path.parent,selected).relative_to(root).as_posix())).resolve()
                    sourcefile=native.with_name('sppr_source.xlsx')
                    if not sourcefile.is_file():sourcefile=native
                    sourcefile=sourcefile.relative_to(root.resolve()).as_posix()
                    model.update({'workbook':region['workbook'],'workbook_sha256':region['sha256'],'source':sourcefile})
                    if not refresh:continue
                    model['review_flags']=review_flags(book)
                    model['review_note']=overview(book).get('source_note') or overview(book).get('calculation_status') or ''
                    # An unsigned review document is evidence, independent of a
                    # registered researcher verdict or display exclusions.
                    document=model_metadata.get((unit,selected),{}).get('validation_report_path')
                    if document and not model_metadata.get((unit,selected),{}).get('researcher_review_status') and (root/document).is_file():
                        model['validation_document']=document
                    provenance=calculation_provenance(book)
                    model.pop('calculation_provenance',None)
                    if provenance is not None:model['calculation_provenance']=provenance
                    for field in ['researcher_review','display_ppr_excluded_group_ids','recorded_review_pending']:model.pop(field,None)
                    review,pending=review_display(root,model_metadata.get((unit,selected)),book)
                    if review:
                        model['researcher_review']=copy.deepcopy(review)
                        model['display_ppr_excluded_group_ids']=review['excluded_group_ids'][:]
                    if pending:model['recorded_review_pending']=copy.deepcopy(pending)
            if nm is not None:
                if changed:nm.pop('discard_sensitivity',None);nm['discard_sensitivity_unavailable']={}
                for scope,s in sm['scopes'].items():
                    for method,record in s['methods'].items():
                        for treatment in ['method','zero','simple']:
                            band=branch(record,treatment,'landings').get('sensitivity')
                            if band:nm.setdefault('discard_sensitivity',{}).setdefault(scope,{}).setdefault(method,{})[treatment]=band
        candidate_metadata={key:value for key,value in model_metadata.items() if key[0]==unit and key[1]!=selected}
        candidate_book=book if refresh and (selected or changed or unit not in series['units']) else None
        add_source_reviews(root,unit,candidate_metadata,(u,nu),candidate_book,candidate_sources)
        nu['default_model']=next((i for i,m in enumerate(nu['models']) if m['id']==selected),None)
        nu['selected_articles']=[r['article_id'] for r in records(project,'Papers','Papers') if r['unit_id']==unit and r.get('selected')]
        if not nu['selected_articles']:nu['selected_articles']=[r['article_id'] for r in records(project,'Papers','Papers') if r['unit_id']==unit]
        if nu['models']:network_units[unit]=nu
        su=copy.deepcopy(network.get('simple_units',{}).get(unit,{}));su.update({k:u[k] for k in ['name','type','simple','sources']});su['years']=YEARS
        if u.get('unidentified') is not None:su['unidentified']=u['unidentified']
        simple_units[unit]=su;series_units[unit]=u
        r=copy.deepcopy(oldregions.get(unit,{'unit_id':unit,'search_status':'not reviewed','search_notes':'','ppr_rank':None,'marker_lat':0,'marker_lon':0}))
        r.update({'region_name':region['name'],'region_type':region['type'],'geometry':geometry.get(unit,r.get('geometry'))})
        newregions.append(r)
        for i,y in enumerate(YEARS):catalog['annual'][str(y)][unit]=[u['simple']['ppr'][i],u['simple']['catch'][i],u['simple']['status']]
    network.update({'units':network_units,'simple_units':simple_units,'npp':dict(npp),'npp_metadata':dict(npp_meta),'npp_years':YEARS,'npp_methods':series['npp_methods']})
    series['units']=series_units;series['years']=YEARS
    oldpapers={r['article_id']:r for r in catalog['articles']};papers=[]
    for row in records(project,'Papers','Papers'):
        paper={**oldpapers.get(row['article_id'],{}),**row};paper['geometry']=geometry.get('article:'+row['article_id']);paper.setdefault('material_files',[])
        for field in ['title','authors','recommendation','coverage_class','coverage_note','quality_rationale','geometry_note','geometry_method','search_notes','loadability_class','download_failure_reason']:
            if paper.get(field) is None:paper[field]=''
        papers.append(paper)
    catalog.update({'regions':newregions,'articles':papers,'network':network,'source_workbook':'../'+workbook.name})
    paths=SourcePaths(root)
    catalog=paths.rewrite(catalog)
    reconcile_paper_files(root,catalog['articles'])
    catalog['files']=[dict(f) for paper in catalog['articles'] for f in paper['material_files']]
    series=paths.rewrite(series)
    add_group_efficiencies(root,{k:v for k,v in catalog['network']['units'].items() if not only_units or k in only_units})
    add_group_efficiencies(root,{k:v for k,v in series['units'].items() if not only_units or k in only_units})
    group_sources={}
    for collection in [catalog['network']['units'],series['units']]:
        for path,digest in add_group_catch(root,{k:v for k,v in collection.items() if not only_units or k in only_units}).items():
            if path in group_sources and group_sources[path]!=digest:raise ValueError('Model-catch source changed between payloads: '+path)
            group_sources[path]=digest
    for path,digest in group_sources.items():
        if not Path(path).is_file() or sha(path)!=digest:raise ValueError('Model-catch source changed before payload publication: '+path)
    for path,digest in candidate_sources.items():
        if not path.is_file() or sha(path)!=digest:raise ValueError('Candidate snapshot changed before payload publication: '+str(path))
    return catalog,series,project
