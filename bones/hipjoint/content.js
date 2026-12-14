/* Hip joint পেজের লেখা ও কনফিগারেশন। লেখার রেফারেন্স: A.K. Datta, Essentials of Human Anatomy, Superior & Inferior Extremities, পৃ. ২২৫–২৩২।
   দুই হাড়ের অংশ আর muscle-এর এলাকা hip bone ও femur পেজ থেকে (DATA.regx): hip bone REG ১–২৯, PARTS ১–৪; femur REG ৪১–৬১, PARTS ১১–১৭। */
{
const D=window.DATA,X=D.regx||{},MT=D.meta;
const DT=p=>`Datta, পৃ. ${p}`;
const SCH='স্কিম্যাটিক: স্ক্যানে নেই, মাপা হাড়ের বিন্দু থেকে বইয়ের বর্ণনামতো বসানো',SCAN='স্ক্যান থেকে নেওয়া';
const bn=n=>String(n).replace(/\d/g,d=>'০১২৩৪৫৬৭৮৯'[d]);
const cm=x=>bn((+x).toFixed(1))+' সেমি';
/* দুই হাড়ের এলাকা */
const REG={},PARTS={};
for(const [k,o] of Object.entries(X))if(k!=='parts')REG[k]={...o,t:o.t+(o.bone==='femur'?' (femur)':' (hip bone)')};
REG[8]={c:'#8fd3d6',t:'জোড়ার তল',b:'Articular surface',d:'Hyaline cartilage-এ ঢাকা।'};
for(const [k,o] of Object.entries(X.parts||{}))PARTS[k]=o;
const regsOf=ks=>Object.entries(REG).filter(([k,o])=>ks.includes(o.k)).map(([k])=>+k);
const MUS_REG={psoas:47,iliacus:13,pect:26,rf:6,sart:5,gmax:1,gmed:2,gmin:3,tfl:4,pir:14,oi:15,gsup:17,ginf:18,oe:16,qf:19,al:23,ab:24,am:22,gr:25,st:21,sm:20,bfl:21};
const AX=MT.axes;
/* নড়াচড়া (পৃ. ২২৮–২২৯) */
const MOVES={
 flex:{t:'Flexion',c:'#e76f51',ax:AX.flex,max:120,view:[[-.95,.12,.3],760,[0,-90,0]],reg:regsOf(['ilps','iliacus','pect','rf','sart','al']),
  b:'অক্ষ: neck-এর অক্ষ, head-এর কেন্দ্র দিয়ে (প্রায় আড়াআড়ি)',
  d:`Neck নিজের অক্ষে ঘোরে ("spin"); কিন্তু neck-shaft কোণের জন্য femur-এর নিচের প্রান্ত সামনে দোলে। হাঁটু সোজা থাকলে hamstrings-এর টানে প্রায় ৯০°-এ থামে, হাঁটু ভাঁজ করলে প্রায় ১২০°। Flexion-এ capsule ঢিলা, joint loose-packed।<br><b>Muscle:</b> ilio-psoas প্রধান; pectineus-এর বাইরের অংশ, rectus femoris, sartorius সাহায্য করে; শুরুতে adductor longus। ${DT('২২৮–২২৯')}`,
  l:['এখানে হাঁটু সোজা ধরে femur একাই ঘোরানো','রঙিন = এই নড়াচড়ার muscle-এর attachment']},
 ext:{t:'Extension',c:'#2a9d8f',ax:AX.flex,max:-18,view:[[-.95,.12,.3],760,[0,-90,0]],reg:regsOf(['gmax','ham']),
  b:'অক্ষ একই; সোজা অবস্থার পরে ১০°–২০°',
  d:`Thigh আর trunk এক রেখায় এলে extension প্রায় শেষ; তারপর ১০°–২০°, ilio-femoral ligament-এর টানে থামে। সব ligament সবচেয়ে প্যাঁচানো আর টানটান, head socket-এর গভীরে সবচেয়ে মিলে বসে: "screwed home", joint close-packed।<br><b>Muscle:</b> gluteus maximus (বাধার বিরুদ্ধে: বসা থেকে ওঠা, সিঁড়ি ওঠা), hamstrings (দাঁড়ানো আর হাঁটায়)। ${DT('২২৯')}`,
  l:['রঙিন = এই নড়াচড়ার muscle-এর attachment']},
 abd:{t:'Abduction',c:'#e9c46a',ax:AX.abd,max:40,view:[[.05,.1,1],760,[0,-90,0]],reg:regsOf(['gmed','gmin','tfl','sart']),
  b:'অক্ষ: সামনে-পেছনে, head-এর কেন্দ্র দিয়ে',
  d:`Abduction বেশি স্পষ্ট আর জরুরি: এক পায়ে দাঁড়ালে উল্টো দিকের pelvis ঝুলে পড়া ঠেকায়। Coxa vara-য় (neck-shaft কোণ কম) greater trochanter তাড়াতাড়ি ilium-এ ঠেকে abduction আগে থামে; coxa valga-য় বেশি হয়।<br><b>Muscle:</b> gluteus medius ও minimus-এর সামনের অংশ, tensor fasciae latae, sartorius। ${DT('২২৯')}`,
  l:['কোণটা দেখানোর জন্য; বইয়ে মাপ দেওয়া নেই','রঙিন = এই নড়াচড়ার muscle-এর attachment']},
 add:{t:'Adduction',c:'#8e6cc0',ax:AX.abd,max:-22,view:[[.05,.1,1],760,[0,-90,0]],reg:regsOf(['al','ab','am','pect','gr']),
  b:'অক্ষ একই (সামনে-পেছনে)',
  d:`উল্টো thigh-এ ঠেকে, আর ilio-femoral ligament-এর lateral band ও ligamentum teres-এর টানে থামে। আধা-ভাঁজ thigh-এ adduction বেশি খোলা (ফুটবলের cross-kick)।<br><b>Muscle:</b> adductor longus, brevis, adductor magnus-এর ischium-বিহীন অংশ; সাহায্যে pectineus-এর ভেতরের অংশ আর gracilis। ${DT('২২৯')}`,
  l:['কোণটা দেখানোর জন্য; বইয়ে মাপ দেওয়া নেই','রঙিন = এই নড়াচড়ার muscle-এর attachment']},
 medrot:{t:'Medial rotation',c:'#3a86ff',ax:AX.medrot,max:35,view:[[-.15,.95,.3],640,[0,-90,0]],reg:regsOf(['gmed','gmin','tfl','ilps']),
  b:'অক্ষ: খাড়া, head-এর কেন্দ্র থেকে femur-এর lateral condyle (পা মাটিতে থাকলে)',
  d:`পা মাটিতে থাকলে medial condyle পেছনে আর greater trochanter সামনে ঘোরে। Abductor-রা সাধারণত medial rotator: হাঁটার সময় pelvis ঝুলে পড়া ঠেকায় আর পা সামনে বাড়ায়।<br><b>Muscle:</b> প্রধানত gluteus medius ও minimus-এর সামনের fibre আর tensor fasciae latae; psoas major পা মাটিতে থাকলে (insertion অক্ষের বাইরে), পা মাটির ওপরে থাকলে উল্টো lateral rotator। EMG বলে adductor-রাও medial rotator। ${DT('২২৯')}`,
  l:['কোণটা দেখানোর জন্য; বইয়ে মাপ দেওয়া নেই','রঙিন = এই নড়াচড়ার muscle-এর attachment']},
 latrot:{t:'Lateral rotation',c:'#d1495b',ax:AX.medrot,max:-40,view:[[-.15,.95,.3],640,[0,-90,0]],reg:regsOf(['gmax','pir','oi','oig','oe','gem','qf']),
  b:'অক্ষ একই, উল্টো দিকে',
  d:`<b>Muscle:</b> gluteus maximus শক্তিশালী lateral rotator; তার নিচের piriformis, obturator internus ও externus, gemelli, quadratus femoris। Neck ভাঙলে এরা আর gluteus maximus পা বাইরে ঘুরিয়ে দেয়। ${DT('২২৯, ২৩১')}`,
  l:['কোণটা দেখানোর জন্য; বইয়ে মাপ দেওয়া নেই','রঙিন = এই নড়াচড়ার muscle-এর attachment']}
};
/* মেশ আর নল */
const STR={
 cartF:{t:'Articular cartilage (head)',b:'head-এর hyaline cartilage',d:`Fovea বাদে পুরো head; মাঝে পুরু, কিনারায় পাতলা; neck-এর সামনের পৃষ্ঠের অল্প অংশেও। Head গোলকের প্রায় ২/৩। ${DT('২২৫')}`,l:['পুরুত্ব স্কিম্যাটিক; দুই হাড়ের মাপা ফাঁকের অর্ধেকের বেশি নয়']},
 cartH:{t:'Lunate surface (cartilage)',b:'acetabulum-এর অর্ধচন্দ্র articular পৃষ্ঠ',d:`ঘোড়ার নালের মতো, socket-এর সামনে, পেছনে আর উপরে। সবচেয়ে পুরু postero-superior অংশ: দাঁড়ানোর সময় তাকের মতো ভার নেয় (buttress, গর্ভের ২য় মাসে তৈরি; না হলে congenital dislocation)। ${DT('২২৬')}`,l:['পুরুত্ব স্কিম্যাটিক']},
 labrum:{t:'Acetabular labrum',b:'acetabular labrum',d:`Acetabulum-এর কিনারায় fibro-cartilage-এর বেড়, প্রস্থচ্ছেদে ত্রিকোণ। Socket গভীর করে, আর head-কে equator-এর বাইরে আঁকড়ে ধরে: capsule কেটে দিলেও head জায়গায় রাখে। Posterior dislocation-এ মুক্ত কিনারা বাইরে বা ভেতরে উল্টে যেতে পারে; ভেতরে উল্টালে reduction কঠিন। ${DT('২২৭')} (এই মডেলে দৈর্ঘ্য প্রায় ${cm(MT.labrumLen)})`,l:[SCH]},
 tal:{t:'Transverse acetabular ligament',b:'transverse acetabular ligament',d:`Acetabular notch-এর ওপর সেতু; labrum-এরই অংশ, তবে cartilage cell নেই। Ligament of head-এর গোড়া আর capsule-এর নিচের অংশের সাথে মেশে। নিচের ফাঁক দিয়ে obturator আর medial circumflex femoral-এর acetabular শাখা ঢোকে। ${DT('২২৬–২২৭')} (এই মডেলে notch প্রায় ${bn(MT.notchDeg)}°)`,l:[SCH]},
 ligTeres:{t:'Ligament of head of femur',b:'ligamentum teres femoris',d:`ত্রিকোণ fibrous ফিতা, synovial membrane-এর শঙ্কু খাপে মোড়া। Apex fovea-তে, base acetabular notch-এর দুই প্রান্তে আর transverse ligament-এ। আধা-ভাঁজ hip-এর adduction-এ টানটান, abduction-এ ঢিলা। Joint-কে stable করে না; কাজ থাকলে তা head-এ রক্তনালী নেওয়া। হাতি আর গন্ডারে নেই। ${DT('২২৭–২২৮')}`,l:[SCH]},
 fat:{t:'Haversian fat (acetabular fossa)',b:'acetabular fat',d:`Acetabulum-এর মেঝে non-articular (acetabular fossa), fibro-fatty গদিতে ভরা, synovial membrane-এ ঢাকা: intra-capsular কিন্তু extra-synovial। দেহের তাপে প্রায় তরল; নড়াচড়ায় জোড়ের ফাঁক বাড়লে vacuum ভরে দেয়। ${DT('২২৬')}`,l:[SCH]},
 capsule:{t:'Fibrous capsule',b:'capsular ligament',d:`পুরো জোড়া ঘিরে; fibre প্যাঁচানো: extension-এ টানটান, flexion-এ ঢিলা।<br><b>উপরে:</b> acetabular margin-এর কাছে, labrum-এর ৫–৬ মিমি ওপরে; সামনে labrum-এর সাথে, নিচে transverse ligament-এর সাথে মেশে।<br><b>নিচে:</b> সামনে neck পুরো ঢেকে intertrochanteric line পর্যন্ত; উপরে greater trochanter-এর গোড়ার কাছে, নিচে lesser trochanter-এর একটু উপরে-সামনে; পেছনে neck-এর ভেতরের অংশে, trochanteric crest-এর প্রায় ১ সেমি ভেতরে কলারের মতো আঁটসাঁট। Infero-medial অংশ সবচেয়ে দুর্বল: জোর করে hyper-abduction-এ ছিঁড়ে head বেরিয়ে যেতে পারে। ${DT('২২৬')}`,l:[SCH,'দুইবার ট্যাপ বা চেপে ধরলে সরে যায়']},
 synovial:{t:'Synovial membrane',b:'synovial membrane',d:`Capsule-এর ভেতরের তল, labrum-এর দুই পৃষ্ঠ আর neck-এর intra-capsular অংশ ঢাকে; articular cartilage-এর কিনারায় থামে। Ligament of head-কে চ্যাপ্টা শঙ্কুর মতো মোড়ে। পেছনে কলারের নিচ দিয়ে বেরিয়ে obturator externus-এর bursa; কখনো সামনে pubo-femoral আর ilio-femoral-এর মাঝের ফাঁক দিয়ে বেরিয়ে psoas bursa। ${DT('২২৬–২২৭')}`,l:[SCH]},
 zona:{t:'Zona orbicularis',b:'zona orbicularis',d:`Capsule-এর গভীর fibre neck ঘিরে গোল; neck-এর চারপাশে বালিঘড়ির মতো সরু কোমর। Ischio-femoral ligament-এর কিছু প্যাঁচানো fibre এর সাথে মেশে। ${DT('২২৬, ২২৮')}`,l:[SCH]},
 ilfemStem:{t:'Ilio-femoral ligament: stem',b:'ligament of Bigelow (stem)',d:`সবচেয়ে শক্ত ligament-গুলোর একটা, উল্টো Y; stem বা apex anterior inferior iliac spine-এ। ${DT('২২৮')}`,l:[SCH]},
 ilfemLat:{t:'Ilio-femoral ligament: lateral band',b:'lateral band',d:`তির্যক; intertrochanteric line-এর উপরের অংশের tubercle-এ। Adduction-এ টানটান। ${DT('২২৮–২২৯')}`,l:[SCH]},
 ilfemMed:{t:'Ilio-femoral ligament: medial band',b:'medial band',d:`খাড়া; intertrochanteric line-এর নিচের অংশে। দাঁড়ালে ভারের রেখা দুই head-এর কেন্দ্রের সামান্য পেছনে, তাই pelvis পেছনে হেলতে চায়; এই ligament-এর টান hyper-extension ঠেকায়। Dislocation-এ এটা অক্ষত থাকলে reduction-এর fulcrum। ${DT('২২৮')}`,l:[SCH]},
 pubofem:{t:'Pubo-femoral ligament',b:'pubo-femoral ligament',d:`ত্রিকোণ; capsule-এর নিচ-ভেতরের অংশ ঢাকে। Acetabular margin-এর কাছে ilio-pubic eminence আর obturator crest-এ; ilio-femoral-এর medial band-এর নিচে capsule-এর সাথে মেশে। ${DT('২২৮')}`,l:[SCH]},
 ischfem:{t:'Ischio-femoral ligament',b:'ischio-femoral ligament',d:`Acetabular margin-এর কাছে ischium থেকে; fibre প্যাঁচিয়ে উপরে-বাইরে neck-এর পেছন দিয়ে; কিছু fibre zona orbicularis-এর সাথে মেশে। ${DT('২২৮')}`,l:[SCH]},
 sacrum:{t:'Sacrum',b:'sacrum',d:'Pelvis সম্পূর্ণ দেখাতে।',l:[SCAN]},l5:{t:'L5 vertebra',b:'L5',d:'',l:[SCAN]},hipL:{t:'Left hip bone',b:'বাম hip bone',d:'',l:[SCAN]},
 inglig:{t:'Inguinal ligament',b:'inguinal ligament',d:'ASIS থেকে pubic tubercle; এর মাঝখানের নিচ দিয়ে femoral artery thigh-এ নামে।',l:[SCAN]},
 aorta:{t:'Abdominal aorta',b:'aorta',d:'নিচে L4-এ দুই common iliac-এ ভাগ।',l:[SCAN]},
 aCIA:{t:'Right common iliac artery',b:'common iliac',d:'Origin: aorta। Sacro-iliac joint-এর সামনে external আর internal iliac-এ ভাগ।',l:[SCAN]},
 aEIA:{t:'External iliac artery',b:'external iliac',d:'Origin: common iliac। Inguinal ligament-এর নিচে femoral artery নাম নেয়।',l:[SCAN]},
 aIIA:{t:'Internal iliac artery',b:'internal iliac',d:'Origin: common iliac। এখান থেকে obturator, superior আর inferior gluteal।',l:[SCAN]},
 aFem:{t:'Femoral artery',b:'femoral artery',d:`Origin: external iliac (inguinal ligament-এর মাঝ বরাবর)। Hip joint-এর সামনে psoas tendon-এর সামনে দিয়ে নামে। ${DT('২৩০')}`,l:[SCH]},
 aProf:{t:'Profunda femoris artery',b:'deep femoral artery',d:'Origin: femoral artery (inguinal ligament-এর কয়েক সেমি নিচে, পেছন-বাইরে)। দুই circumflex femoral এর শাখা।',l:[SCH]},
 aLCF:{t:'Lateral circumflex femoral artery',b:'lateral circumflex femoral',d:`Origin: profunda femoris। বাইরে যায়; ascending branch intertrochanteric line ধরে উপরে, ilio-femoral-এর intermediate stratum ফুঁড়ে capsule-এ। ${DT('২২৮, ২৩০')}`,l:[SCH]},
 aLCFasc:{t:'Ascending branch (lateral circumflex)',b:'ascending branch',d:`Origin: lateral circumflex femoral। Intertrochanteric line বরাবর greater trochanter-এর দিকে। ${DT('২২৮')}`,l:[SCH]},
 aLCFdesc:{t:'Descending branch (lateral circumflex)',b:'descending branch',d:'Origin: lateral circumflex femoral। Thigh-এর বাইরে নিচে নামে।',l:[SCH]},
 aLCFcap:{t:'Capsular twig (lateral circumflex)',b:'capsular branch',d:`Intermediate stratum ফুঁড়ে capsule-এর ভেতরে। ${DT('২২৮')}`,l:[SCH]},
 aMCF:{t:'Medial circumflex femoral artery',b:'medial circumflex femoral',d:`Origin: profunda femoris। Pectineus আর ilio-psoas-এর মাঝ দিয়ে পেছনে, neck-এর নিচ ঘুরে trochanteric fossa-য়। Neck আর head-এর প্রধান রক্ত। ${DT('২৩০')}`,l:[SCH]},
 aRetS0:{t:'Retinacular artery (posterosuperior)',b:'retinacular artery',d:`Origin: medial circumflex femoral। Capsule ফুঁড়ে synovial membrane-এর নিচে retinacular fibre ধরে neck-এর উপরের পৃষ্ঠে; শেষ শাখা epiphyseal cartilage-এর উপরে head-এ ঢোকে: lateral epiphyseal artery, head-এর উপর-বাইরের অংশ। এরাই প্রধান; adduction fracture-এ ছিঁড়ে head-এর necrosis বেশি হয়। ${DT('২২৬, ২৩০')}`,l:[SCH]},
 aRetI:{t:'Retinacular artery (inferomedial)',b:'inferior retinacular artery',d:`Origin: medial circumflex femoral। Neck-এর নিচ-ভেতরের পৃষ্ঠ ধরে; head-এর নিচের (metaphyseal) অংশ। ${DT('২৩০')}`,l:[SCH]},
 aObt:{t:'Obturator artery',b:'obturator artery',d:'Origin: internal iliac-এর anterior division। Pelvis-এর পাশের দেয়াল ধরে obturator canal দিয়ে বেরোয়।',l:[SCH]},
 aAcet:{t:'Acetabular branch (obturator)',b:'acetabular branch',d:`Origin: obturator artery। Acetabular notch আর transverse ligament-এর মাঝের ফাঁক দিয়ে ঢুকে acetabular fat-কে রক্ত দেয়। ${DT('২৩০')}`,l:[SCH]},
 aLT:{t:'Artery of ligamentum teres (medial epiphyseal)',b:'medial epiphyseal artery',d:`Origin: obturator-এর acetabular branch। Ligamentum teres-এর সাথে fovea দিয়ে head-এর কিছু (পরিবর্তনশীল) অংশে। ${DT('২২৮, ২৩০')}`,l:[SCH]},
 aSG:{t:'Superior gluteal artery',b:'superior gluteal',d:`Origin: internal iliac। Greater sciatic notch দিয়ে piriformis-এর উপরে; joint-এর পেছনের সম্পর্কে, joint-এ শাখা দেয়। ${DT('২৩০')}`,l:[SCH]},
 aSGcap:{t:'Articular twig (superior gluteal)',b:'',d:DT('২৩০'),l:[SCH]},
 aIG:{t:'Inferior gluteal artery',b:'inferior gluteal',d:`Origin: internal iliac। Piriformis-এর নিচে বেরোয়; joint-এ শাখা দেয়। ${DT('২৩০')}`,l:[SCH]},
 aIGcap:{t:'Articular twig (inferior gluteal)',b:'',d:DT('২৩০'),l:[SCH]},
 vFem:{t:'Femoral vein',b:'femoral vein',d:`Pectineus-এর সামনে, femoral artery-র ভেতরের পাশে। ${DT('২৩০')}`,l:['External iliac vein স্ক্যান থেকে, বাকিটা স্কিম্যাটিক']},
 nFem:{t:'Femoral nerve',b:'femoral nerve',d:`Psoas major আর iliacus-এর মাঝের খাঁজে, joint-এর সামনে। ${DT('২২৯–২৩০')}`,l:['পথ স্ক্যানের psoas আর iliacus-এর খাঁজ থেকে মাপা; nerve স্কিম্যাটিক']},
 nRF:{t:'Nerve to rectus femoris',b:'nerve to rectus femoris',d:`Femoral nerve-এর শাখা; এর থেকে joint-এর nerve। ${DT('২৩০')}`,l:[SCH]},
 nFemCap:{t:'Articular twig (femoral)',b:'',d:DT('২৩০'),l:[SCH]},
 nObt:{t:'Obturator nerve',b:'obturator nerve',d:'Psoas-এর ভেতরের কিনারা থেকে pelvis-এর দেয়াল ধরে obturator canal।',l:[SCH]},
 nObtA:{t:'Obturator nerve: anterior division',b:'anterior division',d:`এর শাখা joint-এ। Capsule-এর infero-medial অংশ abductor-রা টানটান করে; সেই অংশ পায় obturator nerve, যে adductor-দেরও nerve: ফলে capsule সুরক্ষিত থাকে। ${DT('২৩০–২৩১')}`,l:[SCH]},
 nObtCap:{t:'Articular twig (obturator)',b:'',d:DT('২৩১'),l:[SCH]},
 nSci:{t:'Sciatic nerve',b:'sciatic nerve',d:`Piriformis-এর নিচে; joint-এর পেছনে obturator internus, gemelli আর quadratus femoris-এর ওপর দিয়ে নামে। কখনো joint-এ twig দেয়। ${DT('২৩০–২৩১')}`,l:[SCH]},
 nQF:{t:'Nerve to quadratus femoris',b:'nerve to quadratus femoris',d:`Joint-এর ঠিক পেছনে, sciatic-এর সামনে (গভীরে); joint-এ শাখা দেয়। ${DT('২৩০–২৩১')}`,l:[SCH]},
 nQFcap:{t:'Articular twig (nerve to quadratus femoris)',b:'',d:DT('২৩১'),l:[SCH]},
 nSG:{t:'Superior gluteal nerve',b:'superior gluteal nerve',d:`Piriformis-এর উপরে, superior gluteal vessels-এর সাথে; joint-এ একটা শাখা। ${DT('২৩০–২৩১')}`,l:[SCH]},
 nSGcap:{t:'Articular twig (superior gluteal)',b:'',d:DT('২৩১'),l:[SCH]},
 nelaton:{t:"Nelaton's line",b:"Nelaton's line",d:`ASIS থেকে ischial tuberosity; স্বাভাবিকে greater trochanter-এর সবচেয়ে উঁচু বিন্দু দিয়ে যায়। Trochanter লাইনের উপরে বা নিচে থাকলে neck-এর বিকৃতি বা dislocation সন্দেহ। মোটা মানুষে ischial tuberosity খোঁজা কঠিন। ${DT('২৩১')}<br>এই স্ক্যানে (hip সোজা, শোয়া MRI): greater trochanter-এর চূড়া লাইন থেকে ${cm(MT.nelaton)} ${MT.nelatonSide==='below'?'নিচে':'উপরে'}। ক্লিনিকে লাইন টানা হয় hip আধা-ভাঁজ করে, তাই সোজা অবস্থায় মাপ মেলে না।`,l:['হাড়ের মাপা বিন্দু থেকে']},
 bryantH:{t:"Bryant's line: horizontal",b:'দুই ASIS-এর আনুভূমিক রেখা',d:`দুই anterior superior iliac spine দিয়ে আনুভূমিক রেখা। ${DT('২৩২')}`,l:['হাড়ের মাপা বিন্দু থেকে']},
 bryantV:{t:"Bryant's line: vertical distance",b:'greater trochanter থেকে খাড়া দূরত্ব',d:`Greater trochanter-এর চূড়া থেকে ASIS-এর আনুভূমিক রেখা পর্যন্ত খাড়া দূরত্ব; স্বাভাবিকে প্রায় ৫ সেমি; দুই পাশের পার্থক্য বিকৃতি বোঝায় (এক বা দুই পাশে)। ${DT('২৩১–২৩২')}<br>এই স্ক্যানে মাপা: ${cm(MT.bryant)} (pelvis-এর হেলে থাকা আর শোয়া অবস্থা মাপে প্রভাব ফেলে)।`,l:['হাড়ের মাপা বিন্দু থেকে']},
 shenton:{t:"Shenton's line",b:"Shenton's line",d:`Radiograph-এ obturator foramen-এর উপরের কিনারা আর femur neck-এর নিচের কিনারা মিলে একটানা বাঁক। ${DT('২৩২')}`,l:['সামনে থেকে x-ray-এর মতো: মাপা কিনারা থেকে আঁকা']},
 axNeck:{t:'Axis of neck of femur',b:'neck-এর অক্ষ',d:`Flexion-extension এই অক্ষ ঘিরে (প্রায় আড়াআড়ি), head-এর কেন্দ্র দিয়ে; এটাই hip-এর mechanical axis। ${DT('২২৮')}`,l:['মাপা: intertrochanteric line আর crest-এর মাঝখান থেকে head-এর কেন্দ্র']}
};
STR.aRetS1=STR.aRetS0;STR.aRetS2=STR.aRetS0;
const MUSN={psoas:'Psoas major',iliacus:'Iliacus',pect:'Pectineus',rf:'Rectus femoris',gmax:'Gluteus maximus',gmin:'Gluteus minimus',pir:'Piriformis',oi:'Obturator internus',gsup:'Gemellus superior',ginf:'Gemellus inferior',oe:'Obturator externus',qf:'Quadratus femoris'};
const REL={psoas:'সামনে; tendon-এর সামনে femoral artery',iliacus:'সামনে; psoas-এর সাথে খাঁজে femoral nerve',pect:'সামনে (বাইরের অংশ) আর নিচে; সামনে femoral vein',rf:'সামনে straight head; উপরে reflected head (ভেতরের দিকে)',gmin:'উপরে (বাইরের দিকে)',pir:'পেছনে; উপরে superior gluteal, নিচে sciatic ও inferior gluteal',oi:'পেছনে',gsup:'পেছনে',ginf:'পেছনে',oe:'পেছনে আর নিচে; tendon-এর নিচে synovial bursa',qf:'পেছনে',gmax:'পেছনে, সবচেয়ে বাইরে'};
for(const [k,t] of Object.entries(MUSN))STR[k]={t,b:t,d:REL[k]?`Joint-এর ${REL[k]}। ${DT('২২৯–২৩০')}`:'Joint-এর চারপাশের muscle।',l:[SCAN]};
const L=(t,b,d,type,show,l)=>({t,b,d,type,show,l});
const LMS={
 labrum:L('Acetabular labrum','labrum',STR.labrum.d,'part',['inside','cut','lig']),
 tal:L('Transverse acetabular ligament','transverse ligament',STR.tal.d,'part',['inside']),
 ligTeres:L('Ligament of head of femur','ligamentum teres',STR.ligTeres.d,'part',['inside','cut']),
 fat:L('Acetabular fat','Haversian fat',STR.fat.d,'part',['inside','cut']),
 fovea:L('Fovea of head','fovea',`Head-এর কেন্দ্রের কাছে গর্ত, cartilage নেই; ligament of head লাগে। ${DT('২২৫')}`,'groove',['parts']),
 capAnt:L('Capsule: front','capsule-এর সামনে',STR.capsule.d,'surf',['lig']),
 capPost:L('Capsule: back (collar)','capsule-এর পেছন',`পেছনে trochanteric crest-এর প্রায় ১ সেমি ভেতরে কলারের মতো আঁটসাঁট; কলার আর neck-এর মাঝ দিয়ে synovial membrane বেরিয়ে obturator externus-এর bursa। ${DT('২২৬')}`,'surf',['lig']),
 capInf:L('Capsule: infero-medial (weakest)','সবচেয়ে দুর্বল অংশ',`Abduction-এ টানটান; hyper-abduction-এ এখানে ছিঁড়ে dislocation। Obturator nerve এই অংশ পায়। ${DT('২২৬, ২৩১')}`,'surf',['lig']),
 ilfemStem:L('Ilio-femoral ligament (stem)','Y-ligament-এর stem',STR.ilfemStem.d,'part',['lig']),
 ilfemLat:L('Lateral band','lateral band',STR.ilfemLat.d,'part',['lig']),
 ilfemMed:L('Medial band','medial band',STR.ilfemMed.d,'part',['lig']),
 interStratum:L('Intermediate stratum','intermediate stratum',`Y-এর দুই band-এর মাঝের পাতলা অংশ, intertrochanteric line-এর বাকি অংশে; সাধারণত lateral circumflex femoral-এর ascending branch ফুঁড়ে যায়। ${DT('২২৮')}`,'surf',['lig','blood']),
 pubofem:L('Pubo-femoral ligament','pubo-femoral',STR.pubofem.d,'part',['lig']),
 ischfem:L('Ischio-femoral ligament','ischio-femoral',STR.ischfem.d,'part',['lig']),
 psoasBursa:L('Psoas bursa (gap)','psoas bursa',`Capsule-এ pubo-femoral আর ilio-femoral-এর medial band-এর মাঝে কখনো ডিম্বাকার ফাঁক; সেখান দিয়ে synovial membrane বেরিয়ে psoas tendon-এর bursa, joint-এর সাথে যুক্ত। ${DT('২২৭–২২৮')}`,'open',['lig']),
 oeBursa:L('Bursa for obturator externus','obturator externus bursa',STR.synovial.d,'open',['lig']),
 zona:L('Zona orbicularis','zona orbicularis',STR.zona.d,'part',['cut']),
 synovial:L('Synovial membrane','synovial membrane',STR.synovial.d,'part',['cut']),
 cartF:L('Articular cartilage of head','head-এর cartilage',STR.cartF.d,'surf',['parts','cut']),
 cartH:L('Lunate surface','lunate surface',STR.cartH.d,'surf',['inside','cut']),
 asis:L('Anterior superior iliac spine','ASIS',`Nelaton's আর Bryant's line এখান থেকে। ${DT('২৩১')}`,'elev',['applied']),
 aiis:L('Anterior inferior iliac spine','AIIS',`Ilio-femoral ligament-এর stem। ${DT('২২৮')}`,'elev',['lig','parts']),
 ipEmin:L('Ilio-pubic eminence','ilio-pubic eminence',`Pubo-femoral ligament। ${DT('২২৮')}`,'elev',['lig']),
 ischTub:L('Ischial tuberosity','ischial tuberosity',`Nelaton's line-এর পেছনের প্রান্ত। ${DT('২৩১')}`,'elev',['applied']),
 acetNotch:L('Acetabular notch','acetabular notch',`কিনারা নিচে কাটা; transverse ligament আর ligament of head-এর গোড়া লাগে; ফাঁক দিয়ে acetabular শাখা। ${DT('২২৬')}`,'groove',['inside','parts']),
 lunate:L('Lunate surface','lunate surface',STR.cartH.d,'surf',['parts']),
 acet:L('Acetabular fossa','acetabular fossa',STR.fat.d,'groove',['parts']),
 obtGroove:L('Obturator groove','obturator groove','Obturator nerve আর vessels এখান দিয়ে thigh-এ।','groove',['blood','nerve']),
 gsn:L('Greater sciatic notch','greater sciatic notch','Piriformis-এর উপরে superior gluteal, নিচে inferior gluteal আর sciatic nerve।','groove',['blood','nerve']),
 spine:L('Ischial spine','ischial spine','','elev',[]),
 symph:L('Pubic symphysis','pubic symphysis','Mid-inguinal point = ASIS আর symphysis-এর মাঝখান।','joint',['applied']),
 f_head:L('Head of femur','femur-এর head',`গোলকের প্রায় ২/৩, উপরের তল একটু চ্যাপ্টা; fovea বাদে articular। ${DT('২২৫')}`,'part',['parts']),
 f_neck:L('Neck of femur','femur-এর neck',`উপরে, ভেতরে আর একটু সামনে; neck-shaft কোণ প্রাপ্তবয়স্কে প্রায় ১২৫°, শিশুতে প্রায় ১৬০°; সামনে হেলানো (anteversion) প্রাপ্তবয়স্কে ১২°–১৫°, নবজাতকে ৩৫°। Neck-shaft কোণ joint-এর নড়াচড়ার পরিসর ঠিক করে। ${DT('২২৫')}`,'part',['parts']),
 f_gt:L('Greater trochanter','greater trochanter','Capsule এর গোড়ার কাছে লাগে।','elev',['parts']),
 f_trochFossa:L('Trochanteric fossa','trochanteric fossa','Medial circumflex femoral এখানে পৌঁছে retinacular শাখা দেয়।','groove',['blood']),
 f_lt:L('Lesser trochanter','lesser trochanter','Capsule এর একটু উপরে-সামনে লাগে।','elev',['parts']),
 f_itLine:L('Intertrochanteric line','intertrochanteric line',`সামনে capsule এখানে লাগে; Y-ligament-এর দুই band আর intermediate stratum। ${DT('২২৬, ২২৮')}`,'part',['parts','lig']),
 f_itCrest:L('Intertrochanteric crest','trochanteric crest',`পেছনে capsule এর প্রায় ১ সেমি ভেতরে। ${DT('২২৬')}`,'part',['parts']),
 f_quadTub:L('Quadrate tubercle','quadrate tubercle','','elev',[]),
 babcock:L("Babcock's triangle","Babcock's triangle",`Neck-এর নিচের পৃষ্ঠে, head-এর epiphyseal cartilage-এর কাছে ছোট ত্রিকোণ এলাকা; hip-এর tuberculosis-এর প্রাথমিক কেন্দ্র প্রায়ই এখানে। ${DT('২৩১')}`,'surf',['applied']),
 gtTop:L('Highest point of greater trochanter','greater trochanter-এর চূড়া','Nelaton আর Bryant দুটোই এই বিন্দু থেকে মাপা।','elev',['applied']),
 nelatonL:L("Nelaton's line","Nelaton's line",STR.nelaton.d,'part',['applied']),
 bryantL:L("Bryant's line","Bryant's line",STR.bryantV.d,'part',['applied']),
 shentonL:L("Shenton's line","Shenton's line",STR.shenton.d,'part',['applied'])
};
/* নলের মার্কার (pipeline-এর mk): artery রক্ত মোডে, nerve nerve মোডে */
const tubeShow=k=>k==='vFem'?['blood','rel']:k[0]==='a'?['blood']:k[0]==='n'?['nerve']:['rel'];
const VIEWS={ant:[0,.05,1],post:[0,.05,-1],lat:[-1,.08,.12],med:[1,.08,.12],sup:[0,1,.08],inf:[0,-1,.08],acet:MT.acetV};
const B={
 id:'hipjoint',startMode:'lig',boneCap:'#e2bf8f',capDark:.8,polyOff:{hyal:[3,6],syn:[2,4]},PARTS,REG,MUS_REG,STR,views:VIEWS,target:[0,-10,0],dist:340,innerP:false,capAll:true,
 STYLE:{hyal:['#cfe8f2',1],lab:['#e4ddc7',1],lig:['#ede2c4',1],caplig:['#f4f8fb',1],cap:['#b9a27a',1],syn:['#c77dce',1],fat:['#f2cf5b',1],ctx:['#d9d0bd',1],app:['#ffd166',1],axis:['#ffd166',1]},
 moveBone:'femur',moveWith:['cartF','axNeck'],movePivot:[0,0,0],MOVES,
 MK:[['part','অংশ বা ligament'],['elev','উঁচু অংশ'],['joint','জোড়া'],['groove','খাঁজ বা গর্ত'],['surf','পৃষ্ঠ'],['open','bursa বা ফাঁক'],['art','artery'],['node','nerve']],
 modes:{
  parts:{layers:{cart:1},view:['ant',360],card:{t:'জোড়ার হাড়',b:'Multi-axial ball-and-socket synovial joint',d:`Ball = femur-এর head (গোলকের প্রায় ২/৩, fovea বাদে cartilage-এ ঢাকা), socket = hip bone-এর acetabulum (ilium, ischium আর pubis Y-আকার triradiate cartilage-এ মেলে; ১২ বছরের পরে ossify শুরু, ২০ বছরে শেষ)। হাড়ে ট্যাপ করলে অংশের নাম। ${DT('২২৫–২২৬')}`,l:[`এই স্ক্যানে head-এর ব্যাসার্ধ ${cm(MT.headR/10)}, দুই হাড়ের ফাঁক (cartilage-এর জায়গা) প্রায় ${bn(MT.gap)} মিমি`]}},
  lig:{layers:{cap:1,caplig:1,lab:1},markers:true,view:['ant',360],card:{t:'Capsule আর ligament',b:'Ilio-femoral (Y) · pubo-femoral · ischio-femoral',d:`সামনে থেকে উল্টো Y (ilio-femoral) আর নিচে pubo-femoral; পেছন থেকে ischio-femoral। সব ligament প্যাঁচানো: extension-এ টানটান, flexion-এ ঢিলা। Capsule-এ দুইবার ট্যাপ করলে সরে, ভেতরের labrum দেখা যায়। ${DT('২২৬–২২৮')}`,l:[SCH]}},
  inside:{layers:{lab:1,lig:1,fat:1,cart:1},hideBone:['femur'],markers:true,view:['acet',300],card:{t:'Socket-এর ভেতরে',b:'Head সরিয়ে acetabulum (Datta Fig. 25.6-এর মতো)',d:`অর্ধচন্দ্র lunate surface, মাঝে fat-ভরা fossa, কিনারায় labrum, notch-এর ওপর transverse ligament, notch থেকে ligament of head। ${DT('২২৬–২২৮')}`,l:[SCH]}},
  cut:{layers:{cap:1,caplig:1,lab:1,lig:1,fat:1,cart:1,syn:1},clipLayers:['cap','caplig','lab','lig','fat','cart','syn'],cuts:['cor'],markers:true,view:[MT.cutV,250],card:{t:'Section',b:'Neck-এর অক্ষ বরাবর কাটা (Datta Fig. 25.1-এর মতো)',d:`কাটা মুখে: cartilage (নীলচে), labrum-এর ত্রিকোণ, fossa-র fat, ligament of head, capsule আর তার ভেতরে synovial membrane, neck ঘিরে zona orbicularis। Slider দিয়ে কাটার জায়গা বদলান। ${DT('২২৬–২২৮')}`,l:[SCH]}},
  move:{move:true,paint:'reg',layers:{cart:1,lab:1,axis:1},card:{t:'নড়াচড়া'}},
  rel:{layers:{muscle:1,cap:1,caplig:1,nerve:1,artery:1,vein:1,vert:1,organ:1},markers:true,view:['ant',420],card:{t:'চারপাশের গঠন',b:'সামনে · পেছনে · উপরে · নিচে',d:`<b>সামনে:</b> pectineus-এর বাইরের অংশ, psoas major, iliacus, rectus femoris-এর straight head; iliacus আর psoas-এর খাঁজে femoral nerve, psoas tendon-এর সামনে femoral artery, pectineus-এর সামনে femoral vein।<br><b>পেছনে:</b> piriformis, obturator externus ও internus, gemelli, quadratus femoris, gluteus maximus; piriformis-এর উপরে superior gluteal vessels ও nerve; নিচে sciatic, posterior femoral cutaneous, nerve to quadratus femoris, inferior gluteal vessels ও nerve।<br><b>উপরে:</b> rectus femoris-এর reflected head (ভেতরে), gluteus minimus (বাইরে)। <b>নিচে:</b> pectineus আর obturator externus। Muscle-এ দুইবার ট্যাপ করলে সরে। ${DT('২২৯–২৩০')}`,l:['Muscle স্ক্যান থেকে; nerve আর নালী স্কিম্যাটিক']}},
  blood:{layers:{artery:1,vein:1,lab:1,lig:1,cart:1,vert:1},markers:true,view:['ant',460,[0,40,0]],card:{t:'রক্ত সরবরাহ',b:'Medial ও lateral circumflex femoral · obturator · superior ও inferior gluteal',d:`Intra-capsular neck আর head তিন উৎস থেকে: (১) obturator-এর acetabular শাখা notch দিয়ে ঢুকে ligamentum teres ধরে medial epiphyseal artery; (২) medial circumflex femoral-এর শাখা capsule ফুঁড়ে retinacular fibre-এর নিচে neck-এর উপরে, শেষে lateral epiphyseal artery (প্রধান); (৩) medial circumflex-এর শাখা neck-এর নিচ-ভেতরে, head-এর metaphyseal অংশে। Epiphyseal cartilage মিলিয়ে গেলে diaphysis-এর নালীর সাথেও যোগ হয়। Capsule সরানো আছে, তাই ভেতরের নালী দেখা যায়। প্রতিটা artery aorta থেকে টানা। ${DT('২৩০')}`,l:['Aorta, iliac স্ক্যান থেকে; thigh-এর নালী স্কিম্যাটিক']}},
  nerve:{layers:{nerve:1,cap:1,caplig:1,vert:1},markers:true,view:['ant',460,[0,40,0]],card:{t:'Nerve supply',b:'Femoral · obturator · nerve to quadratus femoris · superior gluteal · (sciatic)',d:`Femoral nerve (nerve to rectus femoris দিয়ে), obturator nerve-এর anterior division, থাকলে accessory obturator, nerve to quadratus femoris, কখনো sciatic-এর twig, আর superior gluteal nerve। Infero-medial capsule abductor-রা টানটান করে; সেখানে obturator nerve (adductor-দেরও nerve), ফলে capsule সুরক্ষিত।<br><b>Spinal segment:</b> L2–L5। L2, L3 = flexion, adduction, medial rotation; L4, L5 = extension, abduction, lateral rotation। ${DT('২৩০–২৩১')}`,l:['সব nerve স্কিম্যাটিক']}},
  applied:{layers:{app:1,vert:1},markers:true,view:['ant',560,[0,20,0]],card:{t:'ক্লিনিকে যা মাপে',b:"Nelaton's line · Bryant's line · Shenton's line",d:`Hip জোড়া গভীরে, মোটা muscle-এ ঘেরা, তাই হাড়ের বিন্দু দিয়ে রেখা টেনে বিকৃতি খোঁজা হয়। হলুদ রেখা, সবুজ রেখা আর গোলাপি বাঁকে ট্যাপ করুন। ${DT('২৩১–২৩২')}`,l:['সব রেখা এই স্ক্যানের মাপা বিন্দু থেকে']}},
  quiz:{layers:{cap:1,caplig:1,lab:1}}
 },
 cuts:{cor:{t:'Neck-এর অক্ষ বরাবর',n:MT.cutV.map(x=>-x),o:0}},
 relAsMarkers:true,
 relLabels:Object.keys(MUSN).map(k=>[k,MUSN[k],'rel','part']).concat([['inglig','Inguinal ligament','rel','part']]),
 relLegend:[],
 partLabel:'অংশ'
};
B.lmInfo=id=>{const o=LMS[id];if(o)return {inf:o,lab:o.t,kind:'lm',type:o.type,quiz:o.show&&o.show.length>0,quizName:o.t,show:o.show};
 const s=STR[id]||{t:id};return {inf:s,lab:s.t,kind:'lm',type:id[0]==='a'?'art':id[0]==='n'?'node':id[0]==='v'?'ven':'part',quiz:false,quizName:s.t,show:tubeShow(id)}};
window.BONE=B;
}
