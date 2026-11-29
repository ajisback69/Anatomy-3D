/* Gall bladder ও extra-hepatic biliary apparatus: লেখা ও কনফিগারেশন। রেফারেন্স: A.K. Datta, Essentials of Human Anatomy, Part-I, The Alimentary System: Biliary apparatus, পৃ. 214–219।
   PARTS = fundus, body, neck; REG = সম্পর্ক; TERR = cystic artery-র superficial/deep branch; CH.peri। medical term সবসময় English। */
{
const D=window.DATA,M=D.meas;
const SCAN='স্ক্যান থেকে মাপা';const DT=p=>`Datta I, পৃ. ${p}`;
const SCHD='স্কিম্যাটিক পথ: স্ক্যানে duct নেই (main pancreatic duct ছাড়া); মাপা porta hepatis, duodenum, pancreas-এর head আর pancreatic duct-এর মাথা ধরে আঁকা';
const SCHV='স্কিম্যাটিক পথ: শুরু scan-এর aorta, coeliac trunk, common hepatic artery, SMA থেকে';
const BP=M.bdParts;
const PARTS={
 1:{c:'#7fb069',t:'Fundus',b:'নিচের ফোলা মুক্ত মাথা',d:`Liver-এর inferior border-এর নিচে বেরিয়ে নিচে-সামনে-ডানে, anterior abdominal wall-এর সাথে ৩০° কোণে; চারদিকে peritoneum। সামনে anterior abdominal wall: right ৯ম costal cartilage-এর tip-এর নিচে, rectus-এর lateral border আর costal margin-এর ছেদে। পেছনে transverse colon। ${DT('216')}`,l:[`এই স্ক্যানে fundus ${M.fundusLv}-এর লেভেলে`]},
 2:{c:'#5f9e4a',t:'Body',b:'Fundus থেকে neck, উপরে-পেছনে-বাঁয়ে',d:`উপরের পৃষ্ঠ non-peritoneal, liver-এর fossa-য় (মাঝে loose areolar tissue, cystic artery-র deep branch ও vein); নিচের পৃষ্ঠ আর পাশ peritoneum-এ ঢাকা। নিচে transverse colon আর duodenum-এর first part; ডানে right colic flexure আর superior duodenal flexure; বাঁয়ে stomach-এর pyloric part। ${DT('216')}`},
 3:{c:'#386641',t:'Neck',b:'"S" আকৃতির বাঁক',d:`প্রথমে উপরে-সামনে, তারপর হঠাৎ নিচে-পেছনে বেঁকে সরু খাঁজ পেরিয়ে cystic duct। উপরে liver (মাঝে cystic artery ভাগ হওয়ার আগে), নিচে duodenum-এর first part। Hartmann's pouch কখনো এখান থেকে duodenum-এর দিকে। ${DT('216')}`}
};
const REG={
 1:{c:'#bde0fe',t:'Peritoneal পৃষ্ঠ (মুক্ত)',b:'',d:'Peritoneal cavity-র দিকে।'},
 3:{c:'#9c4a3a',t:'Liver (gall bladder fossa)',b:'',d:`Right lobe-এর নিচের পৃষ্ঠের non-peritoneal fossa; porta hepatis-এর ডান মাথা থেকে inferior border-এর cystic notch পর্যন্ত। ${DT('206, 215')}`},
 4:{c:'#c9a227',t:'Duodenum',b:'',d:`Body আর neck-এর নিচে first part, ডানে superior duodenal flexure। ${DT('216')}`},
 5:{c:'#9cc5a1',t:'Transverse colon / right colic flexure',b:'',d:`Fundus-এর পেছনে, body-র নিচে, ডানে right colic flexure। ${DT('216')}`},
 6:{c:'#e8a87c',t:'Stomach (pyloric part)',b:'',d:`Body-র বাঁয়ে। ${DT('216')}`},
 7:{c:'#8e2a23',t:'Anterior abdominal wall',b:'',d:`Fundus-এর সামনে। ${DT('216')}`}
};
const TERR={
 1:{c:'#ff006e',t:'Cystic artery: superficial branch',d:`Peritoneum-এ ঢাকা নিচের পৃষ্ঠ। ${DT('217')}`},
 2:{c:'#9d0208',t:'Cystic artery: deep branch',d:`Non-peritoneal উপরের পৃষ্ঠ (liver-এর fossa-র দিকে)। ${DT('217')}`}
};
const CH={peri:{1:{c:'#bde0fe',t:'Peritoneum',d:`Fundus চারদিকে, body ও neck-এর নিচের পৃষ্ঠ আর পাশ। ${DT('216–217')}`},
 2:{c:'#9c6644',t:'Non-peritoneal (fossa)',d:`Body ও neck-এর উপরের পৃষ্ঠ liver-এর গায়ে। কখনো mesentery দিয়ে ঝোলে (floating gall bladder), কখনো liver-এর ভেতরে। ${DT('216–217')}`,l:[`এই স্ক্যানে পৃষ্ঠের ${M.fossaPct}% liver-এর গায়ে`]}}};
const ORG=(t,d='')=>({t,b:'',d});
const STR={
 gallbladder:{t:'Gall bladder',b:'নাশপাতি আকৃতির, slate blue',d:`দৈর্ঘ্য ৭–১০ সেমি, প্রস্থ ৩ সেমি, ধারণক্ষমতা ৩০–৫০ মিলি। Bile জমায় আর ১০ গুণ ঘন করে, alkalinity কমায়, duct-এর চাপ সমান রাখে; চর্বিযুক্ত খাবারে cholecystokinin-এ সংকোচন, sphincter of Oddi শিথিল। অপরিহার্য নয়। ${DT('215–217')}`,l:[`এই স্ক্যানে দৈর্ঘ্য ${M.len} সেমি, প্রস্থ ${M.breadth} সেমি, আয়তন ${M.vol} মিলি (স্ক্যানের gall bladder সংকুচিত)`]},
 dRH:{t:'Right hepatic duct',b:'',d:`Physiological right lobe-এর bile। ${DT('215')}`,l:[SCHD]},dLH:{t:'Left hepatic duct',b:'',d:`Physiological left lobe-এর bile। ${DT('215')}`,l:[SCHD]},
 dCHD:{t:'Common hepatic duct',b:'~৩ সেমি, ব্যাস ৪ মিমি',d:`Porta hepatis-এর ডান মাথার কাছে right + left hepatic duct; lesser omentum-এর right free margin-এ নামে। পেছনে portal vein (কখনো right hepatic artery), বাঁয়ে hepatic artery, নিচে-ডানে cystic duct। ${DT('215')}`,l:[`এই স্ক্যানে ${M.chd} সেমি`,SCHD]},
 dCY:{t:'Cystic duct',b:'৩–৪ সেমি, ব্যাস ২ মিমি',d:`Neck থেকে নিচে-পেছনে-বাঁয়ে গিয়ে common hepatic duct-এর ডান দিকে তীক্ষ্ণ কোণে মেশে। ভেতরে ৫–১২টা spiral valve of Heister। Variation: common hepatic-এর সমান্তরালে চলে নিচে মেশা, সামনে বা পেছন দিয়ে বাঁ দিকে মেশা, accessory cystic duct, cystic duct না থাকা। ${DT('218')}`,l:[`এই স্ক্যানে ${M.cy} সেমি`,SCHD]},
 heister:{t:'Spiral valves of Heister',b:'',d:`৫–১২টা অর্ধচন্দ্র ভাঁজ cystic duct-এর lumen খোলা রাখে; শুধু primate আর মানুষে। ${DT('218')}`,l:['স্কিম্যাটিক']},
 dBD1:{t:'Bile duct: supra-duodenal part',b:'',d:`Lesser omentum-এর free margin-এ, epiploic foramen-এর সামনে; পেছনে portal vein, বাঁয়ে hepatic artery। ${DT('218')}`,l:[`এই স্ক্যানে ${BP[0]} সেমি`,SCHD]},
 dBD2:{t:'Bile duct: retro-duodenal part',b:'',d:`Duodenum-এর first part-এর পেছনে; বাঁয়ে gastro-duodenal artery, পেছনে portal vein। ${DT('218')}`,l:[`এই স্ক্যানে ${BP[1]} সেমি`,SCHD]},
 dBD3:{t:'Bile duct: infra-duodenal part',b:'',d:`Pancreas-এর head-এর পেছনের খাঁজে (কখনো head-এর ভেতর দিয়ে); সামনে pancreas-এর head, accessory pancreatic duct, duodenum-এর anterior vasa recta; পেছনে posterior vasa recta আর IVC; বাঁয়ে SMV ও portal vein। ${DT('218')}`,l:[`এই স্ক্যানে ${BP[2]} সেমি`,SCHD]},
 dBD4:{t:'Bile duct: intra-duodenal part',b:'~২ সেমি',d:`Duodenum-এর second part-এর posteromedial দেয়ালে তেরছা; ভেতরে papilla থেকে উপরে লম্বা ভাঁজ। Main pancreatic duct-এর সাথে মিলে ampulla of Vater। ${DT('218')}`,l:[`এই স্ক্যানে ${BP[3]} সেমি`,SCHD]},
 dPD:{t:'Main pancreatic duct',b:'',d:'Pancreas-এর tail থেকে head; ampulla-য় bile duct-এর সাথে মেশে।',l:['স্ক্যানের মেশ থেকে কেন্দ্ররেখা; শেষ অংশ স্কিম্যাটিক']},
 ampulla:{t:'Ampulla of Vater (major duodenal papilla)',b:'~৫ মিমি',d:`দুই duct আলাদা দেয়াল ফুঁড়ে ভেতরে মিলে ফোলা ampulla; সরু মুখ major papilla-র চূড়ায়, pylorus থেকে ৮–১০ সেমি। ~৩০%-এ ampulla হয় না, দুটো আলাদা খোলে। ছোট পাথর আটকে obstructive jaundice। ${DT('218–219')}`,l:[`এই স্ক্যানে ${M.ampLv}-এর লেভেলে; pancreatic duct-এর মাথার কাছের duodenum দেয়াল`]},
 boyden:{t:'Sphincter choledochus (of Boyden)',b:'সবচেয়ে শক্তিশালী',d:`Bile duct-এর ampulla-র আগের অংশ ঘিরে; খাবারের মাঝে ~২০ সেমি পানির চাপ ঠেকায়। ${DT('219')}`,l:['স্কিম্যাটিক আংটি']},
 sphPanc:{t:'Sphincter pancreaticus',b:'',d:`Pancreatic duct-এর ampulla-র আগের অংশ; মাত্র ১/৬ মানুষে। ${DT('219')}`,l:['স্কিম্যাটিক']},
 oddi:{t:'Sphincter of Oddi (proper)',b:'',d:`Ampulla-র শেষ মাথা ঘিরে; মাত্র ১/৬ মানুষে। ${DT('219')}`,l:['স্কিম্যাটিক']},
 aorta:{t:'Abdominal aorta',b:'',d:'Coeliac trunk আর SMA।',l:['স্ক্যান থেকে']},
 aCT:{t:'Coeliac trunk',b:'Origin: abdominal aorta',d:'',l:['স্ক্যান থেকে']},aCHA:{t:'Common hepatic artery',b:'Origin: coeliac trunk',d:'',l:['স্ক্যান থেকে']},
 aPH:{t:'Proper hepatic artery',b:'Origin: common hepatic artery',d:'Free margin-এ bile duct-এর বাঁয়ে।',l:[SCHV]},
 aRH:{t:'Right hepatic artery',b:'Origin: proper hepatic artery',d:'সাধারণত common hepatic duct-এর পেছন দিয়ে; cystic artery দেয়; bile duct-এর মাঝের অংশে ছোট শাখা।',l:[SCHV]},
 aCY:{t:'Cystic artery',b:'Origin: right hepatic artery (সাধারণত)',d:`Calot's triangle-এর ভেতর দিয়ে neck-এ গিয়ে superficial আর deep branch; bile duct-এর উপরের অংশও। ${DT('217, 219')}`,l:[SCHV]},
 aCYs:{t:'Cystic artery: superficial branch',b:'Origin: cystic artery',d:TERR[1].d,l:[SCHV]},aCYd:{t:'Cystic artery: deep branch',b:'Origin: cystic artery',d:TERR[2].d,l:[SCHV]},
 aGDA:{t:'Gastro-duodenal artery',b:'Origin: common hepatic artery',d:'Duodenum-এর first part-এর পেছনে bile duct-এর বাঁয়ে।',l:[SCHV]},
 aPSPD:{t:'Posterior superior pancreatico-duodenal artery',b:'Origin: gastro-duodenal artery',d:`Bile duct-এর নিচের অংশ; ampulla-র কাছে posterior inferior PD-র সাথে মেশে। এই anastomosis দুর্বল হলে ligation-এ bile duct-এর necrosis বা stricture। ${DT('219')}`,l:[SCHV]},
 aSMA:{t:'Superior mesenteric artery',b:'Origin: abdominal aorta',d:'',l:['স্ক্যান থেকে']},
 aPIPD:{t:'Posterior inferior pancreatico-duodenal artery',b:'Origin: superior mesenteric artery',d:'Ampulla-র কাছে PSPD-র সাথে মেশে।',l:[SCHV]},
 anaPD:{t:'Posterior pancreatico-duodenal anastomosis',b:'Ampulla-র কাছে',d:`Bile duct-এর নিচের অংশ এখান থেকে রক্ত পায়। ${DT('219')}`,l:['জোড়া ০ মিমি']},
 vSMV:{t:'Superior mesenteric vein',b:'',d:'Splenic vein-এর সাথে মিলে portal vein।',l:['স্ক্যান থেকে']},vSPL:{t:'Splenic vein',b:'',d:'',l:['স্ক্যান থেকে']},
 vPV:{t:'Portal vein',b:'',d:`Free margin-এ bile duct আর artery-র পেছনে। Cystic vein সাধারণত artery-র সাথে না গিয়ে fossa ফুঁড়ে liver-এর ভেতরের portal vein-এ, কখনো portal vein-এর right branch-এ। ${DT('215, 217')}`,l:['স্কিম্যাটিক পথ']},
 calot:{t:"Calot's triangle (cysto-hepatic)",b:'',d:`নিচে-বাইরে cystic duct, উপরে-বাইরে liver-এর segment V-এর নিচের পৃষ্ঠ, ভেতরে common hepatic duct; দুই স্তর peritoneum-এ ঘেরা। ভেতরে cystic artery, ১–২টা cystic vein, cystic lymph node, কখনো accessory hepatic duct। Cholecystectomy-তে bile duct বাঁধা এড়াতে এই জায়গা চেনা জরুরি। ${DT('218')}`,l:['স্কিম্যাটিক পর্দা: আঁকা duct আর neck-এর বিন্দু থেকে']},
 lnCys:{t:'Cystic lymph node (of Lund)',b:'',d:`Calot's triangle-এ; gall bladder-এর lymph porta-র কাছের hepatic node-এ। ${DT('217–218')}`,l:['স্কিম্যাটিক']},
 fundSM:{t:'Fundus-এর surface marking',b:'',d:`Right ৯ম costal cartilage-এর tip: rectus abdominis-এর lateral border আর right costal margin-এর ছেদ। Cholecystitis-এ এখানে ব্যথা; right phrenic nerve-এর শাখার জন্য ডান কাঁধে referred pain। ${DT('216–217')}`,l:[`এই স্ক্যানে rectus-এর lateral border fundus-এর লেভেলে, fundus থেকে ${M.fundSM} সেমি`]},
 fundLine:{t:'Fundus → surface marking',b:'',d:'',l:['স্কিম্যাটিক']},
 hartmann:{t:"Hartmann's pouch",b:'',d:`Neck থেকে নিচে-পেছনে duodenum-এর দিকে ছোট diverticulum; এর লাগার জায়গাকে isthmus বলে। পাথর এখানে আটকায়। ${DT('216')}`,l:['জায়গা: neck-এর সবচেয়ে নিচের বিন্দু']},
 liver:ORG('Liver'),duo:ORG('Duodenum'),colon:ORG('Colon'),stomach:ORG('Stomach'),panc:ORG('Pancreas'),ivc:ORG('Inferior vena cava'),kidR:ORG('Right kidney'),recR:ORG('Right rectus abdominis')
};
function lmInfo(id){
 let m=id.match(/^r~(\d+)$/);if(m){const o=REG[m[1]];return {inf:{...o,l:[SCAN,'Surface-এর বাইরের দিকে সোজা গেলে প্রথম যে structure']},lab:o.t,kind:'lm',type:'surf',quiz:true,quizName:o.t,show:'rel'}}
 m=id.match(/^p~(\d+)$/);if(m){const o=PARTS[m[1]];return {inf:o,lab:o.t,kind:'lm',type:'part',quiz:true,quizName:o.t,show:'parts'}}
 if(STR[id]){const o=STR[id];
  const ty=/^a[A-Z]/.test(id)||id==='aorta'||id==='anaPD'?'art':/^v[A-Z]/.test(id)?'ven':id.startsWith('ln')?'node':id.startsWith('d')||id==='heister'?'groove':/^(boyden|sphPanc|oddi|ampulla)$/.test(id)?'open':'elev';
  const sh=/^(boyden|sphPanc|oddi)$/.test(id)?'sph':id==='ampulla'?['ducts','sph']:id.startsWith('d')||id==='heister'?['ducts','calot']:/^(calot|lnCys)$/.test(id)?['calot','blood']:id==='fundSM'?['parts','rel']:id==='hartmann'?'parts':'blood';
  return {inf:o,lab:o.t,kind:'lm',type:ty,quiz:true,quizName:o.t,show:sh}}
 return {inf:{t:id,b:'',d:''},lab:id,kind:'lm',type:'part',quiz:false,show:'none'};
}
const STYLE={art:['#e0443e',1],vein:['#5a189a',1],duct:['#2a9d8f',1],sph:['#ef476f',1],valve:['#b7e4c7',1],fold:['#ffd59e',.5],lymph:['#70e000',1],mark:['#ff4d6d',1],
 liver:['#9c4a3a',.55],duo:['#c9a227',.45],colon:['#9cc5a1',1],stomach:['#e8a87c',1],panc:['#e6c27a',1],kidney:['#b0413e',1]};
const VIEWS={ant:[0,.05,1],post:[0,.05,-1],inf:[0,-1,.25],rlat:[-1,.05,.0001],llat:[1,.05,.0001],aobl:[-.5,-.3,1],pm:[.7,.1,-.7]};
const B={id:'gallbladder',startMode:'parts',PARTS,REG,TERR,CH,STR,STYLE,views:VIEWS,target:[0,0,0],dist:300,cuts:{},minDist:30,maxDist:900,innerP:false,
 baseColor:'#5f8f6a',boneRough:.4,cutCap:'#3d6b4a',boneLook:{f:.35,b:.25,m:.15,tr:.3,cc:.7,sh:.3},peelBone:false,partLabel:'Part',regLabel:'Relation',terrLabel:'Artery',
 MK:[['part','Part'],['elev','Landmark'],['groove','Duct'],['open','Ampulla, sphincter'],['surf','Relation'],['art','Artery'],['ven','Vein'],['node','Lymph node']],
 mkNote:'বিন্দুতে বা gall bladder-এর গায়ে ট্যাপ করলে নাম আসে। পাশের organ দুইবার ট্যাপে (বা চেপে ধরে) সরান।',
 modes:{
  parts:{paint:'parts',layers:{surface:1},view:['aobl',260,M.c.gb],card:{t:'Gall bladder',b:'Fundus, body, neck',d:STR.gallbladder.d,l:STR.gallbladder.l}},
  rel:{paint:'reg',layers:{},view:['inf',300,M.c.gb],card:{t:'সম্পর্ক',b:'রঙ = কী ছোঁয়',d:`${PARTS[1].d} ${PARTS[2].d}`,l:[SCAN,'Organ দেখতে লেয়ার চালু করুন']}},
  peri:{paint:'ch',chan:'peri',chLabel:'Peritoneum',view:['inf',300,M.c.gb],card:{t:'Peritoneum',b:'Serous coat অসম্পূর্ণ',d:`${CH.peri[1].d} ${CH.peri[2].d} তিন coat: serous, fibro-muscular, mucous (muscularis mucosae আর submucosa নেই, mucosa-য় ভাঁজ, মৌচাকের মতো)। ${DT('217')}`}},
  ducts:{paint:'parts',layers:{duct:1,gi:1,panc:1},boneOp:.85,view:['ant',360,M.c.calot],card:{t:'Extra-hepatic biliary apparatus',b:'Hepatic duct → common hepatic → (+ cystic) → bile duct → ampulla',d:`Bile duct ~৭.৫ সেমি, ব্যাস ৬ মিমি; চার অংশ: supra-duodenal, retro-duodenal, infra-duodenal, intra-duodenal। দিনে ৫০০–১০০০ মিলি bile; খাবারের মাঝে sphincter-এর বাধায় cystic duct দিয়ে gall bladder-এ জমে। Gall bladder-এর mucosa-য় gland নেই (ঘন করে), bile duct-এ gland আছে (পাতলা করে)। ${DT('214–218')}`,l:[`এই স্ক্যানে bile duct ${M.bd} সেমি (${BP.join(' + ')})`,SCHD,'Duodenum ও pancreas দুইবার ট্যাপে সরান']}},
  calot:{paint:'parts',layers:{duct:1,art:1,calot:1,vein:1},view:['ant',220,M.c.calot],card:{t:"Calot's triangle",b:'Cholecystectomy-র বিপদের জায়গা',d:STR.calot.d,l:STR.calot.l}},
  blood:{paint:'terr',layers:{art:1,vein:1,duct:1},boneOp:.85,view:['ant',380,M.c.calot],card:{t:'Artery ও vein',b:'Aorta থেকে: coeliac → common hepatic → proper hepatic → right hepatic → cystic',d:`Cystic artery neck-এর কাছে superficial (নিচের পৃষ্ঠ) আর deep (উপরের পৃষ্ঠ) branch। Bile duct: উপরে cystic artery, মাঝে right hepatic-এর ছোট শাখা, নিচে posterior superior PD (GDA থেকে), যা ampulla-র কাছে posterior inferior PD (SMA থেকে)-র সাথে মেশে। Lymph: hepatic node। Nerve: coeliac ও hepatic plexus-এর sympathetic, right phrenic-এর কিছু শাখা। ${DT('217, 219')}`,l:[SCHV,'সব জোড়া ০ মিমি']}},
  sph:{paint:'parts',layers:{duct:1,sph:1,gi:1},boneOp:.6,view:['pm',160,M.c.amp],card:{t:'Ampulla ও sphincter',b:'তিন sphincter',d:`${STR.boyden.d} ${STR.sphPanc.d} ${STR.oddi.d} ${STR.ampulla.d}`,l:['Duodenum দুইবার ট্যাপে সরান; sphincter স্কিম্যাটিক']}},
  quiz:{paint:'parts'}
 },relLegend:[],relLabels:[],muscleLabels:[],mkLift:2};
B.lmInfo=lmInfo;window.BONE=B;
}
