/* Oesophagus: লেখা ও কনফিগারেশন। রেফারেন্স: A.K. Datta, Essentials of Human Anatomy, Part-I, Chapter 8: Oesophagus, পৃ. 93–95 (abdominal part পৃ. 160)।
   PARTS = cervical/thoracic/abdominal, REG = পাশের structure-এর সাথে ছোঁয়া (স্ক্যানে মাপা)। medical term সবসময় English। */
{
const D=window.DATA,M=D.meas;
const SCAN='স্ক্যান থেকে মাপা';const DT=p=>`Datta I, পৃ. ${p}`;
const PARTS={
 1:{c:'#f5d08a',t:'Cervical part',b:'',d:`প্রায় ৪ সেমি। Pharynx-এর ধারাবাহিকতা হিসেবে cricoid cartilage-এর নিচের কিনারায় (C6) শুরু। সামনে trachea, tracheo-oesophageal groove-এ দুই recurrent laryngeal nerve; পেছনে cervical vertebra, longus colli, prevertebral fascia; পাশে common carotid, thyroid-এর lateral lobe, বাঁয়ে thoracic duct। ${DT('93')}`,l:[`এই স্ক্যানে jugular notch পর্যন্ত ${M.cerv} সেমি (মেশ C5 থেকে শুরু, তাই একটু বেশি)`]},
 2:{c:'#d98a7a',t:'Thoracic part',b:'',d:`প্রায় ২০ সেমি। Superior mediastinum-এ trachea আর arch of aorta-র পেছনে; posterior mediastinum-এ প্রথমে descending aorta-র সামনে-ডানে, তারপর T7–T8-এর কাছে aorta-র সামনে দিয়ে বাঁয়ে সরে T10-এ diaphragm ফোঁড়ে। ${DT('93')}`,l:[`এই স্ক্যানে ${M.thor} সেমি`]},
 3:{c:'#7a3b8f',t:'Abdominal part',b:'',d:`প্রায় ১.২৫ সেমি; diaphragm থেকে stomach-এর cardiac orifice পর্যন্ত (T11, মধ্যরেখার ২.৫ সেমি বাঁয়ে)। সামনে left lobe of liver আর anterior vagal trunk; পেছনে posterior vagal trunk, left crus। ${DT('93–94, 160')}`,l:['এই স্ক্যানে oesophagus মেশ diaphragm-এর কাছেই stomach-এ মেশে, তাই abdominal অংশ আলাদা করে প্রায় দেখা যায় না']}
};
const REG={
 1:{c:'#d98a7a',t:'Oesophagus (মুক্ত পৃষ্ঠ)',b:'',d:'যেখানে কোনো structure সরাসরি ছোঁয় না (fascia, fat, nerve থাকতে পারে)।'},
 2:{c:'#cfd6dc',t:'Contact with trachea',b:'',d:`সামনে trachea; দুইয়ের মাঝের groove-এ recurrent laryngeal nerve। ${DT('93')}`},
 3:{c:'#f2a65a',t:'Contact with left principal bronchus',b:'',d:`সামনে দিয়ে আড়াআড়ি যায়: ৩য় constriction (T5, incisor থেকে ~২৭.৫ সেমি)। ${DT('93')}`},
 4:{c:'#c0392b',t:'Contact with arch of aorta',b:'',d:`বাঁ পাশ দিয়ে আড়াআড়ি: ২য় constriction (T4, incisor থেকে ~২২.৫ সেমি)। ${DT('93')}`},
 5:{c:'#e0443e',t:'Contact with descending thoracic aorta',b:'',d:`উপরে aorta oesophagus-এর বাঁয়ে-পেছনে; নিচে oesophagus aorta-র সামনে দিয়ে বাঁয়ে যায়। T8–T9-এ meso-oesophagus দিয়ে যুক্ত। ${DT('93')}`},
 6:{c:'#c97a6d',t:'Contact with pericardium (left atrium)',b:'',d:`সামনে fibrous pericardium, তার পেছনে oblique sinus আর left atrium। Left atrium বড় হলে (mitral stenosis) oesophagus চাপে: barium swallow-এ দেখা যায়, গিলতে কষ্ট। ${DT('93')}`},
 7:{c:'#d9c39a',t:'Contact with vertebral column',b:'',d:`পেছনে thoracic vertebra আর disc (anterior longitudinal ligament), right posterior intercostal artery, azygos, hemiazygos-এর শেষ অংশ, thoracic duct। ${DT('93')}`},
 9:{c:'#7a2a24',t:'Oesophageal opening of diaphragm',b:'',d:`T10-এর লেভেলে right crus-এর fibre-এ তৈরি; সাথে দুই vagal trunk আর left gastric vessel-এর oesophageal শাখা। ৪র্থ constriction (incisor থেকে ~৪০ সেমি)। ${DT("93, 147")}`},
 10:{c:'#f6b8b0',t:'Contact with right lung and pleura',b:'',d:`Right lung-এর medial surface-এ hilum-এর পেছনে oesophagus-এর groove। Azygos ও thoracic duct-এর পেছনে pleura-র একটা recess। ${DT('35, 93')}`},
 11:{c:'#f4c7b6',t:'Contact with left lung and pleura',b:'',d:`Left lung দুই জায়গায় ছোঁয়: arch-এর উপরে আর নিচে aorta ও pulmonary ligament-এর মাঝে। ${DT('35, 94')}`},
 12:{c:'#e8a87c',t:'Junction with stomach',b:'',d:`Cardiac orifice; গোল muscle এখানে মোটা হয়ে anatomical sphincter তৈরি করে না, তবে physiological sphincter থাকে। ${DT('94')}`},
 13:{c:'#8d5a3c',t:'Contact with liver (left lobe)',b:'',d:`Abdominal part-এর সামনে left lobe of liver। ${DT('160')}`},
 14:{c:'#f08a7a',t:'Contact with left subclavian artery',b:'',d:`Superior mediastinum-এ বাঁ পাশে। ${DT('94')}`}
};
const STR={trachea:{t:'Trachea',b:'',d:''},bronchus:{t:'Bronchial tree',b:'',d:''},aoArch:{t:'Arch of aorta',b:'',d:REG[4].d},aoDesc:{t:'Descending thoracic aorta',b:'',d:REG[5].d},
 heart:{t:'Heart (left atrium পেছনে)',b:'',d:REG[6].d},lsca:{t:'Left subclavian artery',b:'',d:''},lcca:{t:'Left common carotid artery',b:'',d:''},dia:{t:'Diaphragm',b:'',d:REG[9].d},
 stomach:{t:'Stomach',b:'',d:''},liver:{t:'Liver',b:'',d:''},pv:{t:'Pulmonary vein',b:'',d:''},pa:{t:'Pulmonary artery',b:'',d:''},lung:{t:'Lung',b:'',d:''},sternum:{t:'Sternum',b:'',d:''},
 centreline:{t:'Oesophagus-এর কেন্দ্ররেখা',b:'',d:`দুইবার বাঁয়ে সরে: root of neck থেকে T5 পর্যন্ত বাঁয়ে, T5-এ মধ্যরেখায়, তারপর আবার বাঁয়ে T10-এর দিকে; সামনে-পেছনে cervical আর thoracic বাঁক vertebral column-এর মতো। ${DT('93')}`,l:[SCAN]},
 midline:{t:'মধ্যরেখা (vertebral body বরাবর)',b:'',d:'তুলনার জন্য।'}};
for(const k of ['C5','C6','C7','T1','T2','T3','T4','T5','T6','T7','T8','T9','T10','T11','T12','L1'])STR[k]={t:k+' vertebra',b:'',d:''};
const CON={consStart:['1st constriction: beginning','C6, incisor থেকে ~১৫ সেমি; cricopharyngeus-এর সংকোচনে।'],consArch:['2nd constriction: arch of aorta','T4, ~২২.৫ সেমি।'],
 consBronchus:['3rd constriction: left bronchus','T5, ~২৭.৫ সেমি।'],consDia:['4th constriction: diaphragm','T10, ~৩৭.৫–৪০ সেমি।']};
function lmInfo(id){
 let m=id.match(/^r~(\d+)$/);if(m){const o=REG[m[1]];return {inf:{...o,l:[SCAN]},lab:o.t,kind:'lm',type:'surf',quiz:true,quizName:o.t,show:'rel'}}
 m=id.match(/^p~(\d+)$/);if(m){const o=PARTS[m[1]];return {inf:o,lab:o.t,kind:'lm',type:'part',quiz:true,quizName:o.t,show:'parts'}}
 if(CON[id]){const c=CON[id],s=M[id]||{};const t=c[0];return {inf:{t,b:'',d:`বই: ${c[1]} Endoscope, foreign body আর stricture/cancer-এর জন্য গুরুত্বপূর্ণ। ${DT('93')}`,l:[`এই স্ক্যানে: ${s.level}, উপরের মাথা থেকে ${s.fromTop} সেমি (incisor থেকে আনুমানিক ${s.fromIncisor} সেমি, শুরু ১৫ সেমি ধরে)`,`বাইরের চওড়া এখানে ${s.w} সেমি, গড় ${M.wMed} সেমি`]},lab:t,kind:'lm',type:'node',quiz:true,quizName:t,show:'cons'}}
 m=id.match(/^dev_(\w+)$/);if(m){const dv=(M.dev||[]).find(x=>x.level===m[1])||{};const t=`${m[1]}-এর লেভেলে`;return {inf:{t,b:'',d:`মধ্যরেখা থেকে ${dv.dx>0?'বাঁয়ে '+dv.dx:dv.dx<0?'ডানে '+(-dv.dx):'০'} সেমি।`,l:[SCAN]},lab:t,kind:'lm',type:'node',quiz:false,show:'curve'}}
 if(id==='cardiacEnd'){const t='Cardiac end (stomach-এ মেশে)';return {inf:{t,b:'',d:`Datta: T11-এ, মধ্যরেখার ২.৫ সেমি বাঁয়ে, 7th costal cartilage-এর পেছনে। ${DT('93')}`,l:[`স্ক্যানে মেশের নিচের মাথা ${M.endLevel}-এর লেভেলে, মধ্যরেখার ${M.endLeftOfMid} সেমি বাঁয়ে`]},lab:t,kind:'lm',type:'part',quiz:true,quizName:t,show:['parts','rel']}}
 return {inf:{t:id,b:'',d:''},lab:id,kind:'lm',type:'part',quiz:false,show:'none'};
}
const devTxt=(M.dev||[]).map(x=>`${x.level}: ${x.dx>0?'বাঁয়ে '+x.dx:x.dx<0?'ডানে '+(-x.dx):'মধ্যরেখায়'}`).join(' · ');
const STYLE={stomach:['#e8a87c',1],curve:['#ffd43b',1],mid:['#8ecae6',.9],heart:['#c97a6d',1],trachea:['#cfd6dc',1],pa:['#6c63d9',1],pvein:['#e8738a',1],lung:['#f0b8b2',.16],stomach:['#e8a87c',1],liver:['#8d5a3c',1]};
const VIEWS={ant:[0,0,1],post:[0,0,-1],rlat:[-1,0,.0001],llat:[1,0,.0001]};
const CUTS={tr5:{t:'Transverse (T5)',n:[0,-1,0],o:-20,view:[[0,1,.25],360],card:{t:'Transverse কাটা',b:'উপর থেকে',d:'সামনে trachea/bronchus আর left atrium, পেছনে vertebra, বাঁয়ে aorta।'}},
 sag:{t:'Sagittal',n:[-1,0,0],o:0,view:[[1,.1,.02],520],card:{t:'Sagittal কাটা',b:'মধ্যরেখায়',d:'সামনে-পেছনে বাঁক আর চারটা constriction-এর জায়গা।'}}};
const B={id:'oesophagus',startMode:'parts',PARTS,REG,TERR:{},STR,STYLE,views:VIEWS,target:[0,0,0],dist:520,cuts:CUTS,minDist:50,maxDist:1100,
 baseColor:'#d98a7a',boneRough:.5,cutCap:'#a85d50',boneLook:{f:.3,b:.35,m:.15,tr:.3,cc:.5,sh:.3},peelBone:false,partLabel:'Part',regLabel:'Relation',
 MK:[['part','Part'],['surf','Contact / relation'],['node','Level, constriction']],
 mkNote:'বিন্দুতে বা oesophagus-এর গায়ে ট্যাপ করলে নাম আসে। পাশের structure দুইবার ট্যাপে সরান।',
 modes:{
  parts:{paint:'parts',layers:{vert:1},view:['rlat',560],card:{t:'তিন অংশ',b:'Cervical, thoracic, abdominal',d:`মোট প্রায় ২৫ সেমি: cervical ৪, thoracic ২০, abdominal ১.২৫ সেমি। C6 থেকে T11; incisor থেকে cardiac end প্রায় ৪০ সেমি। Appendix ছাড়া digestive tube-এর সবচেয়ে সরু অংশ। ${DT('93')}`,l:[`এই স্ক্যানে মেশের দৈর্ঘ্য ${M.len} সেমি; শুরু ${M.topLevel}, diaphragm ${M.hiatusLevel}`]}},
  rel:{paint:'reg',layers:{organ:1,great:1},view:['post',460],card:{t:'সম্পর্ক',b:'রঙ = কোন structure ছোঁয়',d:`সামনে trachea, left bronchus, pericardium (left atrium); পেছনে vertebra; বাঁয়ে arch আর descending aorta, left subclavian; দুই পাশে lung ও pleura। পাশের structure দুইবার ট্যাপে সরিয়ে দেখুন। ${DT('93–94')}`,l:[SCAN,'Azygos, thoracic duct, vagus স্ক্যানে নেই']}},
  cons:{paint:'parts',layers:{organ:1,great:1,muscle:1},view:['llat',480],card:{t:'চারটা constriction',b:'বিন্দুতে ট্যাপ করুন',d:`(১) শুরু C6, ১৫ সেমি; (২) arch of aorta T4, ২২.৫ সেমি; (৩) left bronchus T5, ২৭.৫ সেমি; (৪) diaphragm T10, ৩৭.৫–৪০ সেমি (incisor থেকে)। Foreign body আটকায়, stricture আর cancer বেশি হয়। ${DT('93')}`}},
  curve:{paint:'parts',layers:{curve:1},boneOp:.35,view:['ant',400],card:{t:'বাঁক',b:'হলুদ: কেন্দ্ররেখা · নীল: মধ্যরেখা',d:`Lateral: শুরুতে মধ্যরেখায়, root of neck-এ বাঁয়ে, T5-এ আবার মধ্যরেখায়, তারপর আবার বাঁয়ে। Antero-posterior: vertebral column-এর বাঁক মেনে। ${DT('93')}`,l:['স্ক্যানে মাপা: '+devTxt]}},
  cut:{paint:'reg',layers:{organ:1,great:1,vert:1},clipLayers:['organ','great','vert'],cuts:['tr5','sag'],markers:true,view:null},
  quiz:{paint:'parts'}
 },relLegend:[],relLabels:[],muscleLabels:[],mkLift:2};
B.lmInfo=lmInfo;window.BONE=B;
}
