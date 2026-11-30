/* Kidney (দুটোই): লেখা ও কনফিগারেশন। রেফারেন্স: A.K. Datta, Essentials of Human Anatomy, Part-I, The Urinary System: Kidneys, পৃ. 247–260।
   PARTS = surface, end, border; REG = সম্পর্ক; TERR = segment; CH.peri। medical term সবসময় English। */
{
const D=window.DATA,M=D.meas,R=M.R,L=M.L;
const SCAN='স্ক্যান থেকে মাপা';const DT=p=>`Datta I, পৃ. ${p}`;
const SCHV='স্কিম্যাটিক পথ: শুরু scan-এর aorta আর renal artery থেকে; segment-এর কেন্দ্র মাপা kidney-র ভেতরের আয়তন থেকে';
const both=(f)=>`ডান: ${f(R)}; বাঁ: ${f(L)}`;
const PARTS={
 1:{c:'#e07a5f',t:'Anterior surface',b:'উত্তল, সামনে-বাইরে, আংশিক peritoneum',d:`দুই দিকে সম্পর্ক আলাদা (Relations mode)। ${DT('250')}`},
 2:{c:'#81b29a',t:'Posterior surface',b:'চ্যাপ্টা, পুরো non-peritoneal',d:`উপরের অংশ: diaphragm (medial ও lateral arcuate ligament থেকে), pleura-র costo-diaphragmatic recess, ১১–১২ rib (বাঁয়ে), শুধু ১২শ rib (ডানে)। নিচের অংশ: psoas, quadratus lumborum, transversus abdominis; সামনে দিয়ে subcostal vessel ও nerve, ilio-hypogastric, ilio-inguinal nerve। ${DT('249–250')}`},
 3:{c:'#f2cc8f',t:'Upper end',b:'মোটা, গোল',d:`মধ্যরেখা থেকে ~২.৫ সেমি, T12-এর বিপরীতে; suprarenal gland চাপে থাকে। ${DT('250')}`,l:[both(o=>`${o.up}, মধ্যরেখা থেকে ${o.upDx} সেমি`)]},
 4:{c:'#3d405b',t:'Lower end',b:'নিচে-বাইরে',d:`মধ্যরেখা থেকে ~৭.৫ সেমি, L3-এর বিপরীতে, iliac crest-এর সবচেয়ে উঁচু বিন্দুর ~২.৫ সেমি উপরে। ${DT('250')}`,l:[both(o=>`${o.low}, মধ্যরেখা থেকে ${o.lowDx} সেমি, iliac crest-এর ${o.lowAboveCrest} সেমি উপরে`)]},
 5:{c:'#9a8c98',t:'Lateral border',b:'উত্তল, মোটা',d:`Medial border-এর চেয়ে পেছনের তলে। ${DT('251')}`},
 6:{c:'#e9c46a',t:'Medial border ও hilum',b:'মাঝে hilum',d:`উপরে-নিচে উত্তল, মাঝে hilum: মধ্যরেখা থেকে ~৫ সেমি, L1-এর নিচের কিনারার বিপরীতে; সামনে-পেছনে ঠোঁট, ভেতরে renal sinus। Transpyloric plane ডান hilum-এর উপরের অংশ আর বাঁ hilum-এর নিচের অংশ দিয়ে যায়। সামনে থেকে পেছনে: renal vein, renal artery, pelvis of ureter; একটা artery-শাখা আর vein pelvis-এর পেছনে। ${DT('247, 251')}`,l:[both(o=>`hilum ${o.hil}, মধ্যরেখা থেকে ${o.hilDx} সেমি`)]}
};
const REG={
 1:{c:'#f6c7b6',t:'সামনের পৃষ্ঠ (মুক্ত)',b:'',d:'Fat ও fascia।'},2:{c:'#d8a7b1',t:'পেছনের পৃষ্ঠ (মুক্ত)',b:'',d:'Fat ও fascia।'},
 3:{c:'#f2c14e',t:'Suprarenal area',b:'Non-peritoneal',d:`Upper pole আর medial border-এর উপরের অংশ; suprarenal gland ঢেকে থাকে। ${DT('250')}`},
 4:{c:'#9c4a3a',t:'Hepatic area (ডান)',b:'Peritoneum (greater sac)',d:`সামনের পৃষ্ঠের উপরের তিন-চতুর্থাংশ; liver-এর right lobe, মাঝে hepato-renal pouch of Morison। ${DT('250')}`},
 5:{c:'#c9a227',t:'Duodenal area (ডান)',b:'Non-peritoneal',d:`Medial border বরাবর hilum-এর সামনে; duodenum-এর second part। ${DT('250')}`},
 6:{c:'#9cc5a1',t:'Colic area',b:'Non-peritoneal',d:`ডানে: lower pole-এর lateral অংশ, right colic flexure। বাঁয়ে: lateral border-এর নিচের অংশ, left colic flexure ও descending colon। ${DT('250')}`},
 7:{c:'#f0b7a4',t:'Jejunal area',b:'Peritoneum (greater sac)',d:`Lower pole-এর medial অংশ; jejunum-এর coil (বাঁয়ে বড়)। ${DT('250')}`},
 9:{c:'#7b2d26',t:'Splenic area (বাঁ)',b:'Peritoneum (greater sac)',d:`Lateral border-এর উপরের দুই-তৃতীয়াংশ; spleen-এর renal impression। Gastric আর splenic area-র সংযোগে lieno-renal ligament। ${DT('250')}`},
 10:{c:'#f77f00',t:'Gastric area (বাঁ)',b:'Peritoneum (lesser sac)',d:`Suprarenal আর splenic area-র মাঝে ত্রিকোণ; stomach-এর postero-inferior পৃষ্ঠ, মাঝে lesser sac। ${DT('250')}`},
 11:{c:'#e6c27a',t:'Pancreatic area (বাঁ)',b:'Non-peritoneal',d:`Hilum-এর আড়াআড়ি ফিতা; pancreas-এর body আর splenic vessel। ${DT('250')}`},
 12:{c:'#8e2a23',t:'Diaphragm',b:'',d:`Posterior surface-এর উপরের অংশ; মাঝে pleura-র costo-diaphragmatic recess। Lateral arcuate ligament থেকে diaphragm না উঠলে (costo-vertebral trigone) kidney thorax-এ ঢুকতে পারে। ${DT('249–250')}`},
 13:{c:'#bc4749',t:'Psoas major',b:'',d:`Posterior surface-এর নিচের অংশ, medial দিকে। ${DT('250')}`},
 14:{c:'#a4161a',t:'Quadratus lumborum',b:'',d:`Posterior surface-এর নিচের অংশ, মাঝে। ${DT('250')}`},
 15:{c:'#c75b55',t:'Transversus abdominis',b:'',d:`Posterior surface-এর নিচের অংশ, lateral। ${DT('250')}`},
 16:{c:'#e8dfc9',t:'১১শ / ১২শ rib',b:'',d:`বাঁয়ে ১১শ ও ১২শ, ডানে শুধু ১২শ rib। ${DT('249')}`},
 17:{c:'#5a189a',t:'Hilum (renal vessel, pelvis)',b:'',d:PARTS[6].d}
};
const TERR={
 1:{c:'#ff006e',t:'Apical segment',d:`Anterior trunk-এর শাখা। ${DT('258')}`},2:{c:'#fb5607',t:'Upper (and anterior) segment',d:`Anterior trunk। ${DT('258')}`},
 3:{c:'#ffbe0b',t:'Middle (and anterior) segment',d:`Anterior trunk। ${DT('258')}`},4:{c:'#8338ec',t:'Inferior (lower) segment',d:`Anterior trunk। ${DT('258')}`},
 5:{c:'#3a86ff',t:'Posterior segment',d:`Posterior trunk (pelvis-এর পেছন দিয়ে)। ${DT('258')}`}
};
for(const k in TERR)TERR[k].l=['সীমা স্কিম্যাটিক: long axis বরাবর আর সামনে/পেছনে ভাগ; segmental artery end artery'];
const CH={peri:{1:{c:'#bde0fe',t:'Peritoneum (greater sac)',d:`ডানে hepatic ও jejunal area; বাঁয়ে splenic ও jejunal area। ${DT('250')}`},
 2:{c:'#cdb4db',t:'Peritoneum (lesser sac)',d:`বাঁ kidney-র gastric area। ${DT('250')}`},3:{c:'#9a6b4f',t:'Non-peritoneal',d:`Posterior surface পুরোটা; সামনে suprarenal, duodenal, colic, pancreatic area। ${DT('250')}`}}};
const ORG=(t,d='')=>({t,b:'',d});
const STR={
 kidR:{t:'Right kidney',b:'',d:`Liver-এর জন্য বাঁয়ের চেয়ে একটু নিচে; পাঁচ area: suprarenal, duodenal, hepatic, colic, jejunal। ${DT('247, 250')}`,l:[`এই স্ক্যানে ${R.L} × ${R.B} × ${R.T} সেমি, ${R.vol} মিলি; বাঁয়ের চেয়ে ${M.rLower} সেমি নিচে`]},
 kidL:{t:'Left kidney',b:'',d:`ডানের চেয়ে লম্বা, সরু, vertebral column-এর কাছে; ছয় area: suprarenal, splenic, gastric, pancreatic, colic, jejunal। তিনটা gland (suprarenal, spleen, pancreas) আর gut-এর তিন অংশ (stomach = foregut, jejunum = midgut, left colic flexure = hindgut) ছোঁয়। ${DT('247, 250')}`,l:[`এই স্ক্যানে ${L.L} × ${L.B} × ${L.T} সেমি, ${L.vol} মিলি`]},
 aorta:{t:'Abdominal aorta',b:'',d:'L1-L2-এ দুই renal artery।',l:['স্ক্যান থেকে']},
 aRAR:{t:'Right renal artery',b:'Origin: abdominal aorta',d:`বাঁয়ের চেয়ে লম্বা (aorta vertebral column-এর বাঁয়ে), IVC-র পেছন দিয়ে। দুই kidney-তে প্রতি মিনিটে ~১ লিটার রক্ত। Accessory renal artery = আগেভাগে বেরোনো segmental artery, hilum ছাড়াই pole-এ ঢোকে। ${DT('257–258')}`,l:['স্ক্যান থেকে']},
 aRAL:{t:'Left renal artery',b:'Origin: abdominal aorta',d:`Hilum-এ renal vein-এর পেছনে, pelvis-এর সামনে পৌঁছে anterior ও posterior trunk-এ ভাগ। ${DT('258')}`,l:['স্ক্যান থেকে']},
 aATR:{t:'Anterior trunk (right)',b:'Origin: right renal artery',d:'Pelvis-এর সামনে দিয়ে; চারটা segmental (apical, upper, middle, inferior)।',l:[SCHV]},aATL:{t:'Anterior trunk (left)',b:'Origin: left renal artery',d:'Pelvis-এর সামনে; চারটা segmental।',l:[SCHV]},
 aPTR:{t:'Posterior trunk (right)',b:'Origin: right renal artery',d:'Pelvis-এর পেছনে; posterior segmental artery।',l:[SCHV]},aPTL:{t:'Posterior trunk (left)',b:'Origin: left renal artery',d:'Pelvis-এর পেছনে; posterior segmental artery।',l:[SCHV]},
 vRVR:{t:'Right renal vein',b:'Drain: IVC',d:'ছোট; hilum-এ সবচেয়ে সামনে।',l:['স্ক্যান থেকে']},
 vRVL:{t:'Left renal vein',b:'Drain: IVC',d:'লম্বা, aorta-র সামনে SMA-র ঠিক নিচ দিয়ে; left gonadal আর suprarenal vein নেয়।',l:['স্ক্যান থেকে']},
 dPelR:{t:'Pelvis of ureter (right)',b:'',d:`Renal sinus-এ ২–৩টা major calyx মিলে; hilum দিয়ে বেরিয়ে ureter। ${DT('251')}`,l:['স্কিম্যাটিক']},dPelL:{t:'Pelvis of ureter (left)',b:'',d:`Renal sinus-এ major calyx মিলে। ${DT('251')}`,l:['স্কিম্যাটিক']},
 dMjUR:{t:'Major calyx (upper)',b:'',d:'কয়েকটা minor calyx মিলে।',l:['স্কিম্যাটিক']},dMjLR:{t:'Major calyx (lower)',b:'',d:'',l:['স্কিম্যাটিক']},dMjUL:{t:'Major calyx (upper)',b:'',d:'',l:['স্কিম্যাটিক']},dMjLL:{t:'Major calyx (lower)',b:'',d:'',l:['স্কিম্যাটিক']},
 minorCalyx:{t:'Minor calyx',b:'',d:`১–৩টা renal papilla নেয়; papilla-য় ১৬–২০টা duct of Bellini খোলে। ${DT('251')}`,l:['স্কিম্যাটিক']},
 minorR:{t:'Minor calyx',b:'',d:`১–৩টা renal papilla নেয়। ${DT('251')}`,l:['স্কিম্যাটিক']},minorL:{t:'Minor calyx',b:'',d:`১–৩টা renal papilla নেয়। ${DT('251')}`,l:['স্কিম্যাটিক']},
 pyramid:{t:'Renal pyramid (medulla)',b:'৮–১৮টা',d:`Base cortex-এর দিকে, apex (papilla) renal sinus-এ; লাইন: loop of Henle, collecting tubule, vasa recta। একটা pyramid + তার cortex = lobe। Pyramid-এর মাঝে cortex-এর renal column। ${DT('251')}`,l:['স্কিম্যাটিক cone']},
 pyrR:{t:'Renal pyramid',b:'',d:'',l:['স্কিম্যাটিক']},pyrL:{t:'Renal pyramid',b:'',d:'',l:['স্কিম্যাটিক']},
 hilR:{t:'Hilum (right)',b:'',d:PARTS[6].d},hilL:{t:'Hilum (left)',b:'',d:PARTS[6].d},
 perinephric:{t:'Perinephric fat (adipose capsule)',b:'',d:`Fibrous capsule আর renal fascia-র মাঝে (space of Gerota); border বরাবর বেশি, renal sinus-এও। ${DT('248')}`,l:['স্কিম্যাটিক খোল (৭ মিমি)']},
 gerota:{t:'Renal fascia (fascia of Gerota)',b:'False capsule',d:`Extra-peritoneal tissue ঘন হয়ে; সামনের স্তর পাতলা (Toldt), পেছনের মোটা (Zuckerkandl)। পাশে মিলে fascia transversalis; ভেতরে সামনের স্তর aorta-IVC-র সামনে দিয়ে অন্য দিকে, পেছনের স্তর psoas fascia ও vertebra-য়; উপরে মিলে আবার ভাগ হয়ে suprarenal-এর আলাদা ঘর (তাই kidney নামলে suprarenal নামে না); নিচে মেলে না, ureter বরাবর নামে। বাইরে paranephric fat। ${DT('248–249')}`,l:['স্কিম্যাটিক খোল (১৩ মিমি)']},
 fatR:{t:'Perinephric fat',b:'',d:'',l:['স্কিম্যাটিক']},fatL:{t:'Perinephric fat',b:'',d:'',l:['স্কিম্যাটিক']},gerR:{t:'Renal fascia',b:'',d:'',l:['স্কিম্যাটিক']},gerL:{t:'Renal fascia',b:'',d:'',l:['স্কিম্যাটিক']},
 renAngR:{t:'Renal angle (right)',b:'১২শ rib-এর নিচের কিনারা + erector spinae-এর lateral border',d:`এর নিচে kidney-র নিচের অংশ, pleura এখানে নামে না। Renal colic-এর ব্যথা এখান থেকে নিচে-সামনে groin পর্যন্ত। Kidney-র operation-এর incision এখান থেকে; ১২শ rib ছোট হলে ১১শ-কে ১২শ ভেবে ভুল angle-এ কাটলে pleura ফুটো হয়, তাই rib সবসময় sternal angle থেকে গোনা হয়। ${DT('250')}`,l:['স্ক্যান থেকে: ১২শ rib-এর নিচের কিনারার লেভেলে iliocostalis lumborum-এর lateral border']},
 renAngL:{t:'Renal angle (left)',b:'',d:'',l:['স্ক্যান থেকে']},
 lnAo:ORG('Lateral aortic (para-aortic) lymph nodes','Renal artery-র গোড়ায়।'),
 adrenal:ORG('Suprarenal gland'),liver:ORG('Liver'),duo:ORG('Duodenum'),colon:ORG('Colon'),jej:ORG('Jejunum'),spleen:ORG('Spleen'),stomach:ORG('Stomach'),panc:ORG('Pancreas'),
 dia:ORG('Diaphragm'),psoas:ORG('Psoas major'),ql:ORG('Quadratus lumborum'),ta:ORG('Transversus abdominis'),rib11:ORG('11th rib'),rib12:ORG('12th rib'),ureter:ORG('Ureter'),
 ivc:ORG('Inferior vena cava'),erector:ORG('Erector spinae (iliocostalis lumborum)'),hip:ORG('Hip bone (iliac crest)')
};
STR.renAngL.d=STR.renAngR.d;STR.renAngL.b=STR.renAngR.b;
for(const s of 'RL'){for(let k=1;k<=5;k++)STR[`aS${k}${s}`]={t:`${TERR[k].t.replace(' segment','')} segmental artery`,b:`Origin: ${k<5?'anterior':'posterior'} trunk`,d:`End artery; segment → lobar → interlobar (renal column দিয়ে) → arcuate → interlobular। ${DT('258')}`,l:[SCHV]};
 for(let j=0;j<2;j++)for(let i=0;i<4;i++)STR[`dMi${j}${i}${s}`]={t:'Minor calyx',b:'',d:STR.minorCalyx.d,l:['স্কিম্যাটিক']}}
function lmInfo(id){
 let m=id.match(/^r~(\d+)~([RL])$/);if(m){const o=REG[m[1]];return {inf:{...o,l:[SCAN,m[2]==='R'?'Right kidney':'Left kidney']},lab:o.t,kind:'lm',type:+m[1]===17?'open':'surf',quiz:true,quizName:o.t,show:['rel','relP']}}
 m=id.match(/^p~(\d+)~([RL])$/);if(m){const o=PARTS[m[1]];return {inf:o,lab:o.t,kind:'lm',type:'part',quiz:true,quizName:o.t,show:'parts'}}
 if(STR[id]){const o=STR[id];
  const ty=/^a[A-Z]/.test(id)||id==='aorta'?'art':/^v[A-Z]/.test(id)?'ven':id.startsWith('ln')?'node':/^(d|minor|pyr)/.test(id)?'groove':id.startsWith('hil')?'open':'elev';
  const sh=/^(d|minor|pyr)/.test(id)?'inside':/^(fat|ger)/.test(id)?'cover':id.startsWith('renAng')?'relP':id.startsWith('hil')?['parts','blood']:'blood';
  return {inf:o,lab:o.t,kind:'lm',type:ty,quiz:true,quizName:o.t,show:sh}}
 return {inf:{t:id,b:'',d:''},lab:id,kind:'lm',type:'part',quiz:false,show:'none'};
}
const STYLE={art:['#e0443e',1],vein:['#4361ee',1],duct:['#e9c46a',1],pyr:['#8d3b2f',1],perinephric:['#ffe8a3',.35],gerota:['#cdb4db',.25],lymph:['#70e000',1],
 adrenal:['#f2c14e',1],liver:['#9c4a3a',1],duo:['#c9a227',1],colon:['#9cc5a1',1],ileum:['#f0b7a4',1],spleen:['#7b2d26',1],stomach:['#e8a87c',1],panc:['#e6c27a',1],ureter:['#f2e8cf',1],bone2:['#e8dfc9',1]};
const VIEWS={ant:[0,.05,1],post:[0,.05,-1],sup:[0,1,.1],inf:[0,-1,.1],rlat:[-1,.05,.0001],llat:[1,.05,.0001]};
const CUTS={
 corR:{t:'Coronal (right kidney)',n:[0,0,-1],o:-M.cR[2],view:[[0,.05,1],260,M.cR],card:{t:'Right kidney-র coronal কাটা',b:'সামনের অর্ধেক সরানো',d:'Cortex, pyramid (medulla), minor ও major calyx, pelvis, renal sinus।'}},
 corL:{t:'Coronal (left kidney)',n:[0,0,-1],o:-M.cL[2],view:[[0,.05,1],260,M.cL],card:{t:'Left kidney-র coronal কাটা',b:'সামনের অর্ধেক সরানো',d:'Cortex, pyramid, calyx, pelvis।'}}};
const B={id:'kidney',startMode:'parts',PARTS,REG,TERR,CH,STR,STYLE,views:VIEWS,target:[0,0,0],dist:440,cuts:CUTS,minDist:40,maxDist:1200,innerP:false,
 baseColor:'#8d3b2f',boneRough:.4,cutCap:'#b56a5a',boneLook:{f:.3,b:.2,m:.15,tr:.3,cc:.7,sh:.3},peelBone:false,partLabel:'Part',regLabel:'Relation',terrLabel:'Segment',
 MK:[['part','Part'],['elev','Landmark'],['open','Hilum'],['groove','Calyx, pelvis'],['surf','Relation'],['art','Artery'],['ven','Vein'],['node','Lymph node']],
 mkNote:'বিন্দুতে বা kidney-র গায়ে ট্যাপ করলে নাম আসে। পাশের organ দুইবার ট্যাপে (বা চেপে ধরে) সরান।',
 modes:{
  parts:{paint:'parts',layers:{},view:['ant',440],card:{t:'Kidney',b:'দুই surface, দুই end, দুই border',d:`Bean-আকৃতি retroperitoneal excretory organ, vertebral column-এর পাশে T12 থেকে L3; urine তৈরি ছাড়াও renin, erythropoietin, 1,25-dihydroxy-cholecalciferol। ১১ × ৬ × ৩ সেমি; পুরুষে ১৫০–১৭০, মহিলায় ১৩০–১৫০ গ্রাম। Long axis নিচে-বাইরে (উপরের মাথা মধ্যরেখার কাছে), transverse axis বাইরে-পেছনে (paravertebral gutter-এ)। শ্বাসে ১.৫–২.৫ সেমি নড়ে। ${DT('247–248')}`,l:[both(o=>`${o.L} × ${o.B} × ${o.T} সেমি, ${o.vol} মিলি, long axis খাড়া থেকে ${o.tilt}°`),`ডান kidney বাঁয়ের চেয়ে ${M.rLower} সেমি নিচে`]}},
  rel:{paint:'reg',layers:{},view:['ant',440],card:{t:'সামনের সম্পর্ক',b:'Area',d:`${STR.kidR.d} ${STR.kidL.d}`,l:[SCAN,'Organ দেখতে লেয়ার চালু করুন']}},
  relP:{paint:'reg',layers:{ribs:1},view:['post',440],card:{t:'পেছনের সম্পর্ক ও renal angle',b:'',d:`${PARTS[2].d} ${STR.renAngR.d}`,l:[SCAN]}},
  peri:{paint:'ch',chan:'peri',chLabel:'Peritoneum',view:['ant',440],card:{t:'Peritoneum',b:'',d:`${CH.peri[1].d} ${CH.peri[2].d} ${CH.peri[3].d}`,l:['Area মাপা সম্পর্ক থেকে']}},
  seg:{paint:'terr',layers:{art:1},view:['ant',440],card:{t:'Vascular segment',b:'পাঁচটা',d:`Renal artery hilum-এ anterior trunk (pelvis-এর সামনে; apical, upper anterior, middle anterior, inferior) আর posterior trunk (pelvis-এর পেছনে; posterior segment)। Segmental artery end artery। ${DT('258')}`,l:['সীমা স্কিম্যাটিক']}},
  blood:{paint:'terr',layers:{art:1,vein:1,ure:1},boneOp:.6,view:['ant',460],card:{t:'Artery ও vein',b:'Aorta → renal → trunk → segmental',d:`${STR.aRAR.d} Vein: interlobular → arcuate → interlobar → lobar → renal vein → IVC। ${DT('257–259')}`,l:[SCHV,'সব জোড়া ০ মিমি']}},
  inside:{paint:'terr',layers:{inside:1},cuts:['corR','corL'],markers:true,clipLayers:[],view:null,card:CUTS.corR.card},
  cover:{paint:'parts',layers:{fat:1,fascia:1},view:['ant',480],card:{t:'Coverings',b:'ভেতর থেকে বাইরে',d:`Fibrous capsule (সুস্থ kidney থেকে সহজে খোলা যায়; nephropexy-তে ব্যবহার), perinephric fat, renal fascia, paranephric fat। Kidney জায়গায় থাকে: পাশের organ-এর চাপ (abdominal muscle-এর tone), renal fascia ও fat, renal pedicle। ${DT('248–249')}`,l:['Fat আর fascia স্কিম্যাটিক খোল']}},
  quiz:{paint:'parts'}
 },relLegend:[],relLabels:[],muscleLabels:[],mkLift:2};
B.lmInfo=lmInfo;window.BONE=B;
}
