/* Spleen: লেখা ও কনফিগারেশন। রেফারেন্স: A.K. Datta, Essentials of Human Anatomy, Part-I, The Alimentary System: Spleen, পৃ. 227–233।
   PARTS = দুই end, দুই surface; REG = impression ও hilum; TERR = segmental artery; CH.rib। medical term সবসময় English। */
{
const D=window.DATA,M=D.meas;
const SCAN='স্ক্যান থেকে মাপা';const DT=p=>`Datta I, পৃ. ${p}`;
const SCHV='স্কিম্যাটিক পথ: শুরু scan-এর aorta, coeliac trunk আর splenic artery থেকে';
const RP=M.ribPct;
const PARTS={
 1:{c:'#6d597a',t:'Medial end (posterior extremity)',b:'ভোঁতা, গোল',d:`উপরে-পেছনে-মাঝে vertebral column-এর দিকে; T10 spine-এর সামনে, মধ্য-পৃষ্ঠরেখার ৩.৫–৪ সেমি বাঁয়ে। ${DT('228')}`,l:[`এই স্ক্যানে ${M.medEnd.level}-এর লেভেলে, T10 spine থেকে ${M.medEnd.dx} সেমি বাঁয়ে`]},
 2:{c:'#e56b6f',t:'Lateral end (anterior extremity)',b:'চওড়া, superior আর inferior border-এর মাঝে',d:`নিচে-সামনে-বাঁয়ে; সামনে left colic flexure, নিচে phrenico-colic ligament। ${DT('228')}`},
 3:{c:'#b56576',t:'Diaphragmatic surface',b:'মসৃণ, উত্তল',d:`উপরে-পেছনে-বাঁয়ে; ভেতর থেকে বাইরে: diaphragm (মাঝে greater sac-এর recess), উপরের ১/৩-এ left lung ও pleura-র নিচের কিনারা, নিচের ২/৩-এ costo-diaphragmatic recess, তারপর left ৯ম–১১শ rib ও intercostal space। ${DT('228')}`},
 4:{c:'#eaac8b',t:'Visceral surface',b:'চারটা impression আর hilum',d:`Gastric, renal, colic আর (কখনো) pancreatic impression। ${DT('228–229')}`}
};
const REG={
 1:{c:'#b56576',t:'Diaphragmatic surface',b:'',d:PARTS[3].d},2:{c:'#eaac8b',t:'Visceral surface (মুক্ত)',b:'',d:''},
 3:{c:'#f77f00',t:'Gastric impression',b:'উপরে-সামনে, অবতল',d:`Stomach-এর fundus (মাঝে greater sac-এর recess); নিচের অংশে hilum। ${DT('228')}`},
 4:{c:'#b0413e',t:'Renal impression',b:'নিচে-পেছনে',d:`Left kidney-র উপরের-বাইরের অংশের সামনের পৃষ্ঠ, কখনো left suprarenal-এর উপরের মেরু; gastric impression থেকে intermediate border দিয়ে আলাদা। ${DT('228–229')}`},
 5:{c:'#9cc5a1',t:'Colic impression',b:'Lateral end-এর সামনে',d:`Left colic flexure। ${DT('229')}`},
 6:{c:'#e6c27a',t:'Pancreatic impression',b:'কখনো, non-peritoneal',d:`Colic impression আর hilum-এর lateral মাথার মাঝে; lieno-renal ligament-এর মাঝ দিয়ে আসা pancreas-এর tail। ${DT('229')}`},
 7:{c:'#7209b7',t:'Hilum',b:'Gastric impression-এর নিচের অংশে',d:`Gastro-splenic আর lieno-renal ligament লাগে; splenic vessel, nerve, lymphatic ঢোকে-বেরোয়। Lesser sac-এর বাঁ সীমা। ${DT('228, 230')}`},
 10:{c:'#f2c14e',t:'Left suprarenal gland',b:'',d:'Renal impression-এর উপরে কখনো।'}
};
const TERR={};
['#ff006e','#b5179e','#7209b7','#560bad','#3a0ca3'].forEach((c,i)=>TERR[i+1]={c,t:`Segmental artery ${i+1}`,d:`Hilum-এ splenic artery ৫ বা তার বেশি segmental শাখায় ভাগ হয়ে trabecular septa বরাবর ঢোকে; প্রতিটা end artery, বন্ধ হলে সেই অংশে infarction। ${DT('231')}`,l:['ভাগ স্কিম্যাটিক: লম্বা অক্ষ বরাবর সমান পাঁচ ভাগ']});
const CH={rib:{1:{c:'#eaac8b',t:'Visceral surface (rib নয়)',d:''},
 8:{c:'#264653',t:'Left 8th rib',d:'Diaphragmatic surface-এর সবচেয়ে কাছে এই rib।',l:[`এই স্ক্যানে diaphragmatic surface-এর ${RP[8]}%`]},
 9:{c:'#2a9d8f',t:'Left 9th rib',d:`Datta: ৯–১১ rib-এর বিপরীতে spleen। ${DT('228')}`,l:[`${RP[9]}%`]},
 10:{c:'#e9c46a',t:'Left 10th rib',d:`Spleen-এর লম্বা অক্ষ left ১০ম rib বরাবর। ${DT('227–228')}`,l:[`${RP[10]}%`]},
 11:{c:'#f4a261',t:'Left 11th rib',d:`Inferior border ১১শ rib-এর নিচের কিনারা বরাবর। ${DT('229')}`,l:[`${RP[11]}%`]},
 12:{c:'#e76f51',t:'Left 12th rib',d:'',l:[`${RP[12]}%`]}}};
const ORG=(t,d='')=>({t,b:'',d});
const STR={
 spleen:{t:'Spleen',b:'১-৩-৫-৭-৯-১১ (Harris)',d:`সবচেয়ে বড় lymphoid organ: বেগুনি, নরম, রক্তে ভরা; শ্বাসে নড়ে, জীবনের জন্য অপরিহার্য নয়। Left hypochondrium (বাইরের ২/৩) আর epigastrium (ভেতরের ১/৩), stomach-এর fundus আর diaphragm-এর মাঝে। গড়ে ১২ × ৭ × ৩ সেমি, ১৫০ গ্রাম (৮০–৩০০)। Harris: পুরুত্ব ১ ইঞ্চি, প্রস্থ ৩, দৈর্ঘ্য ৫, ওজন ৭ আউন্স, ৯–১১ rib; অক্ষ ১০ম rib বরাবর। ${DT('227–228')}`,l:[`এই স্ক্যানে ${M.size.L} × ${M.size.B} × ${M.size.T} সেমি, আয়তন ${M.vol} মিলি (~${M.wt} গ্রাম)`,`লম্বা অক্ষ আর left ১০ম rib-এর কোণ ${M.axRib10??'—'}°`]},
 supBorder:{t:'Superior border',b:'পাতলা, উত্তল, notch সহ',d:`Gastric impression আর diaphragmatic surface-এর মাঝে; lateral end-এর কাছে ১–২টা notch (development-এ spleen lobulated ছিল)। Splenomegaly-তে notch আঙুলে লাগে। ${DT('229')}`,l:['স্ক্যান থেকে: দুই surface-এর সীমারেখা']},
 infBorder:{t:'Inferior border',b:'',d:`Renal impression আর diaphragmatic surface-এর মাঝে; left ১১শ rib-এর নিচের কিনারা বরাবর। ${DT('229')}`,l:['স্ক্যান থেকে: দুই surface-এর সীমারেখা']},
 notch0:{t:'Notch (superior border)',b:'',d:'Superior border-এর notch।',l:['জায়গা স্কিম্যাটিক']},notch1:{t:'Notch (superior border)',b:'',d:'Superior border-এর notch।',l:['জায়গা স্কিম্যাটিক']},
 aba:{t:'Anterior basal angle (clinical angle)',b:'',d:`Superior border আর lateral end-এর সংযোগ; সবচেয়ে সামনে। সাধারণত ৯ম intercostal space-এ, mid-axillary line-এ বা একটু পেছনে। Spleen costal margin-এর নিচে আঙুলে লাগলে এটাই লাগে; তখন spleen স্বাভাবিকের ২–৩ গুণ। বড় spleen umbilicus-এর দিকে সামনে-মাঝে বাড়ে। ${DT('229')}`,l:[`এই স্ক্যানে left ${M.aba.ribs.join(' আর ')} rib-এর মাঝে, ${M.aba.level}-এর লেভেলে`]},
 pba:{t:'Posterior basal angle',b:'',d:`Inferior border আর lateral end-এর সংযোগ। ${DT('229')}`},
 medEnd:{t:'Medial end',b:'',d:PARTS[1].d,l:PARTS[1].l},latEnd:{t:'Lateral end',b:'',d:PARTS[2].d},
 aorta:{t:'Abdominal aorta',b:'',d:'',l:['স্ক্যান থেকে']},aCT:{t:'Coeliac trunk',b:'Origin: abdominal aorta',d:'',l:['স্ক্যান থেকে']},
 aSPL:{t:'Splenic artery',b:'Origin: coeliac trunk',d:`খুব আঁকাবাঁকা: রক্তপ্রবাহ নিয়ন্ত্রণ, spleen-এর নড়াচড়া আর stomach ফোলার সুযোগ দেয়। Spleen শুধু splenic artery পায়, কিন্তু splenic artery শুধু spleen-এ যায় না: splenic শাখা end artery, অন্যগুলো নয়। ${DT('231')}`,l:['স্ক্যান থেকে']},
 aSPT:{t:'Splenic artery: superior terminal branch',b:'Origin: splenic artery',d:'Short gastric এখান থেকে।',l:[SCHV]},
 aLGE:{t:'Left gastro-epiploic artery',b:'Origin: splenic artery',d:'Gastro-splenic ligament দিয়ে stomach-এর greater curvature-এ।',l:[SCHV]},
 aPB0:{t:'Pancreatic branch',b:'Origin: splenic artery',d:'Pancreas-এর body ও tail।',l:[SCHV]},aPB1:{t:'Pancreatic branch',b:'Origin: splenic artery',d:'',l:[SCHV]},
 vSPL:{t:'Splenic vein',b:'',d:'Hilum থেকে pancreas-এর পেছন দিয়ে; SMV-র সাথে portal vein।',l:['স্ক্যান থেকে']},
 lnHil:ORG('Hilar (splenic) lymph nodes','Hilum-এ; সেখান থেকে pancreatico-splenic → coeliac node।'),lnPS:ORG('Pancreatico-splenic lymph nodes',''),lnCoel:ORG('Coeliac lymph nodes','Pre-aortic।'),
 gsLig:{t:'Gastro-splenic ligament',b:'',d:`Stomach-এর fundus থেকে hilum-এর সামনের ঠোঁট; সামনের স্তর greater sac, পেছনের lesser sac থেকে। ভেতরে short gastric আর left gastro-epiploic vessel। নিচে greater omentum-এর সামনের দুই স্তর। ${DT('229')}`,l:['স্কিম্যাটিক পর্দা']},
 lrLig:{t:'Lieno-renal ligament',b:'',d:`Left kidney-র সামনের পৃষ্ঠ থেকে hilum-এর পেছনের ঠোঁট; সামনের স্তর lesser sac, পেছনের greater sac থেকে। ভেতরে splenic vessel, nerve, lymphatic, কখনো pancreas-এর tail। দুই ligament মিলে spleen-এর pedicle। ${DT('229–230')}`,l:['স্কিম্যাটিক পর্দা']},
 lpLig:{t:'Lieno-phrenic ligament',b:'Suspensory ligament',d:`Lieno-renal-এর উপরের ধারাবাহিক অংশ; hilum-এর medial মাথা থেকে diaphragm, উপর থেকে ঝুলিয়ে রাখে। ${DT('230')}`,l:['স্কিম্যাটিক']},
 pcLig:{t:'Phrenico-colic ligament (sustentaculum lienis)',b:'',d:`Left colic flexure থেকে diaphragm (১০ম–১১শ rib-এর বিপরীতে); spleen-এর lateral end-এর নিচ দিয়ে গিয়ে নিচ থেকে ধরে রাখে। ${DT('230')}`,l:['স্কিম্যাটিক']},
 stomach:ORG('Stomach'),kidL:ORG('Left kidney'),adrL:ORG('Left suprarenal gland'),colon:ORG('Colon (left colic flexure)'),panc:ORG('Pancreas'),dia:ORG('Diaphragm'),lung:ORG('Left lung (lower lobe)'),
 T10:ORG('T10 vertebra'),liver:ORG('Liver'),rib8:ORG('Left 8th rib'),rib9:ORG('Left 9th rib'),rib10:ORG('Left 10th rib'),rib11:ORG('Left 11th rib'),rib12:ORG('Left 12th rib')
};
for(let k=1;k<=5;k++)STR['aSeg'+k]={t:`Segmental artery ${k}`,b:'Origin: splenic artery (hilum-এ)',d:TERR[k].d,l:[SCHV]};
for(let j=0;j<4;j++)STR['aSG'+j]={t:'Short gastric artery',b:'Origin: splenic artery (superior terminal branch)',d:'Gastro-splenic ligament দিয়ে stomach-এর fundus।',l:[SCHV]};
function lmInfo(id){
 let m=id.match(/^r~(\d+)$/);if(m){const o=REG[m[1]];return {inf:{...o,l:[SCAN]},lab:o.t,kind:'lm',type:+m[1]===7?'open':'surf',quiz:true,quizName:o.t,show:'feat'}}
 m=id.match(/^p~(\d+)$/);if(m){const o=PARTS[m[1]];return {inf:o,lab:o.t,kind:'lm',type:'part',quiz:true,quizName:o.t,show:'parts'}}
 m=id.match(/^c~(\d+)$/);if(m){const o=CH.rib[m[1]];return {inf:{...o,b:''},lab:o.t,kind:'lm',type:'num',quiz:true,quizName:o.t,show:'ribs'}}
 if(STR[id]){const o=STR[id];
  const ty=/^a[A-Z]/.test(id)||id==='aorta'?'art':/^v[A-Z]/.test(id)?'ven':id.startsWith('ln')?'node':/Border$/.test(id)?'groove':'elev';
  const sh=/^(a[A-Z]|aorta|v[A-Z]|ln)/.test(id)?'blood':/Lig$/.test(id)?'lig':id==='aba'?['parts','ribs']:'parts';
  return {inf:o,lab:o.t,kind:'lm',type:ty,quiz:true,quizName:o.t,show:sh}}
 return {inf:{t:id,b:'',d:''},lab:id,kind:'lm',type:'part',quiz:false,show:'none'};
}
const STYLE={art:['#e0443e',1],vein:['#5a189a',1],border:['#ffb703',1],lig:['#cdb4db',1],fold:['#ffd59e',.5],lymph:['#70e000',1],stomach:['#e8a87c',1],kidney:['#b0413e',1],adrenal:['#f2c14e',1],
 colon:['#9cc5a1',1],panc:['#e6c27a',1],lung:['#f4acb7',.6],liver:['#9c4a3a',1],bone2:['#e8dfc9',1]};
const VIEWS={ant:[0,.05,1],post:[0,.05,-1],llat:[1,.05,.0001],med:[-1,.05,.0001],sup:[0,1,.1],inf:[0,-1,.1],vis:[-.7,-.1,.6]};
const B={id:'spleen',startMode:'parts',PARTS,REG,TERR,CH,STR,STYLE,views:VIEWS,target:[0,0,0],dist:320,cuts:{},minDist:40,maxDist:1000,innerP:false,
 baseColor:'#7b2d4a',boneRough:.45,cutCap:'#5a1f35',boneLook:{f:.3,b:.25,m:.2,tr:.3,cc:.6,sh:.3},peelBone:false,partLabel:'Part',regLabel:'Impression',terrLabel:'Segment',
 MK:[['part','Part'],['elev','End, angle, ligament'],['groove','Border'],['surf','Impression'],['open','Hilum'],['num','Rib'],['art','Artery'],['ven','Vein'],['node','Lymph node']],
 mkNote:'বিন্দুতে বা spleen-এর গায়ে ট্যাপ করলে নাম আসে। পাশের organ দুইবার ট্যাপে (বা চেপে ধরে) সরান।',
 modes:{
  parts:{paint:'parts',layers:{border:1},view:['vis',320],card:{t:'Spleen',b:'দুই end, দুই surface, দুই border, দুই angle',d:STR.spleen.d,l:STR.spleen.l}},
  feat:{paint:'reg',layers:{},view:['vis',320],card:{t:'Visceral surface',b:'Impression আর hilum',d:`${REG[3].d} ${REG[4].d} ${REG[5].d} ${REG[6].d} আকৃতি: colic impression স্পষ্ট হলে tetrahedral, না থাকলে কমলার কোয়ার মতো। ${DT('227–229')}`,l:[SCAN,'Organ দেখতে লেয়ার চালু করুন']}},
  ribs:{paint:'ch',chan:'rib',chLabel:'Rib',layers:{ribs:1,lung:1},view:['llat',420],card:{t:'Diaphragmatic surface ও rib',b:'৯–১১ rib, অক্ষ ১০ম rib বরাবর',d:`${PARTS[3].d} Spleen সাধারণত costal margin-এর নিচে আঙুলে লাগে না।`,l:[`এই স্ক্যানে rib-এর ভাগ: ৮ম ${RP[8]}%, ৯ম ${RP[9]}%, ১০ম ${RP[10]}%, ১১শ ${RP[11]}%, ১২শ ${RP[12]}%`,'রং = diaphragmatic surface-এর কোন অংশ কোন rib-এর সবচেয়ে কাছে']}},
  blood:{paint:'terr',layers:{art:1,vein:1,lymph:1},boneOp:.75,view:['vis',380],card:{t:'Artery, vein, lymph',b:'Aorta → coeliac → splenic → segmental',d:`${STR.aSPL.d} ${TERR[1].d} Vein: splenic vein → portal। Lymph: hilum → pancreatico-splenic → coeliac node। Nerve: coeliac plexus (sympathetic)।`,l:[SCHV,'সব জোড়া ০ মিমি']}},
  lig:{paint:'reg',layers:{lig:1,gi:1,retro:1},view:['vis',400],card:{t:'Ligament',b:'Gastro-splenic, lieno-renal, lieno-phrenic, phrenico-colic',d:`${STR.gsLig.d} ${STR.lrLig.d} ${STR.pcLig.d} Serous coat পুরো spleen ঢাকে hilum আর pancreatic impression ছাড়া; ভেতরে fibro-elastic capsule থেকে trabecula। ${DT('229–230')}`,l:['Ligament স্কিম্যাটিক']}},
  quiz:{paint:'parts'}
 },relLegend:[],relLabels:[],muscleLabels:[],mkLift:2};
B.lmInfo=lmInfo;window.BONE=B;
}
