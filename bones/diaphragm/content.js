/* Diaphragm: লেখা ও কনফিগারেশন। রেফারেন্স: A.K. Datta, Essentials of Human Anatomy, Part-I, Abdomen and its Walls, পৃ. 146–149।
   PARTS = origin অনুযায়ী muscular part + central tendon-এর তিন leaflet (tendon স্কিম্যাটিক), REG = surface ও সম্পর্ক (স্ক্যানে ছোঁয়া),
   TERR = nerve supply। medical term সবসময় English। */
{
const D=window.DATA,M=D.meas;
const SCAN='স্ক্যান থেকে মাপা';const DT=p=>`Datta I, পৃ. ${p}`;
const SCH='Central tendon স্ক্যানে আলাদা নেই: IVC opening-এর জায়গা থেকে মাপা স্কিম্যাটিক trefoil';
const dx=(o)=>o.dx<0?`মধ্যরেখার ${(-o.dx).toFixed(1)} সেমি ডানে`:o.dx>0?`মধ্যরেখার ${o.dx.toFixed(1)} সেমি বাঁয়ে`:'মধ্যরেখায়';
const PARTS={
 1:{c:'#ffd166',t:'Sternal part',b:'Origin: xiphoid process',d:`Xiphoid process-এর পেছন থেকে দুইটা মাংসল slip। সবচেয়ে ছোট fibre। ${DT('147')}`,l:[SCAN]},
 2:{c:'#f4845f',t:'Costal part (right)',b:'Origin: lower six ribs ও costal cartilage',d:`নিচের ছয়টা rib আর তাদের costal cartilage-এর ভেতরের পৃষ্ঠ থেকে; transversus abdominis-এর সাথে আঙুলের মতো জড়ানো (interdigitation)। ৯ম costal cartilage থেকে ওঠা fibre সবচেয়ে লম্বা। ${DT('147')}`,l:[SCAN]},
 3:{c:'#f7b267',t:'Costal part (left)',b:'Origin: lower six ribs ও costal cartilage',d:`ডান পাশের মতো। ${DT('147')}`,l:[SCAN]},
 4:{c:'#7b2cbf',t:'Right crus',b:'Origin: L1–L3 body ও disc',d:`বড় আর বেশি মাংসল: উপরের তিন lumbar vertebra-র body ও intervertebral disc-এর সামনে থেকে। এর fibre দুই ভাগ হয়ে oesophageal opening তৈরি করে। Oesophageal opening-এর কাছে suspensory muscle of duodenum (duodeno-jejunal flexure পর্যন্ত) এখান থেকে ওঠে। ভারী liver ঠেলে নামাতে বেশি কাজ করে। ${DT('147')}`,l:[`এই স্ক্যানে নিচের মাথা ${M.crusR}-এর লেভেলে`]},
 5:{c:'#b185db',t:'Left crus',b:'Origin: L1–L2 body ও disc',d:`শুধু উপরের দুই lumbar vertebra-র body ও disc থেকে। Gastro-phrenic ligament দিয়ে stomach-এর cardiac end-এর পেছনের bare area-র সাথে যুক্ত। দুই crus মধ্যরেখায় median arcuate ligament দিয়ে জোড়া। ${DT('147')}`,l:[`এই স্ক্যানে নিচের মাথা ${M.crusL}-এর লেভেলে`]},
 6:{c:'#2a9d8f',t:'From right medial arcuate ligament',b:'Lumbar (vertebral) origin',d:`Medial arcuate ligament (medial lumbocostal arch): psoas fascia মোটা হয়ে তৈরি, psoas major-এর সামনে দিয়ে L1 (বা L2) body থেকে L1 transverse process-এর মাথা পর্যন্ত। ${DT('147')}`,l:[SCAN]},
 7:{c:'#57cc99',t:'From left medial arcuate ligament',b:'Lumbar (vertebral) origin',d:`ডান পাশের মতো। ${DT('147')}`,l:[SCAN]},
 13:{c:'#4ea8de',t:'From right lateral arcuate ligament',b:'Lumbar (vertebral) origin',d:`Lateral arcuate ligament (lateral lumbocostal arch): thoraco-lumbar fascia-র anterior layer মোটা হয়ে তৈরি, quadratus lumborum-এর সামনে দিয়ে L1 transverse process-এর মাথা থেকে 12th rib-এর নিচের কিনারা পর্যন্ত। ${DT('147')}`,l:[SCAN]},
 14:{c:'#8ecae6',t:'From left lateral arcuate ligament',b:'Lumbar (vertebral) origin',d:`ডান পাশের মতো। ${DT('147')}`,l:[SCAN]},
 10:{c:'#f3efe2',t:'Central tendon: median leaflet',b:'Insertion',d:`সব fibre central tendon-এ insert করে। Tendon trefoil leaf-এর মতো: median, right, left leaflet। Median leaflet সামনে, sternum-এর কাছে; এর ওপর pericardium জোড়া। ${DT('147')}`,l:[SCH]},
 11:{c:'#d8cfb8',t:'Central tendon: right leaflet',b:'Insertion',d:`Median আর right leaflet-এর মিলনে vena caval opening। ${DT('147')}`,l:[SCH]},
 12:{c:'#c3cdd8',t:'Central tendon: left leaflet',b:'Insertion',d:`Vena caval opening-এর বাঁয়ে central point of decussation, সেখান থেকে চারটা diagonal band ছড়ায়। ${DT('147')}`,l:[SCH]}
};
const REG={
 1:{c:'#bfe3f2',t:'Thoracic surface (diaphragmatic pleura)',b:'',d:`উপরের পৃষ্ঠ: diaphragmatic pleura আর endothoracic fascia দিয়ে ঢাকা।`},
 2:{c:'#f08f8a',t:'Base of right lung',b:'',d:`Right cupola-র ওপর right lung-এর base বসে; নিচে liver। ${DT('28, 146')}`},
 3:{c:'#c9b3e6',t:'Base of left lung',b:'',d:`Left cupola-র ওপর; নিচে stomach ও spleen। ${DT('28, 146')}`},
 4:{c:'#c97a6d',t:'Pericardium (heart)',b:'',d:`Fibrous pericardium central tendon-এর সাথে জোড়া, তাই heart-এর inferior surface diaphragm-এর ওপর বসে।`},
 5:{c:'#f0d9c4',t:'Abdominal surface (peritoneum)',b:'',d:`নিচের পৃষ্ঠ: বেশিরভাগ peritoneum দিয়ে ঢাকা।`},
 6:{c:'#8d5a3c',t:'Liver',b:'',d:`Right cupola-র নিচে liver; bare area সরাসরি diaphragm ছোঁয়। Liver-এর জন্য right cupola উঁচু। ${DT('146')}`},
 7:{c:'#e8a87c',t:'Stomach (fundus)',b:'',d:`Left cupola-র নিচে fundus; gastro-phrenic ligament। ${DT('147')}`},
 9:{c:'#9b5fc0',t:'Spleen',b:'',d:'Left cupola-র পেছন-বাঁ অংশের নিচে।'},
 10:{c:'#b0413e',t:'Right kidney',b:'',d:'পেছনের অংশে, lateral arcuate ligament-এর কাছে।'},
 11:{c:'#c75b55',t:'Left kidney',b:'',d:'পেছনের অংশে।'},
 12:{c:'#f2c14e',t:'Right suprarenal gland',b:'',d:'Right crus-এর পাশে।'},
 13:{c:'#e9b949',t:'Left suprarenal gland',b:'',d:'Left crus-এর পাশে।'},
 14:{c:'#6a994e',t:'Psoas major',b:'',d:`সামনে দিয়ে medial arcuate ligament যায়। ${DT('147')}`},
 15:{c:'#a7c957',t:'Quadratus lumborum',b:'',d:`সামনে দিয়ে lateral arcuate ligament যায়। ${DT('147')}`},
 16:{c:'#4a78e0',t:'Inferior vena cava',b:'',d:`Vena caval opening দিয়ে যায়; IVC-র wall opening-এর fibrous ring-এ জোড়া। ${DT('147')}`},
 17:{c:'#d79a8e',t:'Oesophagus',b:'',d:`Oesophageal opening দিয়ে যায়; phreno-oesophageal ligament। ${DT('147–148')}`},
 18:{c:'#e0443e',t:'Aorta',b:'',d:`Aortic opening: diaphragm-এর পেছনে, দুই crus-এর মাঝে, median arcuate ligament-এর পেছনে। ${DT('148')}`},
 19:{c:'#d9c39a',t:'Vertebral origin (L1–L3)',b:'',d:`Crus-এর origin: lumbar vertebra-র body ও disc। ${DT('147')}`},
 20:{c:'#9fd6cf',t:'Costal origin (rib ও costal cartilage)',b:'',d:`নিচের ছয়টা rib আর cartilage-এর ভেতরের পৃষ্ঠ। ${DT('147')}`},
 21:{c:'#ffd166',t:'Sternal origin (xiphoid)',b:'',d:`Xiphoid process-এর পেছন। ${DT('147')}`}
};
const TERR={
 1:{c:'#3a86ff',t:'Right phrenic nerve: motor + sensory',d:`Right phrenic oesophageal opening-এর ডান কিনারা পর্যন্ত ডান অংশ supply করে। Central অংশের sensory-ও phrenic। ${DT('148')}`},
 2:{c:'#fb8500',t:'Left phrenic nerve: motor + sensory',d:`Left phrenic oesophageal opening-এর বাঁ কিনারা পর্যন্ত বাঁ অংশ। ${DT('148')}`},
 3:{c:'#9cc3ff',t:'Right phrenic motor · lower intercostal sensory',d:`Peripheral অংশ: motor phrenic, কিন্তু sensory নিচের ৬–৭টা intercostal nerve। ${DT('148')}`},
 4:{c:'#ffc685',t:'Left phrenic motor · lower intercostal sensory',d:`Peripheral অংশ: motor phrenic, sensory নিচের ৬–৭টা intercostal nerve। ${DT('148')}`}
};
const STR={ivc:{t:'Inferior vena cava',b:'',d:REG[16].d},eso:{t:'Oesophagus',b:'',d:REG[17].d},aorta:{t:'Aorta',b:'',d:REG[18].d},coeliac:{t:'Coeliac trunk',b:'',d:'Median arcuate ligament-এর ঠিক নিচে aorta থেকে ওঠে।'},
 liver:{t:'Liver',b:'',d:REG[6].d},stomach:{t:'Stomach',b:'',d:REG[7].d},spleen:{t:'Spleen',b:'',d:REG[9].d},kidney:{t:'Kidney',b:'',d:''},adrenal:{t:'Suprarenal gland',b:'',d:''},
 heart:{t:'Heart',b:'',d:REG[4].d},lung:{t:'Lung',b:'',d:''},psoas:{t:'Psoas major',b:'',d:REG[14].d},ql:{t:'Quadratus lumborum',b:'',d:REG[15].d},
 ta:{t:'Transversus abdominis',b:'',d:'Costal origin-এ diaphragm-এর সাথে interdigitation।'},xiph:{t:'Xiphoid process',b:'',d:''},stBody:{t:'Body of sternum',b:'',d:''},cart:{t:'Costal cartilage',b:'',d:''},disc:{t:'Intervertebral disc',b:'',d:''},
 ligMAR:{t:'Right medial arcuate ligament',b:'স্কিম্যাটিক',d:`${PARTS[6].d} পেছন দিয়ে sympathetic trunk (কখনো least splanchnic nerve) যায়। ${DT('148')}`,l:['স্ক্যানে ligament নেই; L1 body, L1 transverse process আর psoas-এর সামনের পৃষ্ঠ মেপে আঁকা']},
 ligMAL:{t:'Left medial arcuate ligament',b:'স্কিম্যাটিক',d:`পেছন দিয়ে sympathetic trunk। ${DT('148')}`,l:['স্ক্যানে ligament নেই; মাপা বিন্দু ধরে আঁকা']},
 ligLAR:{t:'Right lateral arcuate ligament',b:'স্কিম্যাটিক',d:`${PARTS[13].d} পেছন দিয়ে subcostal vessels ও nerve যায়। ${DT('148')}`,l:['স্ক্যানে ligament নেই; L1 transverse process, 12th rib আর quadratus lumborum মেপে আঁকা']},
 ligLAL:{t:'Left lateral arcuate ligament',b:'স্কিম্যাটিক',d:`পেছন দিয়ে subcostal vessels ও nerve। ${DT('148')}`,l:['স্ক্যানে ligament নেই; মাপা বিন্দু ধরে আঁকা']},
 ligMed:{t:'Median arcuate ligament',b:'স্কিম্যাটিক',d:`দুই crus-কে মধ্যরেখায় জোড়ে; aortic opening-এর সামনের সীমানা। ${DT('147–148')}`,l:['স্ক্যানে ligament নেই; aorta-র সামনে দুই crus যেখানে মেলে সেখানে আঁকা']}};
const SCHN='স্কিম্যাটিক পথ: স্ক্যানে nerve নেই; Datta-র বর্ণনা মেনে পাশের মাপা structure (scalenus anterior, subclavian vessels, SVC, arch, heart, rib) ঘেঁষে আঁকা';
const NV={
 phrenicR:['Right phrenic nerve',`C3, C4, C5-এর ventral ramus থেকে neck-এ scalenus anterior-এর lateral কিনারায় তৈরি; scalenus anterior-এর সামনে দিয়ে নেমে subclavian vein-এর পেছন আর subclavian artery-র সামনে দিয়ে thorax-এ ঢোকে। তারপর right brachiocephalic vein, SVC, right atrium-এর pericardium আর IVC-র ডান পাশ ঘেঁষে নামে (lung root-এর সামনে), central tendon ফুঁড়ে বা IVC opening দিয়ে abdominal surface-এ যায়। Diaphragm-এর একমাত্র motor nerve। ${DT('148')}`],
 phrenicL:['Left phrenic nerve',`C3–C5 থেকে; thorax-এ left common carotid আর left subclavian artery-র মাঝে নামে, arch of aorta-র বাঁ পাশ পার হয়, left ventricle-এর pericardium-এর ওপর দিয়ে নেমে central tendon-এর সামনে left cupola-র muscular অংশ ফোঁড়ে। ${DT('148')}`],
 pierceR:['Right phrenic: diaphragm-এ ঢোকার জায়গা',`Central tendon-এ, vena caval opening-এর কাছে (কিছু শাখা opening দিয়েই যায়)। ${DT('147')}`],
 pierceL:['Left phrenic: diaphragm ফোঁড়ার জায়গা',`Central tendon-এর সামনে left cupola-র muscular অংশে। ${DT('148')}`],
 brAM:['Antero-medial (sternal) branch','Abdominal surface-এ সামনে sternal অংশের দিকে।'],brAL:['Antero-lateral branch','সামনে-পাশে costal অংশের দিকে।'],
 brPM:['Postero-medial (crural) branch','পেছনে crus-এর দিকে।'],brPL:['Postero-lateral branch','পেছন-পাশে costal ও arcuate অংশের দিকে।'],
 rootC3:['C3 root','C3-এর ventral ramus থেকে ছোট শাখা।'],rootC4:['C4 root','প্রধান root।'],rootC5:['C5 root','C5 থেকে; কখনো nerve to subclavius হয়ে accessory phrenic।']};
const sideNm=s=>s==='R'?'right':'left';
function nvInfo(id){
 let m=id.match(/^(phrenic|pierce)(R|L)$/);if(m){const o=NV[id];const l=[SCHN];if(m[1]==='phrenic'&&M.nerve)l.push(`আঁকা পথের দৈর্ঘ্য neck থেকে diaphragm পর্যন্ত প্রায় ${M.nerve['len'+m[2]]} সেমি`);return {t:o[0],b:'',d:o[1],l}}
 m=id.match(/^(br(?:AM|AL|PM|PL))(R|L)$/);if(m){const o=NV[m[1]];return {t:`${o[0]} (${sideNm(m[2])} phrenic)`,b:'',d:`${o[1]} Phrenic diaphragm ফুঁড়ে abdominal surface-এ চার শাখায় ভাগ হয়ে muscle supply করে। ${DT('148')}`,l:[SCHN]}}
 m=id.match(/^(root(?:C3|C4|C5))(R|L)$/);if(m){const o=NV[m[1]];return {t:`${o[0]} of ${sideNm(m[2])} phrenic nerve`,b:'',d:`${o[1]} Phrenic nerve C3, C4, C5 থেকে তৈরি: development-এ এই segment-এর myotome septum transversum-এ ঢোকে, তাদের nerve মিলে phrenic। ${DT('148–149')}`,l:[SCHN]}}
 m=id.match(/^ic(\d+)(R|L)$/);if(m){return {t:`${m[1]}th intercostal nerve (${sideNm(m[2])})`,b:'',d:`T${m[1]}-এর ventral ramus; intervertebral foramen থেকে বেরিয়ে ${m[1]}th rib-এর নিচের কিনারার costal groove ধরে সামনে যায়। নিচের ৬–৭টা intercostal nerve diaphragm-এর peripheral অংশের sensory supply দেয় (motor নয়)। ${DT('148')}`,l:[SCHN]}}
 m=id.match(/^tw(\d+)(R|L)$/);if(m){return {t:`${m[1]}th intercostal nerve: diaphragm-এর শাখা`,b:'',d:`Peripheral অংশে sensory শাখা। ${DT('148')}`,l:[SCHN]}}
 return null;
}
for(const id of ['phrenicR','phrenicL','pierceR','pierceL',...['AM','AL','PM','PL'].flatMap(k=>['br'+k+'R','br'+k+'L']),...['C3','C4','C5'].flatMap(k=>['root'+k+'R','root'+k+'L']),...[6,7,8,9,10,11].flatMap(n=>['ic'+n+'R','ic'+n+'L','tw'+n+'R','tw'+n+'L'])]){STR[id]=nvInfo(id)}
Object.assign(STR,{cv:{t:'Cervical vertebra (C3–C6)',b:'',d:''},scalene:{t:'Scalenus anterior',b:'',d:'Phrenic nerve এর সামনের পৃষ্ঠ দিয়ে lateral থেকে medial-এ নামে।'},svc:{t:'Superior vena cava',b:'',d:'Right phrenic এর ডান পাশ ঘেঁষে নামে।'},
 rbcv:{t:'Right brachiocephalic vein',b:'',d:''},lbcv:{t:'Left brachiocephalic vein',b:'',d:''},rscv:{t:'Right subclavian vein',b:'',d:'Phrenic এর পেছন দিয়ে thorax-এ ঢোকে।'},lscv:{t:'Left subclavian vein',b:'',d:'Phrenic এর পেছন দিয়ে thorax-এ ঢোকে।'},
 rsca:{t:'Right subclavian artery',b:'',d:''},lsca:{t:'Left subclavian artery',b:'',d:'Left phrenic left common carotid আর এর মাঝে নামে।'},rcca:{t:'Right common carotid artery',b:'',d:''},lcca:{t:'Left common carotid artery',b:'',d:''},arch:{t:'Arch of aorta',b:'',d:'Left phrenic এর বাঁ পাশ পার হয় (vagus-এর সামনে)।'},T6:{t:'T6 vertebra',b:'',d:''},rib6:{t:'6th rib',b:'',d:''}});
for(const k of ['T7','T8','T9','T10','T11','T12','L1','L2','L3'])STR[k]={t:k+' vertebra',b:'',d:''};
for(let i=7;i<=12;i++)STR['rib'+i]={t:`${i}th rib`,b:'',d:i>=7?'Costal origin-এর অংশ।':''};
const OPN={
 opIVC:['Vena caval opening',`Central tendon-এ median আর right leaflet-এর মিলনে; T8/T9 disc-এর সামনে, মধ্যরেখার ২.৫ সেমি ডানে; চারকোনা। যায়: IVC (wall fibrous ring-এ জোড়া), right phrenic nerve-এর কয়েকটা শাখা, liver-এর কিছু lymph vessel। Inspiration-এ diaphragm সংকুচিত হলে opening বড় হয়, right atrium-এ বেশি রক্ত ঢোকে। ${DT('147')}`,M.ivc,'T8/T9 disc · ২.৫ সেমি ডানে'],
 opEso:['Oesophageal opening',`Muscular অংশে, T10-এর লেভেলে, মধ্যরেখার ১.২৫ সেমি বাঁয়ে; ডিম্বাকার; right crus-এর fibre দুই ভাগ হয়ে তৈরি। যায়: oesophagus, anterior ও posterior vagal trunk (যথাক্রমে left ও right vagus থেকে), left gastric vessel-এর oesophageal শাখা, liver-এর lymphatics; phreno-oesophageal ligament। Inspiration-এ সরু হয়: stomach থেকে খাবার ফেরা আটকায়, তাই একসাথে শ্বাস নেওয়া আর গেলা যায় না। ${DT('147–148')}`,M.eso,'T10 · ১.২৫ সেমি বাঁয়ে'],
 opAo:['Aortic opening',`আসলে diaphragm-এর পেছনে (osseo-aponeurotic); T12-এর নিচের কিনারায়, মধ্যরেখার সামান্য বাঁয়ে; গোল। সামনে median arcuate ligament, পেছনে T12 body, দুই পাশে crus। যায় (বাঁ থেকে ডানে): abdominal aorta, thoracic duct, কখনো azygos vein। সংকোচনে কোনো পরিবর্তন হয় না। ${DT('148')}`,M.ao,'T12-এর নিচের কিনারা · সামান্য বাঁয়ে'],
 gapSCR:['Space of Larrey (right)',`Sternal আর 7th costal cartilage-এর origin-এর মাঝে ত্রিকোণ ফাঁক: superior epigastric vessels আর liver-এর কিছু lymphatics যায়। বড় হলে foramen of Morgagni; sternal origin না হলে এখান দিয়ে hernia। ${DT('148')}`],
 gapSCL:['Space of Larrey (left)',`Sternal আর 7th costal cartilage-এর origin-এর মাঝে ত্রিকোণ ফাঁক: superior epigastric vessels আর lymphatics। ${DT('148')}`]};
const LMX={cupR:['Right cupola',`Liver-এর জন্য right cupola বাঁয়েরটার চেয়ে একটু উঁচু। ${DT('146')}`,()=>[`এই স্ক্যানে সবচেয়ে উঁচু বিন্দু ${M.cupR.level}-এর লেভেলে; left cupola-র চেয়ে ${M.cupDiff} সেমি উঁচু`]],
 cupL:['Left cupola',`Left lung-এর base এর ওপর বসে, নিচে stomach-এর fundus ও spleen। Left phrenic nerve central tendon-এর সামনে left cupola ফোঁড়ে। ${DT('146, 148')}`,()=>[`এই স্ক্যানে ${M.cupL.level}-এর লেভেলে`]],
 crusR:['Right crus: lower end',PARTS[4].d,()=>[`এই স্ক্যানে ${M.crusR}`]],crusL:['Left crus: lower end',PARTS[5].d,()=>[`এই স্ক্যানে ${M.crusL}`]]};
function lmInfo(id){
 let m=id.match(/^r~(\d+)$/);if(m){const o=REG[m[1]];return {inf:{...o,l:[SCAN]},lab:o.t,kind:'lm',type:'surf',quiz:true,quizName:o.t,show:+m[1]<=4?'surfT':'surfA'}}
 m=id.match(/^p~(\d+)$/);if(m){const o=PARTS[m[1]];return {inf:o,lab:o.t,kind:'lm',type:'part',quiz:true,quizName:o.t,show:'parts'}}
 if(OPN[id]){const o=OPN[id],t=o[0];const l=o[2]?[`বই: ${o[3]}`,`এই স্ক্যানে: ${o[2].level}, ${dx(o[2])}`]:[SCAN];return {inf:{t,b:'',d:o[1],l},lab:t,kind:'lm',type:'open',quiz:true,quizName:t,show:['open','cut']}}
 if(LMX[id]){const o=LMX[id];return {inf:{t:o[0],b:'',d:o[1],l:o[2]()},lab:o[0],kind:'lm',type:'elev',quiz:true,quizName:o[0],show:id.startsWith('crus')?['parts','post']:['parts','surfT']}}
 {const o=nvInfo(id);if(o)return {inf:o,lab:o.t,kind:'lm',type:id.startsWith('pierce')?'open':'node',quiz:/^(phrenic|pierce|ic)/.test(id),quizName:o.t,show:'nerve'}}
 if(STR[id]&&id.startsWith('lig')){const o=STR[id];return {inf:o,lab:o.t,kind:'lm',type:'groove',quiz:true,quizName:o.t,show:['post','open']}}
 return {inf:{t:id,b:'',d:''},lab:id,kind:'lm',type:'part',quiz:false,show:'none'};
}
const STYLE={ntr:['#ffe08a',1],lig:['#fff4cf',1],liver:['#8d5a3c',1],stomach:['#e8a87c',1],spleen:['#9b5fc0',1],kidney:['#b0413e',1],adrenal:['#f2c14e',1],eso:['#d79a8e',1],heart:['#c97a6d',.9],lung:['#f0b8b2',.35]};
const VIEWS={ant:[0,.25,1],post:[0,.15,-1],sup:[0,1,.12],inf:[0,-1,.12],rlat:[-1,.1,.0001],llat:[1,.1,.0001],ainf:[0,-.75,.65],nfront:[.25,.35,1]};
const C=M.cut;
const CUTS={
 sagIVC:{t:'Sagittal (IVC opening দিয়ে)',n:[1,0,0],o:C.ivcX,view:[[-1,.1,.05],420],card:{t:'Sagittal কাটা',b:'ডান অংশ সরানো, ডান দিক থেকে',d:'Vena caval opening দিয়ে কাটা: central tendon-এর উঁচু অংশে IVC ঢোকে; সামনে sternal আর costal part, পেছনে right crus নিচে নামে।'}},
 sagMid:{t:'Sagittal (aortic opening দিয়ে)',n:[1,0,0],o:C.aoX,view:[[-1,.1,.05],420],card:{t:'Sagittal কাটা',b:'মধ্যরেখার কাছে',d:'Aorta diaphragm-এর ভেতর দিয়ে না গিয়ে পেছনে, median arcuate ligament-এর পেছন দিয়ে যায়; সামনে oesophagus muscular opening দিয়ে।'}},
 cor:{t:'Coronal (vertebral body-র সামনে)',n:[0,0,-1],o:-C.vfront-4,view:[[0,.1,1],460],card:{t:'Coronal কাটা',b:'সামনের অংশ সরানো',d:'পেছনের দেয়াল সামনে থেকে: দুই crus, median arcuate, medial ও lateral arcuate ligament, psoas আর quadratus lumborum।'}},
 tr:{t:'Transverse (T10)',n:[0,-1,0],o:-C.t10,view:[[0,1,.15],440],card:{t:'Transverse কাটা',b:'উপরের অংশ সরানো, উপর থেকে',d:'Dome কেটে ফেলায় নিচের liver, stomach, spleen আর তিন opening-এর জায়গা দেখা যায়।'}}};
const B={id:'diaphragm',innerP:false,startMode:'parts',PARTS,REG,TERR,STR,STYLE,views:VIEWS,target:[0,0,0],dist:520,cuts:CUTS,minDist:60,maxDist:1500,
 baseColor:'#a8483f',boneRough:.55,cutCap:'#7a2a24',boneLook:{f:.35,b:.35,m:.12,tr:.25,cc:.4,sh:.35},peelBone:false,partLabel:'Part',regLabel:'Relation',terrLabel:'Nerve supply',
 MK:[['part','Part'],['surf','Surface / relation'],['open','Opening, gap'],['groove','Ligament (স্কিম্যাটিক)'],['elev','Cupola, crus'],['node','Nerve']],
 mkNote:'বিন্দুতে বা diaphragm-এর গায়ে ট্যাপ করলে নাম আসে। পাশের structure দুইবার ট্যাপে (বা চেপে ধরে) সরান।',
 modes:{
  parts:{paint:'parts',layers:{vert:1,rib:1,stern:1},view:['ant',520],card:{t:'অংশ: origin আর insertion',b:'রঙ = কোথা থেকে fibre ওঠে',d:`Thoraco-abdominal muscular partition; উপরে দুইটা গম্বুজ (cupola), ডানটা একটু উঁচু। চারপাশ muscular (striated), মাঝখান tendinous। Origin তিন দলে: sternal (xiphoid), costal (নিচের ছয় rib ও cartilage), vertebral বা lumbar (দুই crus, medial ও lateral arcuate ligament)। সব fibre central tendon-এ insert করে। ${DT('146–147')}`,l:[`এই স্ক্যানে right cupola ${M.cupDiff} সেমি উঁচু; right crus ${M.crusR} পর্যন্ত, left crus ${M.crusL} পর্যন্ত`,'Muscular অংশের ভাগ: প্রতিটা বিন্দু মেশের ওপর যে origin-এর সবচেয়ে কাছে',SCH]}},
  post:{paint:'parts',layers:{vert:1,lig:1,muscle:1},view:['ainf',430],card:{t:'Vertebral (lumbar) origin',b:'সামনে-নিচ থেকে (abdomen-এর ভেতর থেকে)',d:`দুই crus (ডান L1–L3, বাঁ L1–L2), median arcuate ligament দিয়ে জোড়া; medial arcuate (psoas-এর সামনে) আর lateral arcuate (quadratus lumborum-এর সামনে)। ${DT('147')}`,l:['Ligament তিনটা স্কিম্যাটিক: মাপা হাড় আর muscle-র বিন্দু ধরে আঁকা',`মাপা দৈর্ঘ্য: medial arcuate ${M.lig.R.ma}/${M.lig.L.ma} সেমি, lateral arcuate ${M.lig.R.la}/${M.lig.L.la} সেমি (ডান/বাঁ)`]}},
  open:{paint:'parts',layers:{great:1,lig:1,vert:1},view:['sup',430],card:{t:'Opening',b:'বিন্দুতে ট্যাপ করুন',d:`তিনটা major opening: vena caval (T8, central tendon), oesophageal (T10, muscular), aortic (T12, diaphragm-এর পেছনে)। Minor: space of Larrey, arcuate ligament-এর পেছনে, crus ফুঁড়ে splanchnic nerve, left phrenic left cupola ফুঁড়ে। ${DT('147–148')}`,l:[`এই স্ক্যানে: IVC ${M.ivc.level}, oesophagus ${M.eso.level}, aorta ${M.ao.level}`]}},
  surfT:{paint:'reg',layers:{},view:['sup',460],card:{t:'Thoracic surface',b:'উপর থেকে · রঙ = কী ছোঁয়',d:'দুই cupola-র ওপর lung-এর base, মাঝে pericardium (heart) central tendon-এর ওপর। Lung ও heart লেয়ারে চালু করুন।',l:[SCAN]}},
  surfA:{paint:'reg',layers:{great:1},view:['inf',460],card:{t:'Abdominal surface',b:'নিচ থেকে · রঙ = কী ছোঁয়',d:'Right cupola-র নিচে liver, left-এর নিচে stomach ও spleen; পেছনে kidney, suprarenal, psoas, quadratus lumborum। Organ দেখতে লেয়ার চালু করুন।',l:[SCAN]}},
  nerve:{paint:'terr',layers:{ntr:1,heart:1,neck:1,rib:1},view:['nfront',1000,[0,120,0]],card:{t:'Nerve supply',b:'নীল ডান phrenic · কমলা বাঁ phrenic · হলুদ intercostal; nerve-এ ট্যাপ করুন',d:`Motor: পুরোটা শুধু phrenic nerve (C3, C4, C5)। প্রতিটা phrenic diaphragm ফুঁড়ে abdominal surface-এ ছড়ায়: antero-medial, antero-lateral, postero-medial (crural), postero-lateral শাখা। ডান phrenic oesophageal opening-এর ডান কিনারা পর্যন্ত, বাঁ phrenic বাঁ কিনারা পর্যন্ত; তাই right crus দুই phrenic-ই পায়, left crus শুধু বাঁ। Sensory: central অংশ phrenic, peripheral অংশ নিচের ৬–৭টা intercostal nerve। ${DT('148')}`,l:['Peripheral অংশ = costal ও sternal origin-এর ৪ সেমির মধ্যে (স্কিম্যাটিক সীমানা)',SCHN,'উপর থেকে territory দেখতে «উপরে» view চাপুন; heart বা vessel দুইবার ট্যাপে সরান']}},
  cut:{paint:'parts',layers:{great:1,vert:1,abd:1,lig:1},clipLayers:['great','vert','abd','lig'],cuts:['sagIVC','sagMid','cor','tr'],markers:true,view:null},
  quiz:{paint:'parts'}
 },relLegend:[],relLabels:[],muscleLabels:[],mkLift:2};
B.lmInfo=lmInfo;window.BONE=B;
}
