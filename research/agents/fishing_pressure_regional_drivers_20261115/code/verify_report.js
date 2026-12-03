// Test the generated report's table selector as ordinary JavaScript, without a browser.
const fs=require('fs'),path=require('path'),vm=require('vm');
const study=path.resolve(__dirname,'..');
const html=fs.readFileSync(path.join(study,'report.html'),'utf8');
const script=html.match(/<script>([\s\S]*?)<\/script>/)[1];
const controls={region:{value:'LME_022'},period:{value:'2015-2018'},comparison:{value:'new_TE_EEfix_minus_SPPR_1995_TE0.1'},level:{value:'group'},'drivers-table':{innerHTML:''}};
const selectors=Object.values(controls).slice(0,4).map(x=>Object.assign(x,{addEventListener:()=>{}}));
const context=vm.createContext({document:{getElementById:id=>controls[id],querySelectorAll:()=>selectors}});
vm.runInContext(script,context);
const keys=vm.runInContext('Object.keys(blocks)',context);
if(keys.length!==90)throw Error('Expected 90 table states');
for(const key of keys){
  const values=key.split('|');['region','period','comparison','level'].forEach((id,i)=>controls[id].value=values[i]);
  vm.runInContext('show()',context);
  const rendered=controls['drivers-table'].innerHTML;
  if(!rendered.includes('Total displayed difference')||rendered.includes('NaN')||rendered.includes('undefined'))throw Error(key);
}
const result={status:'PASS',table_states:keys.length,verification:'JavaScript execution with a minimal DOM stub; no browser-layout claim.'};
fs.writeFileSync(path.join(study,'results','report_javascript_verification.json'),JSON.stringify(result,null,2));
process.stdout.write(JSON.stringify(result,null,2)+'\n');
