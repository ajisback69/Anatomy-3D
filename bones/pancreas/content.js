/* Pancreas: লেখা ও কনফিগারেশন। রেফারেন্স: A.K. Datta, Essentials of Human Anatomy, Part-I, The Alimentary System: Pancreas, পৃ. 220–227।
   PARTS = head, uncinate, neck, body, tail; REG = সম্পর্ক; TERR = artery; CH.surf, CH.lymph। medical term সবসময় English। */
{
const D=window.DATA,M=D.meas;
const SCAN='স্ক্যান থেকে মাপা';const DT=p=>`Datta I, পৃ. ${p}`;
const SCHV='স্কিম্যাটিক পথ: শুরু scan-এর aorta, coeliac trunk, splenic ও common hepatic artery, SMA থেকে; head-এর arch মাপা duodenum–pancreas খাঁজ বরাবর';
const PL='সীমা: portal vein গঠনের (SMV + splenic vein, স্ক্যান) সামনে neck, left kidney পর্যন্ত body, শেষ ~৩ সেমি tail';
const PARTS={
 1:{c:'#e9c46a',t:'Head',b:'Duodenum-এর C-এর ভেতরে',d:`সামনে-পেছনে চ্যাপ্টা, body-র চেয়ে নিচে (L1–L2)। সামনে: উপরের non-peritoneal অংশে transverse colon, নিচের অংশ (transverse mesocolon-এর নিচের স্তরের peritoneum) jejunum, uncinate-এর সামনে superior mesenteric vessel। পেছনে (non-peritoneal): IVC ও দুই renal vein, right crus, bile duct (duodenum আর pancreas-এর খাঁজে); তার পেছনে psoas, L1–L2। উপরের কিনারা first part, বাকি কিনারা অন্য অংশের duodenum ঢাকে; খাঁজে pancreatico-duodenal arch। ${DT('221–222')}`,l:[`এই স্ক্যানে ${M.headLv}`,PL]},
 2:{c:'#f4a261',t:'Uncinate process',b:'Head-এর নিচে-বাঁয়ের ত্রিকোণ',d:`উপরে-মাঝে superior mesenteric vessel-এর পেছনে ঢোকে, বাকি gland-এর চেয়ে পেছনের তলে। সামনে SMV (ডানে) আর SMA, পেছনে aorta, উপরে left renal vein। Accessory duct এর secretion নেয়। ${DT('222, 224')}`,l:[PL]},
 3:{c:'#e76f51',t:'Neck',b:'~২ সেমি',d:`Head আর body-র মাঝে; সামনে-উপরে-বাঁয়ে ঠেলে থাকে। সামনে lesser sac-এর peritoneum আর stomach-এর pyloric end; পেছনে খাঁজে নিচে SMV আর উপরে portal vein-এর trunk (এখানে portal vein গঠন)। উপরের কিনারা first part-এ ঢাকা, নিচে transverse mesocolon-এর root। ${DT('221–222')}`,l:[`এই স্ক্যানে ${M.neckLv}`]},
 4:{c:'#9d4edd',t:'Body',b:'Aorta-র সামনে থেকে left kidney-র সামনে, prism',d:`তিন surface (anterior, inferior, posterior) আর তিন border। সামনে lesser sac দিয়ে stomach (stomach bed); নিচে DJ flexure, jejunum, left colic flexure; পেছনে (non-peritoneal) aorta ও SMA-র শুরু, left crus, left psoas, left suprarenal, left kidney (hilum), left renal vessel, splenic vein (খাঁজে, IMV নেয়)। উপরের কিনারায় tuber omentale, তার উপরে coeliac trunk, বাঁয়ে আঁকাবাঁকা splenic artery। ${DT('222–223')}`},
 5:{c:'#4361ee',t:'Tail',b:'সবচেয়ে mobile, lieno-renal ligament-এ',d:`Lieno-renal ligament-এর দুই স্তরের মাঝে spleen-এর hilum পর্যন্ত; head-এর চেয়ে উঁচুতে (T12-এর নিচের কিনারা)। সামনে stomach, পেছনে spleen ও splenic vessel, নিচে left colic flexure। Islet tail-এ বেশি। ${DT('223–225')}`,l:[`এই স্ক্যানে ${M.tailLv}, head-এর চেয়ে ${M.tailHigher} সেমি উঁচু; spleen থেকে ${M.tailToSpleen} সেমি`]}
};
const REG={
 1:{c:'#bde0fe',t:'সামনের পৃষ্ঠ (lesser sac)',b:'',d:'Lesser sac-এর peritoneum (transverse mesocolon-এর উপরের স্তর)।'},
 2:{c:'#a2d2ff',t:'নিচের পৃষ্ঠ (greater sac)',b:'',d:'Transverse mesocolon-এর নিচের স্তর।'},
 3:{c:'#e8a87c',t:'Stomach',b:'',d:`Body ও tail-এর সামনে, lesser sac দিয়ে আলাদা (stomach bed); neck-এর সামনে pyloric end। ${DT('222–224')}`},
 4:{c:'#9cc5a1',t:'Transverse colon / mesocolon / left colic flexure',b:'',d:`Head-এর উপরের অংশের সামনে, body-র anterior border-এ mesocolon-এর root, নিচে left colic flexure। ${DT('221–223')}`},
 5:{c:'#c9a227',t:'Duodenum',b:'',d:`Head ঘিরে C; DJ flexure body-র নিচে। ${DT('221–223')}`},
 6:{c:'#f0b7a4',t:'Jejunum',b:'',d:`Head-এর নিচের অংশের সামনে, body-র নিচে। ${DT('221, 223')}`},
 7:{c:'#4a78e0',t:'Inferior vena cava',b:'',d:`Head-এর পেছনে। ${DT('221')}`},
 9:{c:'#e0443e',t:'Abdominal aorta',b:'',d:`Uncinate আর body-র পেছনে। ${DT('222–223')}`},
 10:{c:'#b0413e',t:'Left kidney',b:'',d:`Body-র পেছনে, hilum বরাবর। ${DT('223')}`},
 11:{c:'#f2c14e',t:'Left suprarenal gland',b:'',d:`Body-র পেছনে। ${DT('223')}`},
 12:{c:'#7b2d26',t:'Spleen',b:'',d:`Tail-এর মাথায় hilum। ${DT('224')}`},
 13:{c:'#5a189a',t:'Splenic vein (খাঁজ)',b:'',d:`Body-র পেছনের খাঁজে বাঁ থেকে ডানে; পেছনের অন্য structure-কে pancreas থেকে আলাদা রাখে। ${DT('223')}`},
 14:{c:'#7209b7',t:'SMV / portal vein (খাঁজ)',b:'',d:`Neck-এর পেছনের খাঁজে; uncinate-এর সামনে SMV। ${DT('222')}`},
 15:{c:'#3a86ff',t:'Left renal vein',b:'',d:`Head ও uncinate-এর পেছনে-উপরে। ${DT('221–222')}`},
 16:{c:'#8e2a23',t:'Crus of diaphragm',b:'',d:`Head-এর পেছনে right crus, body-র পেছনে left crus। ${DT('221, 223')}`},
 17:{c:'#4895ef',t:'Right renal vein',b:'',d:`Head-এর পেছনে। ${DT('221')}`},
 19:{c:'#9d0208',t:'Superior mesenteric artery',b:'',d:`Uncinate-এর সামনে, SMV-র বাঁয়ে; body-র নিচের কিনারার ডান মাথার নিচ দিয়ে বেরোয়। ${DT('222–223')}`},
 20:{c:'#9c4a3a',t:'Liver',b:'',d:''}
};
const TERR={
 1:{c:'#e63946',t:'Superior pancreatico-duodenal (GDA থেকে)',d:`Head ও neck-এর উপরের অংশ; ventral ও dorsal arch-এর উপরের অর্ধেক। ${DT('226')}`},
 2:{c:'#3a0ca3',t:'Inferior pancreatico-duodenal (SMA থেকে)',d:`Head-এর নিচের অংশ আর uncinate; arch-এর নিচের অর্ধেক। ${DT('226')}`},
 3:{c:'#b5179e',t:'Splenic artery-র pancreatic branch',d:`Body ও tail; arteria pancreatica magna (লম্বা, main duct-এর সাথে চলে); কখনো dorsal pancreatic branch (splenic বা coeliac থেকে) পেছনের পৃষ্ঠে। ${DT('226')}`}
};
const CH={
 surf:{1:{c:'#bde0fe',t:'Anterior (antero-superior) surface',d:`Body-তে সামান্য অবতল, lesser sac-এর peritoneum। ${DT('223')}`},
       2:{c:'#a2d2ff',t:'Inferior (antero-inferior) surface',d:`Greater sac-এর peritoneum (mesocolon-এর নিচের স্তর)। ${DT('223')}`},
       3:{c:'#9a6b4f',t:'Posterior surface',d:`পুরোটা non-peritoneal (retroperitoneal)। ${DT('221, 223')}`}},
 lymph:{1:{c:'#70e000',t:'Pancreatico-duodenal node',d:`Head ও neck: ventral ও dorsal দল → coeliac ও superior mesenteric pre-aortic node। ${DT('227')}`},
        2:{c:'#ccff33',t:'Pancreatico-splenic node',d:`Body ও tail → coeliac ও superior mesenteric pre-aortic node। ${DT('227')}`}}
};
const ORG=(t,d='')=>({t,b:'',d});
const STR={
 pancreas:{t:'Pancreas',b:'Retort-আকৃতির ফ্লাস্ক, head = বাটি',d:`নরম lobulated gland: exocrine (compound racemose) আর endocrine (islets of Langerhans, ১০ লক্ষের বেশি, tail-এ বেশি; B ৬৮%, α ২০%, δ ১০%, PP ২%)। Duodenum-এর C থেকে spleen-এর hilum পর্যন্ত বাঁয়ে-একটু উপরে, stomach-এর পেছনে (মাঝে lesser sac)। দৈর্ঘ্য ১২–১৫ সেমি, প্রস্থ ৩–৪ সেমি, পুরুত্ব ১.৫–২ সেমি, ওজন ৮০–৯০ গ্রাম। ${DT('220–221, 225')}`,l:[`এই স্ক্যানে দৈর্ঘ্য ${M.len} সেমি, পুরুত্ব ${M.thick} সেমি, আয়তন ${M.vol} মিলি (~${M.wt} গ্রাম)`]},
 tuber:{t:'Tuber omentale (pancreas)',b:'Body-র উপরের কিনারায়, ডান মাথার কাছে',d:`উপরে coeliac trunk, ডানে hepatic artery; liver-এর tuber omentale-এর দিকে, মাঝে lesser omentum। ${DT('223')}`},
 dMain:{t:'Main pancreatic duct (of Wirsung)',b:'',d:`Tail-এ ছোট duct মিলে শুরু; body-র মাঝামাঝি, পেছনের পৃষ্ঠের কাছে বাঁ থেকে ডানে; ছোট duct নিয়মিত কোণে মেশে (herring-bone)। Neck-এ নিচে-পেছনে-ডানে ঘুরে second part-এর posteromedial দেয়ালে bile duct-এর সাথে মিলে ampulla of Vater। ${DT('224')}`,l:[`স্ক্যানের মেশ থেকে কেন্দ্ররেখা; দৈর্ঘ্য ${M.ductLen} সেমি`]},
 hb4u:{t:'Herring-bone শাখা',b:'',d:'ছোট duct-গুলো main duct-এ নিয়মিত কোণে মেশে।',l:['স্কিম্যাটিক']},
 dAcc:{t:'Accessory pancreatic duct (of Santorini)',b:'',d:`Uncinate-এর secretion নিয়ে main duct-এর সামনে উপরে-ডানে, minor papilla-য় খোলে। ${DT('224')}`,l:['স্কিম্যাটিক']},
 dComm:{t:'Communicating duct',b:'',d:'Accessory আর main duct-এর সংযোগ।',l:['স্কিম্যাটিক']},
 dBile:{t:'Bile duct',b:'',d:`Head-এর পেছনের খাঁজে (কখনো head-এর ভেতর দিয়ে); head-এর cancer-এ চাপে obstructive jaundice (Courvoisier's law: ফোলা gall bladder)। ${DT('220, 222')}`,l:['স্কিম্যাটিক']},
 papMaj:{t:'Major duodenal papilla',b:'',d:`Ampulla of Vater খোলে; pylorus থেকে ৮–১০ সেমি। কখনো দুই duct আলাদা খোলে। ${DT('224')}`,l:['জায়গা: স্ক্যানের main duct-এর মাথার কাছের duodenum দেয়াল']},
 papMin:{t:'Minor duodenal papilla',b:'',d:`Major papilla-র ~২ সেমি উপরে, একটু সামনে; accessory duct খোলে। ${DT('224')}`,l:['স্কিম্যাটিক জায়গা']},
 aorta:{t:'Abdominal aorta',b:'',d:'Coeliac trunk (T12) আর SMA (L1)।',l:['স্ক্যান থেকে']},
 aCT:{t:'Coeliac trunk',b:'Origin: abdominal aorta',d:'Tuber omentale-এর উপরে।',l:['স্ক্যান থেকে']},
 aSPL:{t:'Splenic artery',b:'Origin: coeliac trunk',d:'Body-র উপরের কিনারা বরাবর আঁকাবাঁকা; pancreatic branch দেয়।',l:['স্ক্যান থেকে']},
 aCHA:{t:'Common hepatic artery',b:'Origin: coeliac trunk',d:'Tuber omentale-এর ডান দিক দিয়ে।',l:['স্ক্যান থেকে']},
 aPM:{t:'Arteria pancreatica magna',b:'Origin: splenic artery',d:TERR[3].d,l:[SCHV]},aPMd:{t:'Arteria pancreatica magna (duct বরাবর)',b:'Origin: arteria pancreatica magna',d:'Main duct-এর পাশ দিয়ে।',l:[SCHV]},
 aDP:{t:'Dorsal pancreatic artery',b:'Origin: splenic artery (বা coeliac trunk)',d:'Neck ও body-র পেছনের পৃষ্ঠ।',l:[SCHV]},
 aGDA:{t:'Gastro-duodenal artery',b:'Origin: common hepatic artery',d:'Head আর neck-এর মাঝের খাঁজে।',l:[SCHV]},
 aASPD:{t:'Anterior superior pancreatico-duodenal artery',b:'Origin: gastro-duodenal artery',d:'Ventral arch-এর উপরের অর্ধেক।',l:[SCHV]},
 aPSPD:{t:'Posterior superior pancreatico-duodenal artery',b:'Origin: gastro-duodenal artery',d:'Dorsal arch-এর উপরের অর্ধেক।',l:[SCHV]},
 aSMA:{t:'Superior mesenteric artery',b:'Origin: abdominal aorta',d:'Uncinate-এর সামনে নামে।',l:['স্ক্যান থেকে']},
 aIPD:{t:'Inferior pancreatico-duodenal artery',b:'Origin: superior mesenteric artery',d:'Anterior ও posterior শাখায় ভাগ।',l:[SCHV]},
 aAIPD:{t:'Anterior inferior pancreatico-duodenal artery',b:'Origin: inferior pancreatico-duodenal',d:'Ventral arch-এর নিচের অর্ধেক।',l:[SCHV]},
 aPIPD:{t:'Posterior inferior pancreatico-duodenal artery',b:'Origin: inferior pancreatico-duodenal',d:'Dorsal arch-এর নিচের অর্ধেক।',l:[SCHV]},
 archA:{t:'Ventral (anterior) pancreatico-duodenal arch',b:'ASPD + AIPD',d:TERR[1].d,l:['জোড়া ০ মিমি']},archP:{t:'Dorsal (posterior) pancreatico-duodenal arch',b:'PSPD + PIPD',d:TERR[1].d,l:['জোড়া ০ মিমি']},
 vSPL:{t:'Splenic vein',b:'',d:REG[13].d,l:['স্ক্যান থেকে']},vSMV:{t:'Superior mesenteric vein',b:'',d:'Uncinate-এর সামনে, SMA-র ডানে।',l:['স্ক্যান থেকে']},
 vPV:{t:'Portal vein',b:'SMV + splenic vein, neck-এর পেছনে',d:`Head-এর cancer portal vein চাপলে ascites। ${DT('227')}`,l:['শুরুর বিন্দু স্ক্যান থেকে, বাকি স্কিম্যাটিক']},
 lnPD:ORG('Pancreatico-duodenal lymph nodes',CH.lymph[1].d),lnPS:ORG('Pancreatico-splenic lymph nodes',CH.lymph[2].d),lnCoel:ORG('Coeliac lymph nodes','Pre-aortic।'),lnSM:ORG('Superior mesenteric lymph nodes','Pre-aortic।'),
 duo:ORG('Duodenum'),stomach:ORG('Stomach'),colon:ORG('Transverse colon'),jej:ORG('Jejunum'),ivc:ORG('Inferior vena cava'),kidL:ORG('Left kidney'),kidR:ORG('Right kidney'),
 adrL:ORG('Left suprarenal gland'),spleen:ORG('Spleen'),lrv:ORG('Left renal vein'),rrv:ORG('Right renal vein'),lra:ORG('Left renal artery'),dia:ORG('Diaphragm'),psoasL:ORG('Left psoas major'),
 liver:ORG('Liver'),gb:ORG('Gall bladder'),lga:ORG('Left gastric artery')
};
for(let i=0;i<12;i++)STR['aPB'+i]={t:'Pancreatic branch of splenic artery',b:'Origin: splenic artery',d:TERR[3].d,l:[SCHV]};
for(let i=0;i<200;i++){STR['hb'+i+'u']=STR.hb4u;STR['hb'+i+'d']=STR.hb4u}
function lmInfo(id){
 let m=id.match(/^r~(\d+)$/);if(m){const o=REG[m[1]];return {inf:{...o,l:[SCAN,'Surface-এর বাইরের দিকে সোজা গেলে প্রথম যে structure']},lab:o.t,kind:'lm',type:'surf',quiz:true,quizName:o.t,show:['rel','relP']}}
 m=id.match(/^p~(\d+)$/);if(m){const o=PARTS[m[1]];return {inf:o,lab:o.t,kind:'lm',type:'part',quiz:true,quizName:o.t,show:'parts'}}
 if(STR[id]){const o=STR[id];
  const ty=/^a[A-Z]/.test(id)||/^(aorta|archA|archP)$/.test(id)?'art':/^v[A-Z]/.test(id)?'ven':id.startsWith('ln')?'node':id.startsWith('d')||id.startsWith('hb')?'groove':id.startsWith('pap')?'open':'elev';
  const sh=id.startsWith('ln')?'lymph':(id.startsWith('d')||id.startsWith('hb')||id.startsWith('pap'))?'duct':id==='tuber'?'parts':/^v[A-Z]/.test(id)?['blood','duct']:'blood';
  return {inf:o,lab:o.t,kind:'lm',type:ty,quiz:true,quizName:o.t,show:sh}}
 return {inf:{t:id,b:'',d:''},lab:id,kind:'lm',type:'part',quiz:false,show:'none'};
}
const STYLE={art:['#e0443e',1],vein:['#5a189a',1],duct:['#e9c46a',1],lymph:['#70e000',1],duo:['#c9a227',.55],stomach:['#e8a87c',1],colon:['#9cc5a1',1],ileum:['#f0b7a4',1],
 kidney:['#b0413e',1],adrenal:['#f2c14e',1],spleen:['#7b2d26',1],liver:['#9c4a3a',1],gb:['#5f9e4a',1],artery:['#e0443e',1]};
const VIEWS={ant:[0,.1,1],post:[0,.1,-1],sup:[0,1,.2],inf:[0,-1,.2],rlat:[-1,.05,.0001],llat:[1,.05,.0001],aobl:[-.4,.3,1]};
const CUTS={cor:{t:'Coronal (duct-এর লেভেলে)',n:[0,0,-1],o:-M.cut.y,view:[[0,.1,1],380],card:{t:'Coronal কাটা',b:'সামনের অংশ সরানো',d:'Main duct, accessory duct আর bile duct-এর পথ।'}}};
const B={id:'pancreas',startMode:'parts',PARTS,REG,TERR,CH,STR,STYLE,views:VIEWS,target:[0,0,0],dist:380,cuts:CUTS,minDist:40,maxDist:1100,innerP:false,
 baseColor:'#e6c27a',boneRough:.55,cutCap:'#c9a35a',boneLook:{f:.5,b:.45,m:.2,tr:.2,cc:.3,sh:.2},peelBone:false,partLabel:'Part',regLabel:'Relation',terrLabel:'Artery',
 MK:[['part','Part'],['elev','Landmark'],['groove','Duct'],['open','Papilla'],['surf','Relation'],['art','Artery'],['ven','Vein'],['node','Lymph node']],
 mkNote:'বিন্দুতে বা pancreas-এর গায়ে ট্যাপ করলে নাম আসে। পাশের organ দুইবার ট্যাপে (বা চেপে ধরে) সরান।',
 modes:{
  parts:{paint:'parts',layers:{duo:1},view:['ant',380],card:{t:'Pancreas',b:'Head, uncinate, neck, body, tail',d:STR.pancreas.d,l:STR.pancreas.l}},
  surf:{paint:'ch',chan:'surf',chLabel:'Surface',view:['aobl',380],card:{t:'Surface ও peritoneum',b:'Body: তিন surface, তিন border',d:`${CH.surf[1].d} ${CH.surf[2].d} ${CH.surf[3].d} Anterior border-এ transverse mesocolon-এর root; head-এর সামনের পৃষ্ঠ mesocolon দিয়ে উপরে-নিচে ভাগ। ${DT('221, 223')}`,l:['Surface: normal-এর দিক থেকে']}},
  rel:{paint:'reg',layers:{},view:['ant',380],card:{t:'সামনের সম্পর্ক',b:'রঙ = কী ছোঁয়',d:`Stomach (lesser sac দিয়ে), transverse colon ও mesocolon, jejunum, superior mesenteric vessel, duodenum। ${DT('221–224')}`,l:[SCAN,'Organ দেখতে লেয়ার চালু করুন']}},
  relP:{paint:'reg',layers:{},view:['post',380],card:{t:'পেছনের সম্পর্ক',b:'রঙ = কী ছোঁয়',d:`IVC, renal vein, crus, aorta, left kidney ও suprarenal, splenic vein, SMV/portal vein। ${DT('221–223')}`,l:[SCAN]}},
  blood:{paint:'terr',layers:{art:1,vein:1},boneOp:.75,view:['ant',420],card:{t:'Artery',b:'Aorta থেকে: coeliac (splenic, common hepatic → GDA) আর SMA',d:`Head ও neck: superior (GDA থেকে) আর inferior (SMA থেকে) pancreatico-duodenal artery-র ventral ও dorsal arch। Body ও tail: splenic artery-র pancreatic branch, arteria pancreatica magna, dorsal pancreatic। Vein: splenic vein, SMV, portal vein। Nerve: coeliac ও superior mesenteric plexus (sympathetic), vagus। Islet আর acinus-এর আলাদা capillary; islet-এর রক্ত acinus-এ যায় (insulo-acinar portal system)। ${DT('226–227')}`,l:[SCHV,'সব জোড়া ০ মিমি']}},
  duct:{paint:'parts',layers:{duct:1,duo:1},boneOp:.45,view:['post',380],card:{t:'Pancreatic duct',b:'Main (Wirsung) আর accessory (Santorini)',d:`${STR.dMain.d} ${STR.dAcc.d}`,l:['Main duct স্ক্যানের; বাকি স্কিম্যাটিক']}},
  lymph:{paint:'ch',chan:'lymph',chLabel:'Lymph',layers:{lymph:1},view:['ant',420],card:{t:'Lymph drainage',b:'Head/neck বনাম body/tail',d:`${CH.lymph[1].d} ${CH.lymph[2].d}`,l:['Node স্কিম্যাটিক']}},
  inside:{paint:'parts',layers:{duct:1},cuts:['cor'],markers:true,clipLayers:[],view:null,card:CUTS.cor.card},
  quiz:{paint:'parts'}
 },relLegend:[],relLabels:[],muscleLabels:[],mkLift:2};
B.lmInfo=lmInfo;window.BONE=B;
}
