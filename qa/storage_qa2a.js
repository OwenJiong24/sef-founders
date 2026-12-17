// Run the actual generated reader JS with a minimal DOM and storage double.
// Tests normalization, not actual browser persistence.
const fs=require('fs'), vm=require('vm'), assert=require('assert');
const html=fs.readFileSync('reader.html','utf8');const source=html.match(/<script>([\s\S]*?)<\/script>/)[1];
function run(raw,mode='zh'){
 const state={'sef-read':raw,'sef-mode':mode}, chapters=Array.from({length:75},(_,i)=>({dataset:{id:'C'+String(i+1).padStart(2,'0')}}));
 const progress={textContent:''}, modes=['zh','en','both'].map(mode=>({dataset:{mode},setAttribute(){}}));
 const done=chapters.map(c=>({dataset:{chapter:c.dataset.id},classList:{toggle(){}},setAttribute(){},textContent:''}));
 const dialog={querySelector(){return {}},close(){},showModal(){}};
 const doc={body:{},documentElement:{},querySelectorAll(s){return s==='.chapter[data-id]'?chapters:s==='.done'?done:s==='[data-mode]'?modes:[]},querySelector(s){return s==='.progress'?progress:s==='dialog'?dialog:{addEventListener(){}}}};
 vm.runInNewContext(source,{document:doc,localStorage:{getItem:k=>state[k],setItem:(k,v)=>state[k]=v}});
 return {progress,doc,state,done};
}
for(const raw of ['null','{}','42','"C01"','[','false']){const r=run(raw,'invalid');assert(r.progress.textContent.startsWith('0 / 75'));assert.equal(r.doc.body.className,'mode-zh')}
let r=run('["C01","C01","C99",42,"C75"]','en');assert(r.progress.textContent.startsWith('2 / 75'));assert.equal(r.doc.body.className,'mode-en');r.done[0].onclick();assert(r.progress.textContent.startsWith('1 / 75'));assert.deepEqual(JSON.parse(r.state['sef-read']),['C75']);r.done[1].onclick();assert(r.progress.textContent.startsWith('2 / 75'));console.log('PASS 6 invalid storage inputs, deduplication, stale ID removal, mode fallback, mark/unmark and writes (DOM/storage doubles).');
