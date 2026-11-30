/* Urinary bladder: লেখা ও কনফিগারেশন। রেফারেন্স: A.K. Datta, Essentials of Human Anatomy, Part-I, The Urinary System: Urinary bladder, পৃ. 266–273।
   PARTS = apex, surface, base, neck; REG = সম্পর্ক; TERR = artery; CH.peri। medical term সবসময় English। */
{
const D=window.DATA,M=D.meas;
const SCAN='স্ক্যান থেকে মাপা';const DT=p=>`Datta I, পৃ. ${p}`;
const SCHV='স্কিম্যাটিক পথ: শুরু scan-এর aorta, common আর internal iliac artery থেকে';
const PARTS={
 1:{c:'#e76f51',t:'Apex',b:'সামনে, symphysis-এর উপরের অংশের দিকে',d:`Median umbilical ligament (urachus-এর অবশেষ) এখান থেকে umbilicus পর্যন্ত। ${DT('267, 269')}`,l:[`এই স্ক্যানে symphysis-এর উপরের কিনারার ${M.apexVsSym} সেমি উপরে`]},
 2:{c:'#bde0fe',t:'Superior surface',b:'ত্রিকোণ, প্রায় পুরো peritoneum',d:`উপরে sigmoid colon, small gut-এর coil; female-এ anteverted uterus-এর সামনের পৃষ্ঠ। ${DT('267')}`},
 3:{c:'#f4a261',t:'Base (postero-inferior surface, fundus)',b:'পেছনে-নিচে, ত্রিকোণ',d:`Male-এ উপরের অংশ seminal vesicle-এর উপরের মাথা পর্যন্ত peritoneum (recto-vesical pouch), বাকিটা non-peritoneal (external trigone): seminal vesicle, vas deferens-এর ampulla (ভেতরের দিকে), recto-vesical fascia, তার পেছনে rectum-এর ampulla। Female-এ vagina-র সামনের দেয়ালের উপরের অংশ আর cervix। ${DT('267')}`},
 4:{c:'#90be6d',t:'Right infero-lateral surface',b:'নিচে-বাইরে, প্রায় non-peritoneal',d:`Pubis-এর body ও symphysis-এর pelvic পৃষ্ঠ, levator ani আর obturator internus-এর fascia; মাঝে space of Retzius (retro-pubic fat, vesical venous plexus)। ${DT('267')}`},
 5:{c:'#43aa8b',t:'Left infero-lateral surface',b:'',d:'দেখুন right infero-lateral।'},
 6:{c:'#9d4edd',t:'Neck',b:'সবচেয়ে নিচের বিন্দু, urethra শুরু',d:`Symphysis-এর নিচের কিনারার ৩–৪ সেমি পেছনে; male-এ prostate-এর base ঘিরে, female-এ urogenital diaphragm-এর superior fascia-র ওপর (আরও নিচে)। শিশুতে neck symphysis-এর উপরের কিনারায় (bladder abdomino-pelvic), puberty-র পর বড়দের জায়গায়। ${DT('266, 268')}`,l:[`এই স্ক্যানে symphysis-এর নিচের কিনারা থেকে ${M.neckBehind} সেমি দূরে`]}
};
const REG={
 1:{c:'#bde0fe',t:'Peritoneal cavity-র দিকে (মুক্ত)',b:'',d:''},2:{c:'#d8a7b1',t:'Fat (মুক্ত)',b:'',d:''},
 3:{c:'#e8dfc9',t:'Pubis / symphysis pubis',b:'',d:PARTS[4].d},4:{c:'#8e2a23',t:'Levator ani',b:'',d:PARTS[4].d},5:{c:'#a4161a',t:'Obturator internus',b:'',d:PARTS[4].d},
 6:{c:'#d4877a',t:'Rectum',b:'',d:PARTS[3].d},7:{c:'#e9c46a',t:'Seminal vesicle',b:'',d:PARTS[3].d},9:{c:'#90be6d',t:'Vas deferens',b:'',d:PARTS[3].d},
 10:{c:'#b5838d',t:'Prostate',b:'',d:PARTS[6].d},11:{c:'#9cc5a1',t:'Sigmoid colon',b:'',d:PARTS[2].d},12:{c:'#f0b7a4',t:'Small gut (ileum)',b:'',d:PARTS[2].d},
 13:{c:'#f2e8cf',t:'Ureter',b:'',d:`Base-এর উপরের-বাইরের কোণে ঢোকে। ${DT('263')}`}
};
const TERR={1:{c:'#e63946',t:'Superior vesical artery',d:`Internal iliac থেকে; umbilical artery-র খোলা অংশ। উপরের অংশ। ${DT('271')}`,l:['এলাকা স্কিম্যাটিক']},
 2:{c:'#7209b7',t:'Inferior vesical artery',d:`Internal iliac থেকে (female-এ vaginal artery); base, neck, prostate, seminal vesicle। এছাড়া obturator, female-এ uterine artery। ${DT('271')}`,l:['এলাকা স্কিম্যাটিক']}};
const CH={peri:{1:{c:'#bde0fe',t:'Peritoneum (serous coat)',d:`Superior surface আর male-এ base-এর উপরের অংশ। খালি bladder ঘিরে পাঁচটা fossa: দুই supravesical, দুই paravesical, recto-vesical (female-এ utero-vesical)। ${DT('269')}`},
 2:{c:'#9a6b4f',t:'Non-peritoneal',d:`Infero-lateral surface, base-এর নিচের অংশ (external trigone), neck। ভরা bladder anterior abdominal wall থেকে peritoneum সরিয়ে উঠে আসে, তাই symphysis-এর উপরে peritoneum না ফুটিয়ে bladder-এ ঢোকা যায়। ${DT('266, 269')}`}}};
const ORG=(t,d='')=>({t,b:'',d});
const STR={
 bladder:{t:'Urinary bladder',b:'খালি = tetrahedral, ভরা = ovoid',d:`বড়দের খালি অবস্থায় pelvic organ, ভরলে abdomino-pelvic। ধারণক্ষমতা ১২০–৩২০ মিলি (গড় ২২০)। ভরার অনুভূতি ১০০–১৫০ মিলি, প্রথম ইচ্ছা ১৫০–২৫০, স্বস্তিতে ২৫০–৪৫০ (নবজাতকে ২০–৫০), ৪৫০-এর বেশি ব্যথা, ~৮০০ মিলিতে নিয়ন্ত্রণ থাকে না, ফেটে যাওয়ার আগে ~১ লিটার। ${DT('266–267')}`,l:[`এই স্ক্যানে আয়তন ${M.vol} মিলি`]},
 trigone:{t:'Trigonum vesicae (internal trigone)',b:'সমবাহু ত্রিভুজ, base-এর ভেতরে',d:`Submucosa নেই, তাই mucosa টানটান ও মসৃণ (বাকি দেয়ালে rugae)। Apex = internal urethral orifice, base = inter-ureteric ridge, দুই পাশের কোণে ureteric orifice। Mesonephric duct-এর নিচের অংশ থেকে mesoderm (বাকি bladder endoderm)। সবচেয়ে স্থির আর নিচু অংশ, vessel ও nerve বেশি। ${DT('270')}`,l:['স্কিম্যাটিক: মাপা দুই ureteric orifice আর neck-এর মধ্যে']},
 ridge:{t:"Inter-ureteric ridge (Mercier's bar)",b:'',d:`দুই ureteric orifice-এর মাঝে বাঁকা আড়াআড়ি উঁচু রেখা; ureter-এর ভেতরের longitudinal muscle। Cystoscope-এ ফ্যাকাশে ফিতা, ureteric orifice খোঁজার পথ। ${DT('270–271')}`,l:['স্কিম্যাটিক']},
 oriR:{t:'Right ureteric orifice',b:'তেরছা ফাটল',d:`Trigone-এর পেছন-পাশের কোণে; খালি bladder-এ দুটোর দূরত্ব ~২.৫ সেমি, ভরা ~৫ সেমি। Kidney-র tuberculosis-এ গোল ("golf-hole")। ${DT('270–271')}`,l:[`এই স্ক্যানে দুই orifice-এর দূরত্ব ${M.oriGap} সেমি`]},
 oriL:{t:'Left ureteric orifice',b:'',d:'দেখুন right।',l:[`দূরত্ব ${M.oriGap} সেমি`]},
 oriU:{t:'Ureteric orifice',b:'',d:'',l:[]},
 iuo:{t:'Internal urethral orifice',b:'Trigone-এর apex',d:`চারপাশে sphincter vesicae (circular muscle মোটা); male-এ smooth muscle collar (sympathetic, ejaculation-এ semen-এর reflux ঠেকায়)। ${DT('269')}`},
 uvula:{t:'Uvula vesicae',b:'',d:`Urethral orifice-এর পেছনে উঁচু, prostate-এর median lobe। বয়সে বড় হলে ball-valve-এর মতো urine আটকায়, ঘনঘন প্রস্রাব। ${DT('270')}`,l:['স্কিম্যাটিক']},
 ufoldR:{t:'Ureteric fold',b:'',d:`Orifice থেকে উপরে-বাইরে; intra-vesical ureter-এর পথ। ${DT('270')}`,l:['স্কিম্যাটিক']},ufoldL:{t:'Ureteric fold',b:'',d:`${DT('270')}`,l:['স্কিম্যাটিক']},
 ruga0:{t:'Rugae',b:'',d:`অস্থায়ী mucous ভাঁজ, trigone ছাড়া সব জায়গায়; ভরলে মিলিয়ে যায়। Mucosa: transitional epithelium (umbrella cell), muscularis mucosae নেই। ${DT('269–270')}`,l:['স্কিম্যাটিক']},
 aorta:{t:'Abdominal aorta',b:'',d:'L4-এ দুই common iliac।',l:['স্ক্যান থেকে']},
 aCIAR:{t:'Right common iliac artery',b:'Origin: abdominal aorta',d:'',l:['স্ক্যান থেকে']},aCIAL:{t:'Left common iliac artery',b:'Origin: abdominal aorta',d:'',l:['স্ক্যান থেকে']},
 aIIAR:{t:'Right internal iliac artery',b:'Origin: right common iliac',d:'',l:['স্ক্যান থেকে']},aIIAL:{t:'Left internal iliac artery',b:'Origin: left common iliac',d:'',l:['স্ক্যান থেকে']},
 aUMBR:{t:'Right umbilical artery (patent part)',b:'Origin: right internal iliac (anterior division)',d:'খোলা অংশ থেকে superior vesical; বাকিটা obliterated → medial umbilical ligament।',l:[SCHV]},
 aUMBL:{t:'Left umbilical artery (patent part)',b:'Origin: left internal iliac (anterior division)',d:'খোলা অংশ থেকে superior vesical।',l:[SCHV]},
 aSVR:{t:'Right superior vesical artery',b:'Origin: umbilical artery',d:TERR[1].d,l:[SCHV]},aSVL:{t:'Left superior vesical artery',b:'Origin: umbilical artery',d:TERR[1].d,l:[SCHV]},
 aIVR:{t:'Right inferior vesical artery',b:'Origin: right internal iliac',d:TERR[2].d,l:[SCHV]},aIVL:{t:'Left inferior vesical artery',b:'Origin: left internal iliac',d:TERR[2].d,l:[SCHV]},
 vPlexR:{t:'Vesical venous plexus',b:'',d:`Neck আর base-এর চারপাশে (space of Retzius-এও); internal iliac vein-এ। ${DT('268, 271')}`,l:['স্কিম্যাটিক']},vPlexL:{t:'Vesical venous plexus',b:'',d:'',l:['স্কিম্যাটিক']},
 vVESR:{t:'Vesical vein',b:'Drain: internal iliac vein',d:'',l:['স্কিম্যাটিক']},vVESL:{t:'Vesical vein',b:'Drain: internal iliac vein',d:'',l:['স্কিম্যাটিক']},
 ligMed:{t:'Median umbilical ligament',b:'Urachus (allantois)',d:`Apex থেকে umbilicus; ওপরে median umbilical fold। ${DT('269')}`,l:['স্কিম্যাটিক']},
 ligMUR:{t:'Medial umbilical ligament (obliterated umbilical artery)',b:'',d:`ওপরে medial umbilical fold। ${DT('269')}`,l:['স্কিম্যাটিক']},ligMUL:{t:'Medial umbilical ligament',b:'',d:'',l:['স্কিম্যাটিক']},
 ppMR:{t:'Pubo-prostatic (pubo-vesical) ligament',b:'Medial ও lateral, প্রতি পাশে দুটো',d:`Medial: neck থেকে symphysis; lateral: neck থেকে tendinous arch of pelvic fascia। ${DT('269')}`,l:['স্কিম্যাটিক']},
 ppLR:{t:'Pubo-prostatic ligament (lateral)',b:'',d:'',l:['স্কিম্যাটিক']},ppML:{t:'Pubo-prostatic ligament (medial)',b:'',d:'',l:['স্কিম্যাটিক']},ppLL:{t:'Pubo-prostatic ligament (lateral)',b:'',d:'',l:['স্কিম্যাটিক']},
 latLig:{t:'Lateral ligament of bladder',b:'',d:`Infero-lateral surface থেকে tendinous arch of pelvic fascia পর্যন্ত চাদর। আসল ligament মোট ৯টা: median umbilical (১), pubo-prostatic (৪), lateral (২), posterior (২); false (peritoneal fold) ৭টা। ${DT('269')}`,l:['স্কিম্যাটিক পর্দা']},
 retzius:{t:'Space of Retzius (retro-pubic space)',b:'ঘোড়ার নালের মতো',d:`Pubis, symphysis আর bladder ও prostate-এর মাঝে; ভেতরে retro-pubic fat আর vesical venous plexus; bladder ফোলার জন্য bursa। Bladder ও prostate-এর operation এখান দিয়ে, peritoneum না খুলে। ${DT('267–268')}`},
 urethra:ORG('Urethra'),prostate:ORG('Prostate'),hip:ORG('Hip bone (pubis)'),sacrum:ORG('Sacrum'),levator:ORG('Levator ani'),oi:ORG('Obturator internus'),rectum:ORG('Rectum'),
 colon:ORG('Sigmoid colon'),ile:ORG('Ileum'),sv:ORG('Seminal vesicle'),vd:ORG('Vas deferens'),ureter:ORG('Ureter'),eia:ORG('External iliac artery'),iiv:ORG('Internal iliac vein')
};
for(let j=0;j<20;j++)STR['ruga'+j]=STR.ruga0;STR.oriU=STR.oriR;
function lmInfo(id){
 let m=id.match(/^r~(\d+)$/);if(m){const o=REG[m[1]];return {inf:{...o,l:[SCAN]},lab:o.t,kind:'lm',type:'surf',quiz:true,quizName:o.t,show:'rel'}}
 m=id.match(/^p~(\d+)$/);if(m){const o=PARTS[m[1]];return {inf:o,lab:o.t,kind:'lm',type:'part',quiz:true,quizName:o.t,show:'parts'}}
 if(STR[id]){const o=STR[id];
  const ty=/^a[A-Z]/.test(id)||id==='aorta'?'art':/^v[A-Z]/.test(id)?'ven':/^(ori|iuo)/.test(id)?'open':/^(trigone|ridge|uvula|ufold|ruga)/.test(id)?'groove':'elev';
  const sh=/^(trigone|ridge|uvula|ufold|ruga)/.test(id)?'inside':/^(ori|iuo)/.test(id)?['inside','parts']:/^(lig|pp|latLig)/.test(id)?'lig':id==='retzius'?['rel','lig']:'blood';
  return {inf:o,lab:o.t,kind:'lm',type:ty,quiz:true,quizName:o.t,show:sh}}
 return {inf:{t:id,b:'',d:''},lab:id,kind:'lm',type:'part',quiz:false,show:'none'};
}
const STYLE={art:['#e0443e',1],vein:['#4361ee',1],trigone:['#ffafcc',1],ruga:['#e9a0a0',1],lig:['#cdb4db',1],fold:['#ffd59e',.45],urethra:['#f2e8cf',1],prostate:['#b5838d',1],
 bone2:['#e8dfc9',1],rectum:['#d4877a',1],colon:['#9cc5a1',1],ileum:['#f0b7a4',1],sv:['#e9c46a',1],vd:['#90be6d',1],ureter:['#f2e8cf',1],artery:['#e0443e',1]};
const VIEWS={ant:[0,.1,1],post:[0,.1,-1],sup:[0,1,.2],inf:[0,-1,.2],rlat:[-1,.05,.0001],llat:[1,.05,.0001],aobl:[-.6,.3,.8]};
const CUTS={sag:{t:'Mid-sagittal',n:[1,0,0],o:M.cut.x,view:[[-1,.1,.05],260],card:{t:'Mid-sagittal কাটা',b:'ডান অর্ধেক সরানো',d:'Trigone, inter-ureteric ridge, ureteric orifice, internal urethral orifice, uvula, rugae।'}},
 cor:{t:'Coronal',n:[0,0,-1],o:-(M.c.tri[2]+8),view:[[0,.2,1],240,M.c.tri],card:{t:'Coronal কাটা',b:'সামনের অংশ সরানো',d:'সামনে থেকে trigone।'}}};
const B={id:'bladder',startMode:'parts',PARTS,REG,TERR,CH,STR,STYLE,views:VIEWS,target:[0,-10,15],dist:320,cuts:CUTS,minDist:30,maxDist:1000,innerP:false,
 baseColor:'#e8b4a0',boneRough:.5,cutCap:'#c98a78',boneLook:{f:.35,b:.3,m:.15,tr:.3,cc:.55,sh:.3},peelBone:false,partLabel:'Part',regLabel:'Relation',terrLabel:'Artery',
 MK:[['part','Part'],['open','Orifice'],['groove','Trigone, fold'],['elev','Ligament, space'],['surf','Relation'],['art','Artery'],['ven','Vein']],
 mkNote:'বিন্দুতে বা bladder-এর গায়ে ট্যাপ করলে নাম আসে। পাশের organ দুইবার ট্যাপে (বা চেপে ধরে) সরান।',
 modes:{
  parts:{paint:'parts',layers:{},view:['aobl',320],card:{t:'Urinary bladder (খালি)',b:'Apex, base, superior ও দুই infero-lateral surface, চার border, neck',d:`Border: anterior (apex → neck), posterior (দুই ureter-এর প্রবেশ), দুই lateral (ureter → apex)। ভরা bladder-এ antero-inferior, postero-superior, দুই lateral surface, summit, base আর neck; summit apex-এর পেছনে (মাঝে pre-vesical pouch)। ${STR.bladder.d}`,l:STR.bladder.l}},
  rel:{paint:'reg',layers:{bone:1},view:['aobl',360],card:{t:'সম্পর্ক ও bladder bed',b:'রঙ = কী ছোঁয়',d:`${PARTS[3].d} Bladder bed: symphysis ও pubis-এর body, levator ani ও obturator internus-এর fascia, retro-pubic fat। ${DT('267, 269')}`,l:[SCAN,'Organ দেখতে লেয়ার চালু করুন']}},
  peri:{paint:'ch',chan:'peri',chLabel:'Peritoneum',view:['aobl',320],card:{t:'Peritoneum',b:'',d:`${CH.peri[1].d} ${CH.peri[2].d}`,l:['সীমা: superior surface আর seminal vesicle-এর উপরের মাথা (স্ক্যান)']}},
  inside:{paint:'parts',layers:{inside:1},cuts:['sag','cor'],markers:true,clipLayers:[],view:null,card:{t:'ভেতর ও trigone',b:'',d:`${STR.trigone.d} ${STR.ridge.d}`,l:['Trigone, ridge, fold, rugae স্কিম্যাটিক; orifice-এর জায়গা মাপা']}},
  blood:{paint:'terr',layers:{art:1,vein:1},boneOp:.8,view:['aobl',420],card:{t:'Artery ও vein',b:'Aorta → common iliac → internal iliac → superior ও inferior vesical',d:`${TERR[1].d} ${TERR[2].d} Vein: vesical plexus → internal iliac vein। Nerve: parasympathetic pelvic splanchnic (S2–S4, detrusor সংকোচন, sphincter শিথিল), sympathetic (T11–L2)। ${DT('271')}`,l:[SCHV,'সব জোড়া ০ মিমি']}},
  lig:{paint:'parts',layers:{lig:1,bone:1},view:['aobl',420],card:{t:'Ligament ও space of Retzius',b:'৯টা আসল, ৭টা false',d:`${STR.latLig.d} ${STR.retzius.d}`,l:['Ligament স্কিম্যাটিক']}},
  quiz:{paint:'parts'}
 },relLegend:[],relLabels:[],muscleLabels:[],mkLift:2};
B.lmInfo=lmInfo;window.BONE=B;
}
