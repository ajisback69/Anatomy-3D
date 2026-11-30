/* Peritoneum: লেখা ও কনফিগারেশন। রেফারেন্স: A.K. Datta, Essentials of Human Anatomy, Part-I, The Alimentary System: The peritoneum, পৃ. 235–245।
   organ = স্ক্যান; p = organ, t = শ্রেণি, r = কোন peritoneum-এ ঢাকা। fold, space, section-এর রেখা পাইপলাইনে মাপা। medical term সবসময় English। */
{
const D=window.DATA,M=D.meas;
const DT=p=>`Datta I, পৃ. ${p}`;const SCAN='স্ক্যান থেকে মাপা';const SCH='স্কিম্যাটিক, মাপা বিন্দু থেকে';
const CV=M.cov,cov=k=>`এই স্ক্যানে greater sac ${CV[k][0]}%, lesser sac ${CV[k][1]}%, bare ${CV[k][2]}%`;
const ORGN={liver:'Liver',gb:'Gall bladder',stomach:'Stomach',spleen:'Spleen',duo:'Duodenum',panc:'Pancreas',jej:'Jejunum',ile:'Ileum',colon:'Colon (caecum → sigmoid)',app:'Vermiform appendix',
 rectum:'Rectum',kidR:'Right kidney',kidL:'Left kidney',adrR:'Right suprarenal gland',adrL:'Left suprarenal gland',bladder:'Urinary bladder',aorta:'Abdominal aorta',ivc:'Inferior vena cava',ureR:'Right ureter',ureL:'Left ureter',eso:'Oesophagus (abdominal part)'};
const ORGD={liver:'Intra-peritoneal, শুধু bare area (coronary ligament-এর দুই স্তর আর right triangular ligament-এর মাঝে) ঢাকা নয়। Caudate lobe lesser sac-এর peritoneum-এ।',
 stomach:'Intra-peritoneal: সামনে-উপরের পৃষ্ঠ greater sac, পেছন-নিচের পৃষ্ঠ lesser sac; দুই curvature-এ omentum।',spleen:'Intra-peritoneal; hilum-এ gastro-splenic আর lieno-renal ligament, splenic recess।',
 duo:'প্রথম ২–২.৫ সেমি intra-peritoneal (lesser ও greater omentum লাগে); বাকিটা retro-peritoneal।',panc:'Retro-peritoneal; neck, body, tail-এর সামনে lesser sac; tail lieno-renal ligament-এর ভেতরে।',
 colon:'Caecum, transverse আর sigmoid colon intra-peritoneal (mesocolon আছে); ascending আর descending colon-এর পেছনে peritoneum নেই।',jej:'Intra-peritoneal, mesentery-তে ঝোলে।',ile:'Intra-peritoneal, mesentery-তে ঝোলে।',
 rectum:'উপরের ১/৩: সামনে ও পাশে peritoneum; মাঝের ১/৩: শুধু সামনে; নিচের ১/৩: নেই।',bladder:'শুধু superior surface (আর male-এ base-এর উপরের অংশ) peritoneum-এ ঢাকা।',
 kidR:'Retro-peritoneal; সামনের পৃষ্ঠের কিছু অংশ peritoneum-এ (Morison pouch-এর পেছনের দেয়াল)।',kidL:'Retro-peritoneal; gastric area lesser sac-এ।',adrR:'Retro-peritoneal।',adrL:'Retro-peritoneal; সামনের উপরের অংশ lesser sac-এ।',
 aorta:'Retro-peritoneal।',ivc:'Retro-peritoneal; epiploic foramen-এর পেছনের দেয়াল।',ureR:'Retro-peritoneal।',ureL:'Retro-peritoneal।',gb:'Liver-এর নিচে, তলা আর পাশ peritoneum-এ।',app:'Intra-peritoneal (meso-appendix)।',eso:'সামনে-বাঁয়ে peritoneum।'};
const CLS={1:{c:'#43aa8b',t:'Intra-peritoneal',d:'চারদিক (প্রায়) peritoneum-এ ঢাকা, fold দিয়ে ঝোলে বা লাগানো: stomach, প্রথম ২ সেমি duodenum, jejunum, ileum, caecum, appendix, transverse ও sigmoid colon, liver, spleen, pancreas-এর tail।'},
 2:{c:'#f4a261',t:'Primary retro-peritoneal',d:'জন্ম থেকেই posterior abdominal wall-এ, peritoneum-এর পেছনে: kidney, suprarenal, ureter, aorta, IVC।'},
 3:{c:'#e9c46a',t:'Secondarily retro-peritoneal',d:'ভ্রূণে mesentery ছিল, পরে mesentery posterior wall-এর সঙ্গে জুড়ে গেছে: duodenum (২য়–৪র্থ অংশ), pancreas (head, neck, body), ascending ও descending colon।'},
 4:{c:'#9d4edd',t:'Sub-peritoneal / আংশিক',d:'শুধু উপরের পৃষ্ঠে peritoneum: urinary bladder, rectum (উপরে বেশি, নিচে নেই)।'}};
const PARTS={};Object.keys(ORGN).forEach((k,i)=>{});
const PIDK=['liver','gb','stomach','spleen','duo','panc','jej','ile','colon','app','rectum','kidR','kidL','adrR','adrL','bladder','aorta','ivc','ureR','ureL','eso'];
const PC=['#a0522d','#6a994e','#e5989b','#7b2cbf','#f4a261','#e9c46a','#f0b7a4','#e8a598','#9cc5a1','#83c5be','#d4877a','#b56576','#b56576','#ffb703','#ffb703','#e8b4a0','#c62828','#3a0ca3','#ffe5b4','#ffe5b4','#c08497'];
PIDK.forEach((k,i)=>{PARTS[i+1]={c:PC[i],t:ORGN[k],b:CLS[{liver:1,gb:1,stomach:1,spleen:1,duo:3,panc:3,jej:1,ile:1,colon:1,app:1,rectum:4,kidR:2,kidL:2,adrR:2,adrL:2,bladder:4,aorta:2,ivc:2,ureR:2,ureL:2,eso:1}[k]].t,d:ORGD[k]+` ${DT('236–238')}`,l:[cov(k)]}});
const REG={1:{c:'#e63946',t:'Greater sac-এর peritoneum',b:'',d:`Diaphragm থেকে pelvic floor পর্যন্ত বড় থলি; বেশিরভাগ organ এর peritoneum-এ ঢাকা। ${DT('236')}`},
 2:{c:'#9d4edd',t:'Lesser sac-এর peritoneum',b:'',d:`Lesser sac-এ ঢাকা: caudate lobe, stomach-এর পেছন-নিচের পৃষ্ঠ, duodenum-এর প্রথম অংশের পেছনের অর্ধেক, transverse colon-এর সামনে-উপরের পৃষ্ঠ, pancreas-এর neck-body-tail-এর সামনে, বাঁ kidney-র gastric area, বাঁ suprarenal-এর উপরের অংশ। ${DT('236')}`},
 3:{c:'#8d6e63',t:'Bare (peritoneum নেই)',b:'',d:`Organ যেখানে posterior wall, অন্য retro-peritoneal organ বা diaphragm-এর সঙ্গে সরাসরি লাগানো (যেমন liver-এর bare area)। ${DT('236, 243')}`}};
const TERR=CLS;
const SV=k=>M['v_'+k];const SC=k=>(M.schem||[]).includes(k)?'স্ক্যানে organ দেয়ালে লেগে আছে, তাই এটা সম্ভাব্য (potential) space; পাতলা স্তর করে দেখানো (স্কিম্যাটিক)':`এই স্ক্যানে ফাঁকটা মাপা: ~${SV(k)} মিলি`;
const STR={
 sp_ls:{t:'Lesser sac (omental bursa)',b:'Stomach-এর পেছনে, খালি গরম পানির ব্যাগের মতো',d:`শুধু epiploic foramen দিয়ে greater sac-এ খোলা। সামনে: caudate lobe, lesser omentum-এর পেছনের স্তর, stomach-এর পেছন-নিচের পৃষ্ঠ, greater omentum-এর দ্বিতীয় স্তর। পেছনে: greater omentum-এর তৃতীয় স্তর, transverse colon, transverse mesocolon-এর উপরের স্তর, stomach bed (pancreas, বাঁ kidney ও suprarenal, splenic ও coeliac vessel, diaphragm)। ভেতরে superior ও inferior gastro-pancreatic fold; superior recess, inferior recess, splenic recess। বড়দের transverse colon-এর নিচে নামে না। ${DT('241–243')}`,l:[SCAN+`: ~${M.ls} মিলি ফাঁক`]},
 sp_mor:{t:'Hepato-renal pouch (Morison)',b:'Right posterior intra-peritoneal (right sub-hepatic) recess',d:`সামনে right lobe-এর নিচের পৃষ্ঠ, পেছনে ডান kidney, suprarenal ও right colic flexure, উপরে coronary ligament-এর নিচের স্তর। শুয়ে থাকলে উপরের পেটের সবচেয়ে নিচু জায়গা; বাঁয়ে epiploic foramen দিয়ে lesser sac, নিচে right paracolic gutter দিয়ে pelvis। ${DT('243–244')}`,l:[SC('mor')]},
 sp_subR:{t:'Right anterior intra-peritoneal recess (right supra-hepatic)',b:'Falciform-এর ডানে, liver আর diaphragm-এর মাঝে',d:`সামনে anterior abdominal wall ও diaphragm, পেছনে right lobe-এর উপরের ও সামনের পৃষ্ঠ, উপরে coronary ligament-এর উপরের স্তর; নিচে liver-এর কিনারা ঘুরে Morison pouch-এর সঙ্গে যুক্ত। Subphrenic space-এর ছয়টা recess-এর একটা। ${DT('243')}`,l:[SC('subR')]},
 sp_subL:{t:'Left anterior intra-peritoneal recess (left supra-hepatic)',b:'Falciform-এর বাঁয়ে',d:`সামনে anterior abdominal wall, পেছনে left triangular ligament, left lobe, stomach, spleen, উপরে diaphragm। ${DT('244')}`,l:[SC('subL')]},
 sp_pcR:{t:'Right (lateral) para-colic gutter',b:'Ascending colon-এর বাইরের পাশে',d:`উপরে Morison pouch-এর সঙ্গে যুক্ত, নিচে pelvic brim পেরিয়ে pelvis-এ; perforated ulcer-এর রস এ পথে pelvis-এ নামে। Right medial gutter উপর-নিচে বন্ধ। ${DT('244')}`,l:[SC('pcR')]},
 sp_pcL:{t:'Left (lateral) para-colic gutter',b:'Descending colon-এর বাইরের পাশে',d:`উপরে phrenico-colic ligament আংশিক আলাদা করে; নিচে pelvis-এ খোলা। ${DT('244')}`,l:[SC('pcL')]},
 sp_rvp:{t:'Recto-vesical pouch',b:'Rectum আর bladder-এর মাঝে (male)',d:`Seminal vesicle-এর উপরের মাথায় peritoneum rectum থেকে bladder-এ উল্টে যায়; তলা anus-এর ~৭.৫ সেমি উপরে; দুই পাশে sacro-genital fold। Female-এ recto-uterine pouch (Douglas), anus-এর ~৫.৫ সেমি উপরে। শুয়ে থাকলে pelvis-এর সবচেয়ে নিচু জায়গা। ${DT('238–239, 244')}`,l:[`এই স্ক্যানে তলা (seminal vesicle-এর মাথা) anus-এর ${M.pouch} সেমি উপরে`]},
 infraR:{t:'Right infra-colic compartment',b:'',d:`উপরে transverse mesocolon-এর root, বাঁয়ে mesentery-র root, ডানে ascending colon; ত্রিকোণ, নিচে বন্ধ, তাই pelvis-এর সংক্রমণ কম আসে। ${DT('244')}`},
 infraL:{t:'Left infra-colic compartment',b:'',d:`ডানে mesentery-র root, বাঁয়ে descending colon, উপরে transverse mesocolon; নিচে pelvis-এ খোলা। ${DT('244')}`},
 foramen:{t:'Epiploic foramen (foramen of Winslow)',b:'~৩ সেমি খাড়া ফাটল, T12-এর সামনে',d:`সামনে lesser omentum-এর ডান free margin (portal vein, bile duct, hepatic artery proper), পেছনে IVC, উপরে caudate process, নিচে duodenum-এর প্রথম অংশ। ডানে Morison pouch, বাঁয়ে vestibule দিয়ে lesser sac। ${DT('236, 242–243')}`,l:[`এই স্ক্যানে ${M.foramen}`]},
 vestibule:{t:'Vestibule of lesser sac',b:'Foramen-এর পরের আনুভূমিক পথ',d:`${DT('243')}`,l:[SCH]},
 gOmentum:{t:'Greater omentum',b:'Apron, চার স্তর, তিন free margin',d:`Greater curvature আর duodenum-এর প্রথম ২ সেমি থেকে ঝুলে small gut-এর সামনে, ফিরে এসে transverse colon-এ। স্তর ১ ও ৪ greater sac-এর, ২ ও ৩ lesser sac-এর; puberty-র পর ২ ও ৩ জুড়ে যায়। Milky spot (lymphocyte), প্রদাহের জায়গা মুড়ে সংক্রমণ আটকায় ("policeman of abdomen")। ${DT('237, 239, 245')}`,l:[SCH+': greater curvature থেকে L4 পর্যন্ত, পেছনের organ-এর সামনের পৃষ্ঠ মেপে বিছানো',`দৈর্ঘ্য ~${M.gom} সেমি`]},
 lOmentum:{t:'Lesser omentum',b:'Lesser curvature (+ duodenum-এর ২ সেমি) → porta hepatis ও ligamentum venosum-এর fissure',d:`দুই স্তর; ডানে free margin-এ portal vein, bile duct, hepatic artery proper (epiploic foramen-এর সামনের দেয়াল)। Hepato-gastric আর hepato-duodenal অংশ। ${DT('237, 240')}`,l:[SCH]},
 tMesocolon:{t:'Transverse mesocolon',b:'Pancreas-এর সামনের কিনারা → transverse colon',d:`Supra-colic আর infra-colic compartment ভাগ করে; উপরের স্তর lesser sac-এর পেছনের দেয়াল। ${DT('237, 243')}`,l:[SCH]},
 mesentery:{t:'Mesentery (of small intestine)',b:'পাখার মতো, পাশের দিকে ভাঁজ',d:`Root ~১৫ সেমি, L2-এর বাঁয়ে duodeno-jejunal flexure থেকে ডান sacro-iliac joint (ileo-caecal junction); intestine-এর কিনারায় ~৬ মিটার। Root পেরোয়: duodenum-এর ৩য় অংশ, aorta, IVC, ডান ureter, psoas। Infra-colic compartment দুই ভাগ করে। ${DT('237, 244')}`,l:[SCH,`এই মডেলে root ${M.rootM} সেমি, intestine-এর পথ ~${M.gut} সেমি (স্ক্যানের small gut)`]},
 rootM:{t:'Root of the mesentery',b:'DJ flexure → ডান sacro-iliac joint',d:'',l:[`${M.rootM} সেমি`]},
 sMesocolon:{t:'Sigmoid mesocolon',b:'Root উল্টো V',d:`Apex বাঁ common iliac artery-র ভাগের সামনে, তার নিচ দিয়ে বাঁ ureter pelvis-এ ঢোকে; বাঁ বাহু pelvic brim বরাবর, ডান বাহু S3 পর্যন্ত। ${DT('238')}`,l:[SCH]},
 apexSig:{t:'Apex of sigmoid mesocolon',b:'বাঁ common iliac-এর ভাগের সামনে',d:`নিচে intersigmoid recess, বাঁ ureter। ${DT('238')}`,l:['স্ক্যানের common iliac থেকে']},
 gsLig:{t:'Gastro-splenic ligament',b:'Greater curvature (fundus) → splenic hilum-এর সামনের ঠোঁট',d:`Short gastric ও left gastro-epiploic vessel; ভেতরের স্তর lesser sac-এর বাঁ কিনারা। ${DT('237, 240–241')}`,l:[SCH]},
 lrLig:{t:'Lieno-renal ligament',b:'Splenic hilum-এর পেছনের ঠোঁট → বাঁ kidney-র সামনে',d:`ভেতরে splenic vessel আর pancreas-এর tail। ${DT('237, 241')}`,l:[SCH]},
 falciform:{t:'Falciform ligament',b:'কাস্তে-আকৃতি, দুই স্তর',d:`Supra-umbilical anterior wall আর diaphragm থেকে liver-এর সামনে-উপরের পৃষ্ঠ (anatomical right ও left lobe-এর মাঝে); free margin umbilicus থেকে liver-এর notch, ভেতরে ligamentum teres আর para-umbilical vein। উপরে দুই স্তর আলাদা হয়ে coronary-র উপরের স্তর আর left triangular। Right ও left supra-hepatic recess-এর অসম্পূর্ণ দেয়াল। ${DT('236, 241')}`,l:[SCH+': liver-এর ১/৬ বাঁয়ে রেখে']},
 ligTeres:{t:'Ligamentum teres hepatis',b:'Obliterated left umbilical vein',d:`Falciform-এর free margin-এ। ${DT('236')}`,l:[SCH]},
 portal:{t:'Portal vein (free margin-এ)',b:'পেছনে',d:'SMV আর splenic vein মিলে pancreas-এর neck-এর পেছনে শুরু; lesser omentum-এর free margin-এ porta hepatis পর্যন্ত।',l:['শুরু স্ক্যানের SMV–splenic vein সংযোগে; পথ স্কিম্যাটিক']},
 bileDuct:{t:'Bile duct (free margin-এ)',b:'ডানে-সামনে',d:'',l:[SCH]},hepArt:{t:'Hepatic artery proper (free margin-এ)',b:'বাঁয়ে-সামনে',d:'',l:[SCH]},
 freeMargin:{t:'Right free margin of lesser omentum',b:'Epiploic foramen-এর সামনের দেয়াল',d:'ভেতরে portal vein, bile duct, hepatic artery proper, hepatic plexus, lymph।',l:[SCH]},
 bare:{t:'Bare area of liver',b:'Right extra-peritoneal space',d:`Coronary ligament-এর উপরের ও নিচের স্তর, right triangular ligament আর IVC-র খাঁজের মাঝে ত্রিকোণ; diaphragm-এ সরাসরি লাগানো। ${DT('236, 244')}`,l:['diaphragm-ছোঁয়া পেছনের অংশ, স্ক্যান থেকে']},
 rtLig:{t:'Right triangular ligament',b:'Coronary-র দুই স্তর ডানে মেলে',d:`${DT('236')}`},corSup:{t:'Coronary ligament (superior layer)',b:'',d:`${DT('236')}`},
 ltLig:{t:'Left triangular ligament',b:'Left lobe → diaphragm',d:`${DT('237')}`},
 phrenicocolic:{t:'Phrenico-colic ligament (sustentaculum lienis)',b:'Left colic flexure → diaphragm (১০ম–১১শ rib-এর সামনে)',d:`Spleen-এর নিচে; left paracolic gutter-কে উপরে আংশিক আলাদা করে। ${DT('237, 244')}`,l:[SCH]},
 fMedUmb:{t:'Median umbilical fold',b:'Median umbilical ligament (urachus)-এর ওপর',d:`${DT('239')}`,l:[SCH]},
 fMedialR:{t:'Medial umbilical fold',b:'Obliterated umbilical artery-র ওপর',d:`মাঝে supravesical fossa, বাইরে medial inguinal fossa (Hesselbach-এর ত্রিভুজ, direct hernia)। ${DT('239')}`,l:[SCH]},
 fLateralR:{t:'Lateral umbilical fold',b:'Inferior epigastric vessel-এর ওপর',d:`বাইরে lateral inguinal fossa, deep inguinal ring-এর সামনে (oblique hernia)। ${DT('239')}`,l:[SCH]},
 fossaSV:{t:'Supravesical fossa',b:'Median ও medial fold-এর মাঝে',d:`${DT('239')}`,l:[SCH]},
 trG:{t:'Greater sac-এর peritoneum (section-এ)',b:'লাল রেখা',d:'কাটা তলে peritoneal cavity-র সীমানা আর প্রতিটা intra-peritoneal organ-এর বাইরের রেখা; ধীরে আঁকা হয় যেন হাতে ট্রেস করা।',l:['স্ক্যানের voxel থেকে মাপা']},
 trL:{t:'Lesser sac-এর peritoneum (section-এ)',b:'বেগুনি রেখা',d:STR_LS(),l:['স্ক্যানের voxel থেকে মাপা']},
 dia:{t:'Diaphragm',b:'',d:'',l:['স্ক্যান থেকে']},rectus:{t:'Rectus abdominis',b:'',d:'',l:['স্ক্যান থেকে']},hip:{t:'Hip bone',b:'',d:'',l:['স্ক্যান থেকে']},
 sacrum:{t:'Sacrum',b:'',d:'',l:['স্ক্যান থেকে']},vert:{t:'Vertebra',b:'',d:'',l:['স্ক্যান থেকে']}
};
function STR_LS(){return 'Lesser sac-এর দেয়াল।'}
['fMedial','fLateral'].forEach(k=>{STR[k+'L']={...STR[k+'R']}});
STR.sp_mor.l=[SC('mor')];
PIDK.forEach(k=>{STR['o~'+k]={t:ORGN[k],b:'',d:ORGD[k],l:[cov(k)]}});
const SECS=['sagL','sagR','traF','traB'];
const SH={};for(const o of D.lm)SH[o.id]=o.show;
function lmInfo(id){
 if(STR[id]){const o=STR[id];let sh=SH[id]||'folds';
  if(/^sp_|^foramen|^infra/.test(id))sh=[].concat(sh,SECS);
  const ty=/^o~/.test(id)?'part':/^sp_|^infra/.test(id)?'open':/^(foramen|vestibule|fossa)/.test(id)?'open':/^(portal)/.test(id)?'ven':/^hepArt/.test(id)?'art':/^(bileDuct|bare)/.test(id)?'groove':/^(gOm|lOm|tMes|mesent|sMes|gsLig|lrLig|falci|ligTer|rootM|apexSig|rtLig|corSup|ltLig|phren|fMed|fLat|freeM)/.test(id)?'joint':'elev';
  return {inf:o,lab:o.t,kind:'lm',type:ty,quiz:true,quizName:o.t,show:sh}}
 return {inf:{t:id,b:'',d:''},lab:id,kind:'lm',type:'part',quiz:false,show:'none'};
}
const STYLE={gOmentum:['#f2cc8f',1],lOmentum:['#ead2ac',1],tMesocolon:['#e9c46a',1],mesentery:['#f6d6a8',1],sMesocolon:['#e9c46a',1],gsLig:['#ead2ac',1],lrLig:['#ead2ac',1],falciform:['#ead2ac',1],
 fold:['#d8c3a5',1],sp_ls:['#9d4edd',1],sp_mor:['#00b4d8',1],sp_subR:['#4cc9f0',1],sp_subL:['#90e0ef',1],sp_pcR:['#06d6a0',1],sp_pcL:['#52b788',1],sp_rvp:['#ff70a6',1],
 trace:['#e63946',1],art:['#e0443e',1],vein:['#3a0ca3',1],duct:['#2a9d8f',1],bone2:['#e8dfc9',1],muscle:['#8e2a23',1]};
const VIEWS={ant:[0,.1,1],post:[0,.1,-1],sup:[0,1,.2],inf:[0,-1,.2],rlat:[-1,.05,.0001],llat:[1,.05,.0001],aobl:[-.5,.35,.8]};
const PL=M.planes,C=M.c;
const CUTS={
 sagL:{t:'Sagittal (foramen-এর বাঁয়ে)',n:[1,0,0],o:PL.sagL.o,view:[[-1,.05,.02],520,[PL.sagL.o,C.ls[1],C.ls[2]]],card:{t:'Sagittal section',b:'Epiploic foramen-এর একটু বাঁয়ে (Datta Fig. 2.103)',d:'উপর থেকে নিচে: diaphragm → liver → lesser omentum → stomach → greater omentum → transverse colon → transverse mesocolon → mesentery → small gut → pelvis।'}},
 sagR:{t:'Sagittal (ডান kidney)',n:[1,0,0],o:PL.sagR.o,view:[[-1,.05,.02],460,[PL.sagR.o,C.mor[1],C.mor[2]]],card:{t:'Sagittal section, ডান দিকে',b:'Falciform-এর ডানে (Datta Fig. 2.101)',d:'Coronary ligament-এর দুই স্তর, bare area, Morison pouch, right paracolic gutter।'}},
 traF:{t:'Horizontal (epiploic foramen)',n:[0,-1,0],o:-PL.traF.o,view:[[0,1,.05],460,[0,PL.traF.o,0]],card:{t:'Horizontal section, foramen-এর লেভেলে',b:'Datta Fig. 2.106',d:'Falciform → liver → lesser omentum → free margin → foramen → IVC; বাঁয়ে stomach → gastro-splenic → spleen → lieno-renal → বাঁ kidney।'}},
 traB:{t:'Horizontal (transverse colon-এর নিচে)',n:[0,-1,0],o:-PL.traB.o,view:[[0,1,.05],460,[0,PL.traB.o,0]],card:{t:'Horizontal section, transverse colon-এর নিচে',b:'Datta Fig. 2.105',d:'Anterior wall → greater omentum → small gut ও mesentery → ascending ও descending colon-এর সামনে ও পাশে peritoneum, paracolic gutter।'}}};
const secMode=k=>({paint:'reg',layers:{['tr_'+k]:1,fold:1,mes:1,space:1,ls:1,fm:1},cuts:[k],markers:true,clipLayers:['fold','mes','space','ls','fm'],view:null,card:{t:CUTS[k].card.t,b:'লাল = greater sac, বেগুনি = lesser sac; রেখা ধীরে আঁকা হয়',d:CUTS[k].card.d+` ${DT('236–241')}`,l:['রেখা = কাটা তলে peritoneal cavity আর প্রতিটা intra-peritoneal organ-এর সীমানা (স্ক্যানের voxel থেকে)','কাটা পৃষ্ঠে রঙ: organ, fold, space']}});
const B={id:'peritoneum',startMode:'class',PARTS,REG,TERR,STR,STYLE,views:VIEWS,target:[0,0,10],dist:620,cuts:CUTS,minDist:40,maxDist:1500,innerP:false,capAll:true,
 baseColor:'#e8b4a0',boneRough:.5,cutCap:'#c98a78',boneLook:{f:.3,b:.25,m:.12,tr:.25,cc:.5,sh:.3},peelBone:true,partLabel:'Organ',regLabel:'ঢাকা',terrLabel:'শ্রেণি',
 MK:[['part','Organ'],['open','Space, pouch, foramen'],['joint','Fold, ligament'],['groove','Duct, bare area'],['art','Artery'],['ven','Vein'],['elev','অন্য']],
 mkNote:'বিন্দুতে বা গায়ে ট্যাপ করলে নাম আসে। Organ বা fold দুইবার ট্যাপে (বা চেপে ধরে) সরান, পেছনেরটা দেখুন।',
 modes:{
  class:{paint:'terr',layers:{},view:['ant',620],card:{t:'Peritoneum-এর সঙ্গে organ-এর সম্পর্ক',b:'রঙ = শ্রেণি',d:`Peritoneum সবচেয়ে বড় serous sac: parietal layer দেয়ালে (somatic nerve, ব্যথা টের পায়), visceral layer organ-এ (autonomic, কাটা-পোড়া টের পায় না)। Male-এ বন্ধ থলি, female-এ tube-এর মুখ দিয়ে খোলা। ${DT('235–236')}`,l:['organ স্ক্যানের']}},
  cover:{paint:'reg',layers:{},view:['aobl',620],card:{t:'কোন peritoneum-এ ঢাকা',b:'লাল = greater sac, বেগুনি = lesser sac, বাদামি = bare',d:`${REG[2].d}`,l:['প্রতিটা বিন্দু থেকে বাইরে ২–৬ মিমি মেপে: ফাঁকা peritoneal cavity, lesser sac, নাকি retro-peritoneal/দেয়াল (স্ক্যানের voxel)']}},
  folds:{paint:'terr',layers:{fold:1,mes:1,fm:1},view:['ant',620],card:{t:'Fold: omentum, mesentery, mesocolon, ligament',b:'অস্বচ্ছ পর্দা; দুইবার ট্যাপে সরান',d:`Omentum = stomach থেকে অন্য organ-এ; mesentery = intestine-কে দেয়াল থেকে ঝোলায়, vessel ও nerve আনে (large gut-এ mesocolon)। কিছু fold-এ শুধু artery (left gastro-pancreatic = left gastric, right = hepatic), paraduodenal fold-এ inferior mesenteric vein, inferior ileo-caecal fold রক্তহীন (Treves)। ${DT('236')}`,l:[SCH]}},
  omentum:{paint:'terr',layers:{fold:1,fm:1},hideBone:['jej','ile','app'],view:['ant',600],card:{t:'Greater ও lesser omentum',b:'',d:`${STR.gOmentum.d} ${STR.lOmentum.d}`,l:[SCH]}},
  lesser:{paint:'reg',layers:{ls:1,fm:1},hideBone:['stomach','liver','gb','colon','jej','ile','app'],view:['ant',420,C.ls],card:{t:'Lesser sac (omental bursa)',b:'Stomach, liver, colon সরানো; বেগুনি নিরেট = lesser sac',d:`${STR.sp_ls.d} ${STR.foramen.d}`,l:STR.sp_ls.l}},
  spaces:{paint:'terr',layers:{space:1,ls:1},hideBone:['jej','ile','app'],view:['ant',620],card:{t:'Peritoneal space ও pouch',b:'রঙিন নিরেট = space (ফাঁপা খোলস নয়)',d:`Pelvic brim দিয়ে abdomen ও pelvis; abdomen-এ greater omentum ও transverse mesocolon দিয়ে supra-colic আর infra-colic compartment। Supra-colic-এ subphrenic space-এর ছয় recess (তিন ডানে, তিন বাঁয়ে; দুটো extra-peritoneal)। শুয়ে থাকলে সবচেয়ে নিচু Morison pouch আর recto-vesical (female-এ recto-uterine) pouch; pelvic brim জলবিভাজিকা, তাই অপারেশনের পর Fowler's position। ${DT('243–245')}`,l:['স্ক্যানের ফাঁক থেকে; ফাঁক না থাকলে সম্ভাব্য space পাতলা স্তরে']}},
  sagL:secMode('sagL'),sagR:secMode('sagR'),traF:secMode('traF'),traB:secMode('traB'),
  wall:{paint:'parts',layers:{awall:1},hideBone:true,view:['post',420,C.umb],card:{t:'Anterior abdominal wall-এর ভেতরের fold',b:'পেছন থেকে দেখা',d:`Umbilicus-এর নিচে: median umbilical fold (urachus), দুই medial (obliterated umbilical artery), দুই lateral (inferior epigastric vessel)। মাঝে supravesical, medial inguinal ও lateral inguinal fossa; Hesselbach-এর ত্রিভুজ দিয়ে direct, lateral fossa দিয়ে oblique hernia; femoral ring-এর সামনে femoral fossa। ${DT('239')}`,l:[SCH+': fold-এর পথ anterior wall-এর ভেতরের পৃষ্ঠে বসানো']}},
  quiz:{paint:'parts'}
 },relLegend:[],relLabels:[],muscleLabels:[],mkLift:2};
B.lmInfo=lmInfo;window.BONE=B;
}
