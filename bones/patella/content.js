/* patella-র লেখা ও কনফিগারেশন। লেখার রেফারেন্স: A.K. Datta, Essentials of Human Anatomy, Superior & Inferior Extremities, পৃ. ১৪৫–১৪৬।
   REG নম্বর pipeline/lowerlimb.py-র patella() MUS-এর সাথে মেলে; 8 = জোড়ার তল। */
{
const D=window.DATA;
const SCAN='স্ক্যান থেকে নেওয়া';
const DT=p=>`Datta, পৃ. ${p}`;
const PARTS={
 1:{c:'#e9e1cf',t:'Anterior surface',b:'সামনের পৃষ্ঠ',d:`চামড়ার নিচে; quadriceps tendon-এর উপরের স্তর এর উপর দিয়ে নামে। চামড়া আর এর মাঝে pre-patellar bursa। শুকনো হাড়ে লম্বা ridge: tendon-এর ossified fibre। ${DT('১৪৬')}`},
 2:{c:'#8fd3d6',t:'Articular surface',b:'পেছনের articular পৃষ্ঠ',d:`প্রায় পুরো পেছনের পৃষ্ঠ; femur-এর patellar surface-এর সাথে। ${DT('১৪৬')}`},
 3:{c:'#6fa8dc',t:'Lateral facet',b:'lateral অংশ',d:`খাড়া ridge-এর বাইরে; medial-এর চেয়ে বড়। এখানে মাপা: articular পৃষ্ঠের প্রায় ${Math.round((D.meta.latShare||.6)*100)}%। ${DT('১৪৬')}`},
 4:{c:'#9fb8e8',t:'Medial facet',b:'medial অংশ',d:`ছোট; আরেকটা খাড়া ridge দিয়ে সবচেয়ে ভেতরের সরু ফালি থেকে আলাদা। ${DT('১৪৬')}`},
 5:{c:'#c9b6e8',t:'Odd facet',b:'সবচেয়ে ভেতরের ফালি',d:`পুরো ভাঁজে femur-এর medial condyle-এর নিচের পৃষ্ঠের সাথে, intercondylar fossa বরাবর। এখানে ফালিটা মাপা articular পৃষ্ঠের ভেতরের প্রান্ত থেকে আন্দাজ করা। ${DT('১৪৬')}`},
 6:{c:'#d8c3a5',t:'Apex',b:'apex',d:`নিচে; ligamentum patellae (tibial tuberosity-তে যায়)। ${DT('১৪৫')}`}
};
const REG={
 1:{c:'#3a6ea5',k:'rf',t:'Rectus femoris',b:'rectus femoris',w:'Base-এর সামনের অংশ',d:`Base-এ সামনে থেকে পেছনে: rectus femoris, vastus medialis ও lateralis (একই তলে), vastus intermedius। ${DT('১৪৫')}`},
 2:{c:'#7aa6d6',k:'vm',t:'Vastus medialis',b:'vastus medialis',w:'Base-এর ভেতরের ১/৩ আর medial border-এর উপরের ২/৩',d:`লম্বা border বরাবর বেশি ভেতরে টানে: সোজা করার সময় patella-র বাইরে সরে যাওয়ার ঝোঁক ঠেকায়। নিচের ১/৩-এ medial patellar retinaculum। ${DT('১৪৫–১৪৬')}`},
 3:{c:'#4c8fd6',k:'vl',t:'Vastus lateralis',b:'vastus lateralis',w:'Base-এর বাইরের ২/৩ আর lateral border-এর উপরের ১/৩',d:`বাকি lateral border-এ lateral patellar retinaculum। ${DT('১৪৫–১৪৬')}`},
 4:{c:'#8e6cc0',k:'vi',t:'Vastus intermedius',b:'vastus intermedius',w:'Base-এর পেছনের অংশ',d:DT('১৪৫')},
 8:{c:'#8fd3d6',lm:1,t:'জোড়ার তল',b:'Articular surface',w:'পেছনের পৃষ্ঠ',d:'Knee joint-এর femoro-patellar অংশ।'}
};
const MUS_REG={rf:1,vm:2,vl:3,vi:4};
const STR={
 femur:{t:'Femur',b:'femur',d:'Patellar surface-এর সাথে।',l:[SCAN]},
 tibia:{t:'Tibia',b:'tibia',d:'Ligamentum patellae tibial tuberosity-তে।',l:[SCAN]}
};
const L=(t,b,d,type,show,l)=>({t,b,d,type,show:show||'lm',l});
const LMS={
 apex:L('Apex','apex',PARTS[6].d,'elev'),
 base:L('Base (upper border)','base',REG[1].d,'surf',['lm','att']),
 medBorder:L('Medial border','medial border',REG[2].w+'। '+REG[2].d,'surf',['lm','att']),
 latBorder:L('Lateral border','lateral border',REG[3].w+'। '+REG[3].d,'surf',['lm','att']),
 antSurf:L('Anterior surface','সামনের পৃষ্ঠ',PARTS[1].d,'surf'),
 ridge:L('খাড়া ridge','vertical ridge',`Articular পৃষ্ঠকে বড় lateral আর ছোট medial অংশে ভাগ করে। দুই অনুভূমিক রেখা আরও তিন জোড়া এলাকা করে: সাধারণ extension-এ নিচের জোড়া, আধা ভাঁজে মাঝের, সাধারণ ভাঁজে উপরের জোড়া femur ছোঁয়। পুরো সোজা ঢিলা হাঁটুতে patella femur ছোঁয় না। ${DT('১৪৬')}`,'surf',['lm','joint']),
 latFacet:L('Lateral facet','lateral অংশ',PARTS[3].d,'joint',['lm','joint']),
 medFacet:L('Medial facet','medial অংশ',PARTS[4].d,'joint',['lm','joint']),
 oddFacet:L('Odd facet','সবচেয়ে ভেতরের ফালি',PARTS[5].d,'joint',['lm','joint']),
 ligPat:L('Ligamentum patellae-র জায়গা','ligamentum patellae',`Apex-এর কাছে পেছনের non-articular অংশ। ${DT('১৪৬')}`,'surf')
};
const VIEWS={ant:[0,0,1],post:[0,0,-1],lat:[-1,0,.0001],med:[1,0,.0001],sup:[0,1,.05],inf:[0,-1,.05]};
const B={
 id:'patella',PARTS,REG,MUS_REG,STR,views:VIEWS,target:[0,0,0],dist:190,
 modes:{
  parts:{layers:{},view:['post',190],card:{t:'অংশগুলো',b:'apex · base · দুই border · দুই পৃষ্ঠ',d:`শরীরের সবচেয়ে বড় sesamoid হাড়, quadriceps-এর tendon-এ; হাঁটুর সামনে ("knee-cap")। মোটামুটি ত্রিকোণ। ${DT('১৪৫')}`}},
  lm:{layers:{},view:['post',190],card:{t:'মার্কে ট্যাপ করুন',b:'anatomical পয়েন্ট',d:'পেছন থেকে articular পৃষ্ঠের ভাগ, সামনে থেকে border আর apex।'}},
  att:{layers:{},view:['ant',190],card:{t:'কোন muscle কোথায় লাগে',b:'quadriceps femoris',d:`Base আর দুই border-এ quadriceps-এর চার অংশ; apex-এ ligamentum patellae। ${DT('১৪৫')}`}},
  joint:{layers:{vert:1},view:['lat',420],viewDist:420,card:{t:'জোড়া',b:'Knee (femoro-patellar)',d:`পেছনের পৃষ্ঠ femur-এর patellar surface-এর সাথে। ${DT('১৪৬')}`}},
  side:{layers:{}},quiz:{layers:{}}
 },
 relAsMarkers:true,
 relLabels:[['femur','Femur','joint','part'],['tibia','Tibia','joint','part']],
 muscleLabels:[],
 muscleView:r=>['ant',190],
 sideRules:['Apex নিচে, articular পৃষ্ঠ পেছনে','বড় lateral অংশ যে দিকে, হাড়টা সেই পাশের',`Articular পৃষ্ঠ সমতলে রেখে apex নিজের থেকে দূরে রাখলে হাড়টা নিজের পাশে হেলে পড়ে (${DT('১৪৬')})`],
 sideView:[0,0,-1],sideDist:170,sideHint:'Articular পৃষ্ঠের কোন অংশ বড় দেখুন।'
};
B.lmInfo=id=>{const o=LMS[id];return {inf:o,lab:o.t,kind:'lm',type:o.type,quiz:true,quizName:o.t,show:o.show}};
/*JOINTS*/B.JOINTS={"knee":{"t":"Knee joint","ty":"Synovial · condylar, modified hinge (compound)","d":"femur আর tibia-র condyle আর patella-র পেছনের পৃষ্ঠ; তিন primitive অংশ: femoro-patellar আর medial ও lateral condylar (meniscus দিয়ে অসম্পূর্ণভাবে ভাগ)। Modified hinge, কারণ (১) আড়াআড়ি অক্ষ সোজা করার সময় সামনে, ভাঁজে পেছনে সরে; (২) flexion-extension-এর সাথে conjunct rotation হয়। fibula অংশ নেয় না। Datta, পৃ. ২৩২"}};/*/JOINTS*/
window.BONE=B;
}
