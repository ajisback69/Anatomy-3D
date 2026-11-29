// পেজ যাচাই: marker, নাম, রঙের id, mode — সব মিলছে কিনা
const fs=require('fs');const dir=process.argv[2];
global.window={};const ev=f=>{const s=fs.readFileSync(f,'utf8');new Function('window',s)(global.window)};
ev(dir+'/data/core.js');if(fs.existsSync(dir+'/data/layers.js'))ev(dir+'/data/layers.js');ev(dir+'/content.js');
const D=window.DATA,L=window.LAYERS||{},B=window.BONE;const out=[];
const dec=b=>Uint8Array.from(Buffer.from(b,'base64'));
// marker
let bad=0;for(const l of D.lm){const i=B.lmInfo(l.id);if(!i||i.show==='none'||!i.lab||i.lab===l.id){out.push('marker অচেনা: '+l.id);bad++}
 const sh=[].concat(i.show);for(const m of sh)if(!B.modes[m])out.push(`marker ${l.id}: mode ${m} নেই`)}
// mesh/tube/sphere নাম
const keys=new Set();for(const m of L.meshes||[])keys.add(m.key||m.name);for(const t of L.tubes||[])keys.add(t.key);for(const s of L.spheres||[])keys.add(s.key);
for(const k of keys)if(!B.STR[k]||!B.STR[k].t)out.push('নাম নেই: '+k);
// রঙের id
for(const m of D.meshes){const r=m.r?dec(m.r):[];const p=m.p?dec(m.p):[];const t=m.t?dec(m.t):[];
 for(const x of new Set(r))if(x&&x!==8&&!B.REG[x]&&Object.keys(B.REG).length)out.push(`${m.name}: REG ${x} নেই`);
 for(const x of new Set(p))if(x&&!B.PARTS[x])out.push(`${m.name}: PART ${x} নেই`);
 for(const x of new Set(t))if(x&&!B.TERR[x]&&Object.keys(B.TERR||{}).length)out.push(`${m.name}: TERR ${x} নেই`);
 for(const c in m.ch||{}){for(const x of new Set(dec(m.ch[c])))if(x&&!(B.CH[c]||{})[x])out.push(`${m.name}: CH.${c} ${x} নেই`)}}
// mode
for(const [k,M] of Object.entries(B.modes)){if(M.paint==='ch'&&!(B.CH||{})[M.chan])out.push(`mode ${k}: chan ${M.chan} নেই`);
 for(const c of M.cuts||[])if(!B.cuts[c])out.push(`mode ${k}: cut ${c} নেই`);
 if(M.view&&!Array.isArray(M.view[0])&&!B.views[M.view[0]])out.push(`mode ${k}: view ${M.view[0]} নেই`)}
// বাংলা medical term সন্দেহ (সাধারণ কিছু শব্দ)
const bn=['ডিম্বাশয়','পাকস্থলী','যকৃত','অগ্ন্যাশয়','প্লীহা','অন্ত্র','ধমনী','শিরা','স্নায়ু','বৃক্ক','মূত্রনালী','মধ্যচ্ছদা','হৃৎপিণ্ড','ফুসফুস','অস্থি','পেশী','খাদ্যনালী'];
const txt=fs.readFileSync(dir+'/content.js','utf8')+(fs.existsSync(dir+'/index.html')?fs.readFileSync(dir+'/index.html','utf8'):'');
for(const w of bn)if(txt.includes(w))out.push('বাংলা term: '+w);
console.log(dir.split('/').pop(),'markers',D.lm.length,'keys',keys.size,'| সমস্যা',out.length);for(const o of [...new Set(out)].slice(0,40))console.log('  ',o);
