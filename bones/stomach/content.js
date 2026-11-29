/* Stomach: লেখা ও কনফিগারেশন। রেফারেন্স: A.K. Datta, Essentials of Human Anatomy, Part-I, The Alimentary System: Stomach, পৃ. 160–172।
   PARTS = fundus/body/pyloric part, REG = সম্পর্ক (outward normal বরাবর প্রথম structure), TERR = artery territory,
   CH.surf = দুই surface ও bare area, CH.lymph = lymph zone। medical term সবসময় English। */
{
const D=window.DATA,M=D.meas;
const SCAN='স্ক্যান থেকে মাপা';const DT=p=>`Datta I, পৃ. ${p}`;
const dx=o=>o.dx<0?`মধ্যরেখার ${(-o.dx).toFixed(1)} সেমি ডানে`:o.dx>0?`মধ্যরেখার ${o.dx.toFixed(1)} সেমি বাঁয়ে`:'মধ্যরেখায়';
const SCHV='স্কিম্যাটিক পথ: স্ক্যানে এই vessel/nerve নেই; Datta-র বর্ণনা মেনে মাপা curvature আর পাশের vessel (coeliac, common hepatic, splenic) থেকে আঁকা';
const PARTS={
 1:{c:'#f7c59f',t:'Fundus',b:'',d:`Cardiac notch দিয়ে যাওয়া horizontal plane-এর ওপরের অংশ। খালি stomach-এও বাতাসে ভরা (প্রায় ৫০ ml)। Left cupola-র নিচে left 5th intercostal space পর্যন্ত ওঠে (apex beat-এর জায়গা); বেশি গ্যাসে cardiac distress হতে পারে। ${DT('163')}`,l:[`এই স্ক্যানে চূড়া ${M.fundus.level}-এর লেভেলে`]},
 2:{c:'#e98a6d',t:'Body',b:'',d:`Fundus আর pyloric part-এর মাঝে; incisura angularis থেকে greater curvature-এর একটা খাঁজ পর্যন্ত কাল্পনিক plane pyloric part থেকে আলাদা করে। Fundic (body) gland: chief cell (pepsinogen), oxyntic cell (HCl, intrinsic factor), mucous neck cell। ${DT('163–165')}`,l:[SCAN]},
 3:{c:'#c0567a',t:'Pyloric antrum',b:'',d:`Pyloric part-এর প্রথম অংশ, প্রায় ৭.৫ সেমি; sulcus intermedius দিয়ে pyloric canal থেকে আলাদা। Pyloric gland-এর G cell gastrin বানায়। ${DT('163, 165')}`,l:[`এই স্ক্যানে pyloric part (antrum + canal) কেন্দ্ররেখা বরাবর ${M.pyloricLen} সেমি (বই: ~১০ সেমি)`]},
 4:{c:'#8e3b8a',t:'Pyloric canal',b:'',d:`প্রায় ২.৫ সেমি; সরু নল, শেষে pylorus। ${DT('163')}`,l:['Pylorus থেকে মেশের ওপর ২.৫ সেমি ধরে']},
 5:{c:'#4b2a6b',t:'Pylorus (pyloric sphincter)',b:'',d:`Circular muscle মোটা হয়ে sphincter; longitudinal muscle-এর গভীর fibre ভেতরে ঢুকে dilator অংশ দেয়। এর পরে duodenum-এর circular muscle ধারাবাহিক নয় (connective tissue septum)। জীবিত অবস্থায় prepyloric vein of Mayo দিয়ে চেনা যায়। ${DT('161, 163')}`,l:[`এই স্ক্যানে ${M.pylorus.level}, ${dx(M.pylorus)} (বই: L1-এর নিচের কিনারা, ১.২৫ সেমি ডানে, খালি stomach, চিত হয়ে শোয়া)`]}
};
const REG={
 1:{c:'#f2b8a0',t:'Antero-superior surface (মুক্ত)',b:'',d:'Greater sac-এর peritoneum দিয়ে পুরো ঢাকা।'},
 2:{c:'#d79aa8',t:'Postero-inferior surface (মুক্ত)',b:'',d:'Lesser sac-এর peritoneum দিয়ে ঢাকা।'},
 3:{c:'#8d5a3c',t:'Liver (left lobe, quadrate lobe)',b:'Antero-superior',d:`ডান অংশ (cardia থেকে pyloric antrum, lesser curvature সহ) liver-এর left lobe আর quadrate lobe-এর gastric impression ছোঁয়। ${DT('161')}`},
 4:{c:'#b3473f',t:'Diaphragm (left costal margin-এর নিচে)',b:'Antero-superior',d:`উপরে-বাঁয়ে fundus আর body-র অংশ diaphragm ছোঁয়; diaphragm-এর ওপারে left pleura, left lung-এর base, pericardium ও heart, left 6th–9th costal cartilage। কখনো মাঝে spleen-এর gastric impression। ${DT('162')}`},
 5:{c:'#ffd166',t:'Anterior abdominal wall (gastric triangle)',b:'Antero-superior',d:`মাঝের ত্রিকোণ অংশ সরাসরি anterior abdominal wall ছোঁয়: ডানে liver-এর নিচের কিনারা, বাঁয়ে left costal margin, নিচে transverse colon। Gastrostomy-তে এখান দিয়ে নল ঢোকানো হয়। ${DT('162')}`},
 6:{c:'#9cc5a1',t:'Transverse colon',b:'Antero-superior',d:`খালি stomach-এ gastric triangle-এর নিচের অংশে transverse colon আসে। ${DT('162')}`},
 9:{c:'#7a2a24',t:'Left crus of diaphragm (bed)',b:'Stomach bed',d:`Stomach bed-এর অংশ। ${DT('162')}`},
 10:{c:'#f2c14e',t:'Left suprarenal gland (bed)',b:'Stomach bed',d:`Stomach bed; কখনো cardia আর left crus-এর মাঝে আসে। ${DT('161–162')}`},
 11:{c:'#c75b55',t:'Left kidney (bed)',b:'Stomach bed',d:`Anterior surface-এর উপরের অংশ। ${DT('162')}`},
 12:{c:'#e0443e',t:'Splenic artery (bed)',b:'Stomach bed',d:`আঁকাবাঁকা splenic artery pancreas-এর উপরের কিনারা দিয়ে। ${DT('162')}`},
 13:{c:'#e6c27a',t:'Pancreas (bed)',b:'Stomach bed',d:`Anterior surface; মাঝে lesser sac। ${DT('162')}`},
 14:{c:'#7fb8a4',t:'Transverse mesocolon (bed)',b:'Stomach bed',d:`Anterior layer, কখনো left colic flexure। ${DT('162')}`},
 15:{c:'#9b5fc0',t:'Spleen (gastric impression)',b:'Stomach bed',d:`Stomach ফুললে fundus-এর postero-inferior surface spleen-এর gastric impression ছোঁয়; মাঝে greater sac-এর একটা recess। ${DT('162')}`},
 16:{c:'#5c3d2e',t:'Bare area',b:'',d:`Cardiac end-এর পেছনে ত্রিকোণ non-peritoneal অংশ; diaphragm-এর left crus ছোঁয়, এখান থেকে gastro-phrenic ligament। ${DT('161, 163')}`},
 17:{c:'#d79a8e',t:'Oesophagus (cardiac orifice)',b:'',d:`Cardiac orifice: মধ্যরেখার ২.৫ সেমি বাঁয়ে, left 7th costal cartilage-এর পেছনে, T11-এর সামনে, anterior abdominal wall থেকে ১০ সেমি গভীরে, incisor থেকে ৪০ সেমি। Anatomical sphincter নেই, physiological sphincter আছে। ${DT('160–161')}`},
 18:{c:'#f6d186',t:'Duodenum (pyloric orifice)',b:'',d:`Pyloric orifice: খালি stomach-এ খোলা থাকে। ${DT('161')}`}
};
const TERR={
 1:{c:'#e63946',t:'Left gastric artery',d:`Coeliac trunk-এর শাখা; left gastro-pancreatic fold ধরে সামনে বেঁকে lesser omentum-এ lesser curvature-এ পৌঁছায়। Stomach-এর প্রধান artery। ${DT('165')}`},
 2:{c:'#ff9f1c',t:'Right gastric artery',d:`Common hepatic artery-র শাখা; lesser omentum-এ lesser curvature-এর কাছে left gastric-এর সাথে anastomosis। ${DT('166')}`},
 3:{c:'#6a4c93',t:'Short gastric arteries',d:`৩–৪টা, splenic artery-র শাখা, gastro-splenic ligament দিয়ে fundus-এ। ${DT('166')}`},
 4:{c:'#1982c4',t:'Left gastro-epiploic artery',d:`Splenic artery-র শাখা; gastro-splenic ligament আর greater omentum দিয়ে greater curvature-এ। ${DT('166')}`},
 5:{c:'#2a9d8f',t:'Right gastro-epiploic artery',d:`Gastro-duodenal artery-র শাখা (hepatic থেকে); greater omentum-এর সামনের দুই স্তরের মাঝে greater curvature-এর কাছে left gastro-epiploic-এর সাথে anastomosis। ${DT('166')}`}
};
const CH={
 surf:{1:{c:'#f2b8a0',t:'Antero-superior surface',d:`পুরো greater sac-এর peritoneum দিয়ে ঢাকা; liver, diaphragm, anterior abdominal wall ছোঁয়। ${DT('161–162')}`},
       2:{c:'#a989c9',t:'Postero-inferior surface',d:`Lesser sac-এর peritoneum দিয়ে ঢাকা (bare area বাদে); stomach bed-এর ওপর থাকে। ${DT('162')}`},
       3:{c:'#5c3d2e',t:'Bare area',d:REG[16].d}},
 lymph:{1:{c:'#6a4c93',t:'Zone 1 → pancreatico-splenic nodes',d:`Cardiac orifice থেকে টানা vertical line-এর বাঁয়ের অংশ: lymph short gastric আর left gastro-epiploic artery-র সাথে gastro-splenic ও lieno-renal ligament দিয়ে pancreas-এর উপরের কিনারার pancreatico-splenic node-এ; কিছু para-cardiac node-এ। ${DT('167')}`},
        2:{c:'#e63946',t:'Zone 2 → left gastric nodes',d:`ডান অংশের উপরের দুই-তৃতীয়াংশ: lesser omentum-এ lesser curvature বরাবর left gastric node-এ। ${DT('167')}`},
        3:{c:'#2a9d8f',t:'Zone 3 → right gastro-epiploic → pyloric nodes',d:`ডান অংশের নিচের এক-তৃতীয়াংশ: greater curvature-এর দিকে right gastro-epiploic node, সেখান থেকে pyloric group-এ। ${DT('167')}`},
        4:{c:'#ff9f1c',t:'Zone 4 (pyloric part) → hepatic, pyloric, left gastric',d:`তিন দিকে: porta hepatis-এর hepatic group, pylorus-এর নিচে pyloric group, আর left gastric node। সব শেষে coeliac pre-aortic node-এ। ${DT('167')}`}}
};
const SCHN=SCHV;
const STR={
 lesserC:{t:'Lesser curvature',b:'',d:`J-আকৃতির, বেশি স্থির, ডান কিনারা; greater curvature-এর চেয়ে পেছনের তলে। সবচেয়ে নিচু অংশ incisura angularis (transpyloric plane-এর সামান্য নিচে)। Lesser omentum-এর দুই স্তর লাগে; ভেতরে left ও right gastric vessel-এর anastomosis। ${DT('161')}`,l:[`মেশের ওপর সবচেয়ে ছোট পথ: ${M.lesserLen} সেমি`]},
 greaterC:{t:'Greater curvature',b:'',d:`বাঁ কিনারা, বেশি superficial ও movable, lesser-এর ৪–৫ গুণ লম্বা। Cardiac notch থেকে শুরু, ওপরে-পেছনে-বাঁয়ে উঠে fundus, তারপর নিচে-বাঁয়ে বেঁকে left 10th costal cartilage-এর মাথা পেরিয়ে pylorus-এ শেষ। লাগে: gastro-phrenic ligament, gastro-splenic ligament, greater omentum। ${DT('161')}`,l:[`এই স্ক্যানে ${M.greaterLen} সেমি, lesser-এর ${M.ratio} গুণ (স্ক্যানের stomach অনেক ফোলা: ${M.vol} ml)`]},
 aortaO:{t:'Abdominal aorta',b:'সব gastric artery-র মূল',d:'Diaphragm-এর aortic opening দিয়ে abdomen-এ ঢোকে; T12-এর লেভেলে সামনে থেকে coeliac trunk ওঠে।',l:['স্ক্যানের মেশ (coeliac-এর আশপাশের অংশ)']},
 aCT:{t:'Coeliac trunk',b:'Origin: abdominal aorta',d:`Abdominal aorta-র সামনে থেকে ওঠা ছোট মোটা শাখা; সঙ্গে সঙ্গে তিন ভাগ: left gastric, common hepatic, splenic। Stomach-এর সব artery সরাসরি বা ঘুরে এখান থেকে। ${DT('165')}`,l:['স্ক্যান থেকে মাপা পথ']},
 aSPL:{t:'Splenic artery',b:'Origin: coeliac trunk',d:`Coeliac trunk-এর সবচেয়ে বড় শাখা; pancreas-এর উপরের কিনারা ধরে আঁকাবাঁকা পথে বাঁয়ে spleen-এর hilum-এ (stomach bed-এর অংশ)। শাখা: short gastric, left gastro-epiploic, কখনো posterior gastric। ${DT('162, 166')}`,l:['স্ক্যান থেকে মাপা পথ']},
 aCHA:{t:'Common hepatic artery',b:'Origin: coeliac trunk',d:`Coeliac trunk থেকে ডানে; ভাগ হয় proper hepatic আর gastro-duodenal-এ। Datta: right gastric এর শাখা। ${DT('166')}`,l:['স্ক্যান থেকে মাপা পথ']},
 aSPLup:{t:'Splenic artery: superior terminal branch',b:'Origin: splenic artery',d:'Spleen-এর hilum-এ splenic artery কয়েকটা terminal শাখায় ভাগ হয়; উপরেরটা থেকে short gastric artery-গুলো gastro-splenic ligament দিয়ে fundus-এ যায়।',l:[SCHN]},
 aPHA:{t:'Proper hepatic artery',b:'Origin: common hepatic artery',d:'Lesser omentum-এর ডান মুক্ত কিনারায় উপরে porta hepatis-এর দিকে; প্রায়ই right gastric এখান থেকে ওঠে।',l:[SCHN]},
 aGDA:{t:'Gastro-duodenal artery',b:'Origin: common hepatic artery',d:`Duodenum-এর প্রথম অংশের পেছন দিয়ে নামে; নিচের কিনারায় right gastro-epiploic আর superior pancreatico-duodenal-এ ভাগ। এর সাথে কোনো vein নেই। ${DT('166–167')}`,l:[SCHN]},
 aSPD:{t:'Superior pancreatico-duodenal artery',b:'Origin: gastro-duodenal artery',d:'Pancreas-এর head আর duodenum-এ যায় (stomach-এ নয়)।',l:[SCHN]},
 aLG:{t:'Left gastric artery',b:'Origin: coeliac trunk',d:`${TERR[1].d} সবচেয়ে ছোট শাখা হলেও stomach-এর প্রধান artery; lesser curvature বরাবর নেমে right gastric-এর সাথে মেশে।`,l:['শুরুর ছোট অংশ স্ক্যানের; বাকি পথ স্কিম্যাটিক']},
 aLGO:{t:'Oesophageal branch of left gastric',b:'Origin: left gastric artery',d:`Oesophagus-এর নিচের অংশে উঠে যায় (oesophageal opening দিয়ে)। ${DT('94, 148')}`,l:[SCHN]},
 aRG:{t:'Right gastric artery',b:'Origin: common/proper hepatic artery',d:TERR[2].d,l:[SCHN]},
 aRGE:{t:'Right gastro-epiploic artery',b:'Origin: gastro-duodenal artery',d:TERR[5].d,l:[SCHN]},
 aLGE:{t:'Left gastro-epiploic artery',b:'Origin: splenic artery',d:TERR[4].d,l:[SCHN]},
 aPG:{t:'Posterior gastric artery',b:'Origin: splenic artery (কখনো থাকে)',d:`Omental bursa-র নিচ দিয়ে উপরে উঠে gastro-phrenic ligament হয়ে fundus-এর পেছনের দেয়ালে। ${DT('166')}`,l:[SCHN]},
 anaL:{t:'Lesser curvature anastomosis',b:'Left gastric + right gastric',d:`Lesser omentum-এ lesser curvature-এর কাছে দুই artery মেশে। ${DT('166')}`,l:['জায়গা স্কিম্যাটিক: incisura angularis-এর কাছে ধরা']},
 anaG:{t:'Greater curvature anastomosis',b:'Left + right gastro-epiploic',d:`Greater omentum-এর সামনের দুই স্তরের মাঝে greater curvature-এর কাছে মেশে; এখান থেকে epiploic শাখা নিচে omentum-এ। ${DT('166, 171')}`,l:['জায়গা স্কিম্যাটিক: greater curvature-এর মাঝামাঝি ধরা']},
 vagA:{t:'Anterior vagal trunk → nerve of Latarjet',b:'',d:`প্রধানত left vagus থেকে; oesophagus-এর গায়ে লেগে নামে। Oesophageal opening পেরিয়ে hepatic আর gastric শাখায় ভাগ হয়। প্রধান gastric শাখা (nerve of Latarjet) lesser omentum-এ lesser curvature-এর কাছে angular notch পর্যন্ত, শেষে crow's foot। ${DT('169')}`,l:[SCHN]},
 vagP:{t:'Posterior vagal trunk → nerve of Latarjet',b:'',d:`প্রধানত right vagus থেকে; oesophagus থেকে একটু দূরে। Gastric আর coeliac শাখায় ভাগ হয়; প্রধান gastric শাখা lesser curvature-এর কাছে angular notch পর্যন্ত, postero-inferior surface supply করে। কখনো fundus-এ আলাদা শাখা (nerve of Grassi)। ${DT('169–170')}`,l:[SCHN]},
 vagHep:{t:'Hepatic branch (anterior vagal trunk)',b:'',d:`Lesser omentum দিয়ে ডানে porta hepatis-এ; ascending শাখা liver, gall bladder; descending (pyloric) শাখা উল্টো-Y হয়ে pre-pyloric অংশ, pyloric sphincter, duodenum। Selective vagotomy-তে pyloric শাখা রাখা হয়। ${DT('169')}`,l:[SCHN]},
 vagCoel:{t:'Coeliac branch (posterior vagal trunk)',b:'',d:`Left gastric artery ঘিরে coeliac plexus-এ যোগ দেয়, অন্য abdominal organ-এ যায়। ${DT('170')}`,l:[SCHN]},
 eso:{t:'Oesophagus',b:'',d:''},duo:{t:'Duodenum',b:'',d:''},liver:{t:'Liver',b:'',d:REG[3].d},spleen:{t:'Spleen',b:'',d:REG[15].d},panc:{t:'Pancreas',b:'',d:REG[13].d},
 kidL:{t:'Left kidney',b:'',d:REG[11].d},adrL:{t:'Left suprarenal gland',b:'',d:REG[10].d},colon:{t:'Colon',b:'',d:''},dia:{t:'Diaphragm',b:'',d:REG[4].d},
 splA:{t:'Splenic artery',b:'',d:REG[12].d},splV:{t:'Splenic vein',b:'',d:'Short gastric আর left gastro-epiploic vein এতে মেশে।'},lga:{t:'Left gastric artery (শুরু)',b:'',d:TERR[1].d},cha:{t:'Common hepatic artery',b:'',d:''},
 coel:{t:'Coeliac trunk',b:'',d:'Stomach-এর সব artery সরাসরি বা ঘুরে coeliac trunk থেকে।'},recL:{t:'Left rectus abdominis',b:'',d:''},recR:{t:'Right rectus abdominis',b:'',d:''},taL:{t:'Transversus abdominis',b:'',d:''},
 eoL:{t:'External oblique',b:'',d:''},aorta:{t:'Aorta',b:'',d:''},ivc:{t:'Inferior vena cava',b:'',d:''},gb:{t:'Gall bladder',b:'',d:''},sma:{t:'Superior mesenteric artery',b:'',d:''},
 smv:{t:'Superior mesenteric vein',b:'',d:'Right gastro-epiploic vein এতে মেশে।'},jej:{t:'Jejunum',b:'',d:''},ccL:{t:'Left costal cartilage',b:'',d:''},heart:{t:'Heart',b:'',d:''},lung:{t:'Left lung',b:'',d:''}};
for(const k of ['T9','T10','T11','T12','L1','L2','L3'])STR[k]={t:k+' vertebra',b:'',d:''};
for(let i=5;i<=10;i++)STR['rib'+i]={t:`Left ${i}th rib`,b:'',d:''};
for(let j=0;j<4;j++)STR['aSG'+j]={t:'Short gastric artery',b:'Origin: splenic artery-র terminal শাখা (hilum-এ)',d:TERR[3].d,l:[SCHN]};
const LMX={
 cardia:['Cardiac orifice',REG[17].d,()=>[`এই স্ক্যানে ${M.cardia.level}, ${dx(M.cardia)}; left rectus-এর সামনের পৃষ্ঠ থেকে প্রায় ${M.cardiaDepth} সেমি গভীরে`]],
 pylorusO:['Pyloric orifice',PARTS[5].d,()=>[`এই স্ক্যানে ${M.pylorus.level}, ${dx(M.pylorus)}`]],
 notch:['Cardiac notch',`Cardiac orifice-এর বাঁয়ে খাঁজ, এখান থেকে greater curvature শুরু। এর ভেতরের mucous fold flap valve-এর মতো reflux আটকায়। ${DT('160–161')}`,()=>[SCAN]],
 incisura:['Incisura angularis (angular notch)',`Lesser curvature-এর সবচেয়ে নিচু অংশ, transpyloric plane-এর সামান্য নিচে; body আর pyloric part-এর সীমানা এখান থেকে। ${DT('161, 163')}`,()=>[`এই স্ক্যানে lesser curvature-এর সবচেয়ে তীক্ষ্ণ বাঁক (কোণ প্রায় ${M.incAngle}°), ${M.incisura.level}-এর লেভেলে`]],
 fundusTop:['Summit of fundus',PARTS[1].d,()=>[`এই স্ক্যানে ${M.fundus.level}-এর লেভেলে`]],
 sulcus:['Sulcus intermedius',`Pyloric antrum আর pyloric canal-এর মাঝের খাঁজ। ${DT('163')}`,()=>['Pylorus থেকে ২.৫ সেমি ধরে']]};
const NVX={aortaO:1,aCT:1,aSPL:1,aCHA:1,aPHA:1,aGDA:1,aSPD:1,aLGO:1,aPG:1,anaL:1,anaG:1,aLG:1,aRG:1,aRGE:1,aLGE:1,aSG1:1,vagA:1,vagP:1,vagHep:1,vagCoel:1,crowA1:1,crowP1:1,lesserC:1,greaterC:1};
STR.crowA1={t:'Crow\'s foot (anterior)',b:'',d:`Nerve of Latarjet-এর শেষ শাখা pyloric antrum-এ। ${DT('169')}`,l:[SCHN]};STR.crowP1={t:'Crow\'s foot (posterior)',b:'',d:STR.crowA1.d,l:[SCHN]};
for(const k of ['crowA0','crowA2','crowP0','crowP2'])STR[k]=STR[k.startsWith('crowA')?'crowA1':'crowP1'];
for(let k=0;k<300;k++)for(const sd of [1,2]){STR[`twL${k}${sd}`]={t:'Gastric branch of the lesser curvature arcade',b:'Origin: left/right gastric arcade',d:'Arcade থেকে প্রায় সমকোণে surface-এ যায়; mucosal artery end-artery নয়।',l:[SCHV]};STR[`twG${k}${sd}`]={t:'Gastric branch of the greater curvature arcade',b:'Origin: gastro-epiploic arcade',d:'Arcade থেকে surface-এ; epiploic শাখা নিচে omentum-এ।',l:[SCHV]}}
for(const a of ['A','P'])for(let j=0;j<5;j++)STR['gb'+a+j]={t:`Gastric branch (${a==='A'?'anterior':'posterior'} vagal trunk)`,b:'',d:`${a==='A'?'Antero-superior':'Postero-inferior'} surface supply করে (pre-pyloric অংশ বাদে); ৬–১০টা শাখা। ${DT('169')}`,l:[SCHN]};
function lmInfo(id){
 let m=id.match(/^r~(\d+)$/);if(m){const o=REG[m[1]];return {inf:{...o,l:[SCAN,'Surface-এর বাইরের দিকে সোজা গেলে প্রথম যে structure পাওয়া যায় (সামনে ২.২, পেছনে ৩.৮ সেমির মধ্যে)']},lab:o.t,kind:'lm',type:'surf',quiz:true,quizName:o.t,show:['rel','bed']}}
 m=id.match(/^p~(\d+)$/);if(m){const o=PARTS[m[1]];return {inf:o,lab:o.t,kind:'lm',type:'part',quiz:true,quizName:o.t,show:'parts'}}
 if(LMX[id]){const o=LMX[id];return {inf:{t:o[0],b:'',d:o[1],l:o[2]()},lab:o[0],kind:'lm',type:id==='cardia'||id==='pylorusO'?'open':'elev',quiz:true,quizName:o[0],show:['parts','curv']}}
 if(NVX[id]&&STR[id]){const o=STR[id];const sh=id.startsWith('a')?'blood':id.startsWith('vag')||id.startsWith('crow')?'nerve':'curv';return {inf:o,lab:o.t,kind:'lm',type:id.startsWith('a')?'art':id.startsWith('vag')||id.startsWith('crow')?'node':'groove',quiz:id[0]!=='c',quizName:o.t,show:sh}}
 return {inf:{t:id,b:'',d:''},lab:id,kind:'lm',type:'part',quiz:false,show:'none'};
}
const STYLE={art:['#e0443e',1],curv:['#ffd43b',1],liver:['#8d5a3c',1],spleen:['#9b5fc0',1],panc:['#e6c27a',1],kidney:['#b0413e',1],adrenal:['#f2c14e',1],eso:['#d79a8e',1],duo:['#f6d186',1],colon:['#9cc5a1',1],jej:['#f0b7a4',1],gb:['#5f9e4a',1],heart:['#c97a6d',1],lung:['#f0b8b2',.35],nerve:['#ffe08a',1]};
const VIEWS={ant:[0,.1,1],post:[0,.1,-1],sup:[0,1,.12],inf:[0,-1,.12],rlat:[-1,.1,.0001],llat:[1,.1,.0001],pinf:[-.2,-.35,-1],aobl:[.35,.25,1]};
const CUTS={
 cor:{t:'Coronal',n:[0,0,-1],o:-M.cut.ant,view:[[0,.1,1],380],card:{t:'Coronal কাটা',b:'সামনের অর্ধেক সরানো',d:'Stomach-এর ভেতরের গহ্বর; cardia, fundus আর pyloric canal-এর আকার, পেছনে stomach bed।'}},
 tr:{t:'Transverse (body)',n:[0,-1,0],o:-5,view:[[0,1,.15],380],card:{t:'Transverse কাটা',b:'উপর থেকে',d:'সামনে liver ও abdominal wall, পেছনে pancreas, spleen, left kidney: lesser sac-এর জায়গা বোঝা যায়।'}}};
const B={id:'stomach',startMode:'parts',PARTS,REG,TERR,CH,STR,STYLE,views:VIEWS,target:[0,0,0],dist:420,cuts:CUTS,minDist:50,maxDist:1100,innerP:false,
 baseColor:'#e9a593',boneRough:.5,cutCap:'#b4675c',boneLook:{f:.3,b:.3,m:.15,tr:.3,cc:.55,sh:.3},peelBone:false,partLabel:'Part',regLabel:'Relation',terrLabel:'Artery',
 MK:[['part','Part'],['open','Orifice'],['elev','Landmark'],['surf','Relation'],['groove','Curvature'],['art','Artery (স্কিম্যাটিক)'],['node','Nerve (স্কিম্যাটিক)']],
 mkNote:'বিন্দুতে বা stomach-এর গায়ে ট্যাপ করলে নাম আসে। পাশের organ দুইবার ট্যাপে (বা চেপে ধরে) সরান।',
 modes:{
  parts:{paint:'parts',layers:{eso:1},view:['ant',420],card:{t:'অংশ',b:'Fundus, body, pyloric part',d:`দুই orifice (cardiac, pyloric), দুই curvature (lesser, greater), দুই surface, তিন ভাগ: fundus, body, pyloric part (antrum, canal, pylorus)। Cadaver-এ sickle-আকৃতির, জীবিত অবস্থায় J-আকৃতির; capacity নবজাতকে ৩০–৫০ ml, বড়দের গড়ে ১০০০–১৫০০ ml। ${DT('160–161, 163')}`,l:[`এই স্ক্যানে আয়তন ${M.vol} ml`,'ভাগ: fundus = cardiac notch-এর horizontal plane-এর ওপরে; pyloric part = incisura angularis থেকে (মেশের ওপর geodesic দূরত্বে)']}},
  curv:{paint:'ch',chan:'surf',chLabel:'Surface',layers:{curv:1,eso:1,duo:1},view:['ant',420],card:{t:'Orifice ও curvature',b:'হলুদ lesser · সবুজ greater',d:`Lesser curvature ডানে, greater curvature বাঁয়ে; দুইয়ের মাঝে দুই surface। ${DT('161')}`,l:[`মাপা: lesser ${M.lesserLen} সেমি, greater ${M.greaterLen} সেমি`]}},
  surf:{paint:'ch',chan:'surf',chLabel:'Surface',view:['aobl',420],card:{t:'দুই surface',b:'পুরো আস্তরণ',d:`Antero-superior (greater sac-এর peritoneum) আর postero-inferior (lesser sac-এর peritoneum); পেছনে cardia-র কাছে bare area। পেছন থেকে দেখতে "পেছনে" view। ${DT('161–163')}`,l:['দুই surface-এর সীমানা = lesser আর greater curvature (মাপা)']}},
  rel:{paint:'reg',layers:{},view:['ant',420],card:{t:'Antero-superior surface-এর সম্পর্ক',b:'রঙ = কী ছোঁয়',d:`ডান অংশে liver (left ও quadrate lobe); উপরে-বাঁয়ে diaphragm; মাঝে gastric triangle (abdominal wall); নিচে transverse colon। Traube's space: fundus-এর ওপরের tympanic অংশ (ওপরে left lung, নিচে left costal margin, ডানে liver-এর left lobe, বাঁয়ে spleen)। ${DT('161–162')}`,l:[SCAN,'Organ দেখতে লেয়ার চালু করুন']}},
  bed:{paint:'reg',layers:{},view:['pinf',430],card:{t:'Stomach bed',b:'পেছন-নিচ থেকে',d:`Lesser sac-এর peritoneum দিয়ে ঢাকা অগভীর গর্ত: left crus, left suprarenal, left kidney, splenic artery, pancreas, transverse mesocolon; ফুললে spleen-এর gastric impression। ${DT('162')}`,l:[SCAN,'Pancreas, kidney দেখতে লেয়ার চালু করুন; দুইবার ট্যাপে সরান']}},
  blood:{paint:'terr',layers:{art:1,eso:1},boneOp:.6,view:['aobl',520],card:{t:'Artery',b:'Aorta → coeliac trunk → প্রতিটা শাখা; রঙ = কোন artery-র এলাকা',d:`সব artery coeliac trunk থেকে, curvature বরাবর পৌঁছে arcade বানায়; arcade থেকে শাখা প্রায় সমকোণে দুই surface-এ। Mucosal artery end-artery নয়। Lesser curvature-এ submucous plexus নেই, লম্বা সরু mucosal vessel: এখানে peptic ulcer বেশি। Vein artery-র সাথে, শেষে portal vein-এ। ${DT('165–167')}`,l:['Artery-র রঙ আর তার এলাকার রঙ একই; প্রতিটা artery-তে ট্যাপ করলে origin দেখায়','Stomach আধা-স্বচ্ছ, যাতে পেছনের splenic artery দেখা যায়; পেছন থেকে দেখতে «পেছনে» view','এলাকা: curvature-এর কাছের অর্ধেক সেই curvature-এর artery; left/right gastric সীমানা incisura-য়, gastro-epiploic সীমানা greater curvature-এর মাঝামাঝি (স্কিম্যাটিক)',SCHN]}},
  lymph:{paint:'ch',chan:'lymph',chLabel:'Lymph drainage',view:['ant',420],card:{t:'Lymph drainage',b:'চার zone',d:`Submucous, intramuscular, subserous plexus; artery-র সাথে regional node-এ, শেষে coeliac node। Valve থাকায় ডান অংশের lymph lesser curvature-এর দিকে, বাঁ অংশের greater curvature-এর দিকে। Cardia-য় oesophagus-এর lymph-এর সাথে ধারাবাহিক, কিন্তু pylorus-এ duodenum-এর সাথে প্রায় নয়: তাই carcinoma oesophagus-এ ছড়ায়, duodenum-এ সাধারণত নয়। ${DT('167–168')}`,l:['Zone = সেই এলাকার artery territory (Datta: lymph artery-র সাথে যায়)']}},
  nerve:{paint:'ch',chan:'surf',chLabel:'Surface',layers:{vag:1,eso:1,vess:1},view:['aobl',440],card:{t:'Nerve supply',b:'হলুদ: vagal trunk ও শাখা',d:`Parasympathetic: দুই vagus (anterior ও posterior vagal trunk): musculature উত্তেজিত, pyloric sphincter শিথিল, gland-এ secretomotor; ক্ষুধা আর বমিভাবের অনুভূতি। Sympathetic: T6–T9 segment থেকে greater splanchnic হয়ে coeliac plexus, artery-র গা ধরে; মূলত vasomotor, pyloric sphincter সংকুচিত করে; ব্যথা T6–T9-এ, তাই gastric ulcer-এর ব্যথা epigastrium-এ। ${DT('168–170')}`,l:[SCHN,'পেছনের trunk দেখতে "পেছনে" view']}},
  cut:{paint:'parts',layers:{bed:1,liver:1,vess:1},clipLayers:['bed','liver','vess','abd'],cuts:['cor','tr'],markers:true,view:null},
  quiz:{paint:'parts'}
 },relLegend:[],relLabels:[],muscleLabels:[],mkLift:2};
B.lmInfo=lmInfo;window.BONE=B;
}
