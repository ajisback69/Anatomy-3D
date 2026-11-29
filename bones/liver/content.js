/* Liver: লেখা ও কনফিগারেশন। রেফারেন্স: A.K. Datta, Essentials of Human Anatomy, Part-I, The Alimentary System: Liver, পৃ. 202–214।
   PARTS = anatomical lobe, REG = surface feature ও impression, TERR = Couinaud segment, CH.surf = পাঁচ surface, CH.func = physiological lobe, CH.lymph। medical term সবসময় English। */
{
const D=window.DATA,M=D.meas;
const SCAN='স্ক্যান থেকে মাপা';const DT=p=>`Datta I, পৃ. ${p}`;
const PLN='সীমা স্কিম্যাটিক: মাপা landmark (IVC-র অক্ষ, gall bladder fossa, porta hepatis) থেকে টানা plane';
const SCHV='স্কিম্যাটিক পথ: স্ক্যানে এই vessel নেই; মাপা porta hepatis, segment-এর কেন্দ্র আর scan-এর coeliac trunk, common hepatic artery, SMV, splenic vein, IVC থেকে আঁকা';
const SP=M.segPct;
const PARTS={
 1:{c:'#b5533c',t:'Right lobe (anatomical)',b:'Liver-এর ৫/৬ ভাগ',d:`Falciform ligament (সামনে-উপরে) আর ligamentum teres ও venosum-এর fissure (নিচে-পেছনে) দিয়ে left lobe থেকে আলাদা; caudate ও quadrate lobe এর অংশ। ${DT('207')}`,l:[`এই স্ক্যানে আয়তনের ${M.lobePct.R}%`]},
 2:{c:'#e07a5f',t:'Left lobe (anatomical)',b:'Liver-এর ১/৬ ভাগ',d:`Left hypochondrium পর্যন্ত (left lateral plane); নিচে gastric impression, পেছনে oesophageal groove। ${DT('202, 207')}`,l:[`এই স্ক্যানে ${M.lobePct.L}% (falciform plane এমনভাবে বসানো যাতে Datta-র ১/৬ মেলে)`]},
 3:{c:'#6d597a',t:'Caudate lobe',b:'Posterior surface-এ, segment I',d:`ডানে IVC groove, বাঁয়ে fissure for ligamentum venosum, উপরে postero-superior border, নিচে porta hepatis। নিচে caudate process (ডানে, epiploic foramen-এর ছাদ) আর papillary process (বাঁয়ে, coeliac artery-র সামনে)। একমাত্র অংশ যা lesser sac-এর peritoneum-এ ঢাকা। পেছনে upper recess of lesser sac, right crus, T10–T12। ${DT('204, 206')}`,l:[PLN]},
 4:{c:'#e9c46a',t:'Quadrate lobe',b:'Inferior surface-এ, segment IV-এর নিচের অংশ',d:`ডানে gall bladder fossa, বাঁয়ে fissure for ligamentum teres, পেছনে porta hepatis, সামনে inferior border। ওপর দিয়ে pyloric part আর duodenum-এর first part, lesser omentum-এর right free margin, stomach খালি থাকলে transverse colon। ${DT('205')}`,l:[PLN]}
};
const REG={
 1:{c:'#d4a373',t:'Diaphragmatic surface (peritoneum)',b:'Superior, anterior, right lateral',d:`Diaphragm-এর তলায় ঢালাই করা; উপরে diaphragm দিয়ে আলাদা lung-এর base, pleura আর মাঝে heart (cardiac impression)। Right lateral surface-এর পাশে ৭–১১ নম্বর rib; lung ৮ম rib, pleura ১০ম rib পর্যন্ত (mid-axillary line)। Needle biopsy: ৯ম বা ১০ম intercostal space, mid-axillary line, জোরে শ্বাস ছেড়ে। ${DT('203')}`},
 2:{c:'#e9c8a4',t:'Visceral (inferior) surface (peritoneum)',b:'',d:`নিচে, পেছনে, বাঁয়ে মুখ; sharp inferior border দিয়ে সামনের পৃষ্ঠ থেকে আলাদা। ${DT('205')}`},
 3:{c:'#9c6644',t:'Bare area',b:'Posterior surface-এ, peritoneum নেই',d:`সবচেয়ে বড় non-peritoneal এলাকা, ত্রিকোণ: base IVC groove, apex right triangular ligament, উপরে-নিচে coronary ligament-এর দুই স্তর। Diaphragm-এর সাথে loose areolar tissue (right inferior phrenic artery-র শাখা, portal-systemic যোগাযোগ)। নিচের-ভেতরের কোণে right suprarenal gland। ${DT('204, 209')}`,l:[SCAN+': posterior surface-এর diaphragm-ছোঁয়া অংশ, IVC-র ডানে, kidney-র উপরে']},
 4:{c:'#4a78e0',t:'Groove for IVC',b:'Non-peritoneal',d:`খাড়া খাঁজ; তলায় hepatic vein খোলে (valve নেই): উপরের দল right, intermediate, left; নিচের দল ছোট vein। Hepatic vein-এর এই খোলা liver-কে জায়গায় রাখার প্রধান কারণ। কখনো pons hepatis খাঁজকে সুড়ঙ্গ বানায়। ${DT('202, 204')}`,l:[`এই স্ক্যানে খাঁজের দৈর্ঘ্য ${M.ivcGroove} সেমি`]},
 5:{c:'#f77f00',t:'Gastric impression',b:'Left lobe-এর নিচে',d:`Stomach-এর fundus ও body-র antero-superior পৃষ্ঠ, lesser curvature-এর কাছে। ${DT('205')}`},
 6:{c:'#d79a8e',t:'Groove for oesophagus',b:'',d:`Abdominal oesophagus-এর সামনের পৃষ্ঠ আর anterior gastric nerve। ${DT('205')}`},
 7:{c:'#c9a227',t:'Duodenal impression',b:'',d:`Gall bladder-এর neck-এর ডানে; superior duodenal flexure। ${DT('206')}`},
 9:{c:'#9cc5a1',t:'Colic impression',b:'',d:`Gall bladder-এর body-র ডানে, inferior border পর্যন্ত; right colic flexure। ${DT('206')}`},
 10:{c:'#b0413e',t:'Renal impression',b:'',d:`Colic impression-এর উপরে-পেছনে, bare area-র নিচের সীমা পর্যন্ত; right kidney-র উপরের অংশ। মাঝে hepato-renal pouch (of Morison)। ${DT('206')}`},
 11:{c:'#f2c14e',t:'Suprarenal impression',b:'',d:`Bare area-র নিচের-ভেতরের কোণে; right suprarenal gland। ${DT('204, 206')}`},
 12:{c:'#5f9e4a',t:'Fossa for gall bladder',b:'Non-peritoneal',d:`Cystic notch থেকে porta hepatis-এর ডান মাথা পর্যন্ত; gall bladder-এর body ও neck, মাঝে cystic artery-র deep branch ও vein। ${DT('206')}`},
 13:{c:'#8e2a23',t:'Anterior abdominal wall / xiphoid',b:'Anterior surface-এর intermediate অংশ',d:`Infra-sternal এলাকায় anterior abdominal wall আর xiphoid process। ${DT('204')}`},
 14:{c:'#5a189a',t:'Porta hepatis',b:'আনুভূমিক non-peritoneal fissure',d:`Liver-এর দরজা: সামনে quadrate lobe, পেছনে caudate process। সামনে থেকে পেছনে: right ও left hepatic duct, hepatic artery-র right ও left branch, portal vein-এর right ও left division। দুই ঠোঁটে lesser omentum-এর দুই স্তর। Hepatic vein এখান দিয়ে যায় না, তাই আসল দরজা নয়। ${DT('205')}`,l:['স্কিম্যাটিক ফিতা: মাপা porta-র বিন্দু ঘিরে']},
 15:{c:'#ff8fab',t:'Fissure for ligamentum teres',b:'Non-peritoneal তলা',d:`Inferior border-এর notch থেকে porta-র বাঁ মাথা; ভেতরে ligamentum teres (obliterated left umbilical vein)। ${DT('205')}`,l:[PLN]},
 16:{c:'#cdb4db',t:'Fissure for ligamentum venosum',b:'Non-peritoneal তলা',d:`গভীর খাড়া ফাটল; তলায় ligamentum venosum (ductus venosus) আর lesser omentum (hepato-gastric অংশ); পেছনের দেয়াল = caudate lobe-এর সামনের পৃষ্ঠ। চার স্তর peritoneum। ${DT('204–205')}`,l:[PLN]},
 17:{c:'#e6c27a',t:'Tuber omentale',b:'',d:`Gastric impression আর venosum fissure-এর নিচের মাথার মাঝে উঁচু অংশ; lesser omentum ছোঁয়, নিচে-পেছনে pancreas-এর tuber omentale-এর দিকে (মাঝে lesser sac)। ${DT('205')}`}
};
const TERR={
 1:{c:'#6d597a',t:'Segment I (caudate)',d:`IVC-র পেছনে-ডানে; নিচের ছোট hepatic vein দিয়ে সরাসরি IVC-তে। দুই দিকের portal ও hepatic artery পায়। ${DT('207')}`,l:[`আয়তনের ${SP[1]}%`,PLN]},
 2:{c:'#e76f51',t:'Segment II',d:`Left lateral sector, portal vein-এর উপরে; left hepatic vein। ${DT('207')}`,l:[`আয়তনের ${SP[2]}%`,PLN]},
 3:{c:'#f4a261',t:'Segment III',d:`Left lateral sector, portal vein-এর নিচে; left hepatic vein। ${DT('207')}`,l:[`আয়তনের ${SP[3]}%`,PLN]},
 4:{c:'#e9c46a',t:'Segment IV',d:`Left lobe-এর medial sector (falciform আর Cantlie line-এর মাঝে); নিচের অংশ quadrate lobe। Middle আর left hepatic vein। ${DT('207')}`,l:[`আয়তনের ${SP[4]}%`,PLN]},
 5:{c:'#2a9d8f',t:'Segment V',d:`Right lobe-এর anterior sector, portal vein-এর নিচে; right ও middle hepatic vein। ${DT('207')}`,l:[`আয়তনের ${SP[5]}%`,PLN]},
 6:{c:'#264653',t:'Segment VI',d:`Posterior sector, নিচে; right hepatic vein। ${DT('207')}`,l:[`আয়তনের ${SP[6]}%`,PLN]},
 7:{c:'#457b9d',t:'Segment VII',d:`Posterior sector, উপরে; right hepatic vein। ${DT('207')}`,l:[`আয়তনের ${SP[7]}%`,PLN]},
 8:{c:'#8ab17d',t:'Segment VIII',d:`Anterior sector, উপরে; right ও middle hepatic vein। ${DT('207')}`,l:[`আয়তনের ${SP[8]}%`,PLN]}
};
const CH={
 surf:{1:{c:'#f4d58d',t:'Superior surface',d:`দুই পাশে উত্তল, মাঝে cardiac impression; falciform-এর দুই স্তর ফাঁক হওয়া ছোট ত্রিকোণ ছাড়া peritoneum। উপরে diaphragm, তার উপরে lung, pleura আর heart। ${DT('203')}`},
       2:{c:'#f28482',t:'Anterior surface',d:`ত্রিকোণ; falciform ligament দিয়ে ডান-বাঁ ভাগ। ডান অংশ right costal margin-এর নিচে (৬–১০ rib), বাঁ অংশ left ৭–৮ costal cartilage, মাঝে xiphoid ও anterior abdominal wall। ${DT('203–204')}`},
       3:{c:'#84a59d',t:'Right lateral surface',d:`চারদিকে উত্তল; ৭–১১ rib, মাঝে diaphragm, lung (উপরের ১/৩), pleural recess (মাঝের ১/৩)। ${DT('203')}`},
       4:{c:'#9c6644',t:'Posterior surface',d:`মাঝে vertebral column-এর জন্য খাঁজ; ডান থেকে বাঁয়ে bare area, IVC groove, caudate lobe, venosum fissure, oesophageal groove। ${DT('204–205')}`},
       5:{c:'#bde0fe',t:'Inferior (visceral) surface',d:`বাঁ থেকে ডানে gastric impression, tuber omentale, teres fissure, quadrate lobe, porta hepatis, caudate ও papillary process, gall bladder fossa, duodenal, colic, renal impression। ${DT('205–206')}`}},
 func:{1:{c:'#2a9d8f',t:'Physiological right lobe',d:`Cholecysto-vena caval line-এর ডানে (gall bladder fossa থেকে IVC groove; সামনে falciform-এর একটু ডানে)। Right hepatic artery, right portal vein, right hepatic duct; segment V–VIII। ${DT('207')}`,l:[`এই স্ক্যানে আয়তনের ${100-M.physL}%`]},
       2:{c:'#e76f51',t:'Physiological left lobe',d:`Line-এর বাঁয়ে; left hepatic artery, left portal vein, left hepatic duct; segment I–IV (caudate দুই দিকের রক্ত পায়)। ${DT('207')}`,l:[`এই স্ক্যানে আয়তনের ${M.physL}%`]}},
 lymph:{1:{c:'#70e000',t:'Supra-diaphragmatic node (IVC বরাবর)',d:`Posterior surface আর পাশের superior ও right lateral surface-এর বেশিরভাগ superficial lymph; deep lymph hepatic vein বরাবর। ${DT('211')}`},
        2:{c:'#38b000',t:'Hepatic node (porta hepatis)',d:`Inferior surface আর পাশের anterior surface; deep lymph portal vein বরাবর। ${DT('211')}`},
        3:{c:'#ccff33',t:'Coeliac node',d:`Right lobe-এর উত্তল পৃষ্ঠের কিছু। ${DT('211')}`},
        4:{c:'#9ef01a',t:'Paracardiac node',d:`Left lobe-এর posterior surface-এর কিছু। ${DT('211')}`}}
};
const ORG=(t,d='')=>({t,b:'',d});
const STR={
 liver:ORG('Liver'),
 aorta:{t:'Abdominal aorta',b:'',d:'T12-এ coeliac trunk।',l:['স্ক্যান থেকে']},
 aCT:{t:'Coeliac trunk',b:'Origin: abdominal aorta',d:'Left gastric, splenic, common hepatic।',l:['স্ক্যান থেকে']},
 aCHA:{t:'Common hepatic artery',b:'Origin: coeliac trunk',d:'ডানে গিয়ে gastro-duodenal দিয়ে proper hepatic হয়।',l:['স্ক্যান থেকে']},
 aGDA:{t:'Gastro-duodenal artery',b:'Origin: common hepatic artery',d:'Duodenum-এর first part-এর পেছন দিয়ে নামে।',l:[SCHV]},
 aPH:{t:'Proper hepatic artery',b:'Origin: common hepatic artery',d:`Lesser omentum-এর right free margin-এ bile duct-এর বাঁয়ে, portal vein-এর সামনে উঠে porta-য় right ও left branch। Liver-এর ২৫–৩৩% পুষ্টি, ~৩০০ মিলি/মিনিট, চাপ ~১০০ mm Hg। ${DT('209, 211')}`,l:[SCHV]},
 aRG:{t:'Right gastric artery',b:'Origin: proper hepatic artery',d:'Stomach-এর lesser curvature-এ।',l:[SCHV]},
 aRH:{t:'Right hepatic artery',b:'Origin: proper hepatic artery',d:'Physiological right lobe; cystic artery দেয়।',l:[SCHV]},
 aLH:{t:'Left hepatic artery',b:'Origin: proper hepatic artery',d:'Physiological left lobe।',l:[SCHV]},
 aCY:{t:'Cystic artery',b:'Origin: right hepatic artery',d:'Gall bladder।',l:[SCHV]},
 vSMV:{t:'Superior mesenteric vein',b:'',d:'Pancreas-এর neck-এর পেছনে splenic vein-এর সাথে মিলে portal vein।',l:['স্ক্যান থেকে']},
 vSPL:{t:'Splenic vein',b:'',d:'Portal vein গঠনে।',l:['স্ক্যান থেকে']},
 vPV:{t:'Portal vein',b:'SMV + splenic vein',d:`Lesser omentum-এর free margin-এ উঠে porta-য় right ও left division। Liver-এর ৬৬–৭৫% পুষ্টি (হজম হওয়া খাদ্য), প্রতি মিনিটে ~১২০০ মিলি, চাপ ৮–১০ mm Hg। Cirrhosis-এ portal hypertension। ${DT('211')}`,l:[SCHV]},
 vRPV:{t:'Right division of portal vein',b:'Origin: portal vein',d:'Physiological right lobe।',l:[SCHV]},
 vLPV:{t:'Left division of portal vein',b:'Origin: portal vein',d:'Transverse অংশ পেরিয়ে umbilical অংশ; এখানে ligamentum teres আর ligamentum venosum লাগে।',l:[SCHV]},
 vRHV:{t:'Right hepatic vein',b:'Drain: IVC',d:'Segment V, VI, VII, VIII; anterior আর posterior sector-এর মাঝে।',l:[SCHV]},
 vMHV:{t:'Middle hepatic vein',b:'Drain: IVC',d:'Segment IV, V, VIII; physiological right আর left lobe-এর মাঝে (Cantlie line)।',l:[SCHV]},
 vLHV:{t:'Left hepatic vein',b:'Drain: IVC',d:'Segment II, III, IV।',l:[SCHV]},
 hvOpen:{t:'Hepatic vein-এর IVC-তে খোলার জায়গা',b:'',d:REG[4].d,l:['স্কিম্যাটিক']},
 ligTeres:{t:'Ligamentum teres hepatis',b:'Obliterated left umbilical vein',d:`Umbilicus থেকে falciform ligament-এর free margin বরাবর, teres fissure দিয়ে portal vein-এর left branch পর্যন্ত। Foetus-এ placenta থেকে oxygenated রক্ত আনত। ${DT('209')}`,l:['স্কিম্যাটিক']},
 ligVen:{t:'Ligamentum venosum',b:'Obliterated ductus venosus',d:`Portal vein-এর left branch থেকে left hepatic vein বা IVC; foetus-এ umbilical vein-এর রক্ত liver এড়িয়ে IVC-তে পাঠাত। ${DT('209')}`,l:['স্কিম্যাটিক']},
 falciform:{t:'Falciform ligament',b:'কাস্তে-আকৃতি দুই স্তর',d:`Liver-কে diaphragm আর umbilicus পর্যন্ত anterior abdominal wall-এ যোগ করে; free margin-এ ligamentum teres, para-umbilical vein আর accessory portal system of Sappey। ${DT('208–209')}`,l:['স্কিম্যাটিক পর্দা: falciform plane-এর রেখা থেকে']},
 corUp:{t:'Coronary ligament: upper layer',b:'',d:`Diaphragm থেকে liver-এ (parieto-visceral); বাঁয়ে falciform-এর right layer। ${DT('209')}`,l:['স্কিম্যাটিক: মাপা bare area-র উপরের সীমা']},
 corLo:{t:'Coronary ligament: lower layer (hepato-renal ligament)',b:'',d:`Liver থেকে right kidney-র উপরের মাথায়; বাঁয়ে caudate lobe-এর ডান কিনারার peritoneum। ${DT('209')}`,l:['স্কিম্যাটিক: bare area-র নিচের সীমা']},
 triR:{t:'Right triangular ligament',b:'Bare area-র apex',d:`Right lateral surface থেকে diaphragm; coronary-র দুই স্তর এখানে মেলে। ${DT('209')}`},
 triL:{t:'Left triangular ligament',b:'',d:`Left lobe-এর উপরের পৃষ্ঠ থেকে diaphragm; abdominal oesophagus-এর সামনে ঝোলে। ${DT('209')}`},
 bare:{t:'Bare area',b:'',d:REG[3].d},
 lesserOm:{t:'Lesser omentum',b:'',d:`Liver থেকে stomach-এর lesser curvature আর duodenum-এর প্রথম ২.৫ সেমি; liver-এ "J"-আকৃতি লাগা: খাড়া অংশ venosum fissure-এর তলায়, আনুভূমিক অংশ porta-র দুই ঠোঁটে। Right free margin-এ portal vein, bile duct, hepatic artery। ${DT('209')}`,l:['স্কিম্যাটিক পর্দা']},
 epiFor:{t:'Epiploic foramen (of Winslow)',b:'Lesser sac-এর মুখ',d:`সামনে lesser omentum-এর right free margin, পেছনে IVC, ছাদ caudate process, মেঝে duodenum-এর first part আর hepatic artery। Caudate process-এর নিচে আঙুল রাখলে এর জায়গা। ${DT('205–206')}`,l:['জায়গা স্কিম্যাটিক']},
 porta:{t:'Porta hepatis',b:'',d:REG[14].d,l:[`এই স্ক্যানে ${M.porta}-এর লেভেলে`,'Gall bladder-এর neck আর IVC থেকে অনুমান করা বিন্দু']},
 infBorder:{t:'Inferior border: interlobar notch',b:'',d:`তীক্ষ্ণ নিচের কিনারা; একটু ডানে-মাঝে notch-এ ligamentum teres, তার ~৫ সেমি ডানে cystic notch-এ gall bladder-এর fundus। ${DT('206')}`},
 dRH:{t:'Right hepatic duct',b:'',d:'Physiological right lobe-এর bile।',l:['স্কিম্যাটিক']},dLH:{t:'Left hepatic duct',b:'',d:'Physiological left lobe-এর bile।',l:['স্কিম্যাটিক']},
 dCHD:{t:'Common hepatic duct',b:'',d:'Right + left hepatic duct; cystic duct-এর সাথে মিলে bile duct।',l:['স্কিম্যাটিক']},
 dCY:{t:'Cystic duct',b:'',d:'Gall bladder-এর neck থেকে।',l:['স্কিম্যাটিক']},
 dBD:{t:'Bile duct',b:'',d:`Duodenum-এর first part-এর পেছন দিয়ে, pancreas-এর head-এর পেছনে, second part-এ ampulla of Vater (sphincter of Oddi)। দিনে ৫০০–১০০০ মিলি bile। ${DT('211')}`,l:['স্কিম্যাটিক']},
 lnHep:ORG('Hepatic lymph nodes',CH.lymph[2].d),lnCoel:ORG('Coeliac lymph nodes',CH.lymph[3].d),lnSupra:ORG('Supra-diaphragmatic lymph nodes',CH.lymph[1].d),lnPara:ORG('Paracardiac lymph nodes',CH.lymph[4].d),
 gb:ORG('Gall bladder'),ivc:ORG('Inferior vena cava','Liver-এর পেছনে groove-এ; hepatic vein এখানে।'),stomach:ORG('Stomach'),duo:ORG('Duodenum'),colon:ORG('Colon'),eso:ORG('Oesophagus'),
 adrR:ORG('Right suprarenal gland'),kidR:ORG('Right kidney'),panc:ORG('Pancreas'),spleen:ORG('Spleen'),dia:ORG('Diaphragm'),heart:ORG('Heart'),splA:ORG('Splenic artery'),lga:ORG('Left gastric artery')
};
for(let k=1;k<=8;k++){STR['aS'+k]={t:`Segment ${['I','II','III','IV','V','VI','VII','VIII'][k-1]}-এর artery`,b:`Origin: ${k>=5?'right':k===1?'proper':'left'} hepatic artery`,d:TERR[k].d,l:[SCHV]};STR['vP'+k]={t:`Segment ${['I','II','III','IV','V','VI','VII','VIII'][k-1]}-এর portal branch`,b:`Origin: ${k>=5?'right':'left'} division of portal vein`,d:TERR[k].d,l:[SCHV]}}
function lmInfo(id){
 let m=id.match(/^r~(\d+)$/);if(m){const o=REG[m[1]];return {inf:{...o,l:o.l||[SCAN,'Surface-এর বাইরের দিকে সোজা গেলে প্রথম যে organ']},lab:o.t,kind:'lm',type:+m[1]>=14||+m[1]===4||+m[1]===12?'groove':'surf',quiz:true,quizName:o.t,show:['feat','featP']}}
 m=id.match(/^p~(\d+)$/);if(m){const o=PARTS[m[1]];return {inf:o,lab:o.t,kind:'lm',type:'part',quiz:true,quizName:o.t,show:'lobes'}}
 m=id.match(/^s~(\d+)$/);if(m){const o=TERR[m[1]];return {inf:{...o,b:''},lab:o.t,kind:'lm',type:'num',quiz:true,quizName:o.t,show:'seg'}}
 if(STR[id]){const o=STR[id];
  const ty=/^a[A-Z]/.test(id)||id==='aorta'?'art':/^v[A-Z]/.test(id)||id==='hvOpen'?'ven':id.startsWith('ln')?'node':id.startsWith('d')?'groove':id==='epiFor'?'open':'elev';
  const sh=id.startsWith('ln')?'lymph':id.startsWith('d')?'duct':/^(lig|fal|cor|tri|lesser|epi)/.test(id)?'peri':id==='bare'?['feat','peri']:id==='porta'?['lobes','feat','blood']:id==='infBorder'?'lobes':'blood';
  return {inf:o,lab:o.t,kind:'lm',type:ty,quiz:true,quizName:o.t,show:sh}}
 return {inf:{t:id,b:'',d:''},lab:id,kind:'lm',type:'part',quiz:false,show:'none'};
}
const STYLE={art:['#e0443e',1],vein:['#4361ee',1],duct:['#2a9d8f',1],lig:['#cdb4db',1],fold:['#ffd59e',.5],lymph:['#70e000',1],gb:['#5f9e4a',.95],stomach:['#e8a87c',1],duo:['#c9a227',1],
 colon:['#9cc5a1',1],eso:['#d79a8e',1],adrenal:['#f2c14e',1],kidney:['#b0413e',1],panc:['#e6c27a',1],spleen:['#7b2d26',1],heart:['#c1121f',.9],artery:['#e0443e',1]};
const VIEWS={ant:[0,.1,1],post:[0,.1,-1],sup:[0,1,.15],vis:[0,-1,-.55],rlat:[-1,.05,.0001],llat:[1,.05,.0001],aobl:[-.5,-.35,1]};
const CUTS={
 tr:{t:'Transverse (porta-র লেভেলে)',n:[0,-1,0],o:-M.cut.z,view:[[0,1,.15],380],card:{t:'Transverse কাটা',b:'উপরের অংশ সরানো',d:'ভেতরে segment-এর রং আর portal ও hepatic vein।'}}};
const B={id:'liver',startMode:'lobes',PARTS,REG,TERR,CH,STR,STYLE,views:VIEWS,target:[0,0,0],dist:520,cuts:CUTS,minDist:60,maxDist:1300,innerP:false,
 baseColor:'#9c4a3a',boneRough:.45,cutCap:'#7a3326',boneLook:{f:.25,b:.25,m:.18,tr:.25,cc:.6,sh:.25},peelBone:false,partLabel:'Lobe',regLabel:'Feature',terrLabel:'Segment',
 MK:[['part','Lobe'],['num','Segment'],['surf','Impression'],['groove','Fissure, groove, duct'],['elev','Ligament, landmark'],['open','Foramen'],['art','Artery'],['ven','Vein'],['node','Lymph node']],
 mkNote:'বিন্দুতে বা liver-এর গায়ে ট্যাপ করলে নাম আসে। পাশের organ দুইবার ট্যাপে (বা চেপে ধরে) সরান।',
 modes:{
  lobes:{paint:'parts',layers:{},view:['vis',520],card:{t:'Lobe (anatomical)',b:'Right, left, caudate, quadrate',d:`শরীরের সবচেয়ে বড় gland (exocrine: bile; endocrine: glucose, plasma protein, heparin)। Wedge-আকৃতি, চওড়া base ডানে; right hypochondrium, epigastrium-এর উপরের অংশ আর left lateral plane পর্যন্ত left hypochondrium। ওজন পুরুষে ১.৪–১.৮ কেজি, মহিলায় ১.২–১.৪ কেজি (শরীরের ১/৩৬)। নিচের দিকে "H" আকৃতির non-peritoneal fissure: ডান বাহু IVC groove ও gall bladder fossa, বাঁ বাহু venosum ও teres fissure, মাঝের দণ্ড porta hepatis। ${DT('202, 207–208')}`,l:[`এই স্ক্যানে আয়তন ${M.vol} মিলি (~${(M.vol*1.05/1000).toFixed(2)} কেজি), ${M.size.tr} × ${M.size.ap} × ${M.size.h} সেমি; উপরে ${M.top}, নিচে ${M.low}`]}},
  surf:{paint:'ch',chan:'surf',chLabel:'Surface',view:['aobl',520],card:{t:'পাঁচ surface, তিন border',b:'Superior, anterior, right lateral, posterior, inferior',d:`প্রথম তিনটা সীমানা ছাড়াই মিশে যায়। Borders: inferior (তীক্ষ্ণ), postero-superior, postero-inferior। ${DT('202, 206–207')}`,l:['Surface: normal-এর দিক থেকে']}},
  feat:{paint:'reg',layers:{},view:['vis',520],card:{t:'Visceral surface-এর feature',b:'রঙ = কী ছোঁয় বা কী খাঁজ',d:CH.surf[5].d,l:[SCAN,'Organ দেখতে লেয়ার চালু করুন']}},
  featP:{paint:'reg',layers:{},view:['post',520],card:{t:'Posterior surface',b:'Bare area, IVC groove, caudate',d:CH.surf[4].d,l:[SCAN]}},
  seg:{paint:'terr',layers:{},view:['ant',520],card:{t:'Couinaud segment',b:'আটটা, portal ও hepatic vein অনুযায়ী',d:`প্রতিটা segment-এ hepatic artery, portal vein আর bile duct-এর একটা প্রধান শাখা। I = caudate; II–IV left lobe-এ, V–VIII right lobe-এ (VI, VII posterior sector; V, VIII anterior sector)। Portal vein-এর উপরে VII, VIII, IV, II; নিচে VI, V, IV, III। কম vessel ছুঁয়ে segment কেটে বাদ দেওয়া যায়; কয়েক মাসে liver আবার আগের আকারে। ${DT('207–208')}`,l:[PLN,'Segment-এ ট্যাপ করলে আয়তনের % দেখায়']}},
  func:{paint:'ch',chan:'func',chLabel:'Physiological lobe',view:['ant',520],card:{t:'Physiological lobe',b:'Cholecysto-vena caval line',d:CH.func[1].d+' '+CH.func[2].d,l:[PLN]}},
  peri:{paint:'parts',layers:{lig:1,peri:1},view:['aobl',540],card:{t:'Peritoneum ও ligament',b:'পাঁচটা peritoneal fold, দুটো আসল ligament',d:`Peritoneal: falciform, coronary, right triangular, left triangular, lesser omentum। আসল: ligamentum teres, ligamentum venosum। Liver জায়গায় থাকে মূলত hepatic vein-এর IVC-তে খোলা আর intra-abdominal pressure-এ; ligament সবচেয়ে কম গুরুত্বপূর্ণ। Hepato-renal pouch (of Morison): upper abdomen-এর সবচেয়ে নিচু জায়গা, এখানে তরল জমে। ${DT('202, 208–209')}`,l:['Ligament ও fold স্কিম্যাটিক']}},
  blood:{paint:'terr',layers:{art:1,vein:1},boneOp:.45,view:['ant',560],card:{t:'Artery, portal vein, hepatic vein',b:'দ্বৈত রক্ত সরবরাহ',d:`Aorta → coeliac trunk → common hepatic → proper hepatic → right ও left hepatic → segment। Portal vein (SMV + splenic vein) → right ও left division → segment। দুই রক্ত sinusoid-এ মেশে, central vein → hepatic vein → IVC। মোট ~১৫০০ মিলি/মিনিট। ${DT('211')}`,l:[SCHV,'Liver স্বচ্ছ; প্রতিটা vessel-এ ট্যাপ করলে origin; সব জোড়া ০ মিমি']}},
  duct:{paint:'func',layers:{duct:1,gb:1},boneOp:.5,view:['vis',460],card:{t:'Bile duct',b:'Hepatic duct → common hepatic → bile duct',d:STR.dBD.d,l:['স্কিম্যাটিক; gall bladder page-এ বিস্তারিত']}},
  lymph:{paint:'ch',chan:'lymph',chLabel:'Lymph',layers:{lymph:1},view:['aobl',540],card:{t:'Lymph drainage',b:'Superficial ও deep',d:`Lymph protein-সমৃদ্ধ; portal canal-এর চারপাশে (space of Mall) শুরু। ${DT('211')}`,l:['Zone আর node স্কিম্যাটিক']}},
  inside:{paint:'terr',layers:{vein:1,art:1},cuts:['tr'],markers:true,clipLayers:[],view:null,card:CUTS.tr.card},
  quiz:{paint:'parts'}
 },relLegend:[],relLabels:[],muscleLabels:[],mkLift:2};
B.modes.duct.paint='ch';B.modes.duct.chan='func';B.modes.duct.chLabel='Physiological lobe';
B.lmInfo=lmInfo;window.BONE=B;
}
