/* tibia-র লেখা ও কনফিগারেশন। লেখার রেফারেন্স: A.K. Datta, Essentials of Human Anatomy, Superior & Inferior Extremities, পৃ. ১৪৬–১৪৯।
   REG নম্বর pipeline/lowerlimb.py-র tibia() MUS-এর সাথে মেলে; 8 = জোড়ার তল। */
{
const D=window.DATA;
const SCAN='স্ক্যান থেকে নেওয়া',SCH='স্কিম্যাটিক: স্ক্যানে নেই, বইয়ের বর্ণনা অনুযায়ী মাপা জায়গায় বসানো';
const DT=p=>`Datta, পৃ. ${p}`;
const PARTS={
 1:{c:'#9fb8e8',t:'Medial condyle',b:'medial condyle',d:`উপরের articular পৃষ্ঠ বড়, ডিম্বাকার। পেছনে semimembranosus-এর অনুভূমিক খাঁজ। ${DT('১৪৬–১৪৭')}`},
 2:{c:'#8cc0b0',t:'Lateral condyle',b:'lateral condyle',d:`Articular পৃষ্ঠ ছোট, প্রায় গোল। সামনে ilio-tibial tract-এর ত্রিকোণ সমতল, পেছনে popliteus-এর খাঁজ (capsule নেই), নিচে-বাইরে fibula-র head-এর facet। ${DT('১৪৭')}`},
 3:{c:'#f2c96b',t:'Intercondylar area',b:'intercondylar area',d:`দুই articular পৃষ্ঠের মাঝে; মাঝে সরু (intercondylar eminence), সামনে-পেছনে চওড়া। সামনে থেকে পেছনে: medial meniscus-এর anterior horn, ACL, lateral meniscus-এর anterior horn, lateral-এর posterior horn, medial-এর posterior horn, PCL। ${DT('১৪৭')}`},
 4:{c:'#e07a5f',t:'Tibial tuberosity',b:'tuberosity',d:`দুই condyle-এর সামনের ত্রিভুজের নিচের মাথা; ligamentum patellae। ${DT('১৪৭')}`},
 5:{c:'#e9e1cf',t:'Shaft',b:'shaft',d:`কাটলে ত্রিকোণ: তিন border (anterior, medial, interosseous) আর তিন পৃষ্ঠ (medial, lateral, posterior)। ${DT('১৪৭')}`},
 6:{c:'#81b29a',t:'Medial malleolus',b:'medial malleolus',d:`নিচের প্রান্ত ভেতরে বেরিয়ে; পেছনে tibialis posterior-এর খাঁজ, নিচের কিনারায় deltoid ligament। ${DT('১৪৯')}`},
 7:{c:'#d8c3a5',t:'নিচের প্রান্ত',b:'lower end',d:`চওড়া; নিচের articular পৃষ্ঠ talus-এর body ধরে; বাইরে fibular notch। ${DT('১৪৯')}`}
};
const REG={
 1:{c:'#5fae7f',k:'sart',t:'Sartorius',b:'sartorius',w:'Medial পৃষ্ঠের উপরের অংশ, সবচেয়ে সামনে (hockey-stick আকার)',d:`ASIS থেকে; femoral nerve; hip ও knee-র দুর্বল flexor, thigh-এর abductor ও lateral rotator। স্ক্যানে muscle হাড়ের ~৩ মিমির মধ্যে, তাই একটু বড় সীমা ধরে আঁকা। ${DT('১৪৯')}`},
 2:{c:'#e76f51',k:'gr',t:'Gracilis',b:'gracilis',w:'Sartorius-এর পেছনে রেখার মতো',d:`Pubis থেকে; obturator nerve; adductor আর knee-র flexor। ${DT('১৪৯')}`},
 3:{c:'#5f7f9e',k:'st',t:'Semitendinosus',b:'semitendinosus',w:'Gracilis-এর পেছনে রেখার মতো',d:`Ischial tuberosity থেকে; sciatic-এর tibial অংশ; hip-এর extensor, knee-র flexor। তিনটা একসাথে pelvis-কে "guy rope"-এর মতো স্থির রাখে। ${DT('১৪৯')}`},
 4:{c:'#3d405b',k:'sm',t:'Semimembranosus',b:'semimembranosus',w:'Medial condyle-এর পেছনের অনুভূমিক খাঁজ (প্রধান insertion)',d:`কিছু fibre popliteus-এর fascia-য় যায়। ${DT('১৪৭–১৪৯')}`},
 5:{c:'#f28482',k:'pop',t:'Popliteus',b:'popliteus',w:'Posterior পৃষ্ঠের soleal line-এর উপরের ছোট ত্রিভুজ',d:DT('১৪৯')},
 6:{c:'#c77dce',k:'sol',t:'Soleus',b:'soleus',w:'Soleal line, আর medial border-এর মাঝের ১/৩',d:`Soleal line নিচে-ভেতরে নেমে medial border-এর উপরের ১/৩ আর নিচের ২/৩-এর জোড়ায় মেশে। ${DT('১৪৮–১৪৯')}`},
 7:{c:'#9bc53d',k:'fdl',t:'Flexor digitorum longus',b:'FDL',w:'Soleal line-এর নিচে posterior পৃষ্ঠের medial ভাগ',d:`খাড়া ridge এটাকে tibialis posterior থেকে আলাদা করে। ${DT('১৪৯')}`},
 9:{c:'#1c8fa0',k:'tp',t:'Tibialis posterior',b:'tibialis posterior',w:'Posterior পৃষ্ঠের lateral ভাগ',d:DT('১৪৯')},
 10:{c:'#3a6ea5',k:'ta',t:'Tibialis anterior',b:'tibialis anterior',w:'Lateral পৃষ্ঠের উপরের ২/৩ (পুরোটাই এর)',d:`নিচের ১/৩ নিচের প্রান্তের সামনের পৃষ্ঠ হয়ে যায়, যার উপর দিয়ে extensor tendon আর নালী পায়ের পিঠে যায়। ${DT('১৪৯')}`},
 8:{c:'#8fd3d6',lm:1,t:'জোড়ার তল',b:'Articular surface',w:'দুই condyle-এর উপরের পৃষ্ঠ, fibula-র facet ও notch, নিচের পৃষ্ঠ',d:'Knee, tibio-fibular আর ankle joint।'}
};
const MUS_REG={sart:1,gr:2,st:3,sm:4,pop:5,sol:6,fdl:7,tp:9,ta:10};
const STR={
 antTibA:{t:'Anterior tibial artery',b:'anterior tibial artery',d:`Interosseous membrane-এর উপরের ফাঁক দিয়ে সামনে, তারপর নিচের প্রান্তের সামনে (ভেতর থেকে বাইরে: TA, EHL, artery ও venae comitantes, deep peroneal nerve, EDL, peroneus tertius)। ${DT('১৪৯')}`,l:[SCH]},
 postTibA:{t:'Posterior tibial artery',b:'posterior tibial artery',d:`Medial malleolus-এর পেছনে flexor retinaculum-এর নিচে (ভেতর থেকে বাইরে: tibialis posterior, FDL, artery ও venae comitantes, tibial nerve, FHL)। ${DT('১৪৯')}`,l:[SCH]},
 tibN:{t:'Tibial nerve',b:'tibial nerve',d:`Posterior tibial artery-র বাইরে, medial malleolus-এর পেছনে। ${DT('১৪৯')}`,l:[SCH]},
 gsv:{t:'Great saphenous vein',b:'great saphenous vein',d:`Medial পৃষ্ঠের নিচের ১/৩ তির্যকভাবে উপরে-পেছনে পার হয়; medial malleolus-এর সামনে দিয়ে আসে। ${DT('১৪৮–১৪৯')}`,l:[SCH]},
 sapN:{t:'Saphenous nerve',b:'saphenous nerve',d:`Great saphenous vein-এর সাথে। ${DT('১৪৯')}`,l:[SCH]},
 femur:{t:'Femur',b:'femur',d:'দুই condyle meniscus দিয়ে tibia-র condyle-এর সাথে: knee joint।',l:[SCAN]},
 fibula:{t:'Fibula',b:'fibula',d:'উপরে আর নিচে tibio-fibular joint।',l:[SCAN]},
 patella:{t:'Patella',b:'patella',d:'Ligamentum patellae tibial tuberosity-তে।',l:[SCAN]},
 talus:{t:'Talus',b:'talus',d:'Body tibio-fibular mortise-এ: ankle joint।',l:[SCAN]},
 iom:{t:'Interosseous membrane',b:'interosseous membrane',d:'Interosseous border-এ লাগে; tibia আর fibula জোড়ে।',l:[SCAN]}
};
const L=(t,b,d,type,show,l)=>({t,b,d,type,show:show||'lm',l});
const LMS={
 medCond:L('Medial condyle-এর articular পৃষ্ঠ','medial condyle',PARTS[1].d,'joint',['lm','joint']),
 latCond:L('Lateral condyle-এর articular পৃষ্ঠ','lateral condyle',PARTS[2].d,'joint',['lm','joint']),
 icEmin:L('Intercondylar eminence','intercondylar eminence',PARTS[3].d,'elev',['lm','joint']),
 icAnt:L('Anterior intercondylar area','সামনের intercondylar area',`সামনে থেকে: medial meniscus-এর anterior horn, ACL, lateral meniscus-এর anterior horn। ${DT('১৪৭')}`,'surf',['lm','joint']),
 icPost:L('Posterior intercondylar area','পেছনের intercondylar area',`Lateral-এর posterior horn, medial-এর posterior horn, তারপর PCL। ${DT('১৪৭')}`,'surf',['lm','joint']),
 tuberosity:L('Tibial tuberosity','tibial tuberosity',PARTS[4].d,'elev'),
 itTract:L('Ilio-tibial tract-এর জায়গা','ilio-tibial tract',`Lateral condyle-এর সামনের ত্রিকোণ সমতল। ${DT('১৪৭')}`,'surf'),
 fibFacet:L('Fibular facet','fibula-র facet',`Lateral condyle-এর নিচে-বাইরে ডিম্বাকার বা গোল facet; superior tibio-fibular joint। ${DT('১৪৭')}`,'joint',['lm','joint']),
 smGroove:L('Semimembranosus-এর খাঁজ','semimembranosus-এর খাঁজ',REG[4].w+'। '+REG[4].d,'groove',['lm','att']),
 poplNotch:L('Popliteus tendon-এর খাঁজ','popliteus-এর খাঁজ',`Lateral condyle-এর পেছনে; এখানে knee-র capsule নেই। ${DT('১৪৭')}`,'groove'),
 soleal:L('Soleal line','soleal line',`Posterior পৃষ্ঠে নিচে-ভেতরে; soleus, popliteus-এর fascia, deep transverse fascia লাগে। ${DT('১৪৮–১৪৯')}`,'surf',['lm','att']),
 antBorder:L('Anterior (shin) border','anterior border',`পুরোটা চামড়ার নিচে, আঁকাবাঁকা; tuberosity থেকে medial malleolus-এর সামনের কিনারা পর্যন্ত। Deep fascia আর নিচে superior extensor retinaculum। ${DT('১৪৭')}`,'surf'),
 medBorder:L('Medial border','medial border',`উপর থেকে নিচে: tibial collateral ligament-এর superficial অংশ, popliteus-এর fascia, মাঝের ১/৩-এ soleus, deep transverse fascia, malleolus-এ flexor retinaculum। ${DT('১৪৭–১৪৮')}`,'surf'),
 ioBorder:L('Interosseous (lateral) border','interosseous border',`ধারালো; interosseous membrane। নিচে ভাগ হয়ে fibular notch। ${DT('১৪৮')}`,'surf'),
 medSurf:L('Medial surface','medial পৃষ্ঠ',`সামনে-ভেতরে মুখ করা, পুরোটা চামড়ার নিচে। উপরে sartorius, gracilis, semitendinosus; নিচের ১/৩ পার হয় great saphenous vein আর saphenous nerve। ${DT('১৪৮–১৪৯')}`,'surf',['lm','att']),
 latSurf:L('Lateral surface','lateral পৃষ্ঠ',REG[10].w+'। '+REG[10].d,'surf',['lm','att']),
 postSurf:L('Posterior surface','posterior পৃষ্ঠ',`Soleal line উপরে popliteus-এর ছোট ত্রিভুজ, নিচে বড় অংশ: খাড়া ridge-এর ভেতরে FDL, বাইরে tibialis posterior। ${DT('১৪৮–১৪৯')}`,'surf',['lm','att']),
 fibNotch:L('Fibular notch','fibular notch',`নিচের প্রান্তের বাইরের ত্রিকোণ খাঁজ; inferior tibio-fibular joint-এর interosseous ligament। ${DT('১৪৮')}`,'joint',['lm','joint']),
 medMall:L('Medial malleolus','medial malleolus',PARTS[6].d,'elev',['lm','joint']),
 tpGroove:L('Tibialis posterior-এর খাঁজ','malleolus-এর পেছনের খাঁজ',STR.postTibA.d,'groove',['lm','rel']),
 infArt:L('Inferior articular surface','নিচের articular পৃষ্ঠ',`Medial malleolus-সহ; talus-এর body ধরে। কিনারায় ankle-এর capsule। ${DT('১৪৯')}`,'joint',['lm','joint'])
};
const VIEWS={ant:[0,0,1],post:[0,0,-1],lat:[-1,0,.0001],med:[1,0,.0001],sup:[0,1,.05],inf:[0,-1,.05]};
const B={
 id:'tibia',PARTS,REG,MUS_REG,STR,views:VIEWS,target:[0,0,0],dist:1000,
 modes:{
  parts:{layers:{},view:['ant',1000],card:{t:'অংশগুলো',b:'উপরের প্রান্ত · shaft · নিচের প্রান্ত',d:`পায়ের ভেতরের মোটা হাড় (pre-axial); ভারের বেশিরভাগ বহন করে। শুধু tibia-ই knee joint-এ অংশ নেয়; নিচে fibula-র সাথে mortise বানিয়ে talus ধরে। ${DT('১৪৬')}`}},
  lm:{layers:{},view:['ant',1000],card:{t:'মার্কে ট্যাপ করুন',b:'anatomical পয়েন্ট',d:'সামনে থেকে tuberosity আর shin border, পেছন থেকে soleal line, উপর থেকে intercondylar area।'}},
  att:{layers:{},view:['post',1000],card:{t:'কোন muscle কোথায় লাগে',b:'pes anserinus · posterior পৃষ্ঠ · lateral পৃষ্ঠ',d:`Medial পৃষ্ঠের উপরে sartorius, gracilis, semitendinosus; পেছনে popliteus, soleus, FDL, tibialis posterior; বাইরে tibialis anterior। ${DT('১৪৮–১৪৯')}`}},
  rel:{layers:{nerve:1,artery:1,vein:1},view:['med',1000],card:{t:'হাড়ের পাশের nerve ও নালী',b:'Anterior/posterior tibial · great saphenous',d:`নিচের প্রান্তের সামনে anterior tibial artery, malleolus-এর পেছনে posterior tibial artery আর tibial nerve, ভেতরের পৃষ্ঠে great saphenous vein। সব স্কিম্যাটিক। ${DT('১৪৮–১৪৯')}`}},
  joint:{layers:{vert:1},view:['ant',1050],viewDist:1050,card:{t:'জোড়াগুলো',b:'Knee · tibio-fibular (তিনটা) · ankle',d:`উপরে femur (knee), পাশে fibula (superior, middle, inferior tibio-fibular), নিচে talus (ankle)। ${DT('১৪৬–১৪৯')}`}},
  side:{layers:{}},quiz:{layers:{}}
 },
 relLegend:[['antTibA','#e0443e'],['postTibA','#e0443e'],['tibN','#f2c230'],['sapN','#f2c230'],['gsv','#4a78e0']],
 relAsMarkers:true,
 relLabels:[['antTibA','Anterior tibial a.','rel','art'],['postTibA','Posterior tibial a.','rel','art'],['tibN','Tibial nerve','rel','node'],['sapN','Saphenous nerve','rel','node'],['gsv','Great saphenous vein','rel','ven'],
  ['femur','Femur','joint','part'],['fibula','Fibula','joint','part'],['patella','Patella','joint','part'],['talus','Talus','joint','part'],['iom','Interosseous membrane','joint','part']],
 muscleLabels:[],
 muscleView:r=>[[1,2,3].includes(r)?'med':r===10?'lat':'post',1000],
 sideRules:['বড় উপরের প্রান্ত উপরে, tuberosity সামনে','Medial malleolus ভেতরের দিকে, নিচে','ধারালো interosseous border বাইরে (fibula-র দিকে)',`Shin border সামনে চামড়ার নিচে (${DT('১৪৭')})`],
 sideView:[0,0,1],sideDist:900,sideHint:'Medial malleolus আর tuberosity কোন দিকে দেখুন।'
};
B.lmInfo=id=>{const o=LMS[id];return {inf:o,lab:o.t,kind:'lm',type:o.type,quiz:true,quizName:o.t,show:o.show}};
/*JOINTS*/B.JOINTS={"knee":{"t":"Knee joint","ty":"Synovial · condylar, modified hinge (compound)","d":"femur আর tibia-র condyle আর patella-র পেছনের পৃষ্ঠ; তিন primitive অংশ: femoro-patellar আর medial ও lateral condylar (meniscus দিয়ে অসম্পূর্ণভাবে ভাগ)। Modified hinge, কারণ (১) আড়াআড়ি অক্ষ সোজা করার সময় সামনে, ভাঁজে পেছনে সরে; (২) flexion-extension-এর সাথে conjunct rotation হয়। fibula অংশ নেয় না। Datta, পৃ. ২৩২"},"stf":{"t":"Superior tibio-fibular joint","ty":"Synovial · plane","d":"tibia-র lateral condyle-এর পেছনে-বাইরের facet আর fibula-র head-এর facet। পায়ের dorsiflexion-এ fibula একটু উপরে পিছলে যায়। Datta, পৃ. ২৪৩"},"mtf":{"t":"Middle tibio-fibular joint","ty":"Fibrous (interosseous membrane)","d":"crural interosseous membrane দুই হাড়ের interosseous border জোড়ে; বেশিরভাগ fibre নিচে-বাইরে যায়। উপরের মুক্ত কিনারার উপর দিয়ে anterior tibial vessels সামনে যায়। membrane স্ক্যানে আছে, বিন্দুটা দুই হাড়ের মাঝখানে। Datta, পৃ. ২৪৩"},"itf":{"t":"Inferior tibio-fibular joint","ty":"Fibrous · syndesmosis","d":"tibia-র fibular notch আর fibula-র নিচের রুক্ষ ত্রিকোণ পৃষ্ঠ interosseous tibio-fibular ligament দিয়ে জোড়া; ankle-এর mortice শক্ত রাখে। Datta, পৃ. ২৪৩"},"ankle":{"t":"Ankle (talo-crural) joint","ty":"Synovial · uni-axial, modified hinge","d":"উপরে tibia-র নিচের articular পৃষ্ঠ, medial malleolus আর fibula-র lateral malleolus মিলে tibio-fibular mortise; নিচে talus-এর body। অক্ষ আড়াআড়ি কিন্তু বাইরের দিকে একটু নিচে হেলানো, তাই modified hinge। Lateral malleolus-এর ডগা medial-এর চেয়ে নিচে। Datta, পৃ. ২৪৩–২৪৪"}};/*/JOINTS*/
window.BONE=B;
}
