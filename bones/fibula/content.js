/* fibula-র লেখা ও কনফিগারেশন। লেখার রেফারেন্স: A.K. Datta, Essentials of Human Anatomy, Superior & Inferior Extremities, পৃ. ১৪৯–১৫১।
   REG নম্বর pipeline/lowerlimb.py-র fibula() MUS-এর সাথে মেলে; 8 = জোড়ার তল। */
{
const D=window.DATA;
const SCAN='স্ক্যান থেকে নেওয়া',SCH='স্কিম্যাটিক: স্ক্যানে নেই, বইয়ের বর্ণনা অনুযায়ী মাপা জায়গায় বসানো';
const DT=p=>`Datta, পৃ. ${p}`;
const PARTS={
 1:{c:'#f2c96b',t:'Head',b:'head',d:`চওড়া উপরের প্রান্ত; তিন জিনিস: tibia-র lateral condyle-এর সাথে facet, পেছনে-বাইরে styloid process (fibular collateral আর arcuate ligament), সামনে ঢালু পৃষ্ঠ (biceps femoris)। ${DT('১৪৯')}`},
 2:{c:'#c9b6e8',t:'Neck',b:'neck',d:`Head আর shaft-এর মাঝের সরু অংশ; বাইরে common peroneal nerve সরাসরি ছোঁয়, ভেতরে anterior tibial vessels। ${DT('১৪৯–১৫০')}`},
 3:{c:'#e9e1cf',t:'Shaft',b:'shaft',d:`তিন border (anterior, interosseous, posterior) আর তিন পৃষ্ঠ (medial/extensor, lateral/peroneal, posterior/flexor)। ${DT('১৫০')}`},
 4:{c:'#81b29a',t:'Lateral malleolus',b:'lateral malleolus',d:`নিচের প্রান্ত সামনে-পেছনে চওড়া; ডগা medial malleolus-এর ডগার প্রায় ১ সেমি নিচে। ${DT('১৫০')}`}
};
const REG={
 1:{c:'#5f7f9e',k:'bfl',t:'Biceps femoris',b:'biceps femoris',w:'Head-এর সামনের ঢালু পৃষ্ঠ',d:`এর টানে উপরের প্রান্ত traction epiphysis। ${DT('১৪৯, ১৫১')}`},
 2:{c:'#3a6ea5',k:'edl',t:'Extensor digitorum longus',b:'EDL',w:'Medial (extensor) পৃষ্ঠের উপরের ৩/৪',d:DT('১৫০')},
 3:{c:'#4c8fd6',k:'ehl',t:'Extensor hallucis longus',b:'EHL',w:'Medial পৃষ্ঠের মাঝের ২/৪, EDL-এর ভেতরে',d:DT('১৫০')},
 4:{c:'#7aa6d6',k:'pt3',t:'Peroneus tertius',b:'peroneus tertius',w:'Medial পৃষ্ঠের নিচের ১/৪',d:`স্ক্যানে muscle হাড়ের ~৩ মিমির মধ্যে, তাই একটু বড় সীমা ধরে আঁকা। ${DT('১৫০')}`},
 5:{c:'#e07a5f',k:'pl',t:'Peroneus longus',b:'peroneus longus',w:'Lateral (peroneal) পৃষ্ঠের উপরের ২/৩',d:DT('১৫০')},
 6:{c:'#f2a541',k:'pb',t:'Peroneus brevis',b:'peroneus brevis',w:'Lateral পৃষ্ঠের নিচের ২/৩ (মাঝের ১/৩-এ longus-এর সামনে)',d:DT('১৫০')},
 7:{c:'#1c8fa0',k:'tp',t:'Tibialis posterior',b:'tibialis posterior',w:'Posterior পৃষ্ঠের medial crest-এর সামনের অবতল অংশ',d:`স্ক্যানে muscle হাড়ের ~৩ মিমির মধ্যে, তাই একটু বড় সীমা ধরে আঁকা। ${DT('১৫০')}`},
 9:{c:'#c77dce',k:'sol',t:'Soleus',b:'soleus',w:'Posterior পৃষ্ঠের পেছনের অংশের উপরের ১/৪',d:DT('১৫০')},
 10:{c:'#9bc53d',k:'fhl',t:'Flexor hallucis longus',b:'FHL',w:'Posterior পৃষ্ঠের পেছনের অংশের নিচের ৩/৪ (একদম নিচের অংশ বাদে)',d:DT('১৫০')},
 8:{c:'#8fd3d6',lm:1,t:'জোড়ার তল',b:'Articular surface',w:'Head-এর facet, নিচের ত্রিকোণ রুক্ষ অংশ, malleolus-এর articular facet',d:'Superior ও inferior tibio-fibular আর ankle joint।'}
};
const MUS_REG={bfl:1,edl:2,ehl:3,pt3:4,pl:5,pb:6,tp:7,sol:9,fhl:10};
const STR={
 cpn:{t:'Common peroneal nerve',b:'common peroneal nerve',d:`Neck-এর বাইরের পাশে সরাসরি হাড় ছোঁয়; পরে deep আর superficial peroneal-এ ভাগ হয়। ${DT('১৪৯–১৫০')}`,l:[SCH]},
 dpn:{t:'Deep peroneal nerve',b:'deep peroneal nerve',d:`Anterior intermuscular septum-এর উপরের অংশ ফুঁড়ে extensor compartment-এ; ওই compartment-এর muscle-এর nerve। ${DT('১৫০–১৫১')}`,l:[SCH]},
 spn:{t:'Superficial peroneal nerve',b:'superficial peroneal nerve',d:`Peroneal compartment-এর nerve। ${DT('১৫১')}`,l:[SCH]},
 antTibA:{t:'Anterior tibial artery',b:'anterior tibial artery',d:`Neck-এর ভেতরে, interosseous membrane-এর উপরের ফাঁক দিয়ে সামনে। ${DT('১৫০')}`,l:[SCH]},
 perA:{t:'Peroneal artery',b:'peroneal artery',d:`Medial crest-এর সাথে নামে। ${DT('১৫০')}`,l:[SCH]},
 tibia:{t:'Tibia',b:'tibia',d:'উপরে, মাঝে আর নিচে tibio-fibular joint।',l:[SCAN]},
 talus:{t:'Talus',b:'talus',d:'Malleolus-এর facet talus-এর lateral পৃষ্ঠের সাথে।',l:[SCAN]},
 femur:{t:'Femur',b:'femur',d:'Fibula knee joint-এ অংশ নেয় না।',l:[SCAN]},
 iom:{t:'Interosseous membrane',b:'interosseous membrane',d:'Interosseous border-এ; উপরে anterior tibial vessels-এর ফাঁক।',l:[SCAN]}
};
const L=(t,b,d,type,show,l)=>({t,b,d,type,show:show||'lm',l});
const LMS={
 head:L('Head','head',PARTS[1].d,'elev'),
 styloid:L('Styloid process (apex)','styloid process',`Facet-এর পেছনে-বাইরে; fibular collateral আর arcuate ligament। ${DT('১৪৯')}`,'elev',['lm','joint']),
 headFacet:L('Head-এর articular facet','head-এর facet',`Tibia-র lateral condyle-এর পেছনে-বাইরের facet-এর সাথে plane synovial superior tibio-fibular joint। ${DT('১৪৯, ১৫১')}`,'joint',['lm','joint']),
 neck:L('Neck','neck',PARTS[2].d,'part',['lm','rel']),
 antBorder:L('Anterior border','anterior border',`Anterior intermuscular septum (উপরে deep peroneal nerve ফোঁড়ে); নিচে ভাগ হয়ে চামড়ার নিচের ত্রিকোণ পৃষ্ঠ ঘেরে। ${DT('১৫০')}`,'surf'),
 ioBorder:L('Interosseous border','interosseous border',`Interosseous membrane (উপরে anterior tibial vessels-এর ফাঁক); নিচে রুক্ষ ত্রিকোণ পৃষ্ঠে মেশে। ${DT('১৫০')}`,'surf'),
 postBorder:L('Posterior border','posterior border',`Posterior intermuscular septum; নিচে malleolus-এর পেছনের খাঁজের বাইরের কিনারা। ${DT('১৫০')}`,'surf'),
 medCrest:L('Medial crest','medial crest',`Posterior পৃষ্ঠ ভাগ করে: সামনে tibialis posterior, পেছনে soleus আর FHL। পাশে peroneal vessels। ${DT('১৫০')}`,'surf',['lm','att']),
 subcut:L('চামড়ার নিচের ত্রিকোণ পৃষ্ঠ','subcutaneous triangle',`Anterior border ভাগ হয়ে তৈরি; সামনের কিনারায় superior extensor retinaculum, পেছনের কিনারায় superior peroneal retinaculum। ${DT('১৫০')}`,'surf'),
 latMall:L('Lateral malleolus-এর ডগা','lateral malleolus',`ডগায় calcaneo-fibular ligament-এর খাঁজ; সামনের border-এ anterior talo-fibular ligament। ${DT('১৫০')}`,'elev',['lm','joint']),
 mallFossa:L('Malleolar fossa','malleolar fossa',`Medial পৃষ্ঠের পেছনে-নিচে গর্ত; inferior transverse tibio-fibular আর posterior talo-fibular ligament। এটা দেখেই পাশ চেনা যায়। ${DT('১৫০')}`,'groove',['lm','joint']),
 talarFacet:L('Talus-এর ত্রিকোণ facet','talar facet',`Medial পৃষ্ঠের সামনে; talus-এর body-র lateral পৃষ্ঠের সাথে ankle joint সম্পূর্ণ করে। ${DT('১৫০')}`,'joint',['lm','joint']),
 perGroove:L('Peroneal tendon-এর খাঁজ','peroneal groove',`Malleolus-এর পেছনে; peroneus brevis (গভীরে) আর longus, একটা synovial sheath-এ, superior peroneal retinaculum-এর নিচে। Malleolus কপিকলের কাজ করে: না থাকলে eversion হত না। ${DT('১৫০–১৫১')}`,'groove'),
 itfArea:L('Inferior tibio-fibular-এর রুক্ষ পৃষ্ঠ','interosseous ligament-এর জায়গা',`Tibia-র fibular notch-এর সাথে interosseous ligament দিয়ে জোড়া। ${DT('১৫০')}`,'joint',['lm','joint'])
};
const VIEWS={ant:[0,0,1],post:[0,0,-1],lat:[-1,0,.0001],med:[1,0,.0001],sup:[0,1,.05],inf:[0,-1,.05]};
const B={
 id:'fibula',PARTS,REG,MUS_REG,STR,views:VIEWS,target:[0,0,0],dist:1000,
 modes:{
  parts:{layers:{},view:['lat',1000],card:{t:'অংশগুলো',b:'head · neck · shaft · lateral malleolus',d:`Tibia-র বাইরের সরু হাড় (post-axial)। Knee joint-এ অংশ নেয় না, কিন্তু নিচে ankle joint বাইরে থেকে সম্পূর্ণ করে। ${DT('১৪৬, ১৪৯')}`}},
  lm:{layers:{},view:['lat',1000],card:{t:'মার্কে ট্যাপ করুন',b:'anatomical পয়েন্ট',d:'বাইরে থেকে head, neck আর malleolus; ভেতর থেকে facet আর malleolar fossa।'}},
  att:{layers:{},view:['lat',1000],card:{t:'কোন muscle কোথায় লাগে',b:'extensor · peroneal · flexor পৃষ্ঠ',d:`Medial পৃষ্ঠে EDL, EHL, peroneus tertius; lateral-এ peroneus longus ও brevis; posterior-এ tibialis posterior, soleus, FHL; head-এ biceps। ${DT('১৫০')}`}},
  rel:{layers:{nerve:1,artery:1},view:['lat',1000],card:{t:'হাড় ছোঁয়া nerve',b:'Common peroneal nerve',d:`Neck-এর বাইরে common peroneal nerve, ভেতরে anterior tibial vessels; medial crest-এর পাশে peroneal artery। সব স্কিম্যাটিক। ${DT('১৪৯–১৫০')}`}},
  joint:{layers:{vert:1},view:['ant',1050],viewDist:1050,card:{t:'জোড়াগুলো',b:'তিন tibio-fibular · ankle',d:`Head-এ superior (plane synovial), shaft-এ interosseous membrane, নিচে syndesmosis; malleolus-এ talus। ${DT('১৫১')}`}},
  side:{layers:{}},quiz:{layers:{}}
 },
 relLegend:[['cpn','#f2c230'],['dpn','#f2c230'],['spn','#f2c230'],['antTibA','#e0443e'],['perA','#e0443e']],
 relAsMarkers:true,
 relLabels:[['cpn','Common peroneal nerve','rel','node'],['dpn','Deep peroneal nerve','rel','node'],['spn','Superficial peroneal nerve','rel','node'],['antTibA','Anterior tibial a.','rel','art'],['perA','Peroneal a.','rel','art'],
  ['tibia','Tibia','joint','part'],['talus','Talus','joint','part'],['femur','Femur','joint','part'],['iom','Interosseous membrane','joint','part']],
 muscleLabels:[],
 muscleView:r=>[[5,6,1].includes(r)?'lat':[2,3,4].includes(r)?'ant':'post',1000],
 sideRules:['Non-articular malleolar fossa-ওয়ালা প্রান্ত নিচে','Malleolar fossa medial পৃষ্ঠের পেছনে, ত্রিকোণ facet-এর পেছনে-নিচে',`যে পাশের fibula, সেই হাতে খাড়া ধরলে নিচের ত্রিকোণ facet ভেতরে মুখ করে (${DT('১৫০–১৫১')})`],
 sideView:[1,0,.0001],sideDist:900,sideHint:'নিচের প্রান্তে malleolar fossa কোথায় দেখুন।'
};
B.lmInfo=id=>{const o=LMS[id];return {inf:o,lab:o.t,kind:'lm',type:o.type,quiz:true,quizName:o.t,show:o.show}};
/*JOINTS*/B.JOINTS={"stf":{"t":"Superior tibio-fibular joint","ty":"Synovial · plane","d":"tibia-র lateral condyle-এর পেছনে-বাইরের facet আর fibula-র head-এর facet। পায়ের dorsiflexion-এ fibula একটু উপরে পিছলে যায়। Datta, পৃ. ২৪৩"},"mtf":{"t":"Middle tibio-fibular joint","ty":"Fibrous (interosseous membrane)","d":"crural interosseous membrane দুই হাড়ের interosseous border জোড়ে; বেশিরভাগ fibre নিচে-বাইরে যায়। উপরের মুক্ত কিনারার উপর দিয়ে anterior tibial vessels সামনে যায়। membrane স্ক্যানে আছে, বিন্দুটা দুই হাড়ের মাঝখানে। Datta, পৃ. ২৪৩"},"itf":{"t":"Inferior tibio-fibular joint","ty":"Fibrous · syndesmosis","d":"tibia-র fibular notch আর fibula-র নিচের রুক্ষ ত্রিকোণ পৃষ্ঠ interosseous tibio-fibular ligament দিয়ে জোড়া; ankle-এর mortice শক্ত রাখে। Datta, পৃ. ২৪৩"},"ankle":{"t":"Ankle (talo-crural) joint","ty":"Synovial · uni-axial, modified hinge","d":"উপরে tibia-র নিচের articular পৃষ্ঠ, medial malleolus আর fibula-র lateral malleolus মিলে tibio-fibular mortise; নিচে talus-এর body। অক্ষ আড়াআড়ি কিন্তু বাইরের দিকে একটু নিচে হেলানো, তাই modified hinge। Lateral malleolus-এর ডগা medial-এর চেয়ে নিচে। Datta, পৃ. ২৪৩–২৪৪"}};/*/JOINTS*/
window.BONE=B;
}
