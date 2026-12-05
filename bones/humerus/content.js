/* humerus-এর লেখা ও কনফিগারেশন। লেখার রেফারেন্স: A.K. Datta, Essentials of Human Anatomy, Superior & Inferior Extremities, পৃ. ৯–১৩।
   REG নম্বর pipeline/limb.py-র humerus() MUS-এর সাথে মেলে; 8 = জোড়ার তল। */
{
const D=window.DATA;
const SCAN='স্ক্যান থেকে মাপা',SCH='স্কিম্যাটিক: স্ক্যানে nerve নেই, বইয়ের বর্ণনা অনুযায়ী মাপা জায়গায় বসানো',ZN='muscle যেখানে হাড় ছোঁয়, বইয়ে বলা এলাকার ভেতরে';
const DT=p=>`Datta, পৃ. ${p}`;
const PARTS={
 1:{c:'#f2c96b',t:'Head',b:'head',d:`গোলকের প্রায় ১/৩, ভেতরে-পেছনে-উপরে মুখ করা; scapula-র glenoid cavity-র সাথে shoulder joint। Glenoid অনেক ছোট ও অগভীর, তাই নড়াচড়া বেশি। ${DT('৯')}`},
 2:{c:'#e07a5f',t:'Greater tubercle',b:'বড় tubercle',d:`উপরের প্রান্তের সবচেয়ে বাইরের অংশ; acromion ছাড়িয়ে কাঁধের গোল আকার দেয়। উপরে-পেছনে তিনটা ছাপ: supraspinatus, infraspinatus, teres minor। ${DT('১০')}`},
 3:{c:'#81b29a',t:'Lesser tubercle',b:'ছোট tubercle',d:`সামনে, head-এর ঠিক পরে; subscapularis-এর insertion। ${DT('১০')}`},
 4:{c:'#e9e1cf',t:'Shaft',b:'shaft',d:`উপরের অর্ধেক গোলাকার, নিচের অর্ধেক কাটলে ত্রিকোণ। তিনটা border (anterior, medial, lateral) আর তিনটা পৃষ্ঠ (antero-medial, antero-lateral, posterior)। ${DT('১১')}`},
 5:{c:'#c9b6e8',t:'Neck অঞ্চল',b:'neck',d:`Anatomical neck head-এর ঠিক পরে; surgical neck উপরের প্রান্ত আর shaft-এর জোড়ায়। ${DT('১০')}`},
 6:{c:'#8cc0b0',t:'Capitulum',b:'capitulum',d:`গোলকের অর্ধেকের কম, সামনে-নিচে articular; radius-এর head-এর সাথে। ${DT('১২')}`},
 7:{c:'#9fb8e8',t:'Trochlea',b:'trochlea',d:`অসম কপিকল; ulna-র trochlear notch-এর সাথে। ভেতরের কিনারা বাইরেরটার চেয়ে প্রায় ৬ মিমি নিচে, তাই carrying angle। ${DT('১২')}`},
 8:{c:'#d8c3a5',t:'নিচের প্রান্তের অ-জোড়া অংশ',b:'epicondyle ও fossa',d:`Medial ও lateral epicondyle আর radial, coronoid, olecranon fossa। ${DT('১২–১৩')}`}
};
const REG={
 1:{c:'#e07a5f',k:'supra',t:'Supraspinatus',b:'supraspinatus',w:'Greater tubercle-এর উপরের ছাপ',d:`Rotator cuff-এর অংশ। ${DT('১০')}`},
 2:{c:'#f2a541',k:'infra',t:'Infraspinatus',b:'infraspinatus',w:'Greater tubercle-এর মাঝের ছাপ',d:`Rotator cuff। ${DT('১০')}`},
 3:{c:'#c9a227',k:'tmin',t:'Teres minor',b:'teres minor',w:'Greater tubercle-এর পেছনের ছাপ (shaft-এর একটু সহ)',d:`Rotator cuff। ${DT('১০')}`},
 4:{c:'#5fae7f',k:'subsc',t:'Subscapularis',b:'subscapularis',w:'Lesser tubercle',d:`Rotator cuff; tendon shaft-এ একটু নামে। ${DT('১০')}`},
 5:{c:'#4c8fd6',k:'pm',t:'Pectoralis major',b:'pectoralis major',w:'Intertubercular sulcus-এর lateral lip (দুই স্তরে)',d:`তিনটার মধ্যে সবচেয়ে লম্বা attachment। ${DT('১১')}`},
 6:{c:'#3a6ea5',k:'lat',t:'Latissimus dorsi',b:'latissimus dorsi',w:'Sulcus-এর floor',d:`তিনটার মধ্যে সবচেয়ে ছোট। Lateral lip-এ PM, floor-এ LD, medial lip-এ TM: "lady between two majors"। ${DT('১১')}`},
 7:{c:'#7aa6d6',k:'tmaj',t:'Teres major',b:'teres major',w:'Sulcus-এর medial lip',d:DT('১১')},
 9:{c:'#d1495b',k:'delt',t:'Deltoid',b:'deltoid',w:'Deltoid tuberosity (V আকার)',d:`shaft-এর মাঝামাঝি, antero-lateral পৃষ্ঠে। ${DT('১২')}`},
 10:{c:'#8e6cc0',k:'cb',t:'Coracobrachialis',b:'coracobrachialis',w:'Medial border-এর মাঝের খসখসে অংশ',d:`এর কাছে nutrient foramen, নিচের দিকে মুখ করা। ${DT('১১')}`},
 11:{c:'#e3a56a',k:'brach',t:'Brachialis',b:'brachialis',w:'নিচের অর্ধেকের antero-medial ও antero-lateral পৃষ্ঠ',d:`Deltoid-এর V জড়িয়ে ধরে উপরে ওঠে। ${DT('১১–১২')}`},
 12:{c:'#9bc53d',k:'triLat',t:'Triceps: lateral head',b:'triceps (lateral head)',w:'Spiral groove-এর উপরের তির্যক রেখা',d:`উপরের অর্ধেকে একমাত্র origin। ${DT('১২–১৩')}`},
 13:{c:'#1c8fa0',k:'triMed',t:'Triceps: medial head',b:'triceps (medial head)',w:'Spiral groove-এর নিচের বড় পেছনের পৃষ্ঠ',d:DT('১২')},
 14:{c:'#a87bd1',k:'br',t:'Brachioradialis',b:'brachioradialis',w:'Lateral supracondylar ridge-এর উপরের ২/৩',d:DT('১২')},
 15:{c:'#c77dce',k:'ecrl',t:'Extensor carpi radialis longus',b:'ECRL',w:'Lateral supracondylar ridge-এর নিচের ১/৩',d:DT('১২')},
 16:{c:'#f28482',k:'pt',t:'Pronator teres (humeral head)',b:'pronator teres',w:'Medial supracondylar ridge-এর নিচের অংশ',d:DT('১২')},
 17:{c:'#edae49',k:'cfo',t:'Common flexor origin',b:'common flexor origin',w:'Medial epicondyle-এর সামনে-নিচে',d:`Forearm-এর superficial flexor-গুলো (স্ক্যানে: FCR, palmaris longus, FDS, FCU)। ${DT('১৩')}`},
 18:{c:'#5f7f9e',k:'ceo',t:'Common extensor origin',b:'common extensor origin',w:'Lateral epicondyle-এর সামনে-বাইরে',d:`Superficial extensor-গুলো (স্ক্যানে: ECRB, extensor digitorum, EDM)। ECU স্ক্যানে নেই। ${DT('১৩')}`},
 19:{c:'#2a9d8f',k:'anc',t:'Anconeus',b:'anconeus',w:'Lateral epicondyle-এর পেছনে',d:DT('১৩')},
 8:{c:'#8fd3d6',lm:1,t:'জোড়ার তল',b:'Articular surface',w:'Head, capitulum, trochlea',d:'Shoulder আর elbow joint।'}
};
const MUS_REG={supra:1,infra:2,tmin:3,subsc:4,pm:5,lat:6,tmaj:7,delt:9,cb:10,brach:11,triLat:12,triMed:13,br:14,ecrl:15,pt:16,cfo:17,ceo:18,anc:19};
const STR={
 axN:{t:'Axillary nerve',b:'axillary nerve',d:`Surgical neck-কে পেছন থেকে জড়িয়ে যায়, সাথে posterior circumflex humeral vessels। Surgical neck ভাঙলে deltoid অবশ হতে পারে। ${DT('১০, ১৩')}`,l:[SCH]},
 pcha:{t:'Posterior circumflex humeral artery',b:'posterior circumflex humeral',d:`Axillary nerve-এর সাথে surgical neck-এর পেছনে। ${DT('১০, ১২')}`,l:[SCH]},
 radN:{t:'Radial nerve',b:'radial nerve',d:`পেছনের পৃষ্ঠের মাঝের ১/৩ জুড়ে spiral groove-এ নিচে-বাইরে নামে, তারপর lateral intermuscular septum ফুঁড়ে সামনে। shaft-এর মাঝখান ভাঙলে আঘাত পায়। ${DT('১২–১৩')}`,l:[SCH]},
 pfb:{t:'Profunda brachii artery',b:'profunda brachii',d:`Radial nerve-এর সাথে spiral groove-এ। ${DT('১২')}`,l:[SCH]},
 ulnN:{t:'Ulnar nerve',b:'ulna-র nerve',d:`Medial epicondyle-এর গোড়ার পেছনের খাঁজে; এখানে আঙুল দিয়ে গড়ালে ঝিনঝিন লাগে ("funny bone")। মাঝামাঝি medial intermuscular septum ফোঁড়ে। ${DT('১২–১৩')}`,l:[SCH]},
 scapula:{t:'Scapula',b:'scapula',d:'Glenoid cavity-র সাথে shoulder joint।',l:[SCAN]},
 radius:{t:'Radius',b:'radius',d:'Head capitulum-এর সাথে (humero-radial)।',l:[SCAN]},
 ulna:{t:'Ulna',b:'ulna',d:'Trochlear notch trochlea-র সাথে (humero-ulnar)।',l:[SCAN]},
 clavicle:{t:'Clavicle',b:'clavicle',d:'কাঁধের উপরে।',l:[SCAN]}
};
const L=(t,b,d,type,show,l)=>({t,b,d,type,show:show||'lm',l});
const LMS={
 head:L('Head','head',PARTS[1].d,'joint'),
 gtub:L('Greater tubercle','বড় tubercle',PARTS[2].d,'elev'),
 ltub:L('Lesser tubercle','ছোট tubercle',PARTS[3].d,'elev'),
 sulcus:L('Intertubercular sulcus','বাইসিপিটাল groove',`দুই tubercle-এর মাঝের খাঁজ; ভেতরে biceps-এর long head (synovial sheath-সহ) আর anterior circumflex humeral artery-র শাখা। উপরে transverse humeral ligament। ${DT('১০–১১')}`,'groove'),
 anatNeck:L('Anatomical neck','anatomical neck',`Head-এর ঠিক পরের সরু অংশ; shoulder joint-এর capsule এখানে লাগে (নিচে ভেতরের দিকে প্রায় ১ সেমি নামে)। ${DT('১০–১১')}`,'part'),
 surgNeck:L('Surgical neck','surgical neck',`উপরের প্রান্ত আর shaft-এর জোড়ার সরু অংশ; পেছনে axillary nerve আর posterior circumflex humeral vessels। ${DT('১০')}`,'part',['lm','rel']),
 deltTub:L('Deltoid tuberosity','deltoid tuberosity',REG[9].d+' '+REG[9].w,'elev',['lm','att']),
 cbImp:L('Coracobrachialis-এর ছাপ','মাঝের খসখসে অংশ',REG[10].d,'elev',['lm','att']),
 spiral:L('Spiral (radial) groove','স্পাইরাল groove',`পেছনের পৃষ্ঠের মাঝের ১/৩ জুড়ে নিচে-বাইরে নামে; radial nerve আর profunda brachii vessels। উপরে lateral head-এর রেখা, নিচের অংশের মেঝেতে brachialis। ${DT('১২')}`,'groove',['lm','rel']),
 medEpi:L('Medial epicondyle','মিডিয়াল epicondyle',`ভেতরে-একটু পেছনে মুখ করা ভোঁতা উঁচু অংশ; ডগায় ulnar collateral ligament, সামনে-নিচে common flexor origin, গোড়ার পেছনে ulnar nerve-এর খাঁজ। ${DT('১৩')}`,'elev',['lm','joint']),
 latEpi:L('Lateral epicondyle','lateral epicondyle',`কম উঁচু, বাইরে-একটু সামনে মুখ করা; ডগায় radial collateral ligament, সামনে-বাইরে common extensor origin, পেছনে anconeus। ${DT('১৩')}`,'elev',['lm','joint']),
 capitulum:L('Capitulum','capitulum',PARTS[6].d,'joint',['lm','joint']),
 trochlea:L('Trochlea','trochlea',PARTS[7].d,'joint',['lm','joint']),
 olecFossa:L('Olecranon fossa','olecranon fossa',`পেছনে, trochlea-র উপরে গভীর গর্ত; হাত সোজা করলে olecranon-এর ডগা এখানে বসে। কখনো মেঝে ফুটো থাকে। ${DT('১৩')}`,'groove',['lm','joint']),
 coronFossa:L('Coronoid fossa','coronoid fossa',`সামনে trochlea-র উপরে; ভাঁজ করলে ulna-র coronoid process। ${DT('১৩')}`,'groove',['lm','joint']),
 radFossa:L('Radial fossa','radial fossa',`সামনে capitulum-এর উপরে; পুরো ভাঁজে radius-এর head-এর কিনারা। তিনটা fossa-ই elbow joint-এর capsule-এর ভেতরে। ${DT('১২–১৩')}`,'groove',['lm','joint']),
 ulnarGroove:L('Ulnar nerve-এর খাঁজ','মিডিয়াল epicondyle-এর পেছনে',STR.ulnN.d,'groove',['lm','rel']),
 medSupra:L('Medial supracondylar ridge','মিডিয়াল supracondylar ridge',`Medial border-এর নিচের ধারালো অংশ; medial intermuscular septum, সামনে pronator teres-এর humeral head। কখনো epicondyle-এর ৫ সেমি উপরে supracondylar process (ligament of Struthers)। ${DT('১১–১২')}`,'surf'),
 latSupra:L('Lateral supracondylar ridge','lateral supracondylar ridge',`Lateral intermuscular septum; সামনের সরু ফালির উপরের ২/৩-এ brachioradialis, নিচের ১/৩-এ ECRL। ${DT('১২')}`,'surf')
};
const VIEWS={ant:[0,0,1],post:[0,0,-1],lat:[-1,0,.0001],med:[1,0,.0001],sup:[0,1,.05],inf:[0,-1,.05]};
const B={
 id:'humerus',PARTS,REG,MUS_REG,STR,views:VIEWS,target:[0,0,0],dist:640,
 modes:{
  parts:{layers:{},view:['ant',640],card:{t:'অংশগুলো',b:'উপরের প্রান্ত · shaft · নিচের প্রান্ত',d:`উপরের প্রান্তে head, দুই tubercle, sulcus আর neck; নিচের প্রান্তে condyle: জোড়ার অংশ (capitulum, trochlea) আর অ-জোড়া অংশ (তিন fossa, দুই epicondyle)। ${DT('৯, ১২')}`}},
  lm:{layers:{},view:['ant',640],card:{t:'মার্কে ট্যাপ করুন',b:'anatomical পয়েন্ট',d:'সামনে, পেছনে আর দুই পাশ থেকে ঘুরিয়ে দেখুন; শুধু যে পাশ দেখছেন সেই পাশের মার্ক আসবে।'}},
  att:{layers:{},view:['ant',640],card:{t:'কোন muscle কোথায় লাগে',b:'উপরের অর্ধেকে insertion, নিচের অর্ধেকে origin',d:`Scapulo-humeral muscle head ঘিরে, thoraco-humeral muscle sulcus বরাবর। উপরের অর্ধেকে শুধু insertion (triceps-এর lateral head বাদে), নিচের অর্ধেকে শুধু origin। ${DT('১৩')}`,l:[ZN]}},
  rel:{layers:{nerve:1,artery:1},view:['post',640],card:{t:'হাড় ছোঁয়া তিন nerve',b:'Axillary · Radial · Ulnar',d:`Surgical neck ঘিরে axillary, spiral groove-এ radial, medial epicondyle-এর পেছনে ulnar। তিনটাই diaphysis-এর উপর, তাই হাড় ভাঙলে আঘাত পেতে পারে। ${DT('১৩')}`,l:[SCH]}},
  joint:{layers:{vert:1},view:['ant',700],viewDist:700,card:{t:'জোড়াগুলো',b:'Shoulder ও elbow',d:`উপরে glenoid cavity-র সাথে ball-and-socket shoulder joint; নিচে capitulum-radius আর trochlea-ulna মিলে elbow joint। ${DT('৯, ১২')}`}},
  side:{layers:{}},quiz:{layers:{}}
 },
 relLegend:[['axN','#f2c230'],['radN','#f2c230'],['ulnN','#f2c230'],['pcha','#e0443e'],['pfb','#e0443e']],
 relAsMarkers:true,
 relLabels:[['axN','Axillary nerve','rel','node'],['radN','Radial nerve','rel','node'],['ulnN','Ulnar nerve','rel','node'],['pcha','Post. circumflex humeral a.','rel','art'],['pfb','Profunda brachii a.','rel','art'],
  ['scapula','Scapula','joint','part'],['radius','Radius','joint','part'],['ulna','Ulna','joint','part']],
 muscleLabels:[],
 muscleView:r=>[[12,13,19,2,3].includes(r)?'post':[14,15,18].includes(r)?'lat':'ant',640],
 sideRules:['Head উপরে আর ভেতরের দিকে (shaft-এর medial পাশে)','Intertubercular sulcus আর lesser tubercle সামনে','Olecranon fossa পেছনে, নিচের প্রান্তে','Medial epicondyle বেশি উঁচু, ভেতরের দিকে '+`(${DT('৯, ১৩')})`],
 sideView:[0,0,1],sideDist:560,sideHint:'Head, lesser tubercle আর olecranon fossa কোন দিকে দেখুন।'
};
B.lmInfo=id=>{const o=LMS[id];return {inf:o,lab:o.t,kind:'lm',type:o.type,quiz:true,quizName:o.t,show:o.show}};
/*JOINTS*/B.JOINTS={"shoulder":{"t":"Shoulder joint","ty":"Synovial · ball-and-socket (multi-axial)","d":"humerus-এর head আর scapula-র glenoid cavity (glenoidal labrum দিয়ে একটু গভীর)। Head বড়, cavity ছোট ও অগভীর, capsule ঢিলা: নড়াচড়া সবচেয়ে বেশি, কিন্তু dislocation-ও সহজ। Datta, পৃ. ১১১","l":["Movements: flexion-extension, abduction-adduction, medial-lateral rotation, circumduction"]},"elbow":{"t":"Elbow joint","ty":"Synovial · hinge","d":"humero-ulnar (trochlea ↔ trochlear notch) আর humero-radial (capitulum ↔ radius-এর head) অংশ; superior radio-ulnar joint-এর সাথে একটাই synovial cavity (cubital articulation)। কাজের দিক থেকে hinge: শুধু flexion আর extension। Datta, পৃ. ১১৬–১১৭"}};/*/JOINTS*/
window.BONE=B;
}
