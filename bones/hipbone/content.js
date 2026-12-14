/* hip bone-এর লেখা ও কনফিগারেশন। লেখার রেফারেন্স: A.K. Datta, Essentials of Human Anatomy, Superior & Inferior Extremities, পৃ. ১৩০–১৩৮।
   REG নম্বর pipeline/lowerlimb.py-র hipbone() MUS-এর সাথে মেলে; 8 = জোড়ার তল। */
{
const D=window.DATA;
const SCAN='স্ক্যান থেকে নেওয়া',SCH='স্কিম্যাটিক: স্ক্যানে নেই, বইয়ের বর্ণনা অনুযায়ী মাপা landmark-এর পাশে বসানো',ZN='muscle যেখানে হাড় ছোঁয়, বইয়ে বলা এলাকার ভেতরে';
const DT=p=>`Datta, পৃ. ${p}`;
const PARTS={
 1:{c:'#d9c48f',t:'Ilium',b:'ilium',d:`উপরের চওড়া পাত; dorsal অংশ। দুই প্রান্ত (উপরে iliac crest), তিন border (anterior, posterior, medial), তিন পৃষ্ঠ (iliac fossa, sacro-pelvic, gluteal)। Acetabulum-এর উপরের প্রায় ২/৫। এখান থেকে ওঠা muscle (gluteal, TFL) limb plexus-এর dorsal division থেকে nerve পায়। ${DT('১৩০–১৩১, ১৩৮')}`},
 2:{c:'#8fbf73',t:'Ischium',b:'ischium',d:`Body আর ramus; নিচে-পেছনে। Body-র তিন border (anterior, lateral, posterior) আর তিন পৃষ্ঠ (femoral, dorsal, pelvic); নিচে ischial tuberosity। Acetabulum-এর নিচের প্রায় ২/৫। ${DT('১৩৫')}`},
 3:{c:'#5fb8a8',t:'Pubis',b:'pubis',d:`Body আর superior ও inferior ramus; সামনে-ভেতরে। Acetabulum-এর সামনের প্রায় ১/৫। Adductor-রা এখান থেকে ওঠে, obturator nerve (ventral division) থেকে nerve পায়। ${DT('১৩৬–১৩৮')}`},
 4:{c:'#6fa8dc',t:'Acetabulum',b:'acetabulum',d:`তিন অংশ যেখানে মেলে সেই কাপের মতো গর্ত; femur-এর head-এর সাথে hip joint। শুরুতে Y আকারের triradiate cartilage তিন অংশকে আলাদা রাখে, বয়ঃসন্ধিতে হাড়ে বদলায়। ${DT('১৩১, ১৩৮')}`}
};
const REG={
 1:{c:'#b5473a',k:'gmax',t:'Gluteus maximus',b:'gluteus maximus',w:'Posterior gluteal line-এর পেছনের অংশের উপরের দিক, আর crest-এর dorsal অংশের বাইরের পৃষ্ঠ',d:`নিচের অংশে sacro-tuberous ligament লাগে। Inferior gluteal nerve। ${DT('১৩১, ১৩৪')}`},
 2:{c:'#e07a5f',k:'gmed',t:'Gluteus medius',b:'gluteus medius',w:'Posterior আর anterior gluteal line-এর মাঝখান',d:`Superior gluteal nerve। ${DT('১৩৪')}`},
 3:{c:'#f2a541',k:'gmin',t:'Gluteus minimus',b:'gluteus minimus',w:'Anterior আর inferior gluteal line-এর মাঝখান (পুরোটাই এর)',d:`Superior gluteal nerve। ${DT('১৩৫')}`},
 4:{c:'#c9a227',k:'tfl',t:'Tensor fasciae latae',b:'TFL',w:'ASIS থেকে iliac tubercle পর্যন্ত crest-এর outer lip',d:`Superior gluteal nerve (dorsal division)। ${DT('১৩১, ১৩৮')}`},
 5:{c:'#5fae7f',k:'sart',t:'Sartorius',b:'sartorius',w:'ASIS আর তার নিচের খাঁজ',d:`Femoral nerve। ${DT('১৩১, ১৪৯')}`},
 6:{c:'#3a6ea5',k:'rf',t:'Rectus femoris',b:'rectus femoris',w:'Straight head: AIIS-এর উপরের অংশ; reflected head: acetabulum-এর উপরের কিনারার উপরে',d:`AIIS-এর নিচের অংশে ilio-femoral ligament-এর stem। ${DT('১৩২, ১৩৫')}`},
 7:{c:'#7aa6d6',k:'abd',t:'External oblique',b:'external oblique',w:'Crest-এর ventral অংশের outer lip, সামনের ২/৩',d:`পেছনে latissimus dorsi-র সাথে ফাঁক রেখে: lumbar triangle-এর base। ${DT('১৩০')}`},
 8:{c:'#4c8fd6',k:'abd',t:'Internal oblique',b:'internal oblique',w:'Crest-এর ventral অংশের intermediate area পুরোটা',d:DT('১৩১')},
 9:{c:'#8e6cc0',k:'abd',t:'Transversus abdominis',b:'transversus abdominis',w:'Crest-এর inner lip, সামনের ২/৩',d:DT('১৩১')},
 10:{c:'#a87bd1',k:'ql',t:'Quadratus lumborum',b:'quadratus lumborum',w:'Inner lip-এর পেছনের ১/৩',d:`Thoraco-lumbar fascia-র anterior আর middle স্তরের মাঝে। ${DT('১৩১')}`},
 11:{c:'#c77dce',k:'ld',t:'Latissimus dorsi',b:'latissimus dorsi',w:'Outer lip-এর পেছনের অংশ (external oblique-এর পেছনে)',d:DT('১৩০')},
 12:{c:'#6d597a',k:'es',t:'Erector spinae',b:'erector spinae',w:'Crest-এর dorsal অংশের ভেতরের খসখসে পৃষ্ঠ',d:`মাঝের ridge-এ thoraco-lumbar fascia-র posterior স্তর। ${DT('১৩১')}`},
 13:{c:'#9bc53d',k:'iliacus',t:'Iliacus',b:'iliacus',w:'Iliac fossa-র উপরের ২/৩',d:`নিচের অংশ থেকে iliac শাখার নালী muscle-কে আলাদা রাখে। Fascia iliaca-র নিচে iliacus আর psoas-এর মাঝের খাঁজে femoral nerve। ${DT('১৩৩')}`},
 14:{c:'#edae49',k:'pir',t:'Piriformis',b:'piriformis',w:'Greater sciatic notch-এর উপরের border আর pre-auricular sulcus-এর সামনে',d:`অল্প কিছু fibre; muscle-টা মূলত sacrum থেকে ওঠে। Greater sciatic foramen-এর মধ্য দিয়ে বেরোয়। ${DT('১৩২, ১৩৪')}`},
 15:{c:'#1c8fa0',k:'oi',t:'Obturator internus',b:'obturator internus',w:'Pelvic পৃষ্ঠ: obturator foramen ঘিরে, ischium-এর উপরে আর ilium-এর pre-auricular sulcus পর্যন্ত',d:`পুরো origin-এর আকার pancreas-এর মতো; obturator membrane-এর ভেতরের পৃষ্ঠও (canal বাদে)। Tendon lesser sciatic foramen-এ সমকোণে বাঁক নেয়। ${DT('১৩৫–১৩৬')}`},
 16:{c:'#2a9d8f',k:'oe',t:'Obturator externus',b:'obturator externus',w:'বাইরের পৃষ্ঠে obturator foramen ঘিরে',d:`Pubis-এর body আর ischio-pubic ramus-এর বাইরের পৃষ্ঠ। ${DT('১৩৫–১৩৭')}`},
 17:{c:'#f28482',k:'gem',t:'Gemellus superior',b:'gemellus superior',w:'Ischial spine-এর গোড়ার dorsal পৃষ্ঠ',d:DT('১৩৫')},
 18:{c:'#f5cac3',k:'gem',t:'Gemellus inferior',b:'gemellus inferior',w:'Lesser sciatic notch-এর নিচের প্রান্ত',d:DT('১৩৫')},
 19:{c:'#d1495b',k:'qf',t:'Quadratus femoris',b:'quadratus femoris',w:'Ischial tuberosity-র lateral border বরাবর',d:DT('১৩৫')},
 20:{c:'#3d405b',k:'ham',t:'Semimembranosus',b:'semimembranosus',w:'Tuberosity-র উপরের চতুর্ভুজ অংশের উপরে-বাইরের ভাগ',d:`Oblique ridge এটাকে নিচে-ভেতরের ভাগ থেকে আলাদা করে। Sciatic nerve-এর tibial অংশ। ${DT('১৩৫, ১৩৮')}`},
 21:{c:'#5f7f9e',k:'ham',t:'Semitendinosus ও biceps femoris (long head)',b:'hamstring-এর common origin',w:'Tuberosity-র উপরের অংশের নিচে-ভেতরের ভাগ',d:`দুটোর একসাথে origin। ${DT('১৩৫')}`},
 22:{c:'#81b29a',k:'am',t:'Adductor magnus',b:'adductor magnus',w:'Tuberosity-র নিচের ত্রিভুজের বাইরের ভাগ (hamstring অংশ) আর ischio-pubic ramus (adductor অংশ)',d:`Tuberosity-র নিচের ভেতরের ভাগ চর্বি-fibrous টিস্যুতে ঢাকা, বসলে এখানেই ভার পড়ে। ${DT('১৩৫–১৩৬')}`},
 23:{c:'#f4a261',k:'al',t:'Adductor longus',b:'adductor longus',w:'Pubic crest আর symphysial পৃষ্ঠের কোণের খাঁজ থেকে গোল tendon',d:DT('১৩৭')},
 24:{c:'#e9c46a',k:'ab',t:'Adductor brevis',b:'adductor brevis',w:'Pubis-এর body আর inferior ramus-এর বাইরের পৃষ্ঠ',d:DT('১৩৬–১৩৭')},
 25:{c:'#e76f51',k:'gr',t:'Gracilis',b:'gracilis',w:'Body-র সামনের পৃষ্ঠ আর ischio-pubic ramus-এর নিচের অংশ',d:`Obturator nerve। ${DT('১৩৬–১৩৭, ১৪৯')}`},
 26:{c:'#264653',k:'pect',t:'Pectineus',b:'pectineus',w:'Pecten pubis-এর বাইরের অংশ আর pectineal পৃষ্ঠের উপরের অংশ',d:DT('১৩৭')},
 27:{c:'#8d99ae',k:'ra',t:'Rectus abdominis ও pyramidalis',b:'rectus abdominis',w:'Pubic crest',d:`Rectus-এর lateral head আর তার সামনে pyramidalis (থাকলে)। ${DT('১৩৭')}`},
 28:{c:'#457b9d',k:'la',t:'Levator ani (সামনের fibre)',b:'levator ani',w:'Pubis-এর pelvic পৃষ্ঠের মাঝখান',d:DT('১৩৭')},
 29:{c:'#a8dadc',k:'la',t:'Coccygeus',b:'coccygeus',w:'Ischial spine-এর pelvic পৃষ্ঠ',d:`সাথে levator ani-র পেছনের fibre। এর পাশে ureter-এর pelvic অংশ। ${DT('১৩৫')}`},
 8:{c:'#8fd3d6',lm:1,t:'জোড়ার তল',b:'Articular surface',w:'Lunate surface, auricular surface, symphysial surface',d:'Hip joint, sacro-iliac joint আর pubic symphysis।'}
};
const MUS_REG={gmax:1,gmed:2,gmin:3,tfl:4,sart:5,rf:6,abd:7,ql:10,ld:11,es:12,iliacus:13,pir:14,oi:15,oe:16,gem:17,qf:19,ham:20,am:22,al:23,ab:24,gr:25,pect:26,ra:27,la:28};
const STR={
 supGlutN:{t:'Superior gluteal nerve',b:'superior gluteal nerve',d:`Greater sciatic foramen দিয়ে piriformis-এর উপরে বেরোয়; gluteus medius, minimus আর TFL-কে nerve দেয়। ${DT('১৩২, ১৩৮')}`,l:[SCH]},
 supGlutA:{t:'Superior gluteal artery',b:'superior gluteal artery',d:`Nerve-এর সাথে piriformis-এর উপরে। ${DT('১৩২')}`,l:[SCH]},
 sciatic:{t:'Sciatic nerve',b:'sciatic nerve',d:`Piriformis-এর নিচে বেরোনো আটটা গঠনের সবচেয়ে বাইরেরটা; ischium-এর dorsal পৃষ্ঠের উপরের অংশ সরাসরি ছোঁয়। ${DT('১৩২, ১৩৫')}`,l:[SCH]},
 pudN:{t:'Pudendal nerve',b:'pudendal nerve',d:`Piriformis-এর নিচের সবচেয়ে ভেতরের গঠন; ischial spine-এর dorsal পৃষ্ঠে একটু থেকে lesser sciatic foramen দিয়ে সামনে, pudendal canal (Alcock)-এ। ${DT('১৩২, ১৩৫–১৩৬')}`,l:[SCH]},
 intPudA:{t:'Internal pudendal artery',b:'internal pudendal artery',d:`Pudendal nerve-এর বাইরে, spine পার হয়ে lesser sciatic foramen দিয়ে pudendal canal-এ। ${DT('১৩২, ১৩৫')}`,l:[SCH]},
 obtN:{t:'Obturator nerve',b:'obturator nerve',d:`Obturator canal দিয়ে (উপর থেকে নিচে nerve, artery, vein) thigh-এ; adductor-দের nerve। ${DT('১৩৭')}`,l:[SCH]},
 obtA:{t:'Obturator artery',b:'obturator artery',d:`Nerve-এর নিচে obturator canal দিয়ে। এর acetabular শাখা acetabular notch দিয়ে ঢোকে। ${DT('১৩৭–১৩৮')}`,l:[SCH]},
 lfcn:{t:'Lateral femoral cutaneous nerve',b:'lateral femoral cutaneous nerve',d:`Iliacus-এর সামনে দিয়ে তির্যকভাবে, ASIS আর AIIS-এর মাঝের খাঁজে inguinal ligament-এর নিচ দিয়ে thigh-এ। এখানে চাপ পড়লে meralgia paraesthetica। ${DT('১৩২–১৩৩, ১৫৮')}`,l:[SCH]},
 femN:{t:'Femoral nerve',b:'femoral nerve',d:`Fascia iliaca-র নিচে iliacus আর psoas major-এর মাঝের খাঁজে। ${DT('১৩৩')}`,l:[SCH]},
 crestL:{t:'Iliac crest',b:'iliac crest',d:`ASIS থেকে PSIS পর্যন্ত উপরে উত্তল border; মাপা পথ (এই স্ক্যানে প্রায় ${(D.meta.crestLen/10).toFixed(1)} সেমি)। ${DT('১৩০')}`,l:[SCAN]},
 lineaT:{t:'Linea terminalis',b:'linea terminalis',d:`Arcuate line + pecten pubis + pubic crest; pelvic inlet-এর পাশের সীমা। স্ক্যানের মেশের উপর দিয়ে auricular surface-এর সামনের প্রান্ত থেকে pubic tubercle পর্যন্ত মাপা পথ। ${DT('১৩২')}`,l:[SCAN]},
 sacrum:{t:'Sacrum',b:'sacrum',d:'Auricular surface-এর সাথে sacro-iliac joint।',l:[SCAN]},
 femur:{t:'Femur',b:'femur',d:'Head acetabulum-এ: hip joint।',l:[SCAN]},
 hipL:{t:'বাম hip bone',b:'বাম hip bone',d:'Symphysial surface-এ pubic symphysis।',l:[SCAN]},
 l5:{t:'5th lumbar vertebra',b:'L5',d:'Ilio-lumbar ligament iliac crest-এর পেছনের অংশে লাগে।',l:[SCAN]},
 inglig:{t:'Inguinal ligament',b:'inguinal ligament',d:`ASIS থেকে pubic tubercle। ${DT('১৩১, ১৩৭')}`,l:[SCAN]}
};
const L=(t,b,d,type,show,l)=>({t,b,d,type,show:show||'lm',l});
const LMS={
 asis:L('Anterior superior iliac spine (ASIS)','ASIS',`Crest-এর সামনের প্রান্ত, চামড়ার নিচে হাত দিয়ে পাওয়া যায়। Inguinal ligament-এর lateral প্রান্ত আর sartorius। ASIS আর symphysis-এর উপরের প্রান্ত একই coronal তলে। ${DT('১৩১, ১৩৮')}`,'elev'),
 aiis:L('Anterior inferior iliac spine (AIIS)','AIIS',`Anterior border-এ, acetabulum-এর উপরের কিনারার ঠিক উপরে। উপরে rectus femoris-এর straight head, নিচে ilio-femoral ligament-এর stem। ASIS আর AIIS-এর মাঝের খাঁজ দিয়ে lateral femoral cutaneous nerve। ${DT('১৩২')}`,'elev',['lm','att']),
 psis:L('Posterior superior iliac spine (PSIS)','PSIS',`Crest-এর পেছনের প্রান্ত; চামড়ায় একটা টোল। দুই PSIS-এর সংযোগরেখা S2-এর spine দিয়ে যায়: subarachnoid space-এর নিচের শেষ। ${DT('১৩১')}`,'elev'),
 pisis:L('Posterior inferior iliac spine','PIIS',`PSIS-এর নিচে, খসখসে posterior border-এর শেষে; greater sciatic notch-এর ঠিক উপরে। Sacro-tuberous ligament-এর উপরের প্রান্ত। ${DT('১৩২')}`,'elev'),
 summit:L('Iliac crest-এর সবচেয়ে উঁচু বিন্দু','crest-এর চূড়া',`ASIS আর PSIS-এর মাঝখানের একটু পেছনে। দুই পাশের চূড়া যোগ করলে supra-cristal plane: L4-এর spine-এর নিচের border। ${DT('১৩১')}`,'elev'),
 tubercle:L('Tubercle of iliac crest','iliac tubercle',`Outer lip-এ ASIS থেকে প্রায় ৫ সেমি পেছনে। এখান থেকে ischial tuberosity-র নিচের বিন্দু পর্যন্ত খাড়া রেখা acetabulum-এর কেন্দ্র দিয়ে যায়। ${DT('১৩০, ১৩৮')}`,'elev'),
 gsn:L('Greater sciatic notch','greater sciatic notch',`Posterior border-এর গভীর খাঁজ; ischial spine পর্যন্ত। Sacro-tuberous আর sacro-spinous ligament মিলে greater sciatic foramen: piriformis, উপরে superior gluteal vessels ও nerve, নিচে আটটা গঠন (বাইরে থেকে ভেতরে: sciatic nerve, nerve to quadratus femoris, posterior femoral cutaneous nerve, inferior gluteal nerve, inferior gluteal vessels, nerve to obturator internus, internal pudendal vessels, pudendal nerve)। ${DT('১৩২')}`,'groove',['lm','rel']),
 spine:L('Ischial spine','ischial spine',`Posterior border-এর ত্রিকোণ উঁচু অংশ, পেছনে-ভেতরে মুখ করা। ডগায় sacro-spinous ligament; pelvic পৃষ্ঠে levator ani (পেছনের fibre) আর coccygeus; dorsal পৃষ্ঠ পার হয় (বাইরে থেকে ভেতরে) nerve to obturator internus, internal pudendal artery, pudendal nerve। ${DT('১৩৫')}`,'elev',['lm','rel']),
 lsn:L('Lesser sciatic notch','lesser sciatic notch',`Spine থেকে tuberosity পর্যন্ত; lesser sciatic foramen দিয়ে obturator internus-এর tendon, তার nerve, internal pudendal vessels আর pudendal nerve। Fibro-cartilage আর bursa ঘষা কমায়। ${DT('১৩৫')}`,'groove',['lm','rel']),
 ischTub:L('Ischial tuberosity','ischial tuberosity',`খসখসে, সবচেয়ে নিচের অংশ। Transverse ridge উপরের চতুর্ভুজ (semimembranosus; semitendinosus + biceps long head) আর নিচের ত্রিভুজ (বাইরে adductor magnus; ভেতরে বসার ভার) ভাগে। ${DT('১৩৫')}`,'elev',['lm','att']),
 pubTub:L('Pubic tubercle','pubic tubercle',`Pubic crest-এর বাইরের প্রান্ত সামনে উঁচু। Inguinal ligament-এর medial প্রান্ত, lacunar ligament-এর apex ইত্যাদি। Inguinal hernia এর উপরে-ভেতরে, femoral hernia নিচে-বাইরে। Greater trochanter-এর ডগা আর femur-এর head-এর কেন্দ্রের সাথে একই অনুভূমিক তলে। ${DT('১৩৭, ১৩৯')}`,'elev'),
 pubCrest:L('Pubic crest','pubic crest',`Body-র মোটা উপরের border। সামনে থেকে পেছনে: fascia lata, rectus sheath-এর সামনের দেয়াল, rectus abdominis-এর lateral head ও pyramidalis, conjoint tendon, fascia transversalis। ${DT('১৩৭')}`,'surf',['lm','att']),
 symph:L('Symphysial surface','symphysial surface',`Hyaline cartilage-এ ঢাকা; অন্য পাশের হাড়ের সাথে fibro-cartilaginous disc দিয়ে pubic symphysis (secondary cartilaginous joint): femur-এর head-এর ভেতরমুখী ধাক্কা শোষণ করে। নিচে-সামনে-ভেতরে মুখ করা। ${DT('১৩৭–১৩৮')}`,'joint',['lm','joint']),
 pecten:L('Pecten pubis (pectineal line)','pecten pubis',`Superior ramus-এর posterior border; arcuate line-এর সাথে মিলে যায়। Medial অংশে lacunar ligament, conjoint tendon ইত্যাদি; lateral অংশে pectineal ligament (Cooper) আর pectineus। ${DT('১৩৭')}`,'surf',['lm','att']),
 ipEmin:L('Ilio-pubic eminence','ilio-pubic eminence',`Ilium আর superior ramus of pubis-এর জোড়া; psoas minor (থাকলে) লাগে। ${DT('১৩২, ১৩৭')}`,'elev'),
 arcuate:L('Arcuate line','arcuate line',`Medial border-এর সামনের ১/৩, গোলাকার; pecten-এর সাথে মিলে linea terminalis। এটা পার হয়ে lesser pelvis-এ ঢোকে (পেছন থেকে সামনে): internal iliac vessels, ureter, ovarian vessels, vas deferens / round ligament, obliterated umbilical artery। দাঁড়ালে ভার sacro-iliac joint থেকে এই রেখা ধরে acetabulum-এ যায়। ${DT('১৩২–১৩৩, ১৩৮')}`,'surf'),
 obtForamen:L('Obturator foramen','obturator foramen',`পুরুষে ডিম্বাকার ও বড়, মহিলায় ত্রিকোণ ও ছোট। Obturator membrane কিনারায় লাগে, শুধু উপরে obturator canal-এর ফাঁক রেখে। ${DT('১৩৭')}`,'part'),
 obtGroove:L('Obturator groove (obturator canal)','obturator groove',`Superior ramus-এর obturator পৃষ্ঠের খাঁজ; নিচে membrane-এর মুক্ত কিনারা। উপর থেকে নিচে: obturator nerve, artery, vein। ${DT('১৩৭')}`,'groove',['lm','rel']),
 ramus:L('Ischio-pubic ramus','ischio-pubic ramus',`Ischium-এর ramus আর pubis-এর inferior ramus, ৭–৮ বছরে জোড়া লাগে। বাইরের পৃষ্ঠে নিচ থেকে উপরে gracilis, adductor brevis, adductor magnus, obturator externus; ভেতরের পৃষ্ঠে perineum-এর গঠন (crus penis, ischio-cavernosus ইত্যাদি)। নিচের border subpubic angle-এর বাইরের সীমা, পুরুষে বেশি উল্টানো। ${DT('১৩৬')}`,'part',['lm','att']),
 aur:L('Auricular surface','auricular surface',`কানের মতো আকারের articular পৃষ্ঠ; sacrum-এর সাথে plane synovial sacro-iliac joint। শরীরের ভার এখান দিয়ে নিচে যায়, তাই নড়াচড়া কম, শক্ত ligament। ${DT('১৩৩–১৩৪')}`,'joint',['lm','joint']),
 ilTub:L('Iliac tuberosity','iliac tuberosity',`Auricular surface-এর পেছনে খসখসে উঁচু অংশ। পেছন থেকে সামনে: ilio-lumbar, dorsal sacro-iliac, interosseous sacro-iliac ligament (শরীরের সবচেয়ে শক্ত ligament-এর একটি)। ${DT('১৩৪')}`,'elev'),
 preaur:L('Pre-auricular sulcus','pre-auricular sulcus',`Auricular surface-এর ঠিক সামনে; ventral sacro-iliac ligament লাগে। সন্তান প্রসব করা মহিলায় বেশি স্পষ্ট। ${DT('১৩৪')}`,'groove'),
 ilFossa:L('Iliac fossa','iliac fossa',`ভেতরের অগভীর অবতল পৃষ্ঠ; উপরের ২/৩-এ iliacus, ভেতরে psoas major। ডান পাশে caecum ও appendix, বাম পাশে descending colon। ${DT('১৩৩')}`,'surf',['lm','att']),
 acet:L('Acetabular fossa','acetabular fossa',`Lunate surface-এর নিচের non-articular মেঝে; চর্বির প্যাডে ভরা, synovial membrane-এ ঢাকা (intracapsular কিন্তু extrasynovial)। ${DT('১৩৮')}`,'groove',['lm','joint']),
 acetNotch:L('Acetabular notch','acetabular notch',`নিচের কিনারার ফাঁক; transverse acetabular ligament আর ligamentum teres লাগে। ফাঁক দিয়ে obturator আর medial circumflex femoral vessels-এর acetabular শাখা। ${DT('১৩৮')}`,'groove',['lm','joint']),
 lunate:L('Lunate surface','lunate surface',`ঘোড়ার নালের মতো articular পৃষ্ঠ, কিনারা ঘিরে; femur-এর head-এর সাথে। কিনারায় acetabular labrum। ${DT('১৩৮')}`,'joint',['lm','joint']),
 postGL:L('Posterior gluteal line','posterior gluteal line',`Greater sciatic notch-এর উপরের কিনারা থেকে crest-এর dorsal অংশে; পেছনে gluteus maximus, সামনে medius। এখানে gluteus maximus আর medius-এর ছোঁয়ার সীমানা থেকে মাপা। ${DT('১৩৪')}`,'surf',['lm','att']),
 antGL:L('Anterior gluteal line','anterior gluteal line',`Iliac tubercle-এর কাছে crest-এ মেশে; উপরে medius, নিচে minimus। এখানে দুই muscle-এর ছোঁয়ার সীমানা থেকে মাপা। ${DT('১৩৪')}`,'surf',['lm','att']),
 infGL:L('Inferior gluteal line','inferior gluteal line',`AIIS-এর উপরের প্রান্তে মেশে; উপরে minimus, নিচে acetabulum-এর কিনারা পর্যন্ত rectus femoris-এর reflected head। ${DT('১৩৪–১৩৫')}`,'surf',['lm','att'])
};
const VIEWS={ant:[0,0,1],post:[0,0,-1],lat:[-1,0,.0001],med:[1,0,.0001],sup:[0,1,.05],inf:[0,-1,.05]};
const B={
 id:'hipbone',PARTS,REG,MUS_REG,STR,views:VIEWS,target:[0,0,0],dist:560,
 modes:{
  parts:{layers:{},view:['lat',560],card:{t:'অংশগুলো',b:'Ilium · ischium · pubis · acetabulum',d:`তিন অংশ acetabulum-এ মেলে; বয়ঃসন্ধির পরে হাড়ে জুড়ে যায়। প্রাপ্তবয়স্কের হাড়ে সীমানা দেখা যায় না, তাই এখানে সীমানা মাপা landmark (acetabulum-এর কেন্দ্র, ilio-pubic eminence, greater sciatic notch, ischio-pubic ramus) দিয়ে আন্দাজ করা। ${DT('১৩০–১৩১')}`}},
  lm:{layers:{},view:['lat',560],card:{t:'মার্কে ট্যাপ করুন',b:'anatomical পয়েন্ট',d:'বাইরে থেকে gluteal পৃষ্ঠ আর acetabulum, ভেতর থেকে iliac fossa, auricular surface আর linea terminalis। ঘুরিয়ে দেখুন: শুধু যে পাশ দেখছেন সেই পাশের মার্ক আসবে।'}},
  att:{layers:{},view:['lat',560],card:{t:'কোন muscle কোথায় লাগে',b:'gluteal পৃষ্ঠ · crest · tuberosity · pubis',d:`Gluteal পৃষ্ঠের তিন রেখা চার এলাকা ভাগ করে (maximus, medius, minimus, rectus femoris-এর reflected head)। Ilium-এর muscle dorsal division, pubis-ischium-এর muscle ventral division থেকে nerve পায়। ${DT('১৩৪–১৩৮')}`}},
  rel:{layers:{nerve:1,artery:1},view:['post',560],card:{t:'হাড়ের পাশের nerve ও নালী',b:'Greater ও lesser sciatic foramen · obturator canal',d:`Piriformis-এর উপরে superior gluteal, নিচে sciatic আর pudendal; pudendal spine ঘুরে lesser foramen দিয়ে সামনে; obturator nerve canal দিয়ে thigh-এ। সব স্কিম্যাটিক। ${DT('১৩২–১৩৭')}`}},
  joint:{layers:{vert:1,organ:1},view:['ant',720],viewDist:720,card:{t:'জোড়াগুলো',b:'Hip · sacro-iliac · pubic symphysis',d:`Acetabulum-এ femur-এর head (hip joint), auricular surface-এ sacrum, symphysial surface-এ অন্য পাশের hip bone। ${DT('১৩৩–১৩৮')}`}},
  side:{layers:{}},quiz:{layers:{}}
 },
 relLegend:[['sciatic','#f2c230'],['supGlutN','#f2c230'],['pudN','#f2c230'],['obtN','#f2c230'],['femN','#f2c230'],['lfcn','#f2c230'],['supGlutA','#e0443e'],['intPudA','#e0443e'],['obtA','#e0443e']],
 relAsMarkers:true,
 relLabels:[['sciatic','Sciatic nerve','rel','node'],['supGlutN','Superior gluteal nerve','rel','node'],['pudN','Pudendal nerve','rel','node'],['obtN','Obturator nerve','rel','node'],['femN','Femoral nerve','rel','node'],['lfcn','Lateral femoral cutaneous nerve','rel','node'],['supGlutA','Superior gluteal a.','rel','art'],['intPudA','Internal pudendal a.','rel','art'],['obtA','Obturator a.','rel','art'],
  ['sacrum','Sacrum','joint','part'],['femur','Femur','joint','part'],['hipL','বাম hip bone','joint','part'],['inglig','Inguinal ligament','joint','part'],['crestL','Iliac crest','lm','surf'],['lineaT','Linea terminalis','lm','surf']],
 muscleLabels:[],
 muscleView:r=>[[9,10,12,13,15,28,29].includes(r)?'med':[17,18,19,20,21,22].includes(r)?'post':[23,24,25,26,27].includes(r)?'ant':'lat',560],
 sideRules:['Acetabulum বাইরের দিকে (একটু নিচে-সামনে) মুখ করা','Obturator foramen acetabulum-এর নিচে-সামনে','Iliac crest উপরে, ischial tuberosity সবচেয়ে নিচে','ASIS আর symphysis-এর উপরের প্রান্ত একই coronal তলে '+`(${DT('১৩৮')})`],
 sideView:[-1,0,.0001],sideDist:520,sideHint:'Acetabulum কোন দিকে আর obturator foramen কোথায় দেখুন।'
};
B.lmInfo=id=>{const o=LMS[id];return {inf:o,lab:o.t,kind:'lm',type:o.type,quiz:true,quizName:o.t,show:o.show}};
/*JOINTS*/B.JOINTS={"hip":{"t":"Hip joint","ty":"Synovial · multi-axial ball-and-socket","d":"femur-এর head (গোলকের ২/৩) acetabulum-এর socket-এ; কিনারায় acetabular labrum। Shoulder joint-এর চেয়ে বেশি stable, বিনিময়ে circumduction-এর নড়াচড়া কিছু কম। Datta, পৃ. ১৩৮; joint-এর পুরো বিবরণ Datta, পৃ. ২২৫–২৩২"},"si":{"t":"Sacro-iliac joint","ty":"Synovial · plane","d":"ilium-এর auricular surface আর sacrum-এর lateral mass। শরীরের ভার trunk থেকে lower limb-এ এখান দিয়ে যায়, তাই নড়াচড়া কমিয়ে stability বাড়ানো: শক্ত ligament (interosseous sacro-iliac সবচেয়ে শক্তগুলোর একটি)। Datta, পৃ. ১৩৪"},"symph":{"t":"Pubic symphysis","ty":"Secondary cartilaginous","d":"দুই pubis-এর symphysial surface (hyaline cartilage) মাঝে fibro-cartilaginous interpubic disc। femur-এর head-এর ভেতরমুখী ধাক্কা শোষণ করে (shock-absorber)। Datta, পৃ. ১৩৭"}};/*/JOINTS*/
window.BONE=B;
}
