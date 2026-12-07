/* পায়ের হাড়ের লেখা ও কনফিগারেশন। লেখার রেফারেন্স: A.K. Datta, Essentials of Human Anatomy, Superior & Inferior Extremities, পৃ. ১৫১–১৫৬ (হাড়), ২৪৬–২৪৯ (joint)।
   PARTS নম্বর pipeline/lowerlimb.py-র foot() ids-এর সাথে মেলে: ১–৭ tarsal, ৮–১২ metatarsal, ১৩–২৬ phalanx। REG: muscle; 8 = জোড়ার তল। */
{
const SCAN='স্ক্যান থেকে নেওয়া',SCH='স্কিম্যাটিক: স্ক্যানে নেই, বইয়ের বর্ণনা অনুযায়ী মাপা জায়গায় বসানো',ZN='muscle বা tendon যেখানে হাড় ছোঁয়, বইয়ে বলা হাড়ের উপরে';
const DT=p=>`Datta, পৃ. ${p}`;
const TARSAL={
 talus:{c:'#f2c96b',t:'Talus',b:'talus',d:`পা আর leg-এর যোগসূত্র; calcaneus-এর সামনের ২/৩-এর উপরে বসে। তিন অংশ: head, neck, body। Head সামনে, ভেতরে আর একটু নিচে মুখ করা: সামনে navicular, নিচে sustentaculum tali-র দুই facet, আর তার নিচের অসমর্থিত অংশ spring ligament-এর উপর (talo-calcaneo-navicular joint)। Neck অ-জোড়া; body থেকে সামনে-ভেতরে প্রায় ১৫০° কোণে (নবজাতকে ১৩০°–১৪০°); নিচে sulcus tali, calcaneus-এর খাঁজের সাথে মিলে sinus tarsi (interosseous talo-calcanean ligament)। Body-র উপর আর দুই পাশ tibio-fibular mortise-এ (ankle joint); নিচে তির্যক অবতল facet (subtalar joint); পেছনে FHL-এর খাঁজ, দুই পাশে medial আর posterior tubercle। কোনো muscle লাগে না, সব attachment ligament-এর। চার হাড়ের সাথে তিন joint: supra-talar (ankle), sub-talar আর pre-talar (talo-calcaneo-navicular)। ${DT('১৫১–১৫২')}`},
 calc:{c:'#e07a5f',t:'Calcaneus',b:'calcaneus',d:`সবচেয়ে বড় tarsal; talus-এর নিচে আর পেছনে বেরিয়ে থাকে, সামনে-বাইরে আর একটু উপরে হেলানো। Posterior পৃষ্ঠের মাঝের ১/৩-এ tendo calcaneus আর plantaris। Plantar পৃষ্ঠে তিন tubercle (anterior, posterior-এর medial আর lateral); দাঁড়ালে medial tubercle মাটি ছোঁয়; তিনটার মাঝের ত্রিকোণে long plantar ligament, anterior tubercle-এর সামনের খাঁজে short plantar ligament। উপরের পৃষ্ঠ তিন ভাগ: সামনের ১/৩ খসখসে (bifurcated ligament, inferior extensor retinaculum-এর stem, EDB), মাঝের ১/৩ articular (subtalar), পেছনের ১/৩ fibro-fatty টিস্যু আর bursa। Medial পৃষ্ঠ অবতল, সামনে-উপরে sustentaculum tali। Lateral পৃষ্ঠে peroneal trochlea, তার উপরের খাঁজে PB আর নিচেরটায় PL। সামনে saddle-আকার পৃষ্ঠ (cuboid)। ${DT('১৫২–১৫৩')}`},
 navic:{c:'#81b29a',t:'Navicular',b:'navicular',d:`মাঝের সারিতে, পায়ের ভেতরের কিনারায়। পেছনে অবতল facet (talus-এর head), সামনে তিন ত্রিকোণ facet (তিন cuneiform); বাইরে cuboid-এর সাথে আংশিক facet আর ligament। Medial পৃষ্ঠে খসখসে tuberosity: tibialis posterior-এর প্রধান insertion। Dorsal পৃষ্ঠে dorsal ligament, plantar পৃষ্ঠে spring ligament-এর সামনের প্রান্ত। ${DT('১৫৩–১৫৪')}`},
 cuboid:{c:'#c9b6e8',t:'Cuboid',b:'cuboid',d:`পায়ের বাইরের কিনারায়, প্রায় ঘনকের মতো (lateral পৃষ্ঠ medial-এর চেয়ে সরু)। পেছনে saddle-আকার facet (calcaneus), সামনে ৪র্থ আর ৫ম metatarsal-এর base। Lateral পৃষ্ঠে PL-এর খাঁজ। Medial পৃষ্ঠ lateral cuneiform আর navicular-এর সাথে। Plantar পৃষ্ঠ তির্যক ridge দিয়ে ভাগ: পেছনের ঢালু অংশে short plantar ligament, ridge-এ long plantar ligament, সামনের খাঁজে synovial sheath-এ মোড়া PL-এর tendon (osseo-fibrous tunnel; কখনো sesamoid হাড়)। নিচে-পেছনে calcanean angle, calcaneus-এর সামনের অংশ উপরে হেলিয়ে রাখে। ${DT('১৫২, ১৫৪')}`},
 cun1:{c:'#9fb8e8',t:'Medial cuneiform',b:'medial cuneiform',d:`সবচেয়ে বড় cuneiform; কীলকের কিনারা dorsal দিকে (বাকি দুটোর plantar দিকে)। পেছনে navicular, সামনে ১ম metatarsal। ১ম metatarsal-এর base-এর সাথে নিচে-ভেতরে tibialis anterior, নিচে-বাইরে peroneus longus-এর insertion। ${DT('১৫৪')}`},
 cun2:{c:'#a87bd1',t:'Intermediate cuneiform',b:'intermediate cuneiform',d:`সবচেয়ে ছোট; কিনারা plantar দিকে। সামনের পৃষ্ঠ বাকি দুটোর চেয়ে পেছনে থাকে, তাই ২য় metatarsal-এর base একটা খাঁজে ঢুকে তিন cuneiform-এর সাথেই জোড়ে: ২য় metatarsal আর ২য় আঙুল সবচেয়ে স্থির, পায়ের অক্ষরেখা ২য় আঙুল দিয়ে যায়; আঙুলের abduction-adduction এর সাপেক্ষে বলা হয়। ${DT('১৫৪')}`},
 cun3:{c:'#5fae7f',t:'Lateral cuneiform',b:'lateral cuneiform',d:`কিনারা plantar দিকে। পেছনে navicular, সামনে ৩য় metatarsal, বাইরে cuboid-এর সাথে জোড়া। Cuneiform-রা পরস্পর synovial inter-cuneiform joint দিয়ে জোড়া। ${DT('১৫৪')}`}
};
const MT={
 mt1:{c:'#f4a261',t:'1st metatarsal',b:'১ম metatarsal',d:`সবচেয়ে ছোট আর সবচেয়ে মোটা; shaft base থেকে head-এ সরু হয় না। Head-এর plantar পৃষ্ঠে দুই লম্বা খাঁজ: FHB-এর দুই tendon, তাতে sesamoid হাড়। Base-এ নিচে-ভেতরে tibialis anterior, নিচে-বাইরে peroneus longus। Epiphysis base-এ (বাকিগুলোর head-এ)। ${DT('১৫৪–১৫৫')}`},
 mt2:{c:'#e9c46a',t:'2nd metatarsal',b:'২য় metatarsal',d:`সবচেয়ে লম্বা; base তিন cuneiform-এর খাঁজে আটকানো, তাই সবচেয়ে কম নড়ে। Base-এর plantar পৃষ্ঠে adductor hallucis-এর oblique head (২য়–৪র্থ)। ${DT('১৫৪–১৫৫')}`},
 mt3:{c:'#e9c46a',t:'3rd metatarsal',b:'৩য় metatarsal',d:`Lateral cuneiform-এর সাথে। Shaft-এর plantar পৃষ্ঠের ভেতরের দিকে ১ম plantar interosseous; base-এ oblique head। ${DT('১৫৪–১৫৫')}`},
 mt4:{c:'#e9c46a',t:'4th metatarsal',b:'৪র্থ metatarsal',d:`Cuboid-এর সাথে। ২য় plantar interosseous। ${DT('১৫৪–১৫৫')}`},
 mt5:{c:'#e9c46a',t:'5th metatarsal',b:'৫ম metatarsal',d:`Base-এর বাইরে tuberosity: peroneus brevis-এর insertion; পিঠে peroneus tertius; plantar পৃষ্ঠে flexor digiti minimi brevis-এর origin আর abductor digiti minimi-র খাঁজ। ৩য় plantar interosseous। ${DT('১৫৫')}`}
};
const PH={p:['Proximal','proximal',`Base-এ অবতল facet, metatarsal-এর head-এর সাথে MTP joint; distal প্রান্ত কপিকলের মতো। Base-এ interossei, বুড়ো আঙুলে abductor ও adductor hallucis, FHB, EHB; ৫ম-এ ADM আর FDMB। ${DT('১৫৫–১৫৬')}`],
 m:['Middle','middle',`প্রায় অবশিষ্ট হাড়; দুই প্রান্ত কপিকলের মতো। Base-এর পিঠে EDL-এর মাঝের slip (dorsal expansion); shaft-এর দুই পাশে FDB। ছোট আঙুলে কখনো distal-এর সাথে জোড়া থাকে। ${DT('১৫৫–১৫৬')}`],
 d:['Distal','distal',`ডগার plantar পৃষ্ঠে খসখসে tuberosity (আঙুলের pulp)। Base-এর নিচে FDL (বুড়ো আঙুলে FHL), পিঠে EDL-এর শেষ slip (বুড়ো আঙুলে EHL)। ${DT('১৫৫–১৫৬')}`]};
const TN=['','great toe','2nd toe','3rd toe','4th toe','little toe'],FN=['','বুড়ো আঙুল','২য় আঙুল','৩য় আঙুল','৪র্থ আঙুল','কড়ে আঙুল'];
const ORDER=['talus','calc','navic','cuboid','cun1','cun2','cun3','mt1','mt2','mt3','mt4','mt5','pp1','pp2','pp3','pp4','pp5','mp2','mp3','mp4','mp5','dp1','dp2','dp3','dp4','dp5'];
const PARTS={};
ORDER.forEach((k,i)=>{
 let o=TARSAL[k]||MT[k];
 if(!o){const t=k[0],f=+k[2],x=PH[t];o={c:t==='p'?'#cfd9c4':t==='m'?'#b5c7a6':'#9cb58c',t:`${x[0]} phalanx (${TN[f]})`,b:`${FN[f]}: ${x[1]} phalanx`,d:x[2]}}
 PARTS[i+1]=o;
});
const REG={
 1:{c:'#d1495b',k:'tc',t:'Tendo calcaneus',b:'tendo calcaneus (Achilles)',w:'Calcaneus-এর posterior পৃষ্ঠের মাঝের ১/৩',d:`Gastrocnemius আর soleus-এর মিলিত tendon; plantar flexion-এর প্রধান শক্তি। ${DT('১৫৩, ২৪৬')}`},
 2:{c:'#f2a541',k:'plant',t:'Plantaris',b:'plantaris',w:'Calcaneus-এর posterior পৃষ্ঠের মাঝের ১/৩, tendo calcaneus-এর ভেতরের পাশে',d:DT('১৫৩')},
 3:{c:'#3a6ea5',k:'ta',t:'Tibialis anterior',b:'tibialis anterior',w:'Medial cuneiform আর ১ম metatarsal-এর base, নিচে-ভেতরে',d:DT('১৫৪–১৫৫')},
 4:{c:'#2a9d8f',k:'tp',t:'Tibialis posterior',b:'tibialis posterior',w:'Navicular-এর tuberosity (প্রধান); sustentaculum tali-তে একটা slip; বাকি tarsal আর মাঝের metatarsal-এর base-এ ছড়ানো slip',d:`Spring ligament-কে নিচ থেকে ধরে রাখে, তাই talus-এর head নিচে নামে না। ${DT('১৫৩, ২৪৮')}`},
 5:{c:'#c9a227',k:'pl',t:'Peroneus longus',b:'peroneus longus',w:'Medial cuneiform আর ১ম metatarsal-এর base, নিচে-বাইরে',d:`Cuboid-এর plantar খাঁজ দিয়ে সোল আড়াআড়ি পার হয়ে আসে। ${DT('১৫৪–১৫৫')}`},
 6:{c:'#e07a5f',k:'pb',t:'Peroneus brevis',b:'peroneus brevis',w:'৫ম metatarsal-এর base-এর বাইরের tuberosity',d:DT('১৫৫')},
 7:{c:'#a87bd1',k:'pt3',t:'Peroneus tertius',b:'peroneus tertius',w:'৫ম metatarsal-এর base-এর পিঠ',d:DT('১৫৫')},
 9:{c:'#9bc53d',k:'edb',t:'Extensor digitorum brevis',b:'EDB',w:'Calcaneus-এর উপরের পৃষ্ঠের সামনের ১/৩ (origin)',d:DT('১৫৩')},
 10:{c:'#b5c7a6',k:'ehb',t:'Extensor hallucis brevis',b:'EHB',w:'Calcaneus-এর উপরের পৃষ্ঠ (origin); বুড়ো আঙুলের proximal phalanx-এর base-এর পিঠ',d:DT('১৫৩, ১৫৫')},
 11:{c:'#7aa6d6',k:'ehl',t:'Extensor hallucis longus',b:'EHL',w:'বুড়ো আঙুলের distal phalanx-এর base-এর পিঠ',d:`স্ক্যানের tendon এতদূর পৌঁছায় না; এলাকাটা বইয়ের বর্ণনামতো (স্কিম্যাটিক)। ${DT('১৫৬')}`},
 12:{c:'#5f6fae',k:'edl',t:'Extensor digitorum longus',b:'EDL',w:'বাইরের চার আঙুলের middle phalanx-এর base (মাঝের slip) আর distal phalanx-এর base (শেষ slip), পিঠে',d:`Lumbrical আর interossei dorsal expansion দিয়ে এর সাথে মেশে। ${DT('১৫৬')}`},
 13:{c:'#1c8fa0',k:'fhl',t:'Flexor hallucis longus',b:'FHL',w:'বুড়ো আঙুলের distal phalanx-এর base-এর নিচে',d:`পথে talus-এর পেছনের খাঁজ আর sustentaculum tali-র নিচের খাঁজ দিয়ে যায়। ${DT('১৫২–১৫৩, ১৫৬')}`},
 14:{c:'#4c8fd6',k:'fdl',t:'Flexor digitorum longus',b:'FDL',w:'বাইরের চার আঙুলের distal phalanx-এর base-এর নিচে',d:DT('১৫৬')},
 15:{c:'#edae49',k:'fdb',t:'Flexor digitorum brevis',b:'FDB',w:'Calcaneus-এর medial tubercle (origin); middle phalanx-এর shaft-এর দুই পাশে',d:DT('১৫৩, ১৫৬')},
 16:{c:'#ef8a62',k:'abh',t:'Abductor hallucis',b:'abductor hallucis',w:'Calcaneus-এর medial tubercle (origin); বুড়ো আঙুলের proximal phalanx-এর base-এর ভেতরে',d:DT('১৫৩, ১৫৫')},
 17:{c:'#3fa7a0',k:'adh',t:'Adductor hallucis',b:'adductor hallucis',w:'Oblique head: ২য়–৪র্থ metatarsal-এর base-এর নিচে; বুড়ো আঙুলের proximal phalanx-এর base-এর বাইরে',d:DT('১৫৫')},
 18:{c:'#e3a56a',k:'fhb',t:'Flexor hallucis brevis',b:'FHB',w:'Cuboid আর lateral cuneiform-এর নিচে (origin); দুই tendon বুড়ো আঙুলের proximal phalanx-এর base-এর দুই পাশে, প্রতিটায় sesamoid',d:DT('১৫৩, ১৫৫')},
 19:{c:'#c77dce',k:'fdmb',t:'Flexor digiti minimi brevis',b:'FDMB',w:'৫ম metatarsal-এর base-এর নিচে (origin); কড়ে আঙুলের proximal phalanx-এর base-এর বাইরে',d:DT('১৫৫–১৫৬')},
 20:{c:'#8e6cc0',k:'dio',t:'Dorsal interossei',b:'dorsal interossei',w:'পাশাপাশি দুই metatarsal-এর shaft-এর মুখোমুখি পৃষ্ঠ (bipennate)',d:`Insertion: ২য় আঙুলের দুই পাশে, ৩য় আর ৪র্থ-এর বাইরে; মাঝের তিন আঙুলের abductor (২য় আঙুলের অক্ষ থেকে)। ${DT('১৫৫–১৫৬')}`},
 21:{c:'#6dc0b8',k:'pio',t:'Plantar interossei',b:'plantar interossei',w:'৩য়, ৪র্থ, ৫ম metatarsal-এর shaft-এর plantar পৃষ্ঠের ভেতরের দিক (unipennate)',d:`Insertion: ৩য়, ৪র্থ, ৫ম আঙুলের proximal phalanx-এর base-এর ভেতরে; ২য় আঙুলের দিকে adduction। ${DT('১৫৫–১৫৬')}`},
 22:{c:'#f28482',k:'adm',t:'Abductor digiti minimi',b:'abductor digiti minimi',w:'Calcaneus-এর tubercle (origin); কড়ে আঙুলের proximal phalanx-এর base-এর বাইরে',d:DT('১৫৩, ১৫৬')},
 23:{c:'#cfa0e0',k:'fa',t:'Flexor accessorius',b:'flexor accessorius (quadratus plantae)',w:'Calcaneus-এর plantar পৃষ্ঠ, দুই head (medial আর lateral)',d:DT('১৫৩')},
 8:{c:'#8fd3d6',lm:1,t:'জোড়ার তল',b:'Articular surface',w:'পাশের হাড় যেখানে ছোঁয়',d:'Ankle, subtalar, mid-tarsal, intertarsal, TMT, MTP আর IP জোড়া।'}
};
const MUS_REG={tc:1,plant:2,ta:3,tp:4,pl:5,pb:6,pt3:7,edb:9,ehb:10,ehl:11,edl:12,fhl:13,fdl:14,fdb:15,abh:16,adh:17,fhb:18,fdmb:19,dio:20,pio:21,adm:22,fa:23};
const STR={
 dpA:{t:'Dorsalis pedis artery',b:'dorsalis pedis artery',d:'Anterior tibial artery ankle-এর সামনে দুই malleolus-এর মাঝখানে নাম বদলে dorsalis pedis হয়; talus, navicular আর intermediate cuneiform-এর পিঠ দিয়ে ১ম intermetatarsal ফাঁকের পেছনের প্রান্তে যায়, সেখানে deep plantar branch হয়ে সোলে ঢুকে plantar arch সম্পূর্ণ করে।',l:[SCH]},
 ptA:{t:'Posterior tibial artery',b:'posterior tibial artery',d:`Medial malleolus-এর পেছনে, tibial nerve-এর সামনে-ভেতরে; flexor retinaculum-এর নিচে medial আর lateral plantar artery-তে ভাগ হয়। ${DT('২৪৬')}`,l:[SCH]},
 mpA:{t:'Medial plantar artery',b:'medial plantar artery',d:'ছোট শাখা; সোলের ভেতরের কিনারা ধরে বুড়ো আঙুলের দিকে।',l:[SCH]},
 lpA:{t:'Lateral plantar artery',b:'lateral plantar artery',d:'বড় শাখা; সোল তির্যকভাবে পার হয়ে ৫ম metatarsal-এর base-এর কাছে গিয়ে plantar arch হয়ে ভেতরে ঘোরে।',l:[SCH]},
 arch:{t:'Plantar arch',b:'plantar arch',d:'Lateral plantar artery-র শেষ অংশ, metatarsal-এর base-এর গভীরে ভেতরে যায়; ১ম ফাঁকে dorsalis pedis-এর deep plantar branch-এর সাথে মেলে।',l:[SCH]},
 dpN:{t:'Deep peroneal nerve',b:'deep peroneal nerve',d:`Ankle-এর সামনে artery-র বাইরে; extensor compartment-এর nerve। ${DT('২৪৬')}`,l:[SCH]},
 tibN:{t:'Tibial nerve',b:'tibial nerve',d:`Medial malleolus-এর পেছনে posterior tibial vessels আর FHL-এর মাঝে; medial আর lateral plantar nerve-এ ভাগ হয়। ${DT('২৪৬')}`,l:[SCH]},
 mpN:{t:'Medial plantar nerve',b:'medial plantar nerve',d:'Medial plantar artery-র পাশে, সোলের ভেতরের দিকে।',l:[SCH]},
 lpN:{t:'Lateral plantar nerve',b:'lateral plantar nerve',d:'Lateral plantar artery-র পাশে, সোল তির্যকভাবে পার হয়।',l:[SCH]},
 lpl:{t:'Long plantar ligament',b:'long plantar ligament',d:`Tarsal-এর সবচেয়ে লম্বা আর শক্ত ligament: পেছনে calcaneus-এর তিন tubercle-এর মাঝের ত্রিকোণ, সামনে cuboid-এর ridge; উপরের fibre ২য়–৪র্থ metatarsal-এর base পর্যন্ত গিয়ে PL-এর tunnel বানায়। Lateral longitudinal arch চ্যাপ্টা হতে দেয় না। ${DT('১৫৩–১৫৪, ২৪৮')}`,l:[SCAN]},
 tibia:{t:'Tibia',b:'tibia',d:'Medial malleolus আর নিচের প্রান্ত talus-এর সাথে ankle joint।',l:[SCAN]},
 fibula:{t:'Fibula',b:'fibula',d:'Lateral malleolus mortise-এর বাইরের দেয়াল।',l:[SCAN]}
};
const L=(t,b,d,type,show,l)=>({t,b,d,type,show:show||'lm',l});
const LMS={
 talHead:L('Head of talus','talus-এর head',`সামনে navicular, নিচে sustentaculum tali-র দুই facet আর spring ligament: talo-calcaneo-navicular joint-এর "ball"। ${DT('১৫১–১৫২')}`,'joint',['lm','joint']),
 talTroch:L('Trochlear surface of talus','talus-এর trochlea',`Body-র উপরের পৃষ্ঠ, mortise-এ বসে (ankle joint); পেছনের অংশ সরু, তাই plantar flexion-এ জোড়া ঢিলা। ${DT('১৫২, ২৪৬')}`,'joint',['lm','joint']),
 talNeck:L('Neck of talus','talus-এর neck',`অ-জোড়া; body থেকে সামনে-ভেতরে প্রায় ১৫০°। নিচে sulcus tali (sinus tarsi-র ছাদ)। ${DT('১৫২')}`,'part'),
 talLatProc:L('Lateral surface of talus','talus-এর lateral পৃষ্ঠ',`Body-র বাইরের পৃষ্ঠ lateral malleolus-এর সাথে (mortise)। ${DT('১৫২')}`,'surf'),
 talPost:L('Groove for FHL (talus)','talus-এর পেছনের খাঁজ',`Medial আর posterior tubercle-এর মাঝে, FHL-এর tendon যায়। ${DT('১৫২')}`,'groove'),
 calPost:L('Posterior surface of calcaneus','calcaneus-এর posterior পৃষ্ঠ',`মাঝের ১/৩-এ tendo calcaneus আর plantaris; উপরের ১/৩-এ bursa। ${DT('১৫৩')}`,'surf',['lm','att']),
 calTubMed:L('Medial tubercle of calcaneus','calcaneus-এর medial tubercle',`দাঁড়ালে মাটি ছোঁয়; abductor hallucis, FDB-এর origin। ${DT('১৫৩')}`,'elev',['lm','att']),
 calTubLat:L('Lateral tubercle of calcaneus','calcaneus-এর lateral tubercle',`Plantar পৃষ্ঠের পেছনের দুই tubercle-এর বাইরেরটা। ${DT('১৫৩')}`,'elev',['lm','att']),
 calAntTub:L('Anterior tubercle of calcaneus','calcaneus-এর anterior tubercle',`তিন tubercle-এর মাঝের ত্রিকোণে long plantar ligament; এর সামনের খাঁজে short plantar ligament। ${DT('১৫৩')}`,'elev',['lm','rel']),
 sustent:L('Sustentaculum tali','sustentaculum tali',`Medial পৃষ্ঠের তাক: উপরে talus-এর head-এর দুই facet, নিচে FHL-এর খাঁজ; ভেতরে spring, deltoid ligament, tibialis posterior-এর slip, medial talo-calcanean ligament; পাশ দিয়ে FDL। ${DT('১৫৩')}`,'elev'),
 peronTroch:L('Peroneal trochlea','peroneal trochlea',`Lateral পৃষ্ঠের সামনের tubercle; inferior peroneal retinaculum; উপরের খাঁজে PB, নিচের খাঁজে PL। পেছনের tubercle-এ calcaneo-fibular ligament। ${DT('১৫৩')}`,'elev'),
 calDors:L('Anterior third of upper surface','calcaneus-এর উপরের সামনের অংশ',`খসখসে: bifurcated ligament-এর stem, inferior extensor retinaculum-এর stem, EDB-এর origin। ${DT('১৫৩')}`,'surf',['lm','att']),
 calCub:L('Cuboid facet of calcaneus','calcaneus-এর সামনের facet',`Saddle-আকার, cuboid-এর সাথে calcaneo-cuboid joint। ${DT('১৫২')}`,'joint',['lm','joint']),
 navTub:L('Tuberosity of navicular','navicular-এর tuberosity',TARSAL.navic.d,'elev',['lm','att']),
 cubGroove:L('Groove for peroneus longus','cuboid-এর খাঁজ',TARSAL.cuboid.d,'groove',['lm','rel']),
 cubTub:L('Oblique ridge of cuboid','cuboid-এর ridge',`Long plantar ligament লাগে; পেছনের ঢালু অংশে short plantar ligament। ${DT('১৫৪')}`,'elev',['lm','rel']),
 cun1:L('Medial cuneiform','medial cuneiform',TARSAL.cun1.d,'part'),
 cun2:L('Intermediate cuneiform','intermediate cuneiform',TARSAL.cun2.d,'part'),
 cun3:L('Lateral cuneiform','lateral cuneiform',TARSAL.cun3.d,'part'),
 mt1Head:L('Head of 1st metatarsal','১ম metatarsal-এর head',MT.mt1.d,'groove'),
 mt2Base:L('Base of 2nd metatarsal','২য় metatarsal-এর base',MT.mt2.d,'joint',['lm','joint']),
 mt5Tub:L('Tuberosity of 5th metatarsal','৫ম metatarsal-এর tuberosity',MT.mt5.d,'elev',['lm','att']),
 mt3Head:L('Head of metatarsal','metatarsal-এর head',`Head সাধারণত base-এর চেয়ে ছোট, সামনে মুখ করা; উত্তল পৃষ্ঠ plantar দিকে বেশি ছড়ানো, proximal phalanx-এর সাথে MTP joint। ${DT('১৫৫, ২৪৭')}`,'joint',['lm','joint']),
 pp1Base:L('Base of proximal phalanx (great toe)','বুড়ো আঙুলের proximal phalanx-এর base',`চারটা muscle: ভেতরে abductor hallucis আর FHB-এর medial tendon, বাইরে adductor hallucis আর FHB-এর lateral tendon, পিঠে EHB। ${DT('১৫৫')}`,'joint',['lm','att']),
 mp3:L('Middle phalanx','middle phalanx',PH.m[2],'part'),
 dpTuft:L('Ungual tuberosity','distal phalanx-এর ডগা',PH.d[2],'elev'),
 dp1:L('Distal phalanx of great toe','বুড়ো আঙুলের distal phalanx',`বুড়ো আঙুলে দুটো phalanx। Base-এর নিচে FHL, পিঠে EHL। ${DT('১৫৫–১৫৬')}`,'part')
};
const VIEWS={fdors:[0,1,.2],plan:[0,-1,.05],med:[1,.05,.0001],lat:[-1,.05,.0001],ant:[0,.25,1],post:[0,.25,-1]};
const WHICH_NAMES={talus:'Talus',calc:'Calcaneus',navic:'Navicular',cuboid:'Cuboid',cun1:'Medial cuneiform',cun2:'Intermediate cuneiform',cun3:'Lateral cuneiform'};
const WHICH_RULES={
 talus:['Head, neck, body; উপরে মসৃণ trochlea','কোনো muscle-এর দাগ নেই, প্রায় পুরোটা articular','পেছনে FHL-এর খাঁজ '+`(${DT('১৫১–১৫২')})`],
 calc:['সবচেয়ে বড় tarsal, পেছনে বড় খসখসে প্রান্ত','ভেতরে sustentaculum tali-র তাক','সামনে saddle-আকার facet '+`(${DT('১৫২–১৫৩')})`],
 navic:['নৌকার মতো চ্যাপ্টা','পেছনে অবতল facet, সামনে তিন ত্রিকোণ facet','ভেতরে বড় tuberosity '+`(${DT('১৫৩')})`],
 cuboid:['প্রায় ঘনক, বাইরের পৃষ্ঠ সরু','Plantar পৃষ্ঠে তির্যক ridge আর PL-এর খাঁজ','পেছনে saddle facet '+`(${DT('১৫৪')})`],
 cun1:['সবচেয়ে বড় cuneiform','কীলকের কিনারা পিঠের দিকে (বাকি দুটোর নিচে) '+`(${DT('১৫৪')})`],
 cun2:['সবচেয়ে ছোট','কিনারা নিচে; সামনের পৃষ্ঠ অন্য দুটোর চেয়ে পেছনে '+`(${DT('১৫৪')})`],
 cun3:['কিনারা নিচে','বাইরের পৃষ্ঠে cuboid-এর facet '+`(${DT('১৫৪')})`]
};
const B={
 id:'foot',startMode:'parts',PARTS,REG,MUS_REG,STR,views:VIEWS,target:[0,0,0],dist:520,
 MK:[['part','হাড় বা অংশ'],['elev','উঁচু অংশ: tubercle, tuberosity, trochlea'],['joint','জোড়ার তল'],['groove','খাঁজ'],['surf','পৃষ্ঠ']],
 modes:{
  parts:{layers:{},view:['fdors',520],card:{t:'পায়ের কঙ্কাল',b:'৭ tarsal · ৫ metatarsal · ১৪ phalanx',d:`পা leg-এর সাথে সমকোণে, তাই সোল মাটি ভালো ধরে। Tarsal তিন সারিতে: পেছনে talus আর calcaneus, মাঝে navicular, সামনে তিন cuneiform (medial, intermediate, lateral) আর cuboid। Metatarsal ভেতর থেকে বাইরে নম্বর। হাড়ে ট্যাপ করলে নাম আর বিবরণ। ${DT('১৫১')}`}},
  lm:{layers:{},view:['med',520],card:{t:'মার্কে ট্যাপ করুন',b:'anatomical পয়েন্ট',d:'ভেতর থেকে sustentaculum tali আর navicular-এর tuberosity; বাইরে থেকে peroneal trochlea আর ৫ম metatarsal-এর tuberosity; নিচ থেকে calcaneus-এর tubercle।'}},
  att:{layers:{},view:['plan',520],card:{t:'কোন muscle কোথায় লাগে',b:'Tendon-এর insertion · সোলের muscle-এর origin',d:`সোল, পিঠ আর দুই পাশ থেকে দেখুন। ${DT('১৫৩–১৫৬')}`,l:[ZN]}},
  rel:{layers:{nerve:1,artery:1,organ:1},view:['plan',520],card:{t:'পায়ের নালী, nerve আর ligament',b:'Dorsalis pedis · plantar arteries · plantar arch',d:`Ankle-এর সামনে dorsalis pedis পিঠ দিয়ে ১ম ফাঁকে নেমে সোলে plantar arch-এর সাথে মেলে; পেছনে medial malleolus-এর পেছনে posterior tibial artery আর tibial nerve, দুটোই medial আর lateral plantar শাখায় ভাগ। Long plantar ligament স্ক্যান থেকে। ${DT('২৪৬, ২৪৮')}`,l:['নালী আর nerve স্কিম্যাটিক']}},
  joint:{layers:{vert:1},view:['fdors',620],viewDist:620,card:{t:'জোড়াগুলো',b:'Ankle · Subtalar · Mid-tarsal · TMT · MTP · IP',d:`সামনে থেকে পেছনে: interphalangeal, MTP, TMT, intermetatarsal, intertarsal, mid-tarsal (talo-calcaneo-navicular + calcaneo-cuboid) আর subtalar। Tarsus আর metatarsus-এ মোট ছয়টা synovial গহ্বর। Inversion-eversion হয় subtalar আর mid-tarsal জোড়ায়। ${DT('২৪৭–২৪৯')}`}},
  which:{layers:{}},side:{layers:{}},quiz:{layers:{}}
 },
 relLegend:[['dpA','#e0443e'],['ptA','#e0443e'],['mpA','#e0443e'],['lpA','#e0443e'],['arch','#e0443e'],['dpN','#f2c230'],['tibN','#f2c230'],['mpN','#f2c230'],['lpN','#f2c230'],['lpl','#cfd6dc']],
 relAsMarkers:true,
 relLabels:[['dpA','Dorsalis pedis a.','rel','art'],['ptA','Posterior tibial a.','rel','art'],['mpA','Medial plantar a.','rel','art'],['lpA','Lateral plantar a.','rel','art'],['arch','Plantar arch','rel','art'],
  ['dpN','Deep peroneal nerve','rel','node'],['tibN','Tibial nerve','rel','node'],['mpN','Medial plantar nerve','rel','node'],['lpN','Lateral plantar nerve','rel','node'],['lpl','Long plantar ligament','rel','part']],
 muscleLabels:[],
 muscleView:r=>[[3,7,9,10,11,12,20].includes(r)?'fdors':[1,2].includes(r)?'post':r===6?'lat':r===4?'med':'plan',520],
 whichSrc:'data/which.js',whichNames:WHICH_NAMES,whichRules:WHICH_RULES,whichQ:'এটা কোন tarsal হাড়?',whichHint:'আকার, facet আর tubercle দেখুন।',whichView:[0,.5,1],whichDist:150,
 sideRules:['Calcaneus: বড় খসখসে posterior প্রান্ত পেছনে, সামনের saddle-আকার facet সামনে','Sustentaculum tali (ভেতরের তাক) ভেতরের দিকে; উপরের মাঝের ১/৩-এ talus-এর facet উপরে '+`(${DT('১৫২–১৫৩')})`,'বাইরের পৃষ্ঠ সমান, তাতে peroneal trochlea'],
 sideView:[0,.8,.6],sideDist:220,sideHint:'এটা calcaneus। Sustentaculum tali কোন দিকে দেখুন।',
 partLabel:'হাড়'
};
B.lmInfo=id=>{const o=LMS[id];return {inf:o,lab:o.t,kind:'lm',type:o.type,quiz:true,quizName:o.t,show:o.show}};
/*JOINTS*/B.JOINTS={"ankle":{"t":"Ankle (talo-crural) joint","ty":"Synovial · uni-axial, modified hinge","d":"উপরে tibia-র নিচের articular পৃষ্ঠ, medial malleolus আর fibula-র lateral malleolus মিলে tibio-fibular mortise; নিচে talus-এর body। অক্ষ আড়াআড়ি কিন্তু বাইরের দিকে একটু নিচে হেলানো, তাই modified hinge। Lateral malleolus-এর ডগা medial-এর চেয়ে নিচে। Datta, পৃ. ২৪৩–২৪৪"},"subtalar":{"t":"Subtalar (posterior talo-calcanean) joint","ty":"Synovial · modified multi-axial","d":"talus-এর body-র নিচের তির্যক অবতল facet আর calcaneus-এর উপরের পৃষ্ঠের মাঝের ১/৩-এর উত্তল facet। Ligament: capsular, medial ও lateral talo-calcanean, interosseous talo-calcanean (sinus tarsi ভরে, eversion-এ টানটান) আর cervical (inversion-এ টানটান)। Inversion-eversion-এর বড় অংশ এখানে। Datta, পৃ. ২৪৮–২৪৯"},"tcn":{"t":"Talo-calcaneo-navicular joint","ty":"Synovial · restricted ball-and-socket","d":"Ball: talus-এর head; socket: navicular-এর অবতল পেছনের পৃষ্ঠ, spring (plantar calcaneo-navicular) ligament-এর উপরের পৃষ্ঠ আর sustentaculum tali-র দুই facet। Calcaneo-cuboid-এর সাথে মিলে mid-tarsal (transverse tarsal) joint; দুটোর গহ্বর আলাদা, bifurcated ligament দিয়ে যুক্ত। Spring ligament talus-এর head নিচে নামতে দেয় না; tibialis posterior নিচ থেকে ধরে রাখে। Datta, পৃ. ২৪৭–২৪৮"},"cc":{"t":"Calcaneo-cuboid joint","ty":"Synovial · saddle (sellar)","d":"calcaneus-এর সামনের আর cuboid-এর পেছনের পৃষ্ঠ, দুটোই অবতল-উত্তল। Ligament: capsule (dorsal calcaneo-cuboid), bifurcated-এর calcaneo-cuboid অংশ, short আর long plantar ligament। Mid-tarsal joint-এর বাইরের অংশ। Datta, পৃ. ২৪৮"},"it":{"t":"Intertarsal joints (cuneo-navicular, intercuneiform, cuneo-cuboid)","ty":"Synovial · plane","d":"পাশাপাশি cuneiform আর lateral cuneiform-cuboid-এর মাঝে plane synovial joint। Cuneo-navicular, cuneo-cuboid, intercuneiform আর ২য়-৩য় metatarsal-এর base একটা সাধারণ গহ্বরে। Datta, পৃ. ২৪৭"},"tmt":{"t":"Tarso-metatarsal joints","ty":"Synovial · plane","d":"পাঁচটা জোড়া কিন্তু তিন গহ্বর: ১ম (medial cuneiform–১ম metatarsal) আলাদা, ২য় আর ৩য় একসাথে, ৪র্থ আর ৫ম (cuboid) একসাথে। Dorsal, plantar আর interosseous cuneo-metatarsal ligament। সামান্য gliding। Datta, পৃ. ২৪৭"},"imt":{"t":"Intermetatarsal joints","ty":"Synovial · plane","d":"২য়, ৩য়, ৪র্থ metatarsal-এর base-এর মুখোমুখি পৃষ্ঠ; tarso-metatarsal-এর সাধারণ গহ্বরের অংশ। Datta, পৃ. ২৪৭"},"mtp":{"t":"Metatarso-phalangeal joints","ty":"Synovial · ellipsoid","d":"metatarsal-এর উত্তল head (plantar দিকে বেশি) আর proximal phalanx-এর অবতল base। Capsular, collateral, plantar আর deep transverse metatarsal ligament। Dorsiflexion (৫০°–৬০°) plantar flexion-এর (৩০°–৪০°) চেয়ে বেশি, হাঁটতে সুবিধা; abduction-adduction ২য় আঙুলের অক্ষ থেকে। ১ম জোড়ার নিচে দুই sesamoid। Datta, পৃ. ২৪৭"},"fpip":{"t":"Proximal interphalangeal joints (toes)","ty":"Synovial · hinge","d":"Capsule আর collateral ligament; শুধু dorsiflexion আর plantar flexion। Proximal জোড়ায় নড়াচড়া বেশি। Datta, পৃ. ২৪৭"},"fdip":{"t":"Distal interphalangeal joints (toes)","ty":"Synovial · hinge","d":"Proximal-এর মতো hinge, নড়াচড়া কম। Datta, পৃ. ২৪৭"},"fip1":{"t":"Interphalangeal joint of great toe","ty":"Synovial · hinge","d":"বুড়ো আঙুলে একটাই interphalangeal joint। Datta, পৃ. ২৪৭, ১৫৫"}};/*/JOINTS*/
window.BONE=B;
}
