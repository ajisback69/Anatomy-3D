/* sternum-এর সব লেখা ও কনফিগারেশন।
   নতুন হাড় বানাতে এই ফাইলটা কপি করে লেখা বদলান; ভিউয়ারের কোড (viewer/viewer.js) একই থাকবে।
   REG-এর নম্বরগুলো pipeline/sternum.py-এর MUSCLE_REGIONS-এর সাথে মেলে। */
{
const REG={
 1:{c:'#d1495b',k:'pm',t:'Pectoralis major',b:'pectoralis major',w:'Manubrium-এর anterior surface-এর দুপাশ, নিচে body বরাবর ('+'Datta I, পৃ. ১৪–১৫'+')',d:'Sternocostal head এখান থেকে শুরু হয়ে humerus-এর bicipital groove-এর lateral lip-এ গিয়ে লাগে। Humerus-কে ভেতরের দিকে টানে (adduction) ও ঘোরায় (medial rotation)।'},
 2:{c:'#edae49',k:'scm',t:'Sternocleidomastoid (sternal head)',b:'sternocleidomastoid',w:'Manubrium-এর anterior surface-এ, pectoralis major-এর উপরে (tendinous origin) ('+'Datta I, পৃ. ১৪'+')',d:'গোল দড়ির মতো tendon দিয়ে শুরু হয়ে mastoid process-এ গিয়ে লাগে। মাথা উল্টো দিকে ঘোরায়, দুপাশেরটা একসাথে ঘাড় সামনে বাঁকায়।'},
 3:{c:'#5fae7f',k:'sh',t:'Sternohyoid',b:'sternohyoid',w:'Posterior surface-এ clavicular notch-এর কাছে অল্প কিছু fibre ('+'Datta I, পৃ. ১৪'+')',d:'Infrahyoid (strap) muscle, hyoid হাড়ের body-তে গিয়ে লাগে। ঢোঁক গেলার পর hyoid-কে নিচে নামায়।'},
 4:{c:'#1c8fa0',k:'sth',t:'Sternothyroid',b:'sternothyroid',w:'Posterior surface-এর দুপাশে লম্বা origin, নিচে-ভেতরে হেলানো ('+'Datta I, পৃ. ১৪'+')',d:'Thyroid cartilage-এর oblique line-এ গিয়ে লাগে, larynx-কে নিচে নামায়।'},
 5:{c:'#8e6cc0',k:'tt',t:'Transversus thoracis (sternocostalis)',b:'transversus thoracis',w:'Body-র posterior surface-এর নিচের এক-তৃতীয়াংশ ও xiphoid-এর পেছনের নিচের অংশ ('+'Datta I, পৃ. ১৫–১৬'+')',d:'উপরে-বাইরের দিকে গিয়ে 2nd থেকে 6th costal cartilage-এ লাগে। Internal thoracic vessel এর সামনে দিয়ে নামে।'},
 6:{c:'#3b82d6',k:'dia',t:'Diaphragm (sternal part)',b:'diaphragm',w:'Xiphoid process-এর posterior surface (sternal origin) ('+'Datta I, পৃ. ১৬'+')',d:'দুটি ছোট slip দিয়ে শুরু হয়। জন্মগতভাবে sternal slip না থাকলে xiphoid আর diaphragm-এর মাঝে foramen of Morgagni তৈরি হয়, সেখান দিয়ে retrosternal diaphragmatic hernia হতে পারে ('+'Datta I, পৃ. ১৬'+')।'},
 7:{c:'#f28482',k:'ra',t:'Rectus abdominis',b:'rectus abdominis',w:'Xiphoid-এর anterior surface (aponeurosis) ('+'Datta I, পৃ. ১৬'+')',d:'Pubic crest ও symphysis থেকে উঠে এখানে লাগে। পেট সামনে বাঁকায়।'},
 9:{c:'#e9e3d0',k:'la',t:'Linea alba',b:'linea alba',w:'Xiphoid process-এর নিচের প্রান্ত',d:'দুপাশের পেটের muscle-এর aponeurosis মাঝখানে মিলে তৈরি সাদা fibrous দাগ, xiphoid থেকে pubic symphysis পর্যন্ত।'},
 10:{c:'#c2a35a',k:'eo',t:'External oblique aponeurosis',b:'external oblique',w:'Xiphoid-এর anterior surface (aponeurosis) ('+'Datta I, পৃ. ১৬'+')',d:'এর aponeurosis rectus sheath-এর সামনের দেয়াল তৈরি করে আর linea alba-তে মেশে।'},
 8:{c:'#8fd3d6',k:null,t:'Articular surface',b:'joint-এর তল',w:'Clavicular notch ও costal notch-গুলো',d:'Clavicle আর costal cartilage এখানে জোড়া লাগে। আসল cartilage যেখানে ছোঁয় সেখানে রং করা।'}
};
const KEY2REG={};for(const r in REG)if(REG[r].k)KEY2REG[REG[r].k]=+r;
const ATT_ROWS=[['Manubrium','Anterior surface','Pectoralis major (দুপাশে), sternocleidomastoid-এর sternal head (উপরে)'],['Manubrium','Posterior surface','Sternothyroid (লম্বা origin), clavicular notch-এর কাছে sternohyoid-এর অল্প fibre'],['Manubrium','Jugular notch','Interclavicular ligament, deep cervical fascia-র investing layer'],['Manubrium','Clavicular notch','Sternoclavicular joint-এর capsular, anterior ও posterior sternoclavicular ligament'],['Body','Anterior surface','Pectoralis major (দুপাশে)'],['Manubrium','Lateral border (দুই notch-এর মাঝে)','Anterior intercostal membrane, intercostalis internus'],['Body','Lateral border (notch-এর মাঝের কিনারা)','Anterior intercostal membrane, intercostalis internus'],['Body','Posterior surface (নিচের এক-তৃতীয়াংশ)','Sternocostalis (transversus thoracis)'],['Xiphoid','Anterior surface','External oblique আর rectus abdominis-এর aponeurosis'],['Xiphoid','Posterior surface','Sternocostalis-এর নিচের অংশ, diaphragm-এর sternal origin'],['Xiphoid','Lateral border','Internal oblique ও transversus abdominis-এর aponeurosis'],['Xiphoid','নিচের প্রান্ত','Linea alba']];
const PARTS={
 manubrium:{c:'#f2c96b',t:'Manubrium sterni',b:'manubrium',d:'সবচেয়ে চওড়া, মোটা, চতুর্ভুজাকার উপরের অংশ। এখানেই jugular notch, clavicular notch আর 1st costal notch থাকে।',l:['T3 আর T4 vertebra-র body-র সামনে (Datta I, পৃ. ১১, ১৪)','নিচে body-র সাথে secondary cartilaginous manubriosternal joint','sternum axial আর appendicular skeleton-এর সংযোগস্থলে: clavicle দিয়ে হাতের ভার এখানে আসে (Datta I, পৃ. ১৪)']},
 body:{c:'#f1ece0',t:'Body of sternum',b:'sternum-এর body',d:'Manubrium-এর চেয়ে লম্বা, সরু আর পাতলা; চারটি sternebra জুড়ে তৈরি। দৈর্ঘ্য manubrium-এর মোটামুটি দ্বিগুণ। 5th costal cartilage-এর লেভেলে সবচেয়ে চওড়া।',l:['T5 থেকে T8 vertebra-র body-র সামনে (Datta I, পৃ. ১১, ১৫)','পাশের border-এ 3rd–6th-এর চারটা পূর্ণ notch, উপরে 2nd আর নিচে 7th-এর অর্ধেক notch','True rib-এর cartilage segment-এর জোড়ায় লাগে, শুধু 1st আর 6th ছাড়া (Datta I, পৃ. ১৫)']},
 xiphoid:{c:'#8cc0b0',t:'Xiphoid process',b:'xiphoid process',d:'সবচেয়ে ছোট আর সবচেয়ে বেশি ভিন্ন আকারের অংশ: ত্রিভুজাকার, চওড়া-চ্যাপ্টা, bifid, ছিদ্রযুক্ত, একপাশে বাঁকা বা সামনে বাঁকানো হতে পারে।',l:['Infrasternal angle-এর চূড়ায়, epigastric region-এ (Datta I, পৃ. ১৫)','পেছনের diaphragm-এর নিচের অংশ liver-এর left lobe-এর সাথে লেগে থাকে (Datta I, পৃ. ১৬)']}
};
const SCAN='স্ক্যান থেকে নেওয়া',SCH='স্কিম্যাটিক (বইয়ের বর্ণনা অনুযায়ী বসানো)';
const STR={
 aoAsc:{t:'Ascending aorta',b:'ascending aorta',d:'Left ventricle থেকে বের হয়ে উপরে উঠে sternal angle-এর লেভেলে arch-এ পরিণত হয়।',l:['শরীরে body-র উপরের অংশ আর manubrium-এর নিচের অংশের পেছনে থাকে',SCAN]},
 aoArch:{t:'Arch of aorta',b:'aortic arch',d:'Manubrium-এর নিচের অর্ধেকের পেছনে থাকে। Sternal angle-এর লেভেলে শুরু হয়ে, সামনে থেকে পেছনে ও ডান থেকে বামে বেঁকে, আবার এই লেভেলেই শেষ হয়।',l:['উপর থেকে তিনটি শাখা বের হয়: brachiocephalic trunk, left common carotid, left subclavian','Sternal puncture-এ সুই বেশি গভীরে গেলে বিপদ',SCAN]},
 aoDesc:{t:'Descending thoracic aorta',b:'descending aorta',d:'T4–T5 লেভেলে arch শেষ হয়ে vertebra-র বাম পাশ দিয়ে নামে।',l:[SCAN]},
 bct:{t:'Brachiocephalic trunk',b:'brachiocephalic trunk',d:'Arch-এর প্রথম ও সবচেয়ে বড় শাখা। Manubrium-এর পেছনে উপরে-ডানে উঠে right sternoclavicular joint-এর পেছনে right subclavian আর right common carotid-এ ভাগ হয়।',l:[SCAN]},
 lcca:{t:'Left common carotid artery',b:'বাম common carotid',d:'Arch থেকে সরাসরি বের হয়ে manubrium-এর পেছন দিয়ে গলায় ওঠে।',l:[SCAN]},
 lsa:{t:'Left subclavian artery',b:'বাম subclavian',d:'Arch-এর শেষ শাখা। এর প্রথম অংশ থেকে বাম internal thoracic artery বের হয়।',l:[SCAN]},
 rcca:{t:'Right common carotid artery',b:'ডান common carotid',d:'Brachiocephalic trunk থেকে right sternoclavicular joint-এর পেছনে শুরু হয়।',l:[SCAN]},
 rsa:{t:'Right subclavian artery',b:'ডান subclavian',d:'Brachiocephalic trunk থেকে শুরু হয়। এর প্রথম অংশ থেকে ডান internal thoracic artery বের হয়।',l:[SCAN]},
 svc:{t:'Superior vena cava',b:'superior vena cava',d:'দুই brachiocephalic vein মিলে ডান 1st costal cartilage-এর পেছনে তৈরি হয়, 3rd cartilage-এর লেভেলে right atrium-এ খোলে।',l:['Sternal angle-এর লেভেলে azygos vein এসে এতে মেশে',SCAN]},
 lbcv:{t:'Left brachiocephalic vein',b:'বাম brachiocephalic vein',d:'Manubrium-এর উপরের অংশের ঠিক পেছন দিয়ে আড়াআড়ি নিচে-ডানে যায়। Manubrium-এর সবচেয়ে কাছের posterior relation।',l:['বাম internal thoracic vein এতে খোলে',SCAN]},
 rbcv:{t:'Right brachiocephalic vein',b:'ডান brachiocephalic vein',d:'প্রায় খাড়া নামে, বাম brachiocephalic vein-এর সাথে মিলে SVC তৈরি করে।',l:['ডান internal thoracic vein এতে খোলে',SCAN]},
 rscv:{t:'Right subclavian vein',b:'ডান subclavian vein',d:'Internal jugular vein-এর সাথে মিলে brachiocephalic vein তৈরি করে।',l:[SCAN]},
 lscv:{t:'Left subclavian vein',b:'বাম subclavian vein',d:'Internal jugular vein-এর সাথে মিলে brachiocephalic vein তৈরি করে। Thoracic duct এই জোড়ায় খোলে।',l:[SCAN]},
 heart:{t:'Heart (in pericardium)',b:'heart',d:'Body-র পেছনে মূলত right ventricle থাকে (sternocostal surface)। Pericardium sternopericardial ligament দিয়ে sternum-এ আটকে থাকে।',l:['এজন্য sternal puncture-এর সুই বেশি গভীরে গেলে heart-এ লাগতে পারে','CPR-এ sternum-এর নিচের অর্ধেকে চাপ দিলে heart চাপ খায়',SCAN]},
 lung:{t:'Lung ও pleura',b:'lung',d:'দুপাশের lung-এর anterior margin sternum-এর পেছনে মাঝখানের দিকে চলে আসে। বাম lung-এ 4th cartilage-এর নিচে cardiac notch থাকে, তাই সেখানে heart pericardium-সহ বুকের দেয়ালের কাছে আসে।',l:[SCAN]},
 thymus:{t:'Thymus',b:'thymus',d:'Manubrium-এর পেছনে superior mediastinum-এর সামনের অংশে থাকে। শিশুদের বড়, puberty-র পর ধীরে ধীরে চর্বিতে পরিণত হয়।',l:['Internal thoracic artery থেকে thymic শাখা পায়',SCAN]},
 trachea:{t:'Trachea',b:'trachea',d:'Jugular notch-এর ঠিক পেছনে থাকে। Sternal angle-এর লেভেলে (T4–T5) দুই principal bronchus-এ ভাগ হয়।',l:['Jugular notch-এ আঙুল রেখে trachea মাঝখানে আছে কি না দেখা হয়',SCAN]},
 eso:{t:'Esophagus',b:'oesophagus',d:'Trachea-র পেছনে, vertebra-র সামনে থাকে।',l:[SCAN]},
 ita:{t:'Internal thoracic artery',b:'internal thoracic artery',d:'Subclavian artery-র প্রথম অংশ থেকে বের হয়। Sternal margin থেকে প্রায় 1.25 cm বাইরে দিয়ে উপরের ছয়টা costal cartilage-এর পেছনে নামে, 6th intercostal space-এ ভাগ হয়ে যায়।',l:['শাখা: pericardiacophrenic, anterior intercostal (উপরের ৬টা space), perforating (2nd–4th বড়, স্তনে যায়), sternal, thymic, mediastinal','শেষ শাখা: superior epigastric ও musculophrenic','CABG-তে বাম ITA (LIMA) গ্রাফট হিসেবে ব্যবহার হয়',SCH]},
 sea:{t:'Superior epigastric artery',b:'superior epigastric',d:'Internal thoracic artery-র শেষ শাখা। Diaphragm-এর sternal আর costal অংশের ফাঁক দিয়ে rectus sheath-এ ঢোকে, inferior epigastric-এর সাথে মেশে।',l:[SCH]},
 mph:{t:'Musculophrenic artery',b:'musculophrenic',d:'Internal thoracic artery-র অন্য শেষ শাখা। Costal margin বরাবর নিচে-বাইরে যায়, 7th–9th intercostal space আর diaphragm-কে রক্ত দেয়।',l:[SCH]},
 itv:{t:'Internal thoracic vein',b:'internal thoracic vein',d:'নিচে দুটো venae comitantes হিসেবে থাকে, উপরে মিলে একটা vein হয়। artery-র ভেতরের (medial) পাশে থাকে, brachiocephalic vein-এ খোলে।',l:[SCH]},
 nodes:{t:'Parasternal (internal thoracic) lymph nodes',b:'parasternal lymph node',d:'Internal thoracic vessel বরাবর intercostal space-গুলোতে থাকে, প্রতি পাশে ৪–৫টি।',l:['যেখান থেকে lymph আসে: স্তনের medial অংশ, সামনের বুক ও উপরের পেটের দেয়াল, diaphragm-এর উপরের তল, liver-এর উপরের অংশ','যেখানে যায়: bronchomediastinal trunk','স্তন cancer এই পথে mediastinum-এ ছড়াতে পারে',SCH]},
 nerve:{t:'Intercostal nerve → anterior cutaneous branch',b:'intercostal nerve',d:'T2–T6 intercostal nerve intercostal space ধরে সামনে আসে। Internal thoracic vessel-এর সামনে দিয়ে গিয়ে sternal border-এর কাছে internal intercostal, external intercostal membrane আর pectoralis major ভেদ করে চামড়ায় বের হয়।',l:['sternum-এর উপরের চামড়া আর periosteum-এ সাড় দেয়','সাথে internal thoracic artery-র perforating branch থাকে',SCH]},
 vert:{t:'Thoracic vertebra',b:'thoracic vertebra',d:'sternum-এর landmark-গুলো কোন vertebra-র লেভেলে আছে, সেটা দেখার জন্য।',l:[SCAN]}
};
const MUS_REG={pm:1,scm:2,sh:3,sth:4,tt:5,dia:6,ra:7,la:9,eo:10};
const LM={
 jugular:{t:'Jugular notch',b:'jugular (suprasternal) notch',lab:'Jugular notch',d:'Manubrium-এর superior border-এর মাঝখানের খাঁজ। গলার নিচে আঙুলে সহজে অনুভব করা যায়।',l:['এই স্ক্যানে T2–T3 disc-এর লেভেলে (Datta-র এই অধ্যায়ে লেভেল দেওয়া নেই)','Interclavicular ligament লাগে; দুই কিনারায় deep cervical fascia-র investing layer, যা দুই স্তরে ভাগ হয়ে suprasternal space (of Burns) ঘিরে রাখে (Datta I, পৃ. ১৪)','ঠিক পেছনে trachea, তাই trachea সরে গেছে কি না এখানে দেখা হয়']},
 clav:{t:'Clavicular notch',b:'clavicular notch',lab:'Clavicular notch',d:'Jugular notch-এর দুপাশের ডিম্বাকার খাঁজ। উপর-পেছন-পাশের দিকে মুখ করে থাকে।',l:['Clavicle-এর sternal end-এর সাথে, মাঝে articular disc রেখে, saddle আকারের synovial sternoclavicular joint (Datta I, পৃ. ১৪)','কিনারায় capsular, anterior ও posterior sternoclavicular ligament','উপরের অঙ্গ (upper limb) আর axial skeleton-এর মধ্যে এটাই একমাত্র হাড়ের জোড়']},
 angle:{t:'Sternal angle (Angle of Louis)',b:'sternal angle',lab:'Sternal angle',d:'Manubrium আর body একটু আলাদা সমতলে থাকে, তাই manubriosternal joint-এ সামনে উঁচু একটা কোণ তৈরি হয়। joint-টা secondary cartilaginous, প্রায় ৬০ বছরের পর হাড়ে পরিণত হতে পারে। (Datta I, পৃ. ১১, ১৪, ১৬)',l:['T4-এর নিচের border-এর লেভেলে (Datta I, পৃ. ১১)','দুপাশে 2nd costal cartilage, rib গোনা এখান থেকে শুরু হয়','Arch of aorta শুরু ও শেষ, trachea-র bifurcation, superior আর inferior mediastinum-এর ভাগ']},
 xsj:{t:'Xiphisternal joint',b:'xiphisternal joint',lab:'Xiphisternal jt.',d:'Body আর xiphoid-এর জোড়া; ৪০ বছরের পর হাড়ে পরিণত হয় (Datta I, পৃ. ১১)।',l:['Datta: T8 আর T9-এর মাঝের disc-এর লেভেলে (Datta I, পৃ. ১১, ১৫); এই স্ক্যানে T9-এর লেভেলে, অর্থাৎ প্রায় একই','Xiphoid-এর lateral angle-এর demifacet আর body-র demifacet মিলে 7th costal cartilage-এর জায়গা','দুপাশে 7th costal cartilage','Diaphragm-এর central tendon আর heart-এর নিচের border প্রায় এই লেভেলে']},
 ridge:{t:'Transverse ridge',b:'transverse ridge',lab:'Ridge',d:'Body-র anterior surface-এর আড়াআড়ি দাগ। চারটি sternebra জোড়া লাগার চিহ্ন।',l:['সামনে সাধারণত তিনটি ridge, চারটি sternebra-র মাঝে; পেছনেও তিনটি হালকা ridge (Datta I, পৃ. ১৫)','স্ক্যান মডেলে খুব হালকা দেখা যায়, আসল হাড়েও অনেক সময় অস্পষ্ট থাকে']},
 xtip:{t:'Lower end of xiphoid',b:'xiphoid-এর নিচের প্রান্ত',lab:'Xiphoid tip',d:'Xiphoid process-এর মুক্ত নিচের প্রান্ত।',l:['Linea alba এখানে লাগে','আকার ভিন্ন হতে পারে: bifid, ছিদ্রযুক্ত বা সামনে-পেছনে বাঁকানো']},
 antman:{t:'Anterior surface of manubrium',b:'manubrium-এর সামনের পৃষ্ঠ',lab:'Ant. surface',surf:1,d:'উত্তল, খসখসে পৃষ্ঠ।',l:['সামনে-নিচে হেলানো; পাশাপাশি উত্তল, উপর-নিচে সামান্য অবতল (Datta I, পৃ. ১৪)','দুপাশে pectoralis major, তার উপরে sternocleidomastoid']},
 postman:{t:'Posterior surface of manubrium',b:'manubrium-এর পেছনের পৃষ্ঠ',lab:'Post. surface',surf:1,d:'সামান্য অবতল; superior mediastinum-এর সামনের সীমানা (Datta I, পৃ. ১৪)।',l:['Sternothyroid, আর clavicular notch-এর কাছে sternohyoid-এর অল্প fibre','দুই lung আর pleura-র anterior margin clavicular notch থেকে sternal angle-এর মাঝ পর্যন্ত তির্যক রেখায় ঢেকে রাখে','তার পেছনে নিচের অর্ধেকে arch of aorta; উপরের অর্ধেকে তির্যকভাবে left brachiocephalic vein, তার পেছনে brachiocephalic trunk, left common carotid আর left subclavian artery (Datta I, পৃ. ১৫)']},
 antbody:{t:'Anterior surface of body',b:'body-র সামনের পৃষ্ঠ',lab:'Ant. surface',surf:1,d:'প্রায় চ্যাপ্টা, একটু উপরে মুখ করা; তিনটি transverse ridge।',l:['দুপাশে pectoralis major','দুই pectoral-এর মাঝে শুধু চামড়া, superficial fascia আর periosteum (Datta I, পৃ. ১৫)']},
 postbody:{t:'Posterior surface of body',b:'body-র পেছনের পৃষ্ঠ',lab:'Post. surface',surf:1,d:'সামান্য অবতল, তিনটি হালকা ridge।',l:['নিচের এক-তৃতীয়াংশে দুপাশে sternocostalis','ডান lung আর pleura-র পাতলা anterior border মধ্যরেখার ডানে পুরো দৈর্ঘ্য জুড়ে','বাম lung আর pleura শুধু উপরের দুই segment-এর বাম অর্ধেকে; 4th cartilage-এ বাইরে সরে যায়, তাই নিচের দুই segment-এর বাম অর্ধেক সরাসরি pericardium আর heart-এর সাথে লেগে থাকে (Datta I, পৃ. ১৫)']},
 latman:{t:'Lateral border of manubrium',b:'manubrium-এর পাশের border',lab:'Lat. border',surf:1,d:'উপরে 1st costal notch, নিচে 2nd costal notch-এর উপরের অর্ধেক।',l:['দুই notch-এর মাঝে নিচে-ভেতরে হেলানো; 1st intercostal space-এর সামনের প্রান্ত। Anterior intercostal membrane আর intercostalis internus লাগে (Datta I, পৃ. ১৪)']}
};
const ORD=['১','২','৩','৪','৫','৬','৭'];
function cnInfo(side,n){
 const sd=side==='R'?'ডান':'বাম';
 const where={1:'Manubrium-এর lateral border-এর উপরের অংশ',2:'অর্ধেক manubrium-এ, অর্ধেক body-তে (demifacet), sternal angle-এর ঠিক পাশে',7:'Body আর xiphoid-এর জোড়ায়, দুটোতে ভাগ হয়ে'}[n]||'Body-র lateral border-এ';
 const jt=n===1?'Primary cartilaginous; সাধারণত ২৫ বছরের পর হাড়ে পরিণত হয় (Datta I, পৃ. ১৪)':n===2?'Synovial, intra-articular ligament দিয়ে দুটো cavity':'Synovial, plane type';
 return {t:`Costal notch ${n} (${side==='R'?'right':'left'})`,b:`${sd} পাশের ${ORD[n-1]} নম্বর costal notch`,d:`${n} নম্বর costal cartilage এখানে জোড়া লাগে।`,l:['অবস্থান: '+where,'joint: '+jt].concat(n===2?['জীবিত মানুষে rib গোনা এখান থেকে শুরু হয়']:[])};
}
const VIVA=[
 ['sternum কী ধরনের হাড়?','Flat, unpaired (জোড়াহীন) হাড়, বুকের সামনের দেয়ালের মাঝখানে থাকে। প্রাপ্তবয়স্কেও এতে red marrow থাকে।'],
 ['sternum কীভাবে ধরবেন?','চওড়া-মোটা অংশ (manubrium) উপরে, উত্তল খসখসে পৃষ্ঠ সামনে। এটা unpaired, তাই side determination হয় না।'],
 ['Sternal angle কী, কোন লেভেলে থাকে?','Manubriosternal joint-এ সামনে উঁচু কোণ। T4-এর নিচের border-এর লেভেলে, দুপাশে 2nd costal cartilage; rib গোনায় সাহায্য করে। (Datta I, পৃ. ১১, ১৪)'],
 ['Manubrium-এর posterior relation কী কী?','দুই lung আর pleura-র anterior margin; তার পেছনে নিচের অর্ধেকে arch of aorta, উপরের অর্ধেকে left brachiocephalic vein আর তার পেছনে brachiocephalic trunk, left common carotid, left subclavian। (Datta I, পৃ. ১৫)'],
 ['Internal thoracic artery কোথা থেকে আসে, কোথায় শেষ হয়?','Subclavian artery-র প্রথম অংশ থেকে। Sternal margin থেকে প্রায় 1.25 cm বাইরে দিয়ে নেমে 6th intercostal space-এ superior epigastric আর musculophrenic-এ ভাগ হয়।'],
 ['Parasternal lymph node-এর clinical গুরুত্ব কী?','স্তনের medial অংশের lymph এখানে আসে, তাই স্তন cancer এই পথে mediastinum-এ ছড়াতে পারে।'],
 ['Manubriosternal joint কী ধরনের?','Secondary cartilaginous joint (symphysis)।'],
 ['প্রথম sternocostal joint অন্যগুলো থেকে আলাদা কেন?','এটা primary cartilaginous, ২৫ বছরের পর হাড়ে পরিণত হয়; বাকি সব chondrosternal joint synovial। (Datta I, পৃ. ১৪)'],['Sternal foramen কোথায় হয়?','3rd আর 4th sternebra-র মাঝে, ossification-এর ত্রুটিতে; সাধারণত clinical গুরুত্ব নেই। (Datta I, পৃ. ১৫)'],['Pectus excavatum আর carinatum কী?','Excavatum (funnel chest): sternum-এর নিচের প্রান্ত বসে যায়, xiphoid সামনে উঁচু হয়; heart বামে সরে, বাম lung ফুলতে পারে না। Carinatum (pigeon chest): sternum সামনে উঁচু, rickets-এ দেখা যায়, সাথে rickety rosary। (Datta I, পৃ. ১৬)'],
 ['Sternal puncture কোথায় করা হয়, বিপদ কী?','Manubrium বা body-র উপরের অংশে। পেছনে aorta আর right ventricle থাকে, তাই guard লাগানো সুই দিয়ে শুধু সামনের cortex পার করতে হয়।'],
 ['Hyrtl\'s law কী?','পুরুষে body-র দৈর্ঘ্য manubrium-এর দ্বিগুণের বেশি, নারীতে কম। লিঙ্গ নির্ণয়ে কাজে লাগে।'],
 ['sternum কয়টি center থেকে ossify হয়?','ছয়টি: manubrium-এ ১টি, body-তে ৪টি (প্রতি sternebra-য় ১টি), xiphoid-এ ১টি।'],
 ['Xiphoid-এ কী কী লাগে?','পেছনে diaphragm, সামনে rectus abdominis ও external oblique aponeurosis, নিচের প্রান্তে linea alba।']
];


/* ---------- ভিউয়ারের কনফিগারেশন ---------- */
const LM_TYPE={jugular:'groove',angle:'joint',xsj:'joint',xtip:'elev'};
const lmInfo=id=>{
 const cn=/^cn([RL])(\d)$/.exec(id);
 if(cn)return {inf:cnInfo(cn[1],+cn[2]),lab:ORD[+cn[2]-1],kind:'num',type:'num',quizName:'Costal notch '+cn[2],quiz:cn[1]==='R'};
 if(/^clav/.test(id))return {inf:LM.clav,lab:LM.clav.lab,kind:'lm',type:'joint',quiz:true};
 if(/^ridge/.test(id))return {inf:LM.ridge,lab:LM.ridge.lab,kind:'lm',type:'elev',quiz:true};
 const o=LM[id];return {inf:o,lab:o.lab,kind:o.surf?'surf':'lm',type:o.surf?'surf':LM_TYPE[id],quiz:!o.surf};
};
const TGT=[0,-5,0];
window.BONE={
 id:'sternum',
 PARTS,REG,STR,MUS_REG,lmInfo,
 views:{ant:[0,0,1],post:[0,0,-1],lat:[-1,0,.0001],sup:[0,1,.35],obl:[-.7,.25,.8],pobl:[-.55,.2,-.8],rel:[-.42,.3,-.86]},
 target:TGT,
 dist:420,
 modes:{
  parts:{layers:{},view:['ant',420],card:{t:'তিনটি অংশ',b:'Manubrium · Body · Xiphoid',d:'রঙ দিয়ে তিনটি অংশ আলাদা করা আছে। যেকোনো অংশে ট্যাপ করলে তার বিবরণ আসবে।'}},
  lm:{layers:{},view:['ant',420],card:{t:'মার্কে ট্যাপ করুন',b:'anatomical পয়েন্ট',d:'প্রতিটা মার্ক একটা landmark, আকার দেখে ধরন বোঝা যায় (নিচের তালিকা)। মার্কে ট্যাপ করলে নাম আর বিবরণ আসবে। হালকা নীল রঙের জায়গাগুলোতে joint আছে।'}},
  att:{layers:{muscle:1},view:['obl',640,[0,-20,0]],card:{t:'কোন muscle কোথায় লাগে',b:'আসল muscle + হাড়ে তার ছাপ',d:'স্বচ্ছ muscle-গুলো স্ক্যান থেকে নেওয়া। হাড়ের রঙিন জায়গায় muscle-টা আসলে হাড়কে ছুঁয়ে আছে। একটা muscle বেছে নিলে শুধু সেটা গাঢ় হবে। পেছনের muscle দেখতে "পেছনে" চাপুন, অথবা "muscle" লেয়ার বন্ধ করে শুধু ছাপ দেখুন।'}},
  rel:{layers:{artery:1,vein:1,nerve:1,lymph:1,organ:1},view:['rel',560,[0,15,-35]],viewDist:600,card:{t:'sternum-এর চারপাশে কী আছে',b:'artery · vein · nerve · lymph node',d:'লাল artery, নীল vein, হলুদ nerve, সবুজ lymph node। যেকোনো কিছুতে ট্যাপ করুন বা নিচের তালিকা থেকে বেছে নিন। পেছন থেকে দেখলে manubrium-এর পেছনের জিনিসগুলো পরিষ্কার দেখা যায়।'}},
  level:{layers:{vert:1},view:['lat',640,[0,-5,-60]],card:{t:'কোন landmark কোন vertebra-র লেভেলে',b:'স্ক্যানে মেপে দেখা',d:'কমলা তলগুলো তিনটি landmark থেকে সোজা পেছনে vertebra পর্যন্ত গেছে। পাশ থেকে দেখলে সবচেয়ে ভালো বোঝা যায়।',l:['Jugular notch → T2–T3 disc (স্ক্যানে মাপা)','Sternal angle → T4-এর নিচের border (Datta পৃ. ১১; স্ক্যানেও মিলেছে)','Xiphisternal joint → Datta: T8/T9 disc; স্ক্যানে T9']}},
  joint:{layers:{rib:1,clav:1},view:['ant',560],viewDist:560,card:{t:'জোড়াগুলো',b:'Sterno-clavicular · Chondro-sternal · Manubrio-sternal · Xiphi-sternal',d:'হলুদ বিন্দু = joint, পাশে নাম আর joint-এর ধরন। নিচের তালিকায় ট্যাপ করলে বিস্তারিত আসবে।'}},
  quiz:{layers:{}}
 },
 relLegend:[['aoArch','#e0443e'],['bct','#e0443e'],['lcca','#e0443e'],['lsa','#e0443e'],['ita','#ff6b5e'],['svc','#4a78e0'],['lbcv','#4a78e0'],['itv','#7aa0ff'],['nerve','#f2c230'],['nodes','#5cc27a'],['heart','#c9706a'],['lung','#f0b8b2'],['thymus','#e7a8c9'],['trachea','#cfd6dc']],
 relLabels:[['aoArch','Arch of aorta'],['lbcv','Lt. brachiocephalic v.'],['svc','SVC'],['heart','Heart (RV)'],['thymus','Thymus'],['trachea','Trachea'],['ita','Internal thoracic a.'],['nodes','Parasternal nodes'],['nerve','Ant. cutaneous n.']],
 muscleLabels:[['pm','Pectoralis major'],['scm','SCM'],['sh','Sternohyoid'],['sth','Sternothyroid'],['tt','Transversus thoracis'],['ra','Rectus abdominis'],['dia','Diaphragm']],
 muscleView:r=>[[5,6,9].includes(r)?'pobl':[3,4].includes(r)?'post':'obl',520,[6,7,9,10].includes(r)?[0,-70,0]:TGT],
 levels:[['jug','Jugular notch → T2/T3 disc',LM.jugular],['ang','Sternal angle → T4-এর নিচের border',LM.angle],['xsj','Xiphisternal joint → T8/T9 (স্ক্যানে T9)',LM.xsj]],
 levelPlane:{w:150,d:190,z:-75},
 holdView:[[-.55,.05,.85],440],
 render(D,$){
  $('#attTable').innerHTML=ATT_ROWS.map(r=>`<tr><td>${r[0]}</td><td>${r[1]}</td><td>${r[2]}</td></tr>`).join('');
  $('#vivaList').innerHTML=VIVA.map(q=>`<details><summary>${q[0]}</summary><p>${q[1]}</p></details>`).join('');
  const dm=D.dims,ratio=dm.body/dm.man;
  $('#dims').innerHTML=[['মোট দৈর্ঘ্য',dm.total],['Manubrium',dm.man],['Body',dm.body],['Xiphoid',dm.xip]].map(x=>`<div><b class="big">${Math.round(x[1])}</b><span>${x[0]}</span></div>`).join('');
  $('#hyrtl').textContent=`এই মডেলে body ÷ manubrium = ${ratio.toFixed(2)}, অর্থাৎ ২-এর বেশি। এটা পুরুষের প্যাটার্ন, আর স্ক্যানটাও একজন পুরুষের। (মাপগুলো স্ক্যান থেকে নেওয়া, সব মানুষের হাড়ে কিছুটা ভিন্নতা থাকে।)`;
  $('#levelNote').textContent='একই স্ক্যানের vertebra মেপে দেখা গেছে: jugular notch T2–T3 disc-এর লেভেলে, sternal angle T4-এর নিচের border-এ (Datta-র সাথে মেলে), আর xiphisternal joint T9-এর লেভেলে (Datta বলে T8/T9 disc, অর্থাৎ প্রায় একই)। উপরের "লেভেল" মোডে নিজে ঘুরিয়ে দেখুন। জীবিত মানুষে শ্বাস নেওয়া আর ভঙ্গির সাথে এক vertebra-র মতো ওঠানামা করতে পারে।';
 }
};
/*JOINTS*/window.BONE.JOINTS={"sc":{"t":"Sterno-clavicular joint","ty":"Synovial · saddle type","d":"clavicle-এর sternal end, manubrium-এর clavicular notch আর 1st costal cartilage মিলে। মাঝে fibrocartilage-এর articular disc joint-কে দুই ভাগ করে: উপরে-বাইরে menisco-clavicular, নিচে-ভেতরে menisco-sternal compartment। Datta, পৃ. ১০৭","l":["Movements: clavicle-এর gliding আর rotation (scapula-র elevation, depression, protraction, retraction-এর সাথে)","রেফারেন্স: Datta, Superior & Inferior Extremities খণ্ড"]},"sc1":{"t":"First chondro-sternal joint","ty":"Primary cartilaginous","d":"1st costal cartilage আর manubrium-এর lateral border-এর খাঁজ; সাধারণত ২৫ বছরের পরে হাড়ে বদলে যায়। Datta, পৃ. ১৪"},"csn":{"t":"Chondro-sternal joints (2nd–7th)","ty":"Synovial","d":"2nd costal cartilage sternal angle-এ manubrium আর body-র দুই demifacet-এ বসে; 3rd–6th body-র পাশে; 7th body আর xiphoid-এর demifacet-এ। 1st ছাড়া সব chondro-sternal joint synovial। Datta, পৃ. ১৪"},"ms":{"t":"Manubrio-sternal joint","ty":"Secondary cartilaginous","d":"manubrium-এর নিচের border আর body-র উপরের প্রান্ত; সামনে sternal angle (of Louis), T4-এর নিচের border-এর লেভেলে। শ্বাসে hinge-এর মতো নড়ে (pump-handle); ৬০ বছরের পরে হাড়ে বদলে যেতে পারে। Datta, পৃ. ১১, ১৪"},"xs":{"t":"Xiphi-sternal joint","ty":"Primary cartilaginous","d":"body-র নিচের প্রান্ত আর xiphoid process; ৪০ বছরের পরে সাধারণত হাড়ে বদলে যায়। Datta, পৃ. ১১"}};/*/JOINTS*/
}
