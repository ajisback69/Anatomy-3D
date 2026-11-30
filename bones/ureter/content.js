/* Ureter (দুটোই): লেখা ও কনফিগারেশন। রেফারেন্স: A.K. Datta, Essentials of Human Anatomy, Part-I, The Urinary System: Ureters, পৃ. 262–265।
   PARTS = pelvis, abdominal, pelvic (vertical, oblique), intra-vesical; REG = সম্পর্ক; TERR = artery-র এলাকা; CH.cons। medical term সবসময় English। */
{
const D=window.DATA,M=D.meas,R=M.R,L=M.L;
const SCAN='স্ক্যান থেকে মাপা';const DT=p=>`Datta I, পৃ. ${p}`;
const SCHV='স্কিম্যাটিক পথ: শুরু scan-এর aorta, renal, common ও internal iliac artery থেকে; ureter-এর গায়ে লম্বা anastomosis';
const both=f=>`ডান: ${f(R)}; বাঁ: ${f(L)}`;
const PARTS={
 1:{c:'#e9c46a',t:'Pelvis of ureter',b:'ফানেল, ৫–৭ মিলি',d:`Renal sinus-এ major calyx মিলে; hilum দিয়ে নিচে-ভেতরে বেরিয়ে kidney-র lower end-এর লেভেলে abdominal part-এ চলে যায়। ${DT('263')}`,l:[both(o=>`${o.pel} সেমি`),'স্ক্যানের ureter renal sinus-এর ভেতর থেকে শুরু, তাই লম্বা']},
 2:{c:'#f4a261',t:'Abdominal part',b:'Posterior abdominal wall-এ, peritoneum-এর নিচে',d:`নিচে-একটু ভেতরে psoas-এর ওপর দিয়ে নেমে common iliac-এর ভাগ বা external iliac-এর শুরু পেরিয়ে pelvis-এ ঢোকে। পেছনে psoas ও তার fascia, genitofemoral nerve, lumbar transverse process-এর মাথা। সামনে ডানে: peritoneum, right gonadal vessel, duodenum-এর second ও third part, right colic ও ileocolic vessel, root of mesentery, terminal ileum; বাঁয়ে: peritoneum, left gonadal vessel, left colic ও sigmoid vessel, sigmoid mesocolon-এর apex (intersigmoid recess)। ${DT('263')}`,l:[both(o=>`${o.abd} সেমি; brim পার হয় ${o.brim}-এ, ${o.brimArt} artery-র ওপর দিয়ে`)]},
 3:{c:'#e76f51',t:'Pelvic part: first (vertical) part',b:'Ischial spine পর্যন্ত',d:`Lateral pelvic wall-এর peritoneum-এর নিচে greater sciatic notch-এর সামনের কিনারা বরাবর। পেছনে internal iliac artery (anterior division), internal iliac vein, lumbo-sacral trunk, sacro-iliac joint; পাশে obliterated umbilical artery, obturator nerve ও vessel, inferior vesical ও middle rectal artery; female-এ সামনে ovarian fossa। ${DT('263')}`,l:[both(o=>`${o.vert} সেমি`)]},
 4:{c:'#9d4edd',t:'Pelvic part: second (oblique) part',b:'Bladder-এর base-এর কোণে',d:`Ischial spine থেকে levator ani-র উপরে extra-peritoneal tissue দিয়ে সামনে-ভেতরে। Male: উপরে-ভেতরে vas deferens পার হয়, নিচে seminal vesicle-এর উপরের মাথা, চারপাশে vesical venous plexus। Female: উপরে broad ligament, uterine artery সামনে-উপর দিয়ে পার হয় (lateral থেকে medial), নিচে Mackenrodt's ligament, lateral fornix; cervix-এর ~২ সেমি পাশে। ${DT('263–264')}`,l:[both(o=>`${o.obl} সেমি`)]},
 5:{c:'#3a86ff',t:'Intra-vesical part',b:'~২ সেমি, তেরছা',d:`Bladder-এর দেয়াল ফুঁড়ে submucosa-য় তেরছা নিচে-ভেতরে, ureteric orifice-এ খোলে; ভেতরে ureteric fold। দুই orifice খালি bladder-এ ~২.৫ সেমি, ভরা হলে ~৫ সেমি দূরে। Reflux ঠেকায়: তেরছা পথ (ভরা bladder দেয়াল চেপে বন্ধ করে, flap valve), muscle of Bell, চাপের পার্থক্য; কোনো sphincter নেই। ${DT('263–264')}`,l:[both(o=>`${o.ves} সেমি`),`দুই orifice-এর দূরত্ব ${M.orificeGap} সেমি`]}
};
const REG={
 1:{c:'#bde0fe',t:'সামনে (peritoneum)',b:'',d:'Parietal peritoneum-এ লেপটে থাকে।'},2:{c:'#d8a7b1',t:'পেছনে (মুক্ত)',b:'',d:''},
 3:{c:'#bc4749',t:'Psoas major',b:'',d:`Abdominal part-এর পেছনে। ${DT('263')}`},4:{c:'#e8dfc9',t:'Lumbar transverse process',b:'',d:`Psoas-এর পেছনে, মাথাগুলো। ${DT('263')}`},
 5:{c:'#c9a227',t:'Duodenum',b:'',d:`Right ureter-এর সামনে second ও third part। ${DT('263')}`},6:{c:'#9cc5a1',t:'Colon / mesocolon',b:'',d:`সামনে colic vessel, বাঁয়ে sigmoid mesocolon। ${DT('263')}`},
 7:{c:'#f0b7a4',t:'Ileum / root of mesentery',b:'',d:`Right ureter-এর সামনে। ${DT('263')}`},
 9:{c:'#d00000',t:'Common / external iliac artery',b:'Pelvic brim',d:`এখানে ureter pelvis-এ ঢোকে; দ্বিতীয় constriction। ${DT('263, 265')}`},
 10:{c:'#7209b7',t:'Internal iliac vessels',b:'',d:`Pelvic part-এর পেছনে। ${DT('263')}`},
 11:{c:'#90be6d',t:'Vas deferens',b:'',d:`Male-এ oblique part-এর উপর-ভেতর দিয়ে পার হয়। ${DT('263')}`},
 12:{c:'#e9c46a',t:'Seminal vesicle',b:'',d:`Oblique part-এর নিচে উপরের মাথা। ${DT('263')}`},
 13:{c:'#ffd6a5',t:'Urinary bladder',b:'',d:PARTS[5].d},14:{c:'#d4877a',t:'Rectum',b:'',d:''},15:{c:'#e8dfc9',t:'Sacrum / sacro-iliac joint',b:'',d:`Vertical part-এর পেছনে। ${DT('263')}`},
 16:{c:'#8e2a23',t:'Levator ani',b:'',d:`Pelvic part-এর নিচে-পাশে। ${DT('263')}`},17:{c:'#b0413e',t:'Kidney',b:'',d:'Pelvis hilum দিয়ে বেরোয়।'},18:{c:'#4a78e0',t:'IVC',b:'',d:'Right ureter-এর ভেতরের দিকে।'}
};
const TERR={1:{c:'#e63946',t:'Renal artery-র শাখা',d:`উপরের অংশ। ${DT('265')}`},2:{c:'#f4a261',t:'Gonadal artery-র শাখা',d:`Abdominal part। ${DT('265')}`},
 3:{c:'#d00000',t:'Aorta / common iliac-এর শাখা',d:`Brim-এর কাছে (lumbar, common iliac)। ${DT('265')}`},4:{c:'#7209b7',t:'Internal iliac / inferior vesical (female-এ uterine, vaginal)',d:`Pelvic part। ${DT('265')}`}};
for(const k in TERR)TERR[k].l=['এলাকা স্কিম্যাটিক; শাখাগুলো ureter-এর গায়ে উপর-নিচে ভাগ হয়ে লম্বা anastomosis বানায়'];
const CH={cons:{1:{c:'#e9c46a',t:'সাধারণ অংশ',d:''},2:{c:'#d62828',t:'Constriction',d:`তিনটা: pelvi-ureteric junction (kidney-র lower end), pelvic brim, bladder-এর দেয়াল (সবচেয়ে সরু)। Development-এর: ureteric diverticulum-এর দুই ফোলা অংশের (pelvic, lumbar) প্রান্ত। পাথর এখানে আটকে renal colic। ${DT('265')}`,l:[both(o=>`ব্যাস: ${o.rb.join(', ')} মিমি (মাঝে ${o.diam} মিমি)`),'স্ক্যানে ureter প্রায় সমান মোটা']}}};
const ORG=(t,d='')=>({t,b:'',d});
const STR={
 ureR:{t:'Right ureter',b:'',d:`মোটা দেয়ালের নল; ~২৫ সেমি, গড় ব্যাস ৩ মিমি। তিন coat: fibrous, muscular (উপরের ২/৩-এ দুই স্তর, নিচের ১/৩-এ তিন স্তর; peristalsis মিনিটে ২–৫ বার, urine bladder-এ ফোয়ারার মতো), mucous (transitional epithelium, খালি অবস্থায় ছয়টা ভাঁজ)। ${DT('262, 265')}`,l:[`এই স্ক্যানে মোট ${R.total} সেমি`]},
 ureL:{t:'Left ureter',b:'',d:'দেখুন right ureter।',l:[`এই স্ক্যানে মোট ${L.total} সেমি`]},
 aorta:{t:'Abdominal aorta',b:'',d:'Renal, gonadal, lumbar artery আর L4-এ দুই common iliac।',l:['স্ক্যান থেকে']},
 aRAR:{t:'Right renal artery',b:'Origin: abdominal aorta',d:'Ureteric শাখা দেয়।',l:['স্ক্যান থেকে']},aRAL:{t:'Left renal artery',b:'Origin: abdominal aorta',d:'Ureteric শাখা দেয়।',l:['স্ক্যান থেকে']},
 aGONR:{t:'Right gonadal artery',b:'Origin: abdominal aorta (renal-এর নিচে)',d:'Ureter-এর সামনে দিয়ে নেমে ureteric শাখা দেয়।',l:[SCHV]},aGONL:{t:'Left gonadal artery',b:'Origin: abdominal aorta',d:'Ureteric শাখা দেয়।',l:[SCHV]},
 aCIAR:{t:'Right common iliac artery',b:'Origin: abdominal aorta (L4)',d:'Ureteric শাখা।',l:['স্ক্যান থেকে']},aCIAL:{t:'Left common iliac artery',b:'Origin: abdominal aorta (L4)',d:'Ureteric শাখা।',l:['স্ক্যান থেকে']},
 aIIAR:{t:'Right internal iliac artery',b:'Origin: right common iliac',d:'',l:['স্ক্যান থেকে']},aIIAL:{t:'Left internal iliac artery',b:'Origin: left common iliac',d:'',l:['স্ক্যান থেকে']},
 aIVsR:{t:'Right inferior vesical artery',b:'Origin: right internal iliac',d:'Bladder-এর base; ureteric শাখা দেয়।',l:[SCHV]},aIVsL:{t:'Left inferior vesical artery',b:'Origin: left internal iliac',d:'Bladder-এর base; ureteric শাখা।',l:[SCHV]},
 aLongR:{t:'Longitudinal anastomosis (right ureter)',b:'',d:`প্রতিটা উৎসের শাখা ureter-এর কাছে উপর-নিচে ভাগ হয়ে লম্বা শিকল; operation-এ peritoneum থেকে ureter অযথা ছাড়ালে এই সূক্ষ্ম শাখা ছিঁড়ে ischaemic necrosis। ${DT('265')}`,l:[SCHV]},
 aLongL:{t:'Longitudinal anastomosis (left ureter)',b:'',d:'দেখুন right।',l:[SCHV]},
 cons1R:{t:'Constriction 1: pelvi-ureteric junction',b:'',d:CH.cons[2].d,l:[`ব্যাস ${R.rb[0]} মিমি`]},cons1L:{t:'Constriction 1: pelvi-ureteric junction',b:'',d:CH.cons[2].d,l:[`ব্যাস ${L.rb[0]} মিমি`]},
 cons2R:{t:'Constriction 2: pelvic brim',b:'',d:CH.cons[2].d,l:[`ব্যাস ${R.rb[1]} মিমি`]},cons2L:{t:'Constriction 2: pelvic brim',b:'',d:CH.cons[2].d,l:[`ব্যাস ${L.rb[1]} মিমি`]},
 cons3R:{t:'Constriction 3: bladder wall (সবচেয়ে সরু)',b:'',d:CH.cons[2].d,l:[`ব্যাস ${R.rb[2]} মিমি`]},cons3L:{t:'Constriction 3: bladder wall (সবচেয়ে সরু)',b:'',d:CH.cons[2].d,l:[`ব্যাস ${L.rb[2]} মিমি`]},
 ischR:{t:'Ischial spine',b:'',d:'এর লেভেলে vertical থেকে oblique part।',l:[SCAN]},ischL:{t:'Ischial spine',b:'',d:'এর লেভেলে vertical থেকে oblique part।',l:[SCAN]},
 orificeR:{t:'Right ureteric orifice',b:'',d:PARTS[5].d,l:[SCAN]},orificeL:{t:'Left ureteric orifice',b:'',d:PARTS[5].d,l:[SCAN]},
 kidney:ORG('Kidney'),bladder:ORG('Urinary bladder'),psoas:ORG('Psoas major'),duo:ORG('Duodenum'),colon:ORG('Colon'),ile:ORG('Ileum'),eia:ORG('External iliac artery'),
 iiv:ORG('Internal iliac vein'),vd:ORG('Vas deferens'),sv:ORG('Seminal vesicle'),rectum:ORG('Rectum'),sacrum:ORG('Sacrum'),hip:ORG('Hip bone'),levator:ORG('Levator ani'),
 ivc:ORG('Inferior vena cava'),prostate:ORG('Prostate'),L1:ORG('L1'),L2:ORG('L2'),L3:ORG('L3'),L4:ORG('L4'),L5:ORG('L5')
};
for(const s of 'RL')for(const [k,n,o] of [['UR','Ureteric branch of renal artery','renal artery'],['UG','Ureteric branch of gonadal artery','gonadal artery'],['UC','Ureteric branch of common iliac artery','common iliac artery'],['UV','Ureteric branch of inferior vesical artery','inferior vesical artery']])
 STR[`a${k}${s}`]={t:n,b:`Origin: ${o}`,d:'Longitudinal anastomosis-এ মেশে।',l:[SCHV,'জোড়া ০ মিমি']};
function lmInfo(id){
 let m=id.match(/^r~(\d+)~([RL])$/);if(m){const o=REG[m[1]];return {inf:{...o,l:[SCAN]},lab:o.t,kind:'lm',type:'surf',quiz:true,quizName:o.t,show:'rel'}}
 m=id.match(/^p~(\d+)~([RL])$/);if(m){const o=PARTS[m[1]];return {inf:o,lab:o.t,kind:'lm',type:'part',quiz:true,quizName:o.t,show:'parts'}}
 if(STR[id]){const o=STR[id];
  const ty=/^a[A-Z]/.test(id)||id==='aorta'?'art':id.startsWith('cons')?'groove':id.startsWith('orifice')?'open':'elev';
  const sh=id.startsWith('cons')?['cons','parts']:id.startsWith('orifice')?['parts','cons']:id.startsWith('isch')?'parts':'blood';
  return {inf:o,lab:o.t,kind:'lm',type:ty,quiz:true,quizName:o.t,show:sh}}
 return {inf:{t:id,b:'',d:''},lab:id,kind:'lm',type:'part',quiz:false,show:'none'};
}
const STYLE={art:['#e0443e',1],kidney:['#8d3b2f',1],bladder:['#ffd6a5',.75],duo:['#c9a227',1],colon:['#9cc5a1',1],ileum:['#f0b7a4',1],artery:['#e0443e',1],vein:['#4361ee',1],
 vd:['#90be6d',1],sv:['#e9c46a',1],rectum:['#d4877a',1],bone2:['#e8dfc9',1],prostate:['#b5838d',1]};
const VIEWS={ant:[0,.05,1],post:[0,.05,-1],rlat:[-1,.05,.0001],llat:[1,.05,.0001],aobl:[-.6,.1,.8],pel:[0,.6,.8]};
const B={id:'ureter',startMode:'parts',PARTS,REG,TERR,CH,STR,STYLE,views:VIEWS,target:[0,0,0],dist:620,cuts:{},minDist:40,maxDist:1500,innerP:false,
 baseColor:'#f2e8cf',boneRough:.5,cutCap:'#c9b98f',boneLook:{f:.4,b:.3,m:.1,tr:.3,cc:.5,sh:.3},peelBone:false,partLabel:'Part',regLabel:'Relation',terrLabel:'Artery',
 MK:[['part','Part'],['groove','Constriction'],['open','Orifice'],['elev','Landmark'],['surf','Relation'],['art','Artery']],
 mkNote:'বিন্দুতে বা ureter-এর গায়ে ট্যাপ করলে নাম আসে। পাশের organ দুইবার ট্যাপে (বা চেপে ধরে) সরান।',
 modes:{
  parts:{paint:'parts',layers:{kid:1,pel:1},view:['ant',620],card:{t:'Ureter',b:'Pelvis → abdominal → pelvic (vertical, oblique) → intra-vesical',d:`Kidney থেকে urinary bladder-এ urine নেয়; ~২৫ সেমি, ব্যাস ৩ মিমি। ${DT('262–263')}`,l:[both(o=>`মোট ${o.total} সেমি (pelvis ${o.pel} + abdominal ${o.abd} + vertical ${o.vert} + oblique ${o.obl} + intra-vesical ${o.ves})`),'সীমা: kidney-র lower end-এর লেভেল, iliac artery পার হওয়া, ischial spine-এর লেভেল, শেষ ২ সেমি']}},
  cons:{paint:'ch',chan:'cons',chLabel:'Constriction',layers:{kid:1,pel:1},view:['ant',620],card:{t:'তিন constriction',b:'পাথর আটকানোর জায়গা',d:CH.cons[2].d,l:CH.cons[2].l}},
  rel:{paint:'reg',layers:{},view:['ant',620],card:{t:'সম্পর্ক',b:'রঙ = কী ছোঁয়',d:`${PARTS[2].d}`,l:[SCAN,'Organ দেখতে লেয়ার চালু করুন']}},
  blood:{paint:'terr',layers:{art:1},view:['ant',640],card:{t:'Artery',b:'Aorta থেকে: renal, gonadal, common iliac, internal iliac → inferior vesical',d:`Ureter-এর artery: renal, gonadal, lumbar, common ও internal iliac, inferior vesical; female-এ uterine ও vaginal। ${STR.aLongR.d} Vein একই নামে IVC-তে। ${DT('265')}`,l:[SCHV,'সব জোড়া ০ মিমি']}},
  quiz:{paint:'parts'}
 },relLegend:[],relLabels:[],muscleLabels:[],mkLift:2};
B.lmInfo=lmInfo;window.BONE=B;
}
