"""Conservative combined domain: no positive-area overlap in retained LME boundaries."""
from pathlib import Path
import json,hashlib,itertools
from shapely.geometry import shape
S=Path(__file__).resolve().parents[1];R=S.parents[2]
D=json.loads((S/'inputs/cohort_data.json').read_text(encoding='utf8'))
p=R/'common_reference_data/geography/boundaries/LMEs.geojson';digest=hashlib.sha256(p.read_bytes()).hexdigest()
ids={int(d['unit'].split('_')[1]):d['unit'] for d in D if d['unit'].startswith('LME')}
geo=json.loads(p.read_text(encoding='utf8'));g={ids[f['properties']['region_id']]:shape(f['geometry']) for f in geo['features'] if f['properties']['region_id'] in ids}
assert len(g)==12 and all(v.is_valid for v in g.values())
overlaps=[{'a':a,'b':b,'area_square_degrees':x.intersection(y).area} for (a,x),(b,y) in itertools.combinations(g.items(),2) if x.intersection(y).area>1e-10]
strict={d['unit'] for d in D if d['methods']['TE']['tier']=='eligible' and d['methods']['GE']['tier']=='eligible'}
priority=sorted(g,key=lambda u:(u not in strict,u));kept=[];excluded={}
for u in priority:
 conflicts=[v for v in kept if g[u].intersection(g[v]).area>1e-10]
 if conflicts:excluded[u]=conflicts
 else:kept.append(u)
result={'source':p.relative_to(R).as_posix(),'sha256':digest,'criterion':'Conservative positive-area intersection > 1e-10 square degrees; no area-based scaling or catch redistribution. Boundary slivers may be cartographic, but fine catch records cannot establish deduplication here.','priority':'Both-method annual-ok units first, then unit ID; independent of PPR magnitude','selected_LMEs':kept,'excluded_overlapping_LMEs':excluded,'all_intersections':overlaps,'excluded_geography_types':['HS','EEZ'],'interpretation':'A deliberately limited non-overlapping combined subset; not all available regions and not global.'}
(S/'inputs/combined_domain.json').write_text(json.dumps(result,indent=2),encoding='utf8')
print(json.dumps(result,indent=2))
