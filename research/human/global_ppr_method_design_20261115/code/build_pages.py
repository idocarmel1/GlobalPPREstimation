"""Assemble the theoretical design pages. No scientific inputs are loaded."""
from pathlib import Path
import html
import json
import re

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / 'code' / 'content'
OUT = ROOT / 'results'
CSS = r'''
:root{color-scheme:light;--paper:#f5f9fc;--ink:#18394b;--body:#233b46;--sea:#146f7b;--line:#c8d9df;--pale:#e6f1f4;--note:#835013}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--paper);color:var(--body);font:18px/1.65 Cambria,Georgia,serif}a{color:#096575;text-decoration-thickness:1px;text-underline-offset:3px}a:hover{color:#033b49}a:focus-visible,button:focus-visible{outline:3px solid #9d6c20;outline-offset:4px}h1,h2,h3,nav,.meta,button,.toc{font-family:'Segoe UI',Arial,sans-serif}h1,h2,h3{color:var(--ink);line-height:1.2;overflow-wrap:anywhere}h1{font-size:clamp(2.2rem,4.5vw,3.6rem);font-weight:650;max-width:22ch;margin:20px 0}h2{font-size:1.55rem;font-weight:650;margin:2.8rem 0 1rem}h3{font-size:1.12rem;font-weight:650;margin:1.6rem 0 .7rem}p{margin:.9rem 0 1.1rem}li{margin:.45rem 0}nav{font-size:14px}header{background:#e3eef3;padding:38px max(24px,calc((100vw - 1140px)/2));border-bottom:1px solid var(--line)}.topnav{display:flex;gap:12px 22px;align-items:center;flex-wrap:wrap}.topnav a{text-decoration:none}.topnav a[aria-current=page]{font-weight:750;text-decoration:underline}.meta{font-size:14px;color:#47616d}.subtitle{max-width:72ch;font-size:1.2rem;line-height:1.55}.layout{display:grid;grid-template-columns:220px minmax(0,790px);gap:54px;max-width:1140px;margin:0 auto;padding:32px 24px 80px}.toc{font-size:14px;line-height:1.45;padding-top:12px}.toc-inner{position:sticky;top:25px;max-height:calc(100vh - 50px);overflow-y:auto}.toc strong{display:block;margin-bottom:14px}.toc a{display:block;margin-bottom:12px;text-decoration:none}.toc a:hover{text-decoration:underline}article{min-width:0}article>section:first-child h2{margin-top:8px}.equation{background:var(--pale);padding:18px 22px;margin:22px 0;border-left:4px solid var(--sea);font:1.08rem/1.9 Cambria,'Cambria Math',Georgia,serif;overflow-wrap:anywhere;overflow-x:auto}sub,sup{font-size:.72em;line-height:0}.comparison{display:grid;grid-template-columns:1fr 1fr;gap:30px}.comparison>div{min-width:0}.decision{padding:16px 20px;background:#edf2e2;border-left:4px solid #6a7c40}.note,.common{font-size:1rem;background:#eaf0f4;padding:18px 22px;margin:28px 0}.common h2{font-size:1.18rem;margin:0 0 12px}.table-wrap{overflow-x:auto;margin:22px 0}table{border-collapse:collapse;width:100%;font-size:.96rem}th{text-align:left;font-family:'Segoe UI',Arial,sans-serif;font-size:.86rem;color:var(--ink);padding:12px;border-bottom:2px solid #7794a3}td{padding:13px 12px;border-bottom:1px solid var(--line);vertical-align:top}th:first-child,td:first-child{padding-left:0}td a{font-weight:650}.matrix td,.matrix th{width:33.3%}.matrix td{background:#eaf1f5}.matrix .missing{background:#e3efdf}.sources{font-size:1rem}.sources li{overflow-wrap:anywhere}code{font: .86em Consolas,monospace;background:#e8eff3;padding:2px 4px;overflow-wrap:anywhere}footer{border-top:1px solid var(--line);margin-top:40px;padding-top:22px}.navend{display:flex;gap:22px;justify-content:space-between;margin-top:30px}.skip{position:absolute;left:-10000px}.skip:focus{left:20px;top:10px;background:white;padding:10px}button{background:transparent;border:1px solid #91abb6;border-radius:5px;color:var(--ink);padding:6px 12px;font-size:14px;cursor:pointer}.evidence{color:var(--note);font-size:.95rem}.status{margin:18px 0 0;font-size:.92rem}.legend{font-size:1rem}.short{white-space:nowrap}
@media(max-width:850px){.layout{grid-template-columns:1fr;gap:12px;padding-top:20px}.toc-inner{position:static;max-height:none}.toc{border-bottom:1px solid var(--line);padding-bottom:12px}.toc a{display:inline-block;margin:0 16px 9px 0}.toc strong{margin-bottom:10px}header{padding:26px 22px}h1{font-size:2.4rem}body{font-size:17px}.comparison{grid-template-columns:1fr;gap:8px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
@media print{body{background:white;color:#152d36;font-size:11pt}.topnav,.toc,.navend,.skip,button{display:none}header{background:white;padding:0 0 20px;border-bottom:1px solid #aaa}h1{font-size:27pt;max-width:100%}.layout{display:block;padding:15px 0}.equation{break-inside:avoid;background:#f0f4f5}h2,h3{break-after:avoid}tr{break-inside:avoid}a{color:inherit}.common{background:white;border:1px solid #bbb}h2{margin-top:24px}footer{font-size:9pt}}
'''

# A shorter reading layout, with vector equations generated from LaTeX.
CSS += r'''
body{font:18px/1.65 'Segoe UI',Arial,sans-serif}
header{padding:28px max(24px,calc((100vw - 820px)/2))}
h1{font-size:clamp(2rem,4vw,2.8rem);max-width:30ch;margin:16px 0}
h2{font-size:1.35rem;margin:2.1rem 0 .75rem}
.layout{display:block;max-width:820px;padding:28px 28px 64px}
.subtitle{font-size:1.08rem;max-width:65ch}
.equation{font-size:1.22rem;padding:22px 16px;margin:22px 0;border-left:0;border-radius:6px;background:#e8f2f5;overflow-x:auto}
mjx-container[jax="SVG"]{direction:ltr;line-height:0;text-indent:0;display:inline-block}
mjx-container[jax="SVG"]>svg{overflow:visible;min-height:1px;min-width:1px}
mjx-container[jax="SVG"][display="true"]{display:block;text-align:center;margin:.2em 0;width:max-content;min-width:100%}
.equation svg{max-width:none;height:auto}
.equation-caption{font-size:.94rem;color:#47616d}
.notation{font-size:.86rem;line-height:1.6;color:#47616d;padding:12px 0 18px;border-bottom:1px solid var(--line);margin-bottom:25px}
.notation strong{color:var(--ink);font-family:Cambria,Georgia,serif;font-style:italic;font-size:1.12em}
.common{font-size:.88rem;line-height:1.6;padding:14px 18px;margin:28px 0}
.methods{padding-left:25px}.methods>li{margin:20px 0}.methods a{font-weight:650}.methods p{margin:3px 0;font-size:1rem}
details{font-size:.9rem}summary{cursor:pointer;font-weight:600;color:var(--sea)}details ul{padding-left:22px}
.status{font-size:.82rem}.meta{font-size:.8rem}.topnav{font-size:.82rem;gap:10px 17px}
@media(max-width:600px){.layout{padding:22px 20px 50px}header{padding:24px 20px}body{font-size:17px}.equation{font-size:1.05rem;padding:20px 10px}td,th{font-size:.85rem}code{word-break:break-word}}
@media print{.layout{max-width:100%;padding:15px 0}header{padding:0 0 15px}.common{background:white}.equation{background:#f5f7f8}details{display:block}.notation{font-size:9pt}}
'''

NOTATION = '''<div class="notation"><strong>G</strong> = grouped chain &nbsp; · &nbsp; <strong>T</strong> = taxon chain &nbsp; · &nbsp; <strong>N</strong> = grouped network TE &nbsp; · &nbsp; <strong>U</strong> = the resolved PPR we want. All four are PPR totals for the same catch.</div>'''

COMMON = '''<aside class="common">Use only validated parent models, with the same catch support and accounting settings. Experimental versions need separate checks. These are theoretical proposals; no existing model inputs or results were changed. <a href="index.html#global">See the shared study scope.</a></aside>'''

def render_math(body, cache):
    pattern = r'<(div|span)(\s[^>]*?\bdata-tex=([\"\'])(.*?)\3[^>]*)>(.*?)</\1>'
    def replace(match):
        tag, attrs, _, source, _ = match.groups()
        tex = html.unescape(source)
        key = ('display:' if tag == 'div' else 'inline:') + tex
        rendered = cache[key]['svg_html']
        label = html.escape(tex, quote=True)
        return f'<{tag}{attrs} role="math" aria-label="{label}">{rendered}</{tag}>'
    return re.sub(pattern, replace, body, flags=re.S)

def add_ids(body):
    count = 0
    heads = []
    def repl(match):
        nonlocal count
        count += 1
        label = re.sub('<[^>]*>', '', match.group(1))
        anchor = f'heading-{count}'
        heads.append((anchor, label))
        return f'<h2 id="{anchor}">{match.group(1)}</h2>'
    body = re.sub(r'<h2>(.*?)</h2>', repl, body, flags=re.S)
    return body, heads

def build():
    OUT.mkdir(exist_ok=True)
    ids = ['index'] + [f'method_{i:02}' for i in range(1, 7)]
    documents = {key: json.loads((CONTENT / f'{key}.json').read_text(encoding='utf-8-sig')) for key in ids}
    cache = json.loads((ROOT / 'code' / 'math_cache.json').read_text(encoding='utf-8'))['equations']
    for pos, key in enumerate(ids):
        doc = documents[key]
        body, headings = add_ids(render_math(doc['body_html'], cache))
        links = [('index', 'Overview')] + [(f'method_{i:02}', f'Method {i}') for i in range(1,7)]
        nav = ''.join(f'<a href="{slug}.html"'+(' aria-current="page"' if slug==key else '')+f'>{label}</a>' for slug,label in links)
        toc = ''.join(f'<a href="#{anchor}">{html.escape(label)}</a>' for anchor,label in headings)
        sources = ''.join(f'<li><a href="{html.escape(s["href"],quote=True)}">{html.escape(s["label"])}</a></li>' for s in doc['sources'])
        adjacent = '<a href="index.html">All methods</a>'
        if pos > 1:
            adjacent += f'<a href="{ids[pos-1]}.html">Previous method</a>'
        if pos < len(ids)-1:
            adjacent += f'<a href="{ids[pos+1]}.html">Next method</a>'
        title = html.escape(doc['title'])
        page = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} | Global PPR design</title><meta name="description" content="{html.escape(doc['subtitle'],quote=True)}"><style>{CSS}</style></head>
<body><a class="skip" href="#main">Skip to content</a><header><nav aria-label="Methods" class="topnav">{nav}<button type="button" onclick="window.print()">Print</button></nav><p class="meta">Global PPR estimation · Discussion draft</p><h1>{title}</h1><p class="subtitle">{html.escape(doc['subtitle'])}</p></header>
<div class="layout"><article id="main">{NOTATION if key!='index' else ''}{body}{COMMON if key!='index' else ''}<footer id="sources"><details><summary>Sources and further reading</summary><ul class="sources">{sources}</ul></details><nav class="navend" aria-label="Continue reading">{adjacent}</nav></footer></article></div></body></html>'''
        (OUT / f'{key}.html').write_text(page,encoding='utf-8')
        print(f'{key}.html: {len(page.encode("utf-8")):,} bytes')

if __name__ == '__main__':
    build()
