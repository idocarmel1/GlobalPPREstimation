"""Build the investigation report and scientific overview from audited outputs."""
from analyze import *
from html import escape
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

LABELS={BASE:'Baseline (10%)',TE:'new_TE',GE:'new_GE',SIMPLE:'Simple chain'}
REGIONS={'LME_022':'North Sea','LME_003':'California Current','LME_038':'Indonesian Sea'}
PERS=['1988-1991','2002-2005','2015-2018']

def table(headers,rows,cls=''):
    return '<div class="table-wrap"><table class="'+cls+'"><thead><tr>'+''.join('<th>'+escape(str(x))+'</th>' for x in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+str(x)+'</td>' for x in r)+'</tr>' for r in rows)+'</tbody></table></div>'
def f(x,d=3):return f'{x:,.{d}f}'
def link(path,text):return '<a href="'+escape(path,quote=True)+'">'+escape(text)+'</a>'

def main():
    totals=read_json(OUT/'period_totals.json');groups=read_json(OUT/'group_contributions.json');taxa=read_json(OUT/'taxon_contributions.json')
    params=read_json(OUT/'group_parameters.json');edges=read_json(OUT/'diet_pathways.json');cond=read_json(OUT/'conditional_path_accounting.json')
    diag=read_json(OUT/'diagnostic_evidence.json');rec=read_json(OUT/'reconciliation.json');temp=read_json(OUT/'temporal_factors.json')
    support=read_json(OUT/'simple_chain_support_split.json');ident=read_json(OUT/'identity_checks.json');audit=read_json(OUT/'matrix_audit.json')
    annual=read_json(OUT/'annual_reproduction.json')
    keyed={(r['unit_id'],r['period'],r['method']):r for r in totals}
    def total(uid,method,period='2015-2018'):return keyed[uid,period,method]
    (OUT/'figures').mkdir(exist_ok=True)
    plt.rcParams.update({'font.family':'Times New Roman','svg.fonttype':'none','font.size':11})
    fig,axes=plt.subplots(1,3,figsize=(15.5,5.0),layout='constrained')
    for ax,uid,panel in zip(axes,IDS,['(a)','(b)','(c)']):
        r=[r for r in groups if r['unit_id']==uid and r['period']=='2015-2018' and r['comparison']==TE+'_minus_'+BASE]
        selected=r[:4];rest=r[4:];npp=total(uid,BASE)['mean_npp_tC'];start=100*total(uid,BASE)['ratio']
        labels=['Baseline']+[x['group'] for x in selected]+['Other groups','new_TE']
        vals=[100*x['delta_tC']/npp for x in selected]+[100*sum(x['delta_tC'] for x in rest)/npp]
        ax.bar(0,start,color='#273d60',width=.68);current=start
        ax.text(0,start+.9,f'{start:.1f}',ha='center',fontsize=10)
        for i,v in enumerate(vals,1):
            ax.bar(i,abs(v),bottom=min(current,current+v),color='#b34d3a' if v>0 else '#597d70',width=.68)
            ax.plot([i-1+.34,i-.34],[current,current],color='#777',lw=.6)
            ax.text(i,max(current,current+v)+.9,f'{v:+.1f}',ha='center',fontsize=9)
            current+=v
        end=100*total(uid,TE)['ratio'];ax.bar(len(labels)-1,end,color='#007d8c',width=.68)
        ax.text(len(labels)-1,end+.9,f'{end:.1f}',ha='center',fontsize=10)
        labels=[x.replace('Lg. dem. pred (A)','Adult large\ndemersal predators').replace('Pacific Mackerel','Pacific\nMackerel').replace('Other groups','Other\ngroups') for x in labels]
        ax.set_xticks(range(len(labels)),labels,rotation=58,ha='right');ax.set_ylim(0,max(start,end,current)+max(10,start*.13))
        ax.yaxis.set_major_formatter(PercentFormatter(100,decimals=0));ax.set_ylabel('PPR / NPP');ax.set_title(panel+' '+REGIONS[uid],loc='left')
        ax.spines[['top','right']].set_visible(False);ax.grid(axis='y',alpha=.15);ax.set_axisbelow(True)
    fig.suptitle('2015–2018: how functional groups move the baseline to new_TE',fontsize=15)
    fig.savefig(OUT/'figures/group_waterfalls.png',dpi=180);fig.savefig(OUT/'figures/group_waterfalls.svg');plt.close(fig)

    parts=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Why the regional fishing-pressure methods diverge</title><style>
:root{--ink:#183044;--muted:#52616b;--line:#d8e1e5;--accent:#006b78}*{box-sizing:border-box}body{margin:0;background:#f4f6f6;color:var(--ink);font:17px/1.65 Georgia,'Times New Roman',serif}main{max-width:1180px;margin:auto;padding:42px 46px 80px;background:white}h1{font-size:43px;line-height:1.15;max-width:950px;margin:10px 0 22px}h2{font-size:29px;margin:46px 0 15px;border-top:2px solid var(--line);padding-top:24px}h3{font-size:22px;margin:27px 0 10px}p{max-width:1030px;margin:12px 0}a{color:var(--accent);text-underline-offset:3px}nav{display:flex;gap:18px;flex-wrap:wrap;padding:14px 0;border-block:1px solid var(--line);font-family:Arial,sans-serif;font-size:14px}.eyebrow,.muted,small{color:var(--muted)}.eyebrow{font:13px Arial,sans-serif;letter-spacing:1.4px;text-transform:uppercase}.lead{font-size:21px}.callout{border-left:4px solid var(--accent);padding:10px 20px;background:#eff7f7;margin:24px 0}.equation{font:16px/1.9 Consolas,monospace;background:#f5f7f8;padding:16px;overflow:auto}.table-wrap{overflow-x:auto;margin:17px 0 26px}table{border-collapse:collapse;width:100%;font:14px/1.45 Arial,sans-serif}th{text-align:left;background:#edf2f4;color:#254456;white-space:nowrap}th,td{padding:9px 10px;border-bottom:1px solid var(--line)}td:not(:first-child){font-variant-numeric:tabular-nums}tbody tr:hover{background:#f8fafb}.number{text-align:right}figure{margin:28px 0}img{max-width:100%;height:auto}figcaption{font-size:14px;color:var(--muted)}label{display:inline-block;margin:0 16px 12px 0;font:14px Arial,sans-serif}select{display:block;padding:8px;margin-top:5px;max-width:280px;border:1px solid #aab9c0;background:white;color:var(--ink);font:15px Arial,sans-serif}.controls{padding:18px;background:#f0f5f6}.small{font-size:14px}details{margin:16px 0}summary{cursor:pointer;color:var(--accent)}code{font-size:.9em}ul{padding-left:24px}li{margin:7px 0}.badge{font:13px Arial,sans-serif;padding:4px 8px;background:#e8eff1;border-radius:3px}.sources li{font-size:15px}@media(max-width:700px){main{padding:24px 18px}h1{font-size:32px}h2{font-size:25px}body{font-size:16px}}@media print{body{background:white}main{padding:0}.controls,nav{display:none}h2{break-before:auto}table{font-size:11px}a{color:inherit}details{display:block}}
</style><main><div class="eyebrow">Global PPR research · 15 November 2026 · retained-results investigation</div>
<h1>Why North Sea reverses direction, and why California and Indonesia have large TE gaps</h1>
<p class="lead">The North Sea result is driven by efficient, heavily caught fish groups whose retained food-web coefficients are lower than the 10% trophic-level baseline. California and Indonesia have a second, powerful effect: small mammal-prey links transmit very large mammal coefficients into caught predator groups.</p>
<nav><a href="#results">Reproduced totals</a><a href="#north">North Sea</a><a href="#california">California</a><a href="#indonesia">Indonesia</a><a href="#drivers">Contribution explorer</a><a href="#methods">Equations &amp; qualifications</a><a href="#files">Evidence &amp; code</a></nav>
<div class="callout"><b>The crucial distinction:</b> the signed exclusions remove allocations from displayed catch. They do not delete those groups from the diet network or recompute SPPR. A mammal excluded as a catch item can therefore still influence the coefficient assigned to a fish that eats it.</div>
<p>This report explains the actual retained calculations. It does not establish that the resulting pathways or magnitudes are ecologically representative of each regional catch. The original inputs, reviewed coefficients, selections, signed reports and fishing-pressure figures were preserved.</p>
<h2 id="results">The figures reproduce, and the current files agree</h2>''']
    parts.append(f'<p>All 144 annual estimates and 36 period estimates for these three regions were independently reproduced from full-precision catch, mapping weights and coefficients. The maximum annual relative error is {max(r["relative_error"] for r in annual):.2g}. All 12 checked source workbooks/regional workbooks/model files/signed reports match their figure-era SHA-256 identities; the entire published trends HTML is also byte-identical. All six retained GE/TE source matrices reproduce the saved group coefficients.</p>')
    trows=[]
    for uid in IDS:
        for per in PERS:
            rs=[total(uid,m,per) for m in METHODS]
            trows.append([REGIONS[uid],per]+[f(100*r['ratio'],3)+'%' for r in rs]+[f(rs[1]['ratio']/rs[0]['ratio'],3)+'×',f(rs[1]['ratio']/rs[2]['ratio'],3)+'×'])
    parts.append(table(['Region','Period','Baseline','new_TE','new_GE','Simple chain','TE / baseline','TE / GE'],trows))
    parts.append('<p class="small">Pressure = mean annual PPR (tonnes C) / mean annual NPP. All three model-based methods cover 100% of included catch in all nine region-periods. The simple chain retains its own support. All 16 frozen regions were checked: new_TE exceeds the baseline in 15 in each period; North Sea is the exception.</p><figure><img src="results/figures/group_waterfalls.png" alt="Three waterfalls show the largest signed functional-group contributions from baseline to new TE pressure in 2015–2018"><figcaption>Changes are percentage points of the same regional NPP denominator. Download the <a href="results/figures/group_waterfalls.svg">editable SVG</a>. The six-decimal taxon-coefficient rounding residual is less than 0.1 tonne C in every TE–baseline decomposition.</figcaption></figure>')

    def coeff_table(uid,names):
        rows=[]
        for name in names:
            r=next(g for g in params if g['unit_id']==uid and g['id']==name)
            rows.append([escape(name),f(r['baseline_implied_tl'],3),f(100*r['ge'],3)+'%',f(r['ee'],4),f(100*r['te'],3)+'%',f(r[BASE],2),f(r[TE],2),f(r[GE],2)])
        return table(['Group','Baseline TL*','GE','EE used','TE','Baseline SPPR','new_TE SPPR','new_GE SPPR'],rows)
    def driver_brief(uid):
        rows=[]
        for per in PERS:
            for level,data,key in [('Group',groups,'group'),('Taxon',taxa,'taxon')]:
                rs=[r for r in data if r['unit_id']==uid and r['period']==per and r['comparison']==TE+'_minus_'+BASE][:3]
                rows.append([per,level,'; '.join(escape(r[key])+f' ({r["delta_tC"]/1e6:+.2f})' for r in rs),f(100*sum(r['share_of_net_delta'] for r in rs),1)+'%'])
        return table(['Period','View','Top three contributions, million t C/year','Combined share of net gap'],rows)

    parts.append('''<h2 id="north">1. North Sea: the 10% baseline is expensive relative to its dominant fish pathways</h2>
<p>In 2015–2018, new_TE is <b>40.261% of NPP versus 92.131% for the baseline</b>: a reduction of 98.162 million tonnes C/year. Negative group contributions total −107.273 million t C; positive contributions offset +9.111 million t C. This is a broad catch-weighted result, not one anomalous taxon: 36 caught groups lower the total and 13 raise it.</p>
<p>The model’s Mackerel, adult cod, haddock, hake and plaice have TE values well above 10%. Their actual pathway costs are consequently much lower than the baseline’s fixed-efficiency costs at the model-derived trophic levels. For example, Mackerel has P/B = 0.6, Q/B = 1.73, and EE = 0.7504, giving TE = 0.26026. Its baseline coefficient is 638.39, while new_TE is 115.86. Adult cod has P/B = 1.19, Q/B = 3.5, EE = 0.9202, and TE = 0.31287: 4,657.98 becomes 2,034.22.</p>''')
    parts.append(coeff_table('LME_022',['Mackerel','AduCod','AduHaddock','Hake','Plaice','AduHerring']))
    parts.append('''<p>Efficiencies at the caught group are only part of the calculation. Mackerel also draws on low-cost sandeels and zooplankton: their TE coefficients are 20.93 (Sandeels), 28.88 (CarnivorousZooplankton) and 8.47 (herbivorous/omnivorous copepods). In its exact coefficient equation, sandeels supply 18.42%, carnivorous zooplankton 16.43%, horse mackerel 22.48%, and squid/cuttlefish 19.37%. These are weighted pathway contributions, not diet percentages.</p>
<p>The strongest 2015–2018 reductions are Mackerel −18.788, AduCod −12.248, Hake −8.316, AduSaithe −8.254 and Plaice −7.619 million t C/year. The largest positive offset is Dab, +4.130 million t C. The model therefore does not make every North Sea species cheaper under TE.</p>
<p>The catch mix reinforces the direction over time. Allocated adult-cod catch falls from 124,872 to 42,012 tonnes/year between the first and last periods, while Mackerel rises from 234,740 to 323,609 tonnes/year. Mackerel’s TE/baseline coefficient ratio is only 0.1815. The regional ratio falls from 0.4935 to 0.4370 as the catch weights change; the group coefficients are fixed.</p>''')
    parts.append(driver_brief('LME_022'))
    parts.append('''<p>Three detritus pools and actual fleet-discard returns remain in this model. TE detritus coefficients are 0.4295 (water-column DOM), 0.4431 (sediment POM), and 816.386 (Discards), versus GE values 3.4625, 5.3449 and 440.274. The high Discards value contributes <b>10.878 million t C/year, or 14.28% of regional TE PPR</b>; it pushes TE upward and cannot explain the overall downward reversal. The retained diagnostic warns about that expensive pool. Imported diet contributes zero to the included 2015–2018 catch footprint. In the conditional feeding-path calculation, the reviewed excluded consumers contribute zero within numerical precision; this differs sharply from California and Indonesia.</p>
<p>The simple-chain estimate, 58.850%, is below the modeled baseline but above new_TE. Taxon TL choices thus account for part of the high baseline: Atlantic mackerel has taxon TL 3.63 versus baseline-effective model TL 3.805; plaice 3.26 versus 3.843; hake 4.42 versus 4.817. However, replacing model TL with the frozen taxon lookup does not remove the North Sea reversal.</p>
<p class="small">Qualification: this is the deposited 1991 Rpath port, which differs materially from the accepted ICES native configuration. Both retained GE and TE diagnostics are WARN; the specific repaired loader, three detritus pools, discard-return treatment and EE floor are part of the result.</p>''')

    parts.append('''<h2 id="california">2. California Current: a small shark allocation carries an enormous food-web coefficient</h2>
<p>In 2015–2018, new_TE is <b>60.130% versus 6.791% for the baseline and 10.665% for GE</b>. The TE–baseline gap is +198.009 million t C/year. The <b>Sharks group alone contributes +174.779 million, 88.27% of the net gap</b>; Albacore contributes +18.772 million, 9.48%. Market squid and several other groups partially offset the increase.</p>''')
    parts.append(coeff_table('LME_003',['Sharks','Albacore','Dogfish','Sablefish','Halibut','Market squid']))
    parts.append('''<p>Sharks has P/B = 0.18, Q/B = 2.8 and EE = 0.75, hence TE = 0.048214. That low efficiency matters, but it does not alone explain a coefficient of <b>202,744.82</b>. The inherited cost of its prey is decisive. Four mammal links make up 7% of its diet yet contribute <b>72.77% of its TE coefficient equation</b>:</p>''')
    rs=sorted([r for r in edges if r['unit_id']=='LME_003' and r['method']==TE and r['consumer']=='Sharks' and r['prey'] in ['Porpoises','Sea Lions','Adult N. Ele. Seal','Harbor seals','Sharks']],key=lambda r:r['coefficient_contribution'],reverse=True)
    parts.append(table(['Prey','Diet fraction','Prey TE SPPR','Contribution to shark SPPR','Share of shark equation'],[[r['prey'],f(100*r['diet_fraction_recovered'],3)+'%',f(r['prey_sppr'],2),f(r['coefficient_contribution'],2),f(100*r['fraction_of_consumer_sppr'],2)+'%'] for r in rs]))
    parts.append('''<p>These mammal costs reflect very low P/Q, compounded through their prey: Porpoises has GE 0.0019168 and TE 0.0017672; Sea Lions has GE 0.0050331 and TE 0.0019724. Porpoises also has a <b>0.1% Sharks diet entry</b>, creating reciprocal feedback; this single entry accounts for 54.49% of the porpoise TE coefficient equation. Shark self-feeding adds a feedback term of 0.248889, equivalent to a 1.3314 multiplier if all other prey coefficients are held fixed. These overlapping row terms must not be summed as independent causal effects.</p>
<p>The six decisive diet cells—including the reciprocal link and self-feeding—match the original author diet CSV. The author appendix explicitly describes the pooled shark guild and its mammal diet component. The phenomenon is therefore present in the retained source food web, rather than introduced by the regional plotting calculation. It remains a strong aggregation concern: one pooled shark coefficient is assigned to taxonomically and ecologically different shark catches.</p>
<p>In an isolated calculation that retains the saved basal and detritus coefficients but counts only feeding paths avoiding the reviewed excluded consumers, regional TE PPR falls from 223.221 to 74.198 million t C/year. Thus <b>66.76% of retained regional TE PPR</b> lies on feeding paths through those excluded groups under this accounting. The analogous GE share is 60.65%; the resulting TE–GE gap is smaller by 125.010 million t C. This is conditional path accounting, not a rebalanced or newly validated ecosystem scenario.</p>
<p>Sharks’ TE/GE coefficient ratio is 6.5633. Exactly, its own EE factor supplies 1/0.75 = 1.3333 and the diet-weighted prey-coefficient ratio supplies 4.9225. The gap is chiefly inherited through the food web. The four dominant mammal prey, Sharks and Albacore all have EE above 0.1 and are not directly changed by the retained EE floor. A separate whole-system floor-off effect has not been estimated here.</p>
<p>Only <b>7,796 tonnes/year, 0.8585% of included catch</b>, are allocated to Sharks in the latest period, but they account for about 78.68% of TE PPR. This allocation rose from 4,831 tonnes in 1988–1991 and 3,573 in 2002–2005. That is why the TE/baseline ratio rises to 8.8538 despite lower total catch. The latest taxon drivers are Elasmobranchii (+82.942 million t C), blue shark <i>Prionace glauca</i> (+47.723), and <i>Sphyrna</i> (+23.728). Elasmobranchii sends 23.5549% to Sharks, 41.7490% to Dogfish and 34.6960% to Skates using source Yield weights; its mapping is Very low confidence. Blue shark is explicitly represented; the <i>Sphyrna</i> analogue is Very low confidence.</p>''')
    parts.append(driver_brief('LME_003'))
    parts.append('''<p><b>Albacore has a different mechanism.</b> Its solved EE is 0.113953 and GE is 0.049315, giving TE 0.0056196. The source represents migration by making 75% of its diet imported, treated by this implementation as a basal source of unit SPPR. This depresses the baseline-effective TL to 2.5266 (baseline coefficient 33.62), while the cost of its local fish prey plus its low TE produces 4,977.51. The imported-source column itself contributes only 0.43% of regional TE PPR; imported scope is not the dominant regional numerator. Its TL convention and the use of Albacore as an analogue for other oceanic fish do materially affect comparisons.</p>
<p>The simple-chain total is 23.912%, far above the baseline but far below TE. The biggest simple–baseline driver is Pacific hake, <i>Merluccius productus</i>, +44.184 million t C: taxon TL 4.35 versus baseline-effective model TL 3.416. Yellowfin, skipjack and albacore taxon TLs of about 4.3–4.43 contrast with their assigned Albacore baseline coefficient. These TL/mapping choices explain much of the simple-chain gap, whereas shark–mammal accounting explains most of the TE gap.</p>
<p class="small">Qualification: source-unknown biomass and EE values were completed with the accepted author equations. The historical runtime supplies GS=0.2, sole-detritus routing and import bookkeeping. GE and TE remain WARN and the regional display remains provisional. The geographically restricted coastal model and several Very low analogues are not equivalent to a species-specific model for every whole-LME catch.</p>''')

    parts.append('''<h2 id="indonesia">3. Indonesian Sea: low adult-predator EE, costly prey, and a tiny mammal link</h2>
<p>In 2015–2018, new_TE is <b>35.814% versus 7.196% for the baseline and 3.438% for GE</b>. The TE–baseline gap is +205.032 million t C/year. Adult large demersal predators, <code>Lg. dem. pred (A)</code>, contribute <b>+133.923 million, 65.32%</b>; SAF contributes +22.249 million, adult large pelagic predators +22.126 million and Misc. pelagics +14.678 million.</p>''')
    parts.append(coeff_table('LME_038',['Lg. dem. pred (A)','SAF','Lg. pel. pred (A)','Misc. pelagics','Small demersals','Marine mammals']))
    parts.append('''<p>Adult demersal predators have P/B = 0.92, Q/B = 6.13 and EE = 0.174. Their GE is 0.15008, but TE is only 0.026114. Their retained SPPR rises from 560.49 under GE to 25,172.93 under TE. The ratio 44.9124 factors exactly into an own-EE multiplier of 5.7471 and a diet-weighted prey-coefficient multiplier of 7.8148.</p>
<p>The diet entry for Marine mammals is only <b>0.001, or 0.1%</b>. Because mammal TE is 0.00084696 and its SPPR is 269,815.09, this entry contributes <b>10,332.12 coefficient units, 41.045% of adult-predator TE SPPR</b>. This precise cell was checked visually in Buchary’s primary Table 3.10, PDF page 81 / printed page 72: predator column 26, prey row 27. It is present in the source table and current canonical model. Confirmation of that cell does not establish fidelity of the entire matrix.</p>
<p>Other large terms are SAF (12.4% diet, 24.94% of the coefficient equation), juvenile large demersal predators (20.9% diet, 11.24%), and Small demersals (20.4% diet, 8.97%). SAF itself inherits expensive juvenile-predator and small-demersal pathways. This is a network amplification, rather than a simple adjustment at the caught predator alone. Cannibalism is minor here: the adult self-loop is 0.001 / 0.026114 = 0.03829, giving a fixed-other-prey multiplier of 1.0398.</p>
<p>Under the same conditional path accounting used above, excluding feeding paths through the reviewed Marine mammals group reduces the adult coefficient to 14,429.40 and regional TE PPR from 256.586 to 197.736 million t C/year (35.814% to 27.600% of NPP). The mammal path accounts for <b>22.94% of regional TE PPR</b>, and 58.080 million t C of the TE–GE gap. A large gap remains without it, so the mammal warning explains a substantial part, not the whole result.</p>
<p>The adult predator pool includes Ariidae/catfish, several shark/ray families, conger-like fishes and giant grouper. Its pooled mammal-prey cost is consequently transferred to all allocated taxa. Regional juvenile/adult weights are fixed at <b>0.767442 / 0.232558</b>, based on source Harvest 0.066 / 0.020; they are not observed catch-age composition. The juvenile Harvest was itself an author assumption. <i>Netuma thalassina</i> is source-linked; <i>Lates calcarifer</i> uses a Very low coastal-predator analogue. The unidentified bony-fish category is distributed across mixed guilds with source Harvest weights.</p>
<p>The latest largest taxon contributions are unidentified marine fishes (+60.215 million t C), <i>Lates calcarifer</i> (+45.127), and <i>Netuma thalassina</i> (+37.013). Together these account for 69.43% of the net TE–baseline gap. Adult-predator allocated catch falls from 56,529 to 43,467 tonnes/year and recovers to 49,300; its share of total included catch falls from about 2.74% to 2.00%. This helps explain the lower late-period multiplier relative to 1988–1991 (5.8892 → 4.9770).</p>''')
    parts.append(driver_brief('LME_038'))
    parts.append('''<p>The simple-chain total, 22.301%, shows an additional TL effect. Its principal positive drivers are <i>Scomberomorus commerson</i> (+24.643 million t C), <i>Auxis thazard</i> (+16.057) and <i>Lates calcarifer</i> (+15.291). For example, <i>S. commerson</i> has taxon TL 4.5 but is allocated 69.46% to the low-TL juvenile pelagic-predator pool and 30.54% to adults; its modeled baseline coefficient is 392.16 versus a simple-chain coefficient of 3,162.28. This mapping/TL effect is separate from the large TE coefficient of adult demersal predators.</p>
<p>Detritus is not more costly under TE here: its TE coefficient is 0.77390 versus GE 1.31495. TE does not use the GE coupled detritus recycling equation; its reported recycling b=0 is an accounting convention, not proof that the ecosystem lacks recycling. Both methods include all saved basal sources; imports contribute zero to the regional results. The 10.42-fold regional TE/GE difference therefore cannot be attributed to a larger TE detritus multiplier or a changed source scope.</p>
<p class="small">Chronology and qualification: the October notes’ “pending” state predates the 14 November current-input direct calculations and signed review. Their retained coefficients and matrices now match the figure inputs. GE is OK; TE is WARN for near-zero marine-mammal TE. This calculation used the archived pre-floor engine (no EE-floor API), normalized a separate runtime diet copy, supplied audited defaults and retained 28 computational BA completions. It is a mid-1970s Java Sea model extrapolated to the Indonesian Sea LME; geographic fit, broad mappings and whole-matrix source fidelity remain qualifications. No current default EE floor was substituted.</p>
<details><summary>Inspect the targeted primary-source diet table</summary><p>Only the named adult-predator cells were newly checked visually. <a href="evidence/java_diet_pdf_page_81.png">Open the full-resolution render</a>.</p><img src="evidence/java_diet_pdf_page_81.png" alt="Buchary Table 3.10, with the marine mammals prey row and adult large demersal predator column"></details>''')

    parts.append('''<h2 id="drivers">Complete signed contribution explorer</h2><p>Select a region, period, comparison and decomposition level. Contributions use the original mappings and exclusions. The first ten rows are ranked by absolute contribution; all remaining rows are included in the total and downloadable tables. “Net gap share” is signed and can exceed 100% when positive and negative contributions offset. “Cumulative magnitude” uses the sum of absolute contributions.</p>
<div class="controls"><label>Region<select id="region">'''+''.join(f'<option value="{u}">{n}</option>' for u,n in REGIONS.items())+'''</select></label><label>Period<select id="period">'''+''.join(f'<option{(" selected" if p=="2015-2018" else "")}>{p}</option>' for p in PERS)+'''</select></label><label>Comparison<select id="comparison">'''+''.join(f'<option value="{a}_minus_{b}">{LABELS[a]} − {LABELS[b]}</option>' for a,b in PAIRS)+'''</select></label><label>Level<select id="level"><option value="group">Functional group</option><option value="taxon">Catch taxon</option></select></label></div><div id="drivers-table"></div>
<p><a href="results/group_contributions.csv">All group contributions</a> · <a href="results/taxon_contributions.csv">All taxon contributions</a> · <a href="results/taxon_group_allocations.csv">Taxon × group allocations</a> · <a href="results/reconciliation.csv">Signed sums and rounding reconciliation</a></p>''')
    blocks={}
    for uid in IDS:
        for per in PERS:
            for a,b in PAIRS:
                cmp=a+'_minus_'+b
                for level,data,key in [('group',groups,'group'),('taxon',taxa,'taxon')]:
                    rs=[r for r in data if r['unit_id']==uid and r['period']==per and r['comparison']==cmp]
                    rows=[[escape(r[key]),f(r.get('allocated_catch_t',r.get('included_catch_t',0)),1),f(r['delta_tC']/1e6,4),f(r['delta_percentage_points'],4),f(100*r['share_of_net_delta'],2)+'%',f(100*r['cumulative_absolute_share'],2)+'%'] for r in rs[:10]]
                    npp=total(uid,BASE,per)['mean_npp_tC'];remaining=sum(r['delta_tC'] for r in rs[10:]);delta=total(uid,a,per)['mean_ppr_tC']-total(uid,b,per)['mean_ppr_tC']
                    rows.append(['All remaining '+str(len(rs)-10)+' rows','—',f(remaining/1e6,4),f(100*remaining/npp,4),'—','100%'])
                    if level=='group':
                        rr=next(r for r in rec if r['unit_id']==uid and r['period']==per and r['comparison']==cmp)['rounding_residual_tC']
                        rows.append(['Display rounding residual (t C)','—',f(rr,6)+' t C','negligible','—','—'])
                    rows.append(['<b>Total displayed difference</b>','—',f(delta/1e6,4),f(100*delta/npp,4),'100%','—'])
                    blocks['|'.join([uid,per,cmp,level])]=table(['Driver','Included/allocated catch t/yr','Δ million t C/yr','Δ percentage points','Net gap share','Cumulative magnitude'],rows)
    parts.append('''<h2 id="methods">Equations, time effects and limits of interpretation</h2><p>The methods share the regional NPP denominator within a period. NPP cancels in any within-period method ratio; it cannot cause the reversed ordering. Changing catches alter the weights on fixed coefficients. Changing NPP can change the absolute pressure across periods.</p>
<div class="equation">PPR(method, period) = Σtaxa mean(catch) × Σincluded groups weight × SPPR / 9<br>
ΔPPR = Σtaxa,groups mean(catch) × weight × (SPPRcomparison − SPPRreference) / 9<br>
Baseline SPPRg = 0.1^(1 − TLg, cycle-removed)<br>
Simple-chain SPPRtaxon = 0.1^(1 − frozen taxon TL)<br>
GEg = Pg / Qg; TEg = (Pg − M0g) / Qg = GEg × effective EEg<br>
Living-group equation: Sg = Σprey DCg,prey × Sprey / efficiencyg<br>
The saved basal boundary values and detritus accounting complete this equation.</div>
<p><b>*Baseline TL:</b> the table reports 1 + log10(retained baseline SPPR), the TL actually implied by the baseline. It is not necessarily the displayed group TL. The baseline implementation removes flow cycles and renormalizes diets before computing its TL. The new matrix methods retain feeding cycles. Replacing every network efficiency with 0.1 is therefore not the same method as the baseline; an isolated fixed-basal 0.1 sensitivity even has living spectral radius 1.447 in North Sea and does not yield an admissible convergent positive path sum.</p>
<p><code>new_TE</code> in this report is exactly <code>new_TE_EEfix</code>. The EE=0 dead-end re-credit option and the constructor’s EE floor are different mechanisms. The retained North Sea and California runs use floor ON at 0.1; Indonesia uses its archived pre-floor runtime. A floor redistributes part of modeled nonpredatory mortality to a hypothetical external nonfishery sink. It does not change catch, and it is not a recovered observation. None of the focal shark/adult-demersal/mammal pathways described above depends on silently applying today’s constructor defaults.</p>
<p>The GE solver resolves coupled detritus recycling. TE uses a different mortality accounting; the North Sea’s explicit discard returns also require coupled TE detritus handling. Basal-source columns are retained accounting channels and must not be relabeled as independently observed origins. The study’s source-component table gives their exact contributions for every period.</p>''')
    nr=[]
    for uid in IDS:
        for per in PERS:
            r=next(r for r in temp if r['unit_id']==uid and r['period']==per and r['method']==TE)
            nr.append([REGIONS[uid],per,f(total(uid,TE,per)['mean_ppr_tC']/1e6,3),f(total(uid,TE,per)['mean_npp_tC']/1e6,3),f(r['catch_quantity_factor_vs_1988'],3),f(r['catch_mix_coefficient_factor_vs_1988'],3),f(r['npp_factor_vs_1988'],3)])
    parts.append(table(['Region','Period','TE PPR, million t C','NPP, million t C','Catch quantity factor*','Catch-mix factor*','NPP factor*'],nr))
    parts.append('''<p class="small">*Relative to 1988–1991. PPR factor = catch-quantity factor × catch-mix coefficient factor; pressure factor = PPR factor / NPP factor. “Mix” includes fixed method support. The earliest period uses 1998 NPP for each catch year. Later periods use their own saved annual records; 1998 and 2002 have Antoine–Morel alone, while the ensemble has five products from 2003. Saved NPP support windows and gap-filling remain part of denominator provenance. These are not newly extracted contemporaneous NPP measurements.</p>
<h3>Simple-chain missingness is measured separately</h3>''')
    parts.append(table(['Region','Period','Simple coverage','Missing-support effect, million t C','TL effect on supported catch, million t C'],[[REGIONS[r['unit_id']],r['period'],f(100*total(r['unit_id'],SIMPLE,r['period'])['coverage'],4)+'%',f(r['simple_support_effect_tC']/1e6,4),f(r['simple_TL_effect_on_supported_tC']/1e6,4)] for r in support]))
    parts.append('''<h3>What this investigation establishes</h3><p>The signed contribution sums, prey equations, source cells and temporal weights establish a mathematical explanation of the plotted results. They also identify exactly where the results are sensitive to mixed functional groups, unusual feeding paths and broad catch analogues. They do not establish species-specific mammal consumption by every taxon mapped to a pooled group, prove that 1970s/1991/2000–2014 coefficients apply unchanged to later catches, or supply uncertainty intervals. Researcher signoff, numerical reproducibility and method diagnostic status remain separate.</p>
<p>The conditional path calculations keep the retained basal multipliers fixed, set the excluded consumer rows’ values to zero and solve the remaining linear feeding block. They retain only walks avoiding those consumers, including feedback through retained groups. They do not re-estimate detritus multipliers, normalize modified diets, rebalance production, or measure a feasible ecosystem without mammals. Their exact settings and outputs are saved separately. No sensitivity result replaces a reviewed run.</p>
<h2 id="files">Supporting files and reproducible analysis</h2><ul class="sources">
<li><a href="README.md">Study README and execution instructions</a></li>
<li><a href="results/period_totals.csv">Full-precision regional period totals</a> and <a href="results/annual_reproduction.csv">144 annual reproductions</a></li>
<li><a href="results/group_parameters.csv">Group efficiencies, TLs, coefficients and EE-floor flags</a>; <a href="results/canonical_group_inputs.csv">canonical biological inputs and group definitions</a></li>
<li><a href="results/diet_pathways.csv">Every retained prey-equation term</a>; <a href="results/local_TE_GE_identity.csv">exact local TE–GE factor accounting</a></li>
<li><a href="results/basal_source_coefficients.csv">Basal-source coefficient matrix projections</a>; <a href="results/conditional_path_accounting.csv">period source components and conditional path sensitivities</a></li>
<li><a href="results/all_mapping_evidence.csv">Exact mapping weights, confidence and explanations</a></li>
<li><a href="results/primary_source_checks.json">Targeted primary-source checks</a>; <a href="results/canonical_diet_checks.csv">canonical-to-runtime diet checks</a></li>
<li><a href="results/identity_checks.json">Figure-era/current identity checks</a>; <a href="results/matrix_audit.json">saved-matrix identities and residuals</a>; <a href="results/diagnostic_evidence.json">original method statuses, configuration and signed review payloads</a></li>
<li><a href="results/executed_engine_equations.json">Actual archived equation implementations, source hashes and line locations</a>; <a href="results/final_verification.json">final checks</a>; <a href="results/report_javascript_verification.json">all 90 report table states</a></li>
<li><a href="code/analyze.py">Independent decomposition code</a>, <a href="code/pathways.py">saved-matrix and conditional sensitivity code</a>, <a href="code/source_checks.py">source/mapping/temporal checks</a>, <a href="code/build_report.py">report and figure builder</a></li>
<li><a href="../../../../Figures/fishing_pressure/v01/report.html">Original figure methods report</a> and <a href="../../../../Figures/fishing_pressure/v02/fishing_pressure.html">unchanged current figure set</a></li>
</ul><h3>Exact model-local evidence</h3>''')
    for uid in IDS:
        md=Path(diag[uid]['model']['source']).parent.as_posix();rev=diag[uid]['model']['researcher_review']
        parts.append('<p><b>'+REGIONS[uid]+':</b> '+link('../../../'+md+'/model.json','canonical model')+' · '+link('../../../'+md+'/sppr_source.xlsx','coefficient workbook')+' · '+link('../../../'+rev['report_path'],'signed review ('+str(rev.get('review_date'))+')')+'</p>')
    parts.append('<p class="muted small">Prepared from the frozen v01 figure payload and retained current evidence on 15 November 2026. No scientific input, selected model, signed report, published page or existing figure was modified.</p>')
    parts.append('<script>const blocks='+json.dumps(blocks,ensure_ascii=False).replace('</',r'<\/')+''';function show(){const key=['region','period','comparison','level'].map(id=>document.getElementById(id).value).join('|');document.getElementById('drivers-table').innerHTML=blocks[key]}document.querySelectorAll('select').forEach(s=>s.addEventListener('change',show));show();</script></main></html>''')
    (STUDY/'report.html').write_text(''.join(parts),encoding='utf-8')
    summary={'report':'report.html','period_values':len(totals),'annual_values':len(annual),'matrix_audits':len(audit),'interactive_table_states':len(blocks),
             'max_annual_relative_error':max(r['relative_error'] for r in annual),'current_html_equals_figure':ident['current_html_sha256']==ident['figure_html_sha256']}
    save('report_build',summary);print(json.dumps(summary,indent=2))

if __name__=='__main__':main()
