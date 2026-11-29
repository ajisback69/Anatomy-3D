/* Duodenum: লেখা ও কনফিগারেশন। রেফারেন্স: A.K. Datta, Essentials of Human Anatomy, Part-I, The Alimentary System: Duodenum, পৃ. 173–177।
   PARTS = চার অংশ + duodenal cap, REG = সম্পর্ক, TERR = artery territory, CH.peri = peritoneum, CH.dev = foregut/midgut। medical term সবসময় English। */
{
const D=window.DATA,M=D.meas;
const SCAN='স্ক্যান থেকে মাপা';const DT=p=>`Datta I, পৃ. ${p}`;
const SCHV='স্কিম্যাটিক পথ: স্ক্যানে এই vessel নেই; Datta-র বর্ণনা (Fig. 2.22) মেনে মাপা duodenum-pancreas খাঁজ আর পাশের vessel থেকে আঁকা';
const dx=o=>o.dx<0?`মধ্যরেখার ${(-o.dx).toFixed(1)} সেমি ডানে`:o.dx>0?`মধ্যরেখার ${o.dx.toFixed(1)} সেমি বাঁয়ে`:'মধ্যরেখায়';
const PARTS={
 6:{c:'#ffd6a5',t:'Duodenal cap (bulb)',b:'First part-এর শুরু',d:`Barium meal-এ ত্রিকোণ ছায়া (duodenal cap/bulb); circular fold নেই, দুই দিকেই peritoneum, সবচেয়ে movable, stomach-এর মতো আচরণ। Peptic ulcer বা cancer-এ cap বিকৃত হয়। ${DT('174')}`,l:['Pylorus থেকে মেশের ওপর ২.৫ সেমি ধরে']},
 1:{c:'#f4a261',t:'First (superior) part',b:'~৫ সেমি',d:`Pylorus থেকে superior duodenal flexure; উপরে, পেছনে, ডানে যায়। সামনে liver-এর quadrate lobe, gall bladder-এর neck ও body; পেছনে portal vein, bile duct, gastro-duodenal artery, তার পেছনে IVC; উপরে epiploic foramen-এর floor, lesser omentum; নিচে pancreas-এর head ও neck। End artery দিয়ে supply: peptic ulcer-এর জায়গা। ${DT('173–174')}`,l:[`এই স্ক্যানে কেন্দ্ররেখা বরাবর ${M.len.p1} সেমি`]},
 2:{c:'#e76f51',t:'Second (descending) part',b:'৮–১০ সেমি',d:`Superior flexure (L1) থেকে inferior flexure (L3-এর নিচের কিনারা) পর্যন্ত খাড়া নামে, right kidney-র hilum-এর সামনে, vertebral column-এর ডান পাশের paravertebral gutter-এ। সামনে liver-এর right lobe, transverse colon, jejunum; পেছনে right kidney, renal vessels, ureter-এর pelvis, IVC-এর ডান কিনারা; ডানে right colic flexure; বাঁয়ে pancreas-এর head, pancreatico-duodenal arch, bile duct ও pancreatic duct। Major papilla এই অংশে। ${DT('174–175')}`,l:[`এই স্ক্যানে ${M.len.p2} সেমি`]},
 3:{c:'#9d4edd',t:'Third (horizontal) part',b:'~১০ সেমি',d:`Inferior flexure থেকে L3-এর লেভেলে aorta-র সামনে পর্যন্ত। সামনে superior mesenteric vessel আর root of mesentery আড়াআড়ি; পেছনে right psoas, right ureter, right gonadal vessel, IVC, aorta, inferior mesenteric artery-র শুরু; উপরে pancreas-এর head; নিচে jejunum। Vertebral column আর সামনের আঘাতের মাঝে চাপা পড়তে পারে। ${DT('175, 177')}`,l:[`এই স্ক্যানে ${M.len.p3} সেমি; aorta পার হয় ${M.cross}-এ`]},
 4:{c:'#4361ee',t:'Fourth (ascending) part',b:'~২.৫ সেমি',d:`Aorta-র সামনে থেকে duodeno-jejunal flexure পর্যন্ত উঠে। সামনে transverse colon ও mesocolon, তার ওপারে lesser sac দিয়ে stomach; পেছনে left crus, left psoas, left sympathetic trunk, left renal ও gonadal vessel, inferior mesenteric vein; ডানে uncinate process; বাঁয়ে left kidney ও ureter; উপরে pancreas-এর body। ${DT('175–176')}`,l:[`এই স্ক্যানে ${M.len.p4} সেমি (বইয়ের চেয়ে লম্বা: সীমা = যেখানে aorta-র সামনে পৌঁছায়)`]}
};
const REG={
 1:{c:'#f6c7b6',t:'সামনের পৃষ্ঠ (মুক্ত)',b:'',d:'Peritoneum দিয়ে ঢাকা অংশ।'},2:{c:'#d8a7b1',t:'পেছনের পৃষ্ঠ (মুক্ত)',b:'',d:'Fat ও fascia।'},
 3:{c:'#8d5a3c',t:'Liver',b:'',d:`First part-এর সামনে quadrate lobe; second part-এর সামনে right lobe-এর duodenal impression। ${DT('173–174')}`},
 4:{c:'#5f9e4a',t:'Gall bladder',b:'',d:`First part-এর সামনে neck ও body; কখনো second part-এর সামনে fundus। ${DT('173–174')}`},
 5:{c:'#e6c27a',t:'Pancreas (head, uncinate process)',b:'',d:`C-এর ভেতরে pancreas-এর head; ৪র্থ অংশের ডানে uncinate process। ${DT('173–176')}`},
 6:{c:'#b0413e',t:'Right kidney',b:'',d:`Second part-এর পেছনে, hilum-এর কাছে। ${DT('174')}`},
 7:{c:'#4a78e0',t:'Inferior vena cava',b:'',d:`First part-এর পেছনে (মাঝে portal vein ইত্যাদি), second part-এর পেছনে ডান কিনারা, third part-এর পেছনে। ${DT('173–175')}`},
 9:{c:'#6a994e',t:'Right psoas major',b:'',d:`Third part-এর পেছনে। ${DT('175')}`},10:{c:'#a7c957',t:'Left psoas major',b:'',d:`Fourth part-এর পেছনে। ${DT('176')}`},
 11:{c:'#9cc5a1',t:'Transverse colon / right colic flexure',b:'',d:`Second part-এর সামনে মাঝখান দিয়ে transverse colon আড়াআড়ি (সেখানে peritoneum নেই); পাশে right colic flexure; fourth part-এর সামনে। ${DT('174, 176')}`},
 12:{c:'#f0b7a4',t:'Jejunum',b:'',d:`Second part-এর সামনে আর third part-এর নিচে কয়েকটা coil। ${DT('174–175')}`},
 13:{c:'#c1121f',t:'Superior mesenteric vessels / root of mesentery',b:'',d:`Third part-এর সামনে দিয়ে আড়াআড়ি (সেখানে peritoneum নেই)। ${DT('175')}`},
 14:{c:'#e85d75',t:'Right renal vessels',b:'',d:`Second part-এর পেছনে। ${DT('174')}`},15:{c:'#f2e8cf',t:'Ureter',b:'',d:`Second part-এর পেছনে pelvis, third part-এর পেছনে right ureter, fourth-এর বাঁয়ে left ureter। ${DT('174–176')}`},
 16:{c:'#c75b55',t:'Left kidney',b:'',d:`Fourth part-এর বাঁয়ে। ${DT('176')}`},17:{c:'#e8a87c',t:'Stomach',b:'',d:`Fourth part-এর সামনে (lesser sac দিয়ে আলাদা); first part pylorus থেকে শুরু। ${DT('176')}`},
 18:{c:'#f2c14e',t:'Right suprarenal gland',b:'',d:`কখনো second part-এর পেছনে। ${DT('174')}`},19:{c:'#e0443e',t:'Abdominal aorta',b:'',d:`Third part-এর পেছনে। ${DT('175')}`},
 20:{c:'#ff8fab',t:'Left renal vessels',b:'',d:`Fourth part-এর পেছনে। ${DT('176')}`},21:{c:'#d9c39a',t:'Vertebra',b:'',d:''}
};
const TERR={
 1:{c:'#e76f51',t:'Supra-duodenal artery (of Wilkie)',d:`Gastro-duodenal-এর শাখা, end artery: first part-এর প্রথম অর্ধেকের উপরের কিনারা, সামনের উপরের দুই-তৃতীয়াংশ, পেছনের উপরের এক-তৃতীয়াংশ। ${DT('174')}`},
 2:{c:'#bc6c25',t:'Retro-duodenal artery',d:`কখনো gastro-duodenal থেকে; first part-এর পেছনের অংশ। ${DT('174')}`},
 3:{c:'#52b788',t:'Infra-duodenal branch (right gastro-epiploic)',d:`First part-এর নিচের কিনারা। ${DT('174')}`},
 4:{c:'#e63946',t:'Superior pancreatico-duodenal (anterior + posterior)',d:`Gastro-duodenal থেকে; ventral ও dorsal arch-এর উপরের অর্ধেক। ${DT('176')}`},
 5:{c:'#7b2cbf',t:'Inferior pancreatico-duodenal (anterior + posterior)',d:`Superior mesenteric artery থেকে; arch-এর নিচের অর্ধেক। ${DT('176')}`}
};
const CH={
 peri:{1:{c:'#bde0fe',t:'Peritoneum দিয়ে ঢাকা',d:`First part-এর শুরু দুই দিকেই; বাকি অংশের সামনের পৃষ্ঠ (যেখানে colon বা mesentery আড়াআড়ি সেখানে বাদে)। ${DT('173–176')}`},
       2:{c:'#9a6b4f',t:'Non-peritoneal (retroperitoneal)',d:`Mesentery নেই, posterior abdominal wall-এ আটকানো (fixed part)। পেছনের পৃষ্ঠ, transverse colon আর root of mesentery আড়াআড়ি যাওয়ার জায়গা। ${DT('173–176')}`}},
 dev:{1:{c:'#f4a261',t:'Foregut',d:`Ampulla of Vater পর্যন্ত (ampulla সহ) mucous membrane foregut-এর endoderm থেকে। ${DT('177')}`},
      2:{c:'#4361ee',t:'Midgut',d:`Ampulla-র নিচের mucous membrane midgut থেকে; এজন্য duodenum দুই artery (coeliac ও superior mesenteric) পায়। ${DT('177')}`}}
};
const STR={
 aorta:{t:'Abdominal aorta',b:'',d:'Coeliac trunk আর superior mesenteric artery এখান থেকে।',l:['স্ক্যান থেকে মাপা']},
 aCT:{t:'Coeliac trunk',b:'Origin: abdominal aorta',d:'Foregut-এর artery।',l:['স্ক্যান থেকে মাপা']},
 aCHA:{t:'Common hepatic artery',b:'Origin: coeliac trunk',d:'Gastro-duodenal এর শাখা।',l:['স্ক্যান থেকে মাপা']},
 aGDA:{t:'Gastro-duodenal artery',b:'Origin: common hepatic artery',d:`First part-এর পেছন দিয়ে নামে; peptic ulcer এটা ক্ষয় করলে ভয়ানক রক্তক্ষরণ। ${DT('174, 177')}`,l:[SCHV]},
 aSUP:{t:'Supra-duodenal artery (of Wilkie)',b:'Origin: gastro-duodenal artery',d:TERR[1].d,l:[SCHV]},
 aRET:{t:'Retro-duodenal artery',b:'Origin: gastro-duodenal artery (কখনো)',d:TERR[2].d,l:[SCHV]},
 aRGE:{t:'Right gastro-epiploic artery',b:'Origin: gastro-duodenal artery',d:'Stomach-এর greater curvature-এর দিকে যায়।',l:[SCHV]},
 aINF:{t:'Infra-duodenal branch',b:'Origin: right gastro-epiploic artery',d:TERR[3].d,l:[SCHV]},
 aSPDA:{t:'Anterior superior pancreatico-duodenal artery',b:'Origin: gastro-duodenal artery',d:`Ventral arch-এর উপরের অর্ধেক; এর anterior row vasa recta duodenum-এর সামনের পৃষ্ঠে। ${DT('176')}`,l:[SCHV]},
 aSPDP:{t:'Posterior superior pancreatico-duodenal artery',b:'Origin: gastro-duodenal artery',d:`Dorsal arch-এর উপরের অর্ধেক; posterior row vasa recta পেছনের পৃষ্ঠে। ${DT('176')}`,l:[SCHV]},
 aIPDA:{t:'Anterior inferior pancreatico-duodenal artery',b:'Origin: superior mesenteric artery',d:`Ventral arch-এর নিচের অর্ধেক। ${DT('176')}`,l:[SCHV]},
 aIPDP:{t:'Posterior inferior pancreatico-duodenal artery',b:'Origin: superior mesenteric artery',d:`Dorsal arch-এর নিচের অর্ধেক। ${DT('176')}`,l:[SCHV]},
 aSMA:{t:'Superior mesenteric artery',b:'Origin: abdominal aorta',d:'Midgut-এর artery; third part-এর সামনে দিয়ে নামে।',l:['স্ক্যান থেকে মাপা']},
 anaA:{t:'Ventral (anterior) arch anastomosis',b:'Superior + inferior pancreatico-duodenal',d:`দুই artery মেশে; arch থেকে এক সারি vasa recta। দুই সারির মাঝে pancreas-এর head আর bile duct। ${DT('176')}`,l:['মেশার জায়গা স্কিম্যাটিক: major papilla-র লেভেলে ধরা']},
 anaP:{t:'Dorsal (posterior) arch anastomosis',b:'Superior + inferior pancreatico-duodenal',d:`পেছনের arch; posterior row vasa recta শুধু পেছনের পৃষ্ঠে। ${DT('176')}`,l:['মেশার জায়গা স্কিম্যাটিক']},
 lnPD:{t:'Pancreatico-duodenal lymph nodes',b:'',d:`Duodenum-এর lymph এখানে, সেখান থেকে coeliac আর superior mesenteric pre-aortic node-এ। ${DT('176')}`,l:['স্কিম্যাটিক']},
 treitz:{t:'Suspensory muscle of duodenum (ligament of Treitz)',b:'',d:`Oesophageal opening-এর কাছে right crus থেকে উঠে coeliac artery-র পাশ দিয়ে (কখনো ঘিরে) নেমে duodeno-jejunal flexure-এর পেছন-উপরের পৃষ্ঠে লাগে। উপরের এক-তৃতীয়াংশ striated, মাঝের elastic, নিচের unstriped muscle; midgut loop-এর superior retention band থেকে। ${DT('176')}`,l:['স্কিম্যাটিক: right crus, coeliac trunk আর DJ flexure-এর মাপা বিন্দু ধরে']},
 plica:{t:'Circular fold (plica circularis)',b:'',d:`স্থায়ী mucous fold, duodenum-এ ঘন; প্রথম ২.৫ সেমিতে নেই। ${DT('175, 178')}`,l:['স্কিম্যাটিক আংটি']},
 papMaj:{t:'Major duodenal papilla',b:'',d:`Second part-এর posteromedial দেয়ালে, pylorus থেকে ৮–১০ সেমি; চূড়ায় একটা ছিদ্র দিয়ে bile duct আর main pancreatic duct (ampulla of Vater) খোলে। ওপরে plica semicircularis (monk's hood), নিচে plica longitudinalis। ছোট পাথর এখানে আটকে obstructive jaundice। ${DT('175, 177')}`},
 papMin:{t:'Minor duodenal papilla',b:'',d:`Major papilla-র ~২ সেমি ওপরে, সামান্য সামনে; accessory pancreatic duct খোলে। ${DT('175')}`},
 stomach:{t:'Stomach',b:'',d:''},jej:{t:'Jejunum',b:'',d:''},liver:{t:'Liver',b:'',d:''},gb:{t:'Gall bladder',b:'',d:''},panc:{t:'Pancreas',b:'',d:REG[5].d},kidney:{t:'Kidney',b:'',d:''},
 adrR:{t:'Right suprarenal gland',b:'',d:''},ivc:{t:'Inferior vena cava',b:'',d:''},psoasR:{t:'Right psoas major',b:'',d:''},psoasL:{t:'Left psoas major',b:'',d:''},colon:{t:'Colon',b:'',d:''},
 sma:{t:'Superior mesenteric artery (মেশ)',b:'',d:''},smv:{t:'Superior mesenteric vein',b:'',d:'Duodenum-এর vein এতে আর portal vein-এ মেশে।'},rra:{t:'Right renal artery',b:'',d:''},rrv:{t:'Right renal vein',b:'',d:''},
 lra:{t:'Left renal artery',b:'',d:''},lrv:{t:'Left renal vein',b:'',d:''},ureter:{t:'Ureter',b:'',d:''},coel:{t:'Coeliac trunk (মেশ)',b:'',d:''},cha:{t:'Common hepatic artery (মেশ)',b:'',d:''},
 splA:{t:'Splenic artery',b:'',d:''},splV:{t:'Splenic vein',b:'',d:''},ima:{t:'Inferior mesenteric artery',b:'',d:'Third part-এর পেছনে এর শুরু।'},dia:{t:'Diaphragm',b:'',d:''},eso:{t:'Oesophagus',b:'',d:''}};
for(let i=0;i<80;i++){STR['vrA'+i]={t:'Vasa recta (anterior row)',b:'Origin: ventral arch',d:`সামনের পৃষ্ঠ supply করে। ${DT('176')}`,l:[SCHV]};STR['vrP'+i]={t:'Vasa recta (posterior row)',b:'Origin: dorsal arch',d:`শুধু পেছনের পৃষ্ঠ supply করে। ${DT('176')}`,l:[SCHV]}}
for(const k of ['T11','T12','L1','L2','L3','L4'])STR[k]={t:k+' vertebra',b:'',d:''};
const LMX={
 pylorus:['Pylorus (শুরু)',`Duodenum শুরু হয় pylorus থেকে। ${DT('173')}`,()=>[SCAN]],
 supFlex:['Superior duodenal flexure',`First আর second part-এর মাঝে, L1-এর সামনে। ${DT('174')}`,()=>[`এই স্ক্যানে ${M.supFlex}`]],
 infFlex:['Inferior duodenal flexure',`Second আর third part-এর মাঝে, L3-এর নিচের কিনারায়। ${DT('174–175')}`,()=>[`এই স্ক্যানে ${M.infFlex}`]],
 djFlex:['Duodeno-jejunal flexure',`L2-এর বাঁ পাশে, transpyloric plane-এর ১.২৫ সেমি নিচে, মধ্যরেখার ২.৫ সেমি বাঁয়ে; suspensory muscle ধরে রাখে। ${DT('176')}`,()=>[`এই স্ক্যানে ${M.dj.level}, ${dx(M.dj)}`]],
 recSup:['Superior duodenal recess',`সামনে superior duodenal fold; ওপরে বন্ধ, মুখ নিচে। ${DT('177')}`,()=>['জায়গা স্কিম্যাটিক']],
 recInf:['Inferior duodenal recess',`বন্ধ মাথা নিচে, মুখ ওপরে; সামনে inferior duodenal fold। ${DT('177')}`,()=>['জায়গা স্কিম্যাটিক']],
 recPara:['Paraduodenal recess',`বাঁ দিকে বন্ধ, মুখ ডানে; সামনে paraduodenal fold-এ inferior mesenteric vein। এসব recess-এ internal hernia হয়ে intestinal obstruction। ${DT('177')}`,()=>['জায়গা স্কিম্যাটিক']],
 recRetro:['Retroduodenal recess',`Third আর fourth part-এর মিলনের পেছনে উপরে উঠে যায়। ${DT('177')}`,()=>['জায়গা স্কিম্যাটিক']]};
function lmInfo(id){
 let m=id.match(/^r~(\d+)$/);if(m){const o=REG[m[1]];return {inf:{...o,l:[SCAN,'Surface-এর বাইরের দিকে সোজা গেলে প্রথম যে structure']},lab:o.t,kind:'lm',type:'surf',quiz:true,quizName:o.t,show:['rel','relP']}}
 m=id.match(/^p~(\d+)$/);if(m){const o=PARTS[m[1]];return {inf:o,lab:o.t,kind:'lm',type:'part',quiz:true,quizName:o.t,show:'parts'}}
 if(LMX[id]){const o=LMX[id];return {inf:{t:o[0],b:'',d:o[1],l:o[2]()},lab:o[0],kind:'lm',type:id.startsWith('rec')?'open':'elev',quiz:true,quizName:o[0],show:id.startsWith('rec')?'treitz':['parts','treitz']}}
 if(id==='papMaj'||id==='papMin'){const o=STR[id];return {inf:{...o,l:[`এই স্ক্যানে pylorus থেকে কেন্দ্ররেখা বরাবর ${M.papDist} সেমি ধরে বসানো (স্কিম্যাটিক জায়গা)`]},lab:o.t,kind:'lm',type:'open',quiz:true,quizName:o.t,show:['inside','parts']}}
 if(STR[id]){const o=STR[id];return {inf:o,lab:o.t,kind:'lm',type:id.startsWith('a')&&id!=='aorta'||id==='aorta'?'art':id==='treitz'?'groove':'node',quiz:true,quizName:o.t,show:id==='treitz'?['treitz','blood']:'blood'}}
 return {inf:{t:id,b:'',d:''},lab:id,kind:'lm',type:'part',quiz:false,show:'none'};
}
const STYLE={art:['#e0443e',1],liver:['#8d5a3c',1],gb:['#5f9e4a',1],panc:['#e6c27a',1],kidney:['#b0413e',1],adrenal:['#f2c14e',1],stomach:['#e8a87c',1],jej:['#f0b7a4',1],colon:['#9cc5a1',1],
 eso:['#d79a8e',1],ureter:['#f2e8cf',1],pap:['#ffd166',1],plica:['#f3c4b8',1],lymph:['#9be15d',1],treitzg:['#8e2a23',1]};
const VIEWS={ant:[0,.1,1],post:[0,.1,-1],sup:[0,1,.12],inf:[0,-1,.12],rlat:[-1,.1,.0001],llat:[1,.1,.0001],aobl:[-.35,.2,1]};
const CUTS={
 cor:{t:'Coronal (papilla দিয়ে)',n:[0,0,-1],o:-M.cut.front,view:[[0,.1,1],320],card:{t:'Coronal কাটা',b:'সামনের অর্ধেক সরানো',d:'Second part-এর ভেতরে posteromedial দেয়ালে major papilla (হলুদ) আর তার ওপরে minor papilla; circular fold-এর আংটি।'}},
 sag:{t:'Sagittal (second part)',n:[1,0,0],o:M.cut.x2,view:[[-1,.1,.05],320],card:{t:'Sagittal কাটা',b:'ডান অংশ সরানো',d:'Second part-এর ভেতরের দেয়াল আর C-এর ভেতরে pancreas-এর head।'}}};
const B={id:'duodenum',startMode:'parts',PARTS,REG,TERR,CH,STR,STYLE,views:VIEWS,target:[0,0,0],dist:360,cuts:CUTS,minDist:40,maxDist:1100,innerP:false,
 baseColor:'#e9a593',boneRough:.5,cutCap:'#b4675c',boneLook:{f:.35,b:.3,m:.15,tr:.3,cc:.55,sh:.3},peelBone:false,partLabel:'Part',regLabel:'Relation',terrLabel:'Artery',
 MK:[['part','Part'],['elev','Flexure'],['open','Papilla, recess'],['surf','Relation'],['art','Artery'],['node','Lymph node'],['groove','Suspensory muscle']],
 mkNote:'বিন্দুতে বা duodenum-এর গায়ে ট্যাপ করলে নাম আসে। পাশের organ দুইবার ট্যাপে (বা চেপে ধরে) সরান।',
 modes:{
  parts:{paint:'parts',layers:{},view:['ant',360],card:{t:'চার অংশ',b:'C-আকৃতি, pancreas-এর head ঘিরে',d:`Small intestine-এর শুরুর ফোলা ও স্থির অংশ, mesentery নেই। দৈর্ঘ্য ১২ আঙুল (~২৫ সেমি): first ৫, second ৮–১০, third ১০, fourth ২.৫ সেমি। ${DT('173')}`,l:[`এই স্ক্যানে মোট ${M.len.total} সেমি: ${M.len.p1} + ${M.len.p2} + ${M.len.p3} + ${M.len.p4}`,'অংশের সীমা: কেন্দ্ররেখার দিক থেকে (নিচে নামা শুরু, বাঁয়ে যাওয়া শুরু, aorta-র সামনে)']}},
  rel:{paint:'reg',layers:{},view:['ant',360],card:{t:'সামনের সম্পর্ক',b:'রঙ = কী ছোঁয়',d:`Liver, gall bladder, transverse colon, jejunum, superior mesenteric vessels, stomach। ${DT('173–176')}`,l:[SCAN,'Organ দেখতে লেয়ার চালু করুন']}},
  relP:{paint:'reg',layers:{},view:['post',360],card:{t:'পেছনের সম্পর্ক',b:'রঙ = কী ছোঁয়',d:`Right kidney, renal vessels, IVC, psoas, aorta, left renal vessels; ভেতরের দিকে pancreas। ${DT('173–176')}`,l:[SCAN]}},
  blood:{paint:'terr',layers:{art:1,panc:1,lymph:1},boneOp:.75,view:['aobl',380],card:{t:'Artery',b:'Aorta থেকে: coeliac → hepatic → gastro-duodenal; SMA → inferior PD',d:`First part: end artery (supra-duodenal of Wilkie, কখনো retro-duodenal, infra-duodenal)। বাকিটা: superior আর inferior pancreatico-duodenal artery-র ventral ও dorsal arch; প্রতিটা arch থেকে এক সারি vasa recta, সামনেরটা সামনের পৃষ্ঠে, পেছনেরটা পেছনে; দুই সারির মাঝে pancreas-এর head আর bile duct। Vein: superior mesenteric vein ও portal vein। Lymph: pancreatico-duodenal node → coeliac ও superior mesenteric node। Nerve: coeliac ও superior mesenteric plexus (T9–T10 sympathetic) আর vagus। ${DT('174, 176–177')}`,l:[SCHV,'প্রতিটা artery-তে ট্যাপ করলে origin দেখায়; pancreas দুইবার ট্যাপে সরান']}},
  peri:{paint:'ch',chan:'peri',chLabel:'Peritoneum',view:['ant',360],card:{t:'Peritoneum',b:'ঢাকা বনাম retroperitoneal',d:`Duodenum fixed, mesentery নেই; বেশিরভাগ retroperitoneal। First part-এর শুরু দুই দিকেই peritoneum-এ ঢাকা (movable)। ${DT('173–176')}`,l:['সীমা: সামনে-মুখী পৃষ্ঠ = ঢাকা, পেছন = non-peritoneal, colon আর mesentery-র আড়াআড়ি জায়গা বাদ (স্কিম্যাটিক)']}},
  dev:{paint:'ch',chan:'dev',chLabel:'Development',view:['ant',360],card:{t:'Development',b:'Foregut আর midgut',d:`Ampulla of Vater পর্যন্ত foregut, নিচে midgut; muscle ও অন্য স্তর splanchnic mesoderm। Stomach-এর সাথে ঘুরে ডানে যায়, পেছনের peritoneum zygosis-এ মিলিয়ে fixed হয়। ${DT('177')}`,l:['সীমা = major papilla-র লেভেল']}},
  inside:{paint:'parts',layers:{inside:1,panc:1},cuts:['cor','sag'],markers:true,clipLayers:['inside','panc'],view:null,card:{t:'ভেতর (second part)',b:'কাটা অংশে papilla',d:PARTS[2].d}},
  treitz:{paint:'parts',layers:{treitz:1,art:1,vert:1},view:['aobl',380],card:{t:'Suspensory muscle ও recess',b:'DJ flexure-এর চারপাশ',d:`${STR.treitz.d} DJ flexure-এর চারপাশে চারটা peritoneal recess: superior, inferior, paraduodenal, retroduodenal; এখানে internal hernia। ${DT('176–177')}`,l:['Suspensory muscle আর recess-এর জায়গা স্কিম্যাটিক']}},
  quiz:{paint:'parts'}
 },relLegend:[],relLabels:[],muscleLabels:[],mkLift:2};
B.lmInfo=lmInfo;window.BONE=B;
}
