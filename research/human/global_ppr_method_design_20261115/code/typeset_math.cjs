// Render the draft's LaTeX to self-contained SVGs; no scientific data is read.
// Usage: node typeset_math.cjs /absolute/path/to/mathjax-full
const fs = require('fs');
const path = require('path');
const packageRoot = path.resolve(process.argv[2] || path.join(__dirname, '../work/typesetting/package'));
const mj = p => require(path.join(packageRoot, 'js', p));
const {mathjax} = mj('mathjax.js');
const {TeX} = mj('input/tex.js');
const {SVG} = mj('output/svg.js');
const {liteAdaptor} = mj('adaptors/liteAdaptor.js');
const {RegisterHTMLHandler} = mj('handlers/html.js');
mj('input/tex/ams/AmsConfiguration.js');
const adaptor = liteAdaptor();
RegisterHTMLHandler(adaptor);
const input = new TeX({packages:['base','ams'], formatError: (_jax, err) => {throw err;}});
const output = new SVG({fontCache:'none'});
const document = mathjax.document('', {InputJax:input, OutputJax:output});
const decode = s => s.replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&quot;/g,'"').replace(/&#39;/g,"'").replace(/&amp;/g,'&');
const contentDir = path.join(__dirname, 'content');
const equations = {};
for (const file of fs.readdirSync(contentDir).filter(x=>x.endsWith('.json'))) {
  const doc = JSON.parse(fs.readFileSync(path.join(contentDir,file),'utf8').replace(/^\uFEFF/,''));
  for (const match of doc.body_html.matchAll(/<(div|span)\b[^>]*\bdata-tex=(["'])(.*?)\2[^>]*>/gs)) {
    const tex = decode(match[3]);
    const display = match[1] === 'div';
    const key = (display?'display:':'inline:') + tex;
    if (equations[key]) continue;
    const node = document.convert(tex, {display, em:18, ex:9, containerWidth:680});
    const rendered = adaptor.outerHTML(node);
    if (/data-mjx-error|merror/.test(rendered)) throw new Error('TeX rendering failed: '+tex);
    equations[key] = {tex, display, svg_html:rendered};
  }
}
const cache = {renderer:'MathJax 3.2.2, TeX to SVG, no external fonts', equations};
fs.writeFileSync(path.join(__dirname,'math_cache.json'),JSON.stringify(cache,null,2)+'\n');
console.log(`Typeset ${Object.keys(equations).length} distinct expressions.`);
