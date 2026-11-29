/* Jejunum ও ileum: লেখা ও কনফিগারেশন। রেফারেন্স: A.K. Datta, Essentials of Human Anatomy, Part-I, The Alimentary System: Jejunum and Ileum, Mesentery, পৃ. 177–183।
   দুই bone mesh (jej, ile); PARTS = jejunum/ileum; TERR = artery; CH.qtr = quarter (arcade), CH.border = mesenteric/antimesenteric, CH.peyer। medical term সবসময় English। */
{
const D=window.DATA,M=D.meas;
const SCAN='স্ক্যান থেকে মাপা';const DT=p=>`Datta I, পৃ. ${p}`;
const SCHV='স্কিম্যাটিক: স্ক্যানে এই vessel নেই; Datta-র নিয়ম (Fig. 2.26: quarter অনুযায়ী arcade, vasa recta-র দৈর্ঘ্য) মেনে root of mesentery আর gut-এর মাপা পথের মাঝে আঁকা';
const PARTS={
 1:{c:'#f28482',t:'Jejunum',b:'Small gut-এর প্রথম দুই-পঞ্চমাংশ',d:`খালি নল; চওড়া (৪ সেমি), মোটা দেয়াল, বেশি vascular; সাধারণত umbilical region-এ। চাপলে দুইটা নল টের পাওয়া যায় (mucosa আর muscle)। ১–২টা arcade, লম্বা vasa recta (~৪ সেমি), mesentery-র fat root-এর কাছে তাই translucent window (আয়তাকার)। Circular fold বড় ও ঘন; villi পাতার মতো, বেশি; Peyer's patch কম। ${DT('177–178')}`,l:[`এই স্ক্যানে ${M.jej} সেমি (${M.jejPct}%), গড় ব্যাস ${M.dJ} সেমি`]},
 2:{c:'#b5838d',t:'Ileum',b:'Small gut-এর শেষ তিন-পঞ্চমাংশ',d:`সরু (৩.৫ সেমি), পাতলা দেয়াল, কম vascular; hypogastric ও pelvic region-এ। ৩ বা বেশি arcade, ছোট vasa recta (~১.২৫ সেমি); fat পুরো mesentery-তে, window প্রায় নেই। Circular fold ছোট, দূরে দূরে, শেষ ছয় ইঞ্চিতে নেই; villi আঙুলের মতো, কম; Peyer's patch বেশি (২০–৩০), antimesenteric border-এ। ${DT('178')}`,l:[`এই স্ক্যানে ${M.ile} সেমি, গড় ব্যাস ${M.dI} সেমি`]}
};
const TERR={1:{c:'#e63946',t:'Jejunal branches of SMA',d:`Superior mesenteric artery-র বাঁ দিক থেকে; mesentery-তে ১–২টা arcade, লম্বা vasa recta। ${DT('178')}`},
 2:{c:'#7b2cbf',t:'Ileal branches of SMA',d:`৩ বা বেশি arcade, ছোট vasa recta। ${DT('178')}`},
 3:{c:'#2a9d8f',t:'Ileocolic artery (terminal ileum)',d:'SMA-র শেষ শাখা; terminal ileum, caecum, appendix।'}};
const CH={
 qtr:{1:{c:'#ffd6a5',t:'১ম quarter: ১টা arcade',d:`Small gut-এর প্রথম চতুর্থাংশে একটা arcade। Arcade যত বেশি, gut তত movable। ${DT('178')}`},
      2:{c:'#fdffb6',t:'২য় quarter: ২টা arcade',d:DT('178')},3:{c:'#caffbf',t:'৩য় quarter: ৩টা arcade',d:DT('178')},4:{c:'#9bf6ff',t:'৪র্থ quarter: ৪টা arcade',d:DT('178')}},
 border:{1:{c:'#f6bd60',t:'Mesenteric border',d:'যেখানে mesentery লাগে; vessel এখান দিয়ে ঢোকে।'},2:{c:'#84a59d',t:'Antimesenteric border',d:`উল্টো দিক; Peyer's patch আর Meckel's diverticulum এই দিকে। ${DT('178, 181')}`}},
 peyer:{1:{c:'#ffb703',t:"Peyer's patch",d:`~২৬০টা solitary follicle মিলে; ২০–৩০টা, প্রতিটা ২–১০ সেমি লম্বা, ileum-এর antimesenteric border-এ লম্বালম্বি; শিশুদের বেশি, বয়সে মিলিয়ে যায়; ওপরে villi নেই; M-cell antigen পরিবহন করে। Typhoid-এ ulcer। ${DT('178')}`}}
};
const STR={
 aorta:{t:'Abdominal aorta',b:'',d:'',l:['স্ক্যান থেকে মাপা']},
 aSMA:{t:'Superior mesenteric artery',b:'Origin: abdominal aorta (L1)',d:'Midgut-এর artery; duodenum-এর third part-এর সামনে দিয়ে root of mesentery-তে ঢুকে নিচে-ডানে ileo-caecal junction-এর দিকে; বাঁ দিক থেকে jejunal আর ileal শাখা, শেষে ileocolic।',l:['শুরুর অংশ স্ক্যানের; root-এর ভেতরের পথ স্কিম্যাটিক']},
 aIC:{t:'Ileocolic artery',b:'Origin: superior mesenteric artery',d:TERR[3].d,l:[SCHV]},
 mesRoot:{t:'Root of mesentery',b:'~১৫ সেমি',d:`L2-এর বাঁ পাশে duodeno-jejunal flexure থেকে right sacro-iliac joint (ileo-caecal junction) পর্যন্ত তির্যক। ওপর থেকে নিচে পার হয়: duodenum-এর third part, abdominal aorta, IVC, right gonadal vessel, right ureter ও right psoas, right genito-femoral nerve, right sacro-iliac joint। ${DT('182–183')}`,l:[`এই স্ক্যানে আঁকা root ${M.root} সেমি (DJ flexure থেকে sacro-iliac joint-এর দিকে, posterior wall-এর সামনে)`]},
 mesentery:{t:'Mesentery',b:'',d:`পাখার মতো চওড়া peritoneal fold, দুই স্তর (দুটোই greater sac); jejunum ও ileum-কে posterior abdominal wall থেকে ঝুলিয়ে রাখে। Root ~১৫ সেমি, intestinal border ~৬ মিটার; গড় চওড়া ১৫ সেমি (সর্বোচ্চ ২০)। ভেতরে: jejunal ও ileal vessel, lacteal ও ১০০–২০০ mesenteric lymph node, nerve plexus, fat। ${DT('182–183')}`,l:['স্কিম্যাটিক পর্দা: root আর gut-এর মাপা পথ জুড়ে']},
 lnMes:{t:'Mesenteric lymph nodes',b:'',d:`১০০–২০০টা, mesentery-তে; সেখান থেকে superior mesenteric pre-aortic node। ${DT('182')}`,l:['স্কিম্যাটিক (৬০টা নমুনা)']},
 meckel:{t:"Meckel's diverticulum",b:'২% মানুষে',d:`Ileum-এর antimesenteric border থেকে বন্ধ থলি, ileo-caecal junction-এর ~২ ফুট আগে, ~২ ইঞ্চি লম্বা; vitello-intestinal duct-এর প্রক্সিমাল অংশের অবশেষ (ভ্রূণে midgut-কে yolk sac-এর সাথে যুক্ত রাখে)। ${DT('181')}`,l:['স্কিম্যাটিক: এই স্ক্যানের ileum-এর শেষ থেকে ৬০ সেমি আগে বসানো']},
 duo:{t:'Duodenum',b:'',d:''},colon:{t:'Colon (large gut-এর ফ্রেম)',b:'',d:'Small gut-এর coil তিন-সাড়ে-তিন দিক large gut দিয়ে ঘেরা।'},app:{t:'Vermiform appendix',b:'',d:''},ivc:{t:'Inferior vena cava',b:'',d:''},
 sma:{t:'Superior mesenteric artery (মেশ)',b:'',d:''},smv:{t:'Superior mesenteric vein',b:'',d:'Jejunal ও ileal vein এতে মেশে, তারপর portal vein।'},sacrum:{t:'Sacrum',b:'',d:''},hip:{t:'Hip bone',b:'',d:''},
 ureter:{t:'Ureter',b:'',d:''},psoas:{t:'Psoas major',b:'',d:''},bladder:{t:'Urinary bladder',b:'',d:''},stomach:{t:'Stomach',b:'',d:''},liver:{t:'Liver',b:'',d:''},panc:{t:'Pancreas',b:'',d:''},
 kidney:{t:'Kidney',b:'',d:''},rectus:{t:'Rectus abdominis',b:'',d:''}};
for(const k of ['L1','L2','L3','L4','L5'])STR[k]={t:k+' vertebra',b:'',d:''};
for(let k=0;k<16;k++){const j=k<8;STR['br'+k]={t:(j?'Jejunal':'Ileal')+' artery',b:'Origin: superior mesenteric artery (বাঁ দিক)',d:TERR[j?1:2].d,l:[SCHV]};
 for(let t=0;t<5;t++){STR[`arc${k}_${t}`]={t:`Arterial arcade (${t+1}ম স্তর)`,b:'পাশের শাখার মিলন',d:`পাশাপাশি শাখা জুড়ে arcade তৈরি হয়; collateral circulation দেয়। ${DT('178')}`,l:[SCHV]};STR[`tr${k}_${t}`]=STR['br'+k]}}
for(let i=0;i<120;i++)STR['vr'+i]={t:'Vasa recta',b:'Origin: শেষ arcade',d:`প্রতিটা end artery; gut-এর দুই পাশে পর্যায়ক্রমে (alternate) যায়। Jejunum-এ ~৪ সেমি লম্বা, ileum-এ ~১.২৫ সেমি। ${DT('178')}`,l:[SCHV]};
const XS={x_duo3:['Third part of duodenum','Root প্রথমে এটা পার হয়।'],x_aorta:['Abdominal aorta',''],x_ivc:['Inferior vena cava',''],x_ureR:['Right ureter',''],x_psoasR:['Right psoas major',''],x_sij:['Right sacro-iliac joint','Root-এর শেষ (ileo-caecal junction-এর কাছে)।']};
function lmInfo(id){
 let m=id.match(/^p~(\d+)$/);if(m){const o=PARTS[m[1]];return {inf:o,lab:o.t,kind:'lm',type:'part',quiz:true,quizName:o.t,show:'parts'}}
 m=id.match(/^q~(\d)$/);if(m){const o=CH.qtr[m[1]];return {inf:o,lab:o.t,kind:'lm',type:'num',quiz:false,show:'arc'}}
 if(XS[id]){const o=XS[id],t='Root পার হয়: '+o[0];return {inf:{t,b:'',d:o[1]+' '+STR.mesRoot.d,l:[SCAN+': root-এর যে জায়গা এর সবচেয়ে কাছে']},lab:t,kind:'lm',type:'node',quiz:true,quizName:o[0],show:'mes'}}
 if(id==='djFlex'||id==='icJ'){const t=id==='djFlex'?'Duodeno-jejunal flexure (শুরু)':'Ileo-caecal junction (শেষ)';return {inf:{t,b:'',d:`Jejunum-এর শুরু আর ileum-এর শেষ প্রায় সমান্তরাল। ${DT('177')}`,l:[SCAN]},lab:t,kind:'lm',type:'elev',quiz:true,quizName:t,show:['parts','mes']}}
 if(STR[id]){const o=STR[id];const sh=id==='mesRoot'?'mes':id==='meckel'?'meckel':id==='lnMes'?['blood','lymph']:'blood';return {inf:o,lab:o.t,kind:'lm',type:id.startsWith('a')||id.startsWith('br')||id.startsWith('arc')||id.startsWith('vr')?'art':id==='meckel'?'open':'node',quiz:!id.startsWith('vr'),quizName:o.t,show:sh}}
 return {inf:{t:id,b:'',d:''},lab:id,kind:'lm',type:'part',quiz:false,show:'none'};
}
const STYLE={art:['#e0443e',1],mesentery:['#f6e3a1',.32],mesroot:['#f2c14e',1],lymph:['#9be15d',1],meckel:['#f4978e',1],duo:['#f6d186',1],colon:['#9cc5a1',.9],bone2:['#e9e1cf',1],
 ureter:['#f2e8cf',1],bladder:['#f4d58d',.8],stomach:['#e8a87c',1],liver:['#8d5a3c',1],panc:['#e6c27a',1],kidney:['#b0413e',1]};
const VIEWS={ant:[0,.1,1],post:[0,.1,-1],sup:[0,1,.12],inf:[0,-1,.12],rlat:[-1,.1,.0001],llat:[1,.1,.0001],aobl:[.3,.35,1]};
const B={id:'smallgut',startMode:'parts',PARTS,REG:{},TERR,CH,STR,STYLE,views:VIEWS,target:[0,0,0],dist:520,cuts:{},minDist:60,maxDist:1300,innerP:false,
 baseColor:'#e8a39a',boneRough:.5,cutCap:'#b4675c',boneLook:{f:.3,b:.3,m:.15,tr:.3,cc:.55,sh:.3},peelBone:true,partLabel:'Part',terrLabel:'Artery',
 MK:[['part','Part'],['elev','শুরু/শেষ'],['node','Root যা পার হয়, lymph'],['art','Artery'],['num','Quarter'],['open',"Meckel's"]],
 mkNote:'বিন্দুতে বা gut-এর গায়ে ট্যাপ করলে নাম আসে। দুইবার ট্যাপে (বা চেপে ধরে) কোনো অংশ সরান।',
 modes:{
  parts:{paint:'parts',layers:{gi:1},view:['ant',520],card:{t:'Jejunum ও ileum',b:'Small gut-এর mobile অংশ',d:`DJ flexure থেকে ileo-caecal junction; mesentery দিয়ে ঝোলানো coil, তিন-সাড়ে-তিন দিক large gut-এর ফ্রেমে। জীবিত অবস্থায় ~৬ মিটার (jejunum ~৮ ফুট, ileum ~১২ ফুট), মৃতদেহে ~৭ মিটার; প্রথম ২/৫ jejunum, শেষ ৩/৫ ileum। দুই-পঞ্চমাংশ কেটে ফেললেও সমস্যা হয় না। ${DT('177')}`,l:[`এই স্ক্যানে মোট ${M.total} সেমি (${M.nseg}টা আলাদা টুকরা; স্ক্যানের মডেল সংকুচিত/ছোট)`,`Jejunum ${M.jejPct}% (বই: ৪০%)`,'টুকরার ক্রম: DJ flexure থেকে আর ileo-caecal junction থেকে কাছের প্রান্ত ধরে সাজানো']}},
  arc:{paint:'ch',chan:'qtr',chLabel:'Quarter',layers:{art:1},boneOp:.55,view:['ant',560],card:{t:'চার quarter ও arcade',b:'প্রতিটা quarter-এ arcade সংখ্যা ১ → ৪',d:`Arcade-এর সংখ্যা gut-এর mobility-র সাথে বাড়ে: প্রথম quarter-এ একটা, দ্বিতীয়তে দুইটা, তৃতীয়তে তিনটা, চতুর্থতে চারটা। ${DT('178')}`,l:[SCHV]}},
  blood:{paint:'terr',layers:{art:1,lymph:1},boneOp:.28,view:['ant',560],card:{t:'Artery',b:'Aorta → SMA → jejunal/ileal শাখা → arcade → vasa recta',d:`SMA-র বাঁ দিক থেকে ১৫–১৮টা শাখা mesentery-তে; পাশাপাশি শাখা arcade বানায়; শেষ arcade থেকে vasa recta (end artery) পর্যায়ক্রমে দুই পাশে। Jejunum: ১–২ arcade, vasa recta ~৪ সেমি; ileum: ৩+ arcade, ~১.২৫ সেমি। Vein: superior mesenteric → portal। Lymph: lacteal → mesenteric node → superior mesenteric node। ${DT('178, 182')}`,l:[SCHV,'প্রতিটা শাখায় ট্যাপ করলে origin দেখায়']}},
  mes:{paint:'parts',layers:{mes:1,post:1,great:1,pelvis:1,gi:1},boneOp:.5,view:['ant',600],card:{t:'Mesentery ও তার root',b:'হলুদ দাগ = root; পর্দা = mesentery',d:STR.mesentery.d,l:[`Root: এই স্ক্যানে ${M.root} সেমি (বই: ১৫ সেমি)`,'Root পার হওয়া structure-এর বিন্দুতে ট্যাপ করুন']}},
  border:{paint:'ch',chan:'border',chLabel:'Border',view:['post',520],card:{t:'Mesenteric বনাম antimesenteric border',b:'',d:'Vessel mesenteric border দিয়ে ঢোকে; Peyer\'s patch আর Meckel\'s diverticulum antimesenteric border-এ।',l:['স্কিম্যাটিক: gut-এর কেন্দ্ররেখা থেকে root-এর দিকে মুখ করা অর্ধেক = mesenteric']}},
  peyer:{paint:'ch',chan:'peyer',chLabel:"Peyer's patch",view:['ant',520],card:{t:"Peyer's patch",b:'Ileum-এর antimesenteric border-এ',d:CH.peyer[1].d,l:['স্কিম্যাটিক: ২৪টা patch, ২–৭ সেমি, ileum-এর antimesenteric অর্ধেকে']}},
  meckel:{paint:'parts',layers:{meckel:1},view:['ant',520],card:{t:"Meckel's diverticulum",b:'২%, ২ ফুট, ২ ইঞ্চি',d:STR.meckel.d,l:['স্কিম্যাটিক']}},
  quiz:{paint:'parts'}
 },relLegend:[],relLabels:[],muscleLabels:[],mkLift:2};
B.lmInfo=lmInfo;window.BONE=B;
}
