/* femur-এর লেখা ও কনফিগারেশন। লেখার রেফারেন্স: A.K. Datta, Essentials of Human Anatomy, Superior & Inferior Extremities, পৃ. ১৩৮–১৪৫।
   REG নম্বর pipeline/lowerlimb.py-র femur() MUS-এর সাথে মেলে; 8 = জোড়ার তল। */
{
const D=window.DATA;
const SCAN='স্ক্যান থেকে নেওয়া',SCH='স্কিম্যাটিক: স্ক্যানে নেই, বইয়ের বর্ণনা অনুযায়ী মাপা জায়গায় বসানো';
const DT=p=>`Datta, পৃ. ${p}`;
const PARTS={
 1:{c:'#f2c96b',t:'Head',b:'head',d:`গোলকের প্রায় ২/৩, উপরে-ভেতরে-একটু সামনে; acetabulum-এ hip joint। Hyaline cartilage-এ ঢাকা, শুধু মাঝের কাছে fovea (ligamentum teres)। ${DT('১৩৯')}`},
 2:{c:'#c9b6e8',t:'Neck',b:'neck',d:`প্রায় ৫ সেমি; উপরে-ভেতরে-একটু সামনে। Shaft-এর সাথে প্রাপ্তবয়স্কে প্রায় ১২৫°, শিশুতে প্রায় ১৬০°: lower limb pelvis থেকে দূরে দুলতে পারে। সামনে retinacular fibre-এর জন্য তির্যক ridge, পেছনে obturator externus-এর tendon-এর খাঁজ। ${DT('১৩৯')}`},
 3:{c:'#e07a5f',t:'Greater trochanter',b:'greater trochanter',d:`Neck আর shaft-এর জোড়া থেকে উপরে ওঠা চতুর্ভুজ উঁচু অংশ; iliac crest-এর tubercle থেকে প্রায় ১০ সেমি নিচে। ডগা, head-এর কেন্দ্র আর pubic tubercle একই অনুভূমিক তলে। তিন পৃষ্ঠ (anterior, lateral, medial), দুই border। ${DT('১৩৯')}`},
 4:{c:'#81b29a',t:'Lesser trochanter',b:'lesser trochanter',d:`Neck-shaft কোণের পেছনে-ভেতরে শঙ্কু আকার, ভেতরে-পেছনে মুখ করা। ডগার সামনে psoas major, গোড়ায় iliacus। ${DT('১৪০')}`},
 5:{c:'#e9e1cf',t:'Shaft',b:'shaft',d:`সামনে মৃদু উত্তল, মাঝের ১/৩-এ সবচেয়ে সরু। তিন পৃষ্ঠ (anterior, medial, lateral) আর তিন border; posterior border মাঝের ১/৩-এ linea aspera। উপরের ১/৩-এ posterior আর নিচের ১/৩-এ popliteal পৃষ্ঠ মিলে মোট পাঁচ পৃষ্ঠ। ${DT('১৪১')}`},
 6:{c:'#9fb8e8',t:'Medial condyle',b:'medial condyle',d:`বেশি উঁচু হয়ে বেরিয়ে থাকে; উপরে adductor tubercle, বাইরের উত্তল পৃষ্ঠে medial epicondyle। ${DT('১৪৩')}`},
 7:{c:'#8cc0b0',t:'Lateral condyle',b:'lateral condyle',d:`বেশি ভারী কিন্তু কম বেরোনো, কারণ ভারের বড় অংশ বহন করে। বাইরে lateral epicondyle, তার নিচে popliteus-এর খাঁজ। ${DT('১৪৩–১৪৪')}`}
};
const REG={
 1:{c:'#e07a5f',k:'gmin',t:'Gluteus minimus',b:'gluteus minimus',w:'Greater trochanter-এর anterior পৃষ্ঠ',d:DT('১৩৯')},
 2:{c:'#f2a541',k:'gmed',t:'Gluteus medius',b:'gluteus medius',w:'Greater trochanter-এর lateral পৃষ্ঠের তির্যক ridge',d:`উপরে-নিচের ত্রিকোণে medius আর maximus-এর trochanteric bursa। ${DT('১৩৯')}`},
 3:{c:'#c9a227',k:'pir',t:'Piriformis',b:'piriformis',w:'Greater trochanter-এর upper border-এর পেছনে-উপরের ভেতরমুখী মাথা',d:DT('১৪০')},
 4:{c:'#5fae7f',k:'oig',t:'Obturator internus ও gemelli',b:'obturator internus + gemelli',w:'Trochanteric fossa-র উপরে-সামনের খাঁজ, upper border পর্যন্ত',d:`Upper border-এ পেছন থেকে সামনে: piriformis, gemellus inferior, obturator internus-এর tendon, gemellus superior। ${DT('১৪০')}`},
 5:{c:'#2a9d8f',k:'oe',t:'Obturator externus',b:'obturator externus',w:'Trochanteric fossa',d:`এখানে trochanteric anastomosis। ${DT('১৩৯–১৪০')}`},
 6:{c:'#4c8fd6',k:'qf',t:'Quadratus femoris',b:'quadratus femoris',w:'Intertrochanteric crest-এর মাঝের quadrate tubercle',d:DT('১৪০')},
 7:{c:'#d1495b',k:'ilps',t:'Psoas major ও iliacus',b:'iliopsoas',w:'Lesser trochanter (ডগার সামনে psoas, গোড়ায় ও তার নিচে shaft-এ iliacus)',d:`Lesser trochanter-এর পেছনের মসৃণ পৃষ্ঠে bursa দিয়ে adductor magnus-এর উপরের কিনারা। ${DT('১৪০')}`},
 9:{c:'#b5473a',k:'gmax',t:'Gluteus maximus',b:'gluteus maximus',w:'Gluteal tuberosity',d:`প্রায় ১/৪ fibre এখানে; বাকিটা ilio-tibial tract-এ। ${DT('১৪১')}`},
 10:{c:'#3a6ea5',k:'vl',t:'Vastus lateralis',b:'vastus lateralis',w:'রেখা: intertrochanteric line-এর উপরের অংশ, greater trochanter-এর গোড়া, gluteal tuberosity-র বাইরের কিনারা, linea aspera-র lateral lip (shaft-এর মাঝ পর্যন্ত)',d:DT('১৪০–১৪১')},
 11:{c:'#7aa6d6',k:'vm',t:'Vastus medialis',b:'vastus medialis',w:'রেখা: intertrochanteric line-এর নিচের অংশ, spiral line, medial lip, medial supracondylar line-এর উপরের ২/৩',d:`Medial পৃষ্ঠ ঢেকে রাখে কিন্তু সেখান থেকে ওঠে না। Patella-কে ভেতরে টানতে এর origin vastus lateralis-এর চেয়ে বেশি নিচে নামে। ${DT('১৪১, ১৪৬')}`},
 12:{c:'#8e6cc0',k:'vi',t:'Vastus intermedius',b:'vastus intermedius',w:'Anterior আর lateral পৃষ্ঠের উপরের ৩/৪',d:`ঠিক নিচে articularis genu (suprapatellar bursa-র মাথায় লাগে; স্ক্যানে নেই)। ${DT('১৪১')}`},
 13:{c:'#264653',k:'pect',t:'Pectineus',b:'pectineus',w:'উপরের ১/৩-এর posterior পৃষ্ঠ (lesser trochanter-এর নিচে)',d:DT('১৪২')},
 14:{c:'#e9c46a',k:'ab',t:'Adductor brevis',b:'adductor brevis',w:'Linea aspera-র উপরের অংশ, medial আর posterior septum-এর মাঝে',d:DT('১৪২')},
 15:{c:'#f4a261',k:'al',t:'Adductor longus',b:'adductor longus',w:'Linea aspera-র নিচের অংশ, brevis-এর নিচে',d:DT('১৪২')},
 16:{c:'#81b29a',k:'am',t:'Adductor magnus',b:'adductor magnus',w:'Linea aspera (brevis/longus-এর বাইরে), medial supracondylar line, adductor tubercle',d:`Medial supracondylar line-এ একটা ফাঁক: femoral vessels popliteal হয়ে পেছনে যায়। Adductor tubercle-এ hamstring অংশের tendon। ${DT('১৪২–১৪৩')}`},
 17:{c:'#5f7f9e',k:'bfs',t:'Biceps femoris (short head)',b:'biceps (short head)',w:'Linea aspera-র lateral lip-এর পাশে আর lateral supracondylar line-এর উপরের ২/৩',d:DT('১৪২')},
 18:{c:'#c77dce',k:'gas',t:'Gastrocnemius (medial head)',b:'gastrocnemius (medial head)',w:'Popliteal পৃষ্ঠের নিচে-ভেতরের কোণ',d:DT('১৪২')},
 19:{c:'#a87bd1',k:'gas',t:'Gastrocnemius (lateral head)',b:'gastrocnemius (lateral head)',w:'Lateral condyle-এ popliteus-এর খাঁজের উপরের গর্ত',d:DT('১৪৩')},
 20:{c:'#edae49',k:'plant',t:'Plantaris',b:'plantaris',w:'Popliteal পৃষ্ঠের নিচে-বাইরের কোণ, lateral supracondylar line-এর নিচের ১/৩',d:DT('১৪২–১৪৩')},
 21:{c:'#f28482',k:'pop',t:'Popliteus',b:'popliteus',w:'Lateral epicondyle-এর নিচের খাঁজের সামনের অংশ',d:`খাঁজটা capsule-এর ভেতরে; ভাঁজ করা হাঁটুতে tendon পেছনের অংশে বসে। ${DT('১৪৩')}`},
 8:{c:'#8fd3d6',lm:1,t:'জোড়ার তল',b:'Articular surface',w:'Head, patellar surface আর দুই condyle-এর tibial surface',d:'Hip joint আর knee joint।'}
};
const MUS_REG={gmin:1,gmed:2,pir:3,oig:4,oe:5,qf:6,ilps:7,gmax:9,vl:10,vm:11,vi:12,pect:13,ab:14,al:15,am:16,bfs:17,gas:18,plant:20,pop:21};
const STR={
 popA:{t:'Popliteal artery',b:'popliteal artery',d:`Adductor magnus-এর ফাঁক দিয়ে femoral artery popliteal হয়ে নিচে-বাইরে নামে; popliteal পৃষ্ঠে চর্বির স্তরের উপর, হাড়ের সবচেয়ে কাছে artery। হাঁটু ভাঁজে রক্তপ্রবাহ ধীর হতে পারে, তাই হাঁটুর চারপাশে প্রচুর anastomosis। ${DT('১৪২')}`,l:[SCH]},
 popV:{t:'Popliteal vein',b:'popliteal vein',d:`Artery-র পেছনে-বাইরে। ${DT('১৪২')}`,l:[SCH]},
 hipbone:{t:'Hip bone',b:'hip bone',d:'Acetabulum-এ femur-এর head: hip joint।',l:[SCAN]},
 tibia:{t:'Tibia',b:'tibia',d:'দুই condyle-এর সাথে knee joint (মাঝে meniscus)।',l:[SCAN]},
 patella:{t:'Patella',b:'patella',d:'Patellar surface-এর সাথে femoro-patellar অংশ।',l:[SCAN]},
 fibula:{t:'Fibula',b:'fibula',d:'Knee joint-এ অংশ নেয় না।',l:[SCAN]}
};
const L=(t,b,d,type,show,l)=>({t,b,d,type,show:show||'lm',l});
const LMS={
 head:L('Head','head',PARTS[1].d,'joint',['lm','joint']),
 fovea:L('Fovea capitis','fovea',`Head-এর মাঝের কাছে ছোট গর্ত; ligamentum teres femoris লাগে। ${DT('১৩৯')}`,'groove',['lm','joint']),
 neck:L('Neck','neck',PARTS[2].d,'part'),
 gt:L('Greater trochanter','greater trochanter',PARTS[3].d,'elev'),
 trochFossa:L('Trochanteric fossa','trochanteric fossa',`Greater trochanter-এর medial পৃষ্ঠে neck-এর সাথে জোড়ায় গর্ত; obturator externus-এর insertion আর trochanteric anastomosis। ${DT('১৩৯–১৪০')}`,'groove',['lm','att']),
 lt:L('Lesser trochanter','lesser trochanter',PARTS[4].d,'elev',['lm','att']),
 itLine:L('Intertrochanteric line','intertrochanteric line',`সামনে neck আর shaft-এর সীমা; নিচে spiral line-এ মেশে। দুই ligament (capsular, ilio-femoral) আর দুই muscle (উপরে-বাইরে vastus lateralis-এর, নিচে-ভেতরে vastus medialis-এর সবচেয়ে উঁচু origin)। Hip joint-এর capsule পুরো রেখায় লাগে। ${DT('১৪০–১৪১')}`,'surf'),
 itCrest:L('Intertrochanteric crest','intertrochanteric crest',`পেছনে greater trochanter-এর পেছন-উপরের কোণ থেকে lesser trochanter-এর ডগা; gluteus maximus ঢেকে রাখে। পেছনে capsule এই crest-এর প্রায় ১ সেমি ভেতরে লাগে। ${DT('১৪০–১৪১')}`,'surf'),
 quadTub:L('Quadrate tubercle','quadrate tubercle',`Intertrochanteric crest-এর মাঝখানে; quadratus femoris। ${DT('১৪০')}`,'elev',['lm','att']),
 glutTub:L('Gluteal tuberosity','gluteal tuberosity',`Linea aspera-র lateral lip উপরে greater trochanter-এর গোড়া পর্যন্ত উঁচু ridge; gluteus maximus-এর প্রায় ১/৪। ${DT('১৪১')}`,'elev',['lm','att']),
 pectLine:L('Pectineal line','pectineus-এর জায়গা',REG[13].d+' '+REG[13].w,'surf',['lm','att']),
 spiralLine:L('Spiral line','spiral line',`Intertrochanteric line-এর নিচের অংশ থেকে পেছনে গিয়ে linea aspera-র medial lip-এ মেশে; vastus medialis-এর origin। ${DT('১৪১')}`,'surf'),
 lineaAspera:L('Linea aspera','linea aspera',`মাঝের ১/৩-এ posterior border-এর উঁচু crest; সামনের বাঁকা আকারের চাপ ঠেকানো buttress। ভেতর থেকে বাইরে: vastus medialis, medial septum, adductor brevis/longus, adductor magnus, posterior septum, biceps-এর short head, lateral septum, vastus lateralis। তিন primitive border মিলে তৈরি। ${DT('১৪১–১৪২')}`,'surf',['lm','att']),
 medSupra:L('Medial supracondylar line','medial supracondylar line',`Medial lip থেকে adductor tubercle পর্যন্ত; medial septum, adductor magnus (popliteal vessels-এর ফাঁক বাদে), উপরের ২/৩-এ vastus medialis। ${DT('১৪২')}`,'surf'),
 latSupra:L('Lateral supracondylar line','lateral supracondylar line',`বেশি উঁচু; lateral septum, উপরের ২/৩-এ biceps-এর short head, নিচের ১/৩-এ plantaris। ${DT('১৪২–১৪৩')}`,'surf'),
 poplSurf:L('Popliteal surface','popliteal surface',`দুই supracondylar line-এর মাঝের ত্রিভুজ; popliteal fossa-র মেঝের উপরের অংশ। Popliteal vessels চর্বির স্তরের উপর দিয়ে নিচে-বাইরে নামে, artery হাড়ের সবচেয়ে কাছে। ${DT('১৪২')}`,'surf',['lm','rel']),
 addTub:L('Adductor tubercle','adductor tubercle',`Medial supracondylar ridge-এর নিচের মাথায়। তিন কারণে অনন্য: adductor magnus-এর hamstring অংশের tendon লাগে, নিচের প্রান্তের epiphyseal line এর মধ্য দিয়ে যায়, আর surface anatomy-র landmark। ${DT('১৪৩')}`,'elev',['lm','att']),
 medEpi:L('Medial epicondyle','medial epicondyle',`Medial condyle-এর বাইরের উত্তল পৃষ্ঠের সবচেয়ে উঁচু বিন্দু; tibial collateral ligament-এর উপরের প্রান্ত। ${DT('১৪৩')}`,'elev',['lm','joint']),
 latEpi:L('Lateral epicondyle','lateral epicondyle',`Fibular collateral ligament-এর উপরের প্রান্ত। ${DT('১৪৩')}`,'elev',['lm','joint']),
 poplGroove:L('Popliteus-এর খাঁজ','popliteus groove',REG[21].d,'groove',['lm','att']),
 gasLimp:L('Gastrocnemius (lateral head)-এর গর্ত','lateral head-এর জায়গা',`Lateral epicondyle আর popliteus-এর খাঁজের উপরে। Knee-র capsule খাঁজের উপর দিয়ে কিন্তু এই গর্তের নিচ দিয়ে যায়। ${DT('১৪৩–১৪৪')}`,'groove',['lm','att']),
 gasMimp:L('Gastrocnemius (medial head)-এর জায়গা','medial head-এর জায়গা',REG[18].w+'। '+REG[18].d,'surf',['lm','att']),
 medCond:L('Medial condyle-এর tibial surface','medial condyle',`Meniscus দিয়ে tibia-র medial condyle-এর সাথে। একটা সরু ফালি intercondylar notch বরাবর: পুরো ভাঁজে patella এখানে লাগে। ${DT('১৪৩')}`,'joint',['lm','joint']),
 latCond:L('Lateral condyle-এর tibial surface','lateral condyle',PARTS[7].d,'joint',['lm','joint']),
 patSurf:L('Patellar surface','patellar surface',`V আকারের articular পৃষ্ঠের মাথা, দুই condyle-এর সামনে; জিনের মতো। বাইরের অংশ বেশি চওড়া আর বেশি উঁচু, patella-র সাথে মেলাতে। ${DT('১৪৩')}`,'joint',['lm','joint']),
 icFossa:L('Intercondylar fossa','intercondylar fossa',`দুই condyle-এর মাঝে পেছনে। মেঝের উপরের কিনারায় capsule আর oblique popliteal ligament; নিচের কিনারায় infra-patellar fold-এর মাথা। বাইরের অংশের গভীর খাঁজে সোজা হাঁটুতে ACL বসে: মানুষের সোজা হয়ে দাঁড়ানোর বৈশিষ্ট্য। ${DT('১৪৩')}`,'groove',['lm','joint']),
 aclAtt:L('ACL-এর femoral attachment','ACL',`Intercondylar fossa-র lateral দেয়ালের পেছনে-উপরের অংশ। ${DT('১৪৩')}`,'joint',['lm','joint']),
 pclAtt:L('PCL-এর femoral attachment','PCL',`Medial দেয়ালের সামনে-নিচের অংশ। ${DT('১৪৩')}`,'joint',['lm','joint'])
};
const VIEWS={ant:[0,0,1],post:[0,0,-1],lat:[-1,0,.0001],med:[1,0,.0001],sup:[0,1,.05],inf:[0,-1,.05]};
const B={
 id:'femur',PARTS,REG,MUS_REG,STR,views:VIEWS,target:[0,0,0],dist:1250,
 modes:{
  parts:{layers:{},view:['ant',1250],card:{t:'অংশগুলো',b:'উপরের প্রান্ত · shaft · নিচের প্রান্ত',d:`উপরে head, neck, দুই trochanter, intertrochanteric line ও crest; নিচে দুই condyle, মাঝে intercondylar fossa। শরীরের সবচেয়ে লম্বা হাড়, গড় পুরুষে প্রায় ৪৫ সেমি (উচ্চতার ১/৪)। ${DT('১৩৮–১৩৯')}`}},
  lm:{layers:{},view:['post',1250],card:{t:'মার্কে ট্যাপ করুন',b:'anatomical পয়েন্ট',d:'পেছন থেকে linea aspera আর popliteal পৃষ্ঠ, সামনে থেকে intertrochanteric line আর patellar surface। ঘুরিয়ে দেখুন: শুধু যে পাশ দেখছেন সেই পাশের মার্ক আসবে।'}},
  att:{layers:{},view:['post',1250],card:{t:'কোন muscle কোথায় লাগে',b:'trochanter · linea aspera · condyle',d:`Greater trochanter-এ gluteal আর short lateral rotator; lesser-এ iliopsoas; linea aspera-য় adductor আর vasti; নিচে gastrocnemius, plantaris, popliteus। ${DT('১৩৯–১৪৩')}`}},
  rel:{layers:{artery:1,vein:1},view:['post',1250],card:{t:'popliteal পৃষ্ঠের নালী',b:'Popliteal artery ও vein',d:`Adductor magnus-এর ফাঁক দিয়ে পেছনে এসে popliteal পৃষ্ঠের উপর দিয়ে নামে, artery হাড়ের সবচেয়ে কাছে। স্কিম্যাটিক। ${DT('১৪২')}`}},
  joint:{layers:{vert:1},view:['ant',1300],viewDist:1300,card:{t:'জোড়াগুলো',b:'Hip · knee',d:`উপরে acetabulum-এ hip joint; নিচে tibia আর patella-র সাথে knee joint (fibula অংশ নেয় না)। ${DT('১৩৯, ১৪৩')}`}},
  side:{layers:{}},quiz:{layers:{}}
 },
 relLegend:[['popA','#e0443e'],['popV','#4a78e0']],
 relAsMarkers:true,
 relLabels:[['popA','Popliteal artery','rel','art'],['popV','Popliteal vein','rel','ven'],['hipbone','Hip bone','joint','part'],['tibia','Tibia','joint','part'],['patella','Patella','joint','part'],['fibula','Fibula','joint','part']],
 muscleLabels:[],
 muscleView:r=>[[1,12].includes(r)?'ant':[2,21,19].includes(r)?'lat':'post',1250],
 sideRules:['Head উপরে, ভেতরে আর একটু সামনে','Shaft-এর উত্তল দিক সামনে','দুই condyle-এর নিচের পৃষ্ঠ সমতলে রাখলে shaft নিচে-ভেতরে হেলে থাকে',`Linea aspera পেছনে (${DT('১৪৪')})`],
 sideView:[0,0,1],sideDist:1150,sideHint:'Head কোন দিকে আর linea aspera কোন পাশে দেখুন।'
};
B.lmInfo=id=>{const o=LMS[id];return {inf:o,lab:o.t,kind:'lm',type:o.type,quiz:true,quizName:o.t,show:o.show}};
/*JOINTS*/B.JOINTS={"hip":{"t":"Hip joint","ty":"Synovial · multi-axial ball-and-socket","d":"femur-এর head (গোলকের ২/৩) acetabulum-এর socket-এ; কিনারায় acetabular labrum। Shoulder joint-এর চেয়ে বেশি stable, বিনিময়ে circumduction-এর নড়াচড়া কিছু কম। Datta, পৃ. ১৩৮; joint-এর পুরো বিবরণ Datta, পৃ. ২২৫–২৩২"},"knee":{"t":"Knee joint","ty":"Synovial · condylar, modified hinge (compound)","d":"femur আর tibia-র condyle আর patella-র পেছনের পৃষ্ঠ; তিন primitive অংশ: femoro-patellar আর medial ও lateral condylar (meniscus দিয়ে অসম্পূর্ণভাবে ভাগ)। Modified hinge, কারণ (১) আড়াআড়ি অক্ষ সোজা করার সময় সামনে, ভাঁজে পেছনে সরে; (২) flexion-extension-এর সাথে conjunct rotation হয়। fibula অংশ নেয় না। Datta, পৃ. ২৩২"}};/*/JOINTS*/
window.BONE=B;
}
