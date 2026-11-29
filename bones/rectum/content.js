/* Rectum ও anal canal: লেখা ও কনফিগারেশন। রেফারেন্স: A.K. Datta, Essentials of Human Anatomy, Part-I, The Alimentary System: Rectum, Anal canal, পৃ. 193–202।
   PARTS = rectum-এর তিন ভাগ + anal canal-এর তিন area, REG = সম্পর্ক, TERR = artery, CH = peritoneum, development, vein, lymph, nerve। medical term সবসময় English। */
{
const D=window.DATA,M=D.meas;
const SCAN='স্ক্যান থেকে মাপা';const DT=p=>`Datta I, পৃ. ${p}`;
const SCHV='স্কিম্যাটিক পথ: স্ক্যানে এই vessel নেই; Datta-র বর্ণনা (Fig. 2.51) মেনে মাপা rectum-এর দেয়াল আর scan-এর aorta, IMA, iliac artery থেকে আঁকা';
const PARTS={
 1:{c:'#f4a261',t:'Rectum: upper third',b:'সামনে ও দুই পাশে peritoneum',d:`S3-এর সামনে sigmoid colon থেকে শুরু (sigmoid mesocolon যেখানে শেষ)। সামনে sigmoid colon আর ileum-এর coil; দুই পাশে para-rectal fossa। ${DT('193–194')}`,l:[`এই স্ক্যানে শুরু ${M.top}-এর সামনে`]},
 2:{c:'#e76f51',t:'Rectum: middle third',b:'শুধু সামনে peritoneum',d:`পাশে pelvi-rectal space আর levator ani; space-এ fat আর lateral ligament of rectum (middle rectal vessel)। ${DT('194')}`},
 3:{c:'#c44536',t:'Rectum: lower third (rectal ampulla)',b:'Non-peritoneal, ফোলা অংশ',d:`সামনে male-এ bladder-এর base, seminal vesicle, vas deferens-এর ampulla, prostate-এর পেছন (মাঝে Denonvilliers-এর recto-vesical fascia); female-এ vagina-র পেছনের দেয়াল। পাশে ischio-rectal fossa। Houston-এর ৩য় valve ampulla-র ঠিক উপরে। ${DT('194, 196')}`,l:[`এই স্ক্যানে প্রস্থ: উপরে ${M.width.up} সেমি, ampulla ${M.width.amp} সেমি (খালি অবস্থার স্ক্যান)`]},
 4:{c:'#9d4edd',t:'Anal canal: upper area',b:'~১৫ মিমি, pectinate line পর্যন্ত',d:`Plum-red mucous membrane (ভেতরে internal rectal venous plexus)। Anal column (of Morgagni) ৬–১০টা, নিচে anal valve (of Ball), anal sinus, anal gland, anal papilla। Endodermal cloaca থেকে। ${DT('199–200')}`},
 5:{c:'#4361ee',t:'Anal canal: intermediate area (pecten)',b:'~১৫ মিমি, pectinate থেকে Hilton\'s line',d:`Non-keratinised stratified squamous epithelium, sweat বা sebaceous gland নেই; নিচের স্তরের সাথে সাঁটা; bluish pink। Somatic nerve, তাই খুব সংবেদনশীল। ${DT('200')}`},
 6:{c:'#2a9d8f',t:'Anal canal: lower area (anal verge)',b:'~৮ মিমি, true skin',d:`Pigmented skin, চারদিক থেকে ভাঁজ (corrugator cutis ani); পুরুষে মোটা লোম। ${DT('200')}`}
};
const REG={
 1:{c:'#f6c7b6',t:'সামনের পৃষ্ঠ (মুক্ত)',b:'',d:'Peritoneum বা fat।'},2:{c:'#d8a7b1',t:'পেছনের পৃষ্ঠ (মুক্ত)',b:'',d:'Fat, fascia।'},
 3:{c:'#ffd6a5',t:'Urinary bladder',b:'',d:`Ampulla-র সামনে base; উপরে recto-vesical pouch। ${DT('194')}`},
 4:{c:'#b5838d',t:'Prostate',b:'',d:`Ampulla-র সামনে prostate-এর পেছনের পৃষ্ঠ; বড় prostate anus-এর ~৪ সেমি উপরে আঙুলে লাগে। Ano-rectal junction prostate-এর apex-এর লেভেলে। ${DT('193–194, 202')}`},
 5:{c:'#e9c46a',t:'Seminal vesicle',b:'',d:`Ampulla-র সামনে একজোড়া। ${DT('194')}`},6:{c:'#90be6d',t:'Vas deferens (ampulla)',b:'',d:`Ampulla-র সামনে। ${DT('194')}`},
 7:{c:'#f2e8cf',t:'Urethra',b:'',d:`Anal canal-এর সামনে perineal body; male-এ bulb of penis আর spongy urethra। ${DT('199')}`},
 9:{c:'#e8dfc9',t:'Sacrum ও coccyx',b:'',d:`মধ্যরেখায় নিচের তিন sacral piece, coccyx, ano-coccygeal raphe, ganglion impar, median sacral vessel, S3-এর সামনে superior rectal artery, Waldeyer's fascia। ${DT('194')}`},
 10:{c:'#8e2a23',t:'Piriformis',b:'',d:`দুই পাশে পেছনে; সাথে sympathetic trunk, sacral plexus-এর নিচের অংশ, pelvic splanchnic nerve। ${DT('194')}`},
 11:{c:'#a4161a',t:'Coccygeus',b:'',d:`পেছনে-পাশে। ${DT('194')}`},
 12:{c:'#bc4749',t:'Levator ani (pubococcygeus, iliococcygeus)',b:'',d:`Middle third-এর পাশে; anal canal levator ani-র ফাঁক (pelvic diaphragm) দিয়ে নামে। ${DT('194, 199')}`},
 13:{c:'#d62828',t:'Puborectalis',b:'',d:`U-আকৃতির sling ano-rectal junction-কে সামনে টেনে perineal flexure রাখে; ano-rectal ring-এর অংশ। ${DT('193–194, 202')}`},
 14:{c:'#f77f00',t:'Sphincter ani externus',b:'',d:`Voluntary; পুরো anal canal ঘিরে subcutaneous, superficial, deep অংশ। ${DT('201')}`},
 15:{c:'#f0b7a4',t:'Sigmoid colon / ileum',b:'',d:`Upper third-এর সামনে ও পাশে (para-rectal fossa)। ${DT('194')}`},
 16:{c:'#7209b7',t:'Internal iliac vessels',b:'',d:`পাশে-পেছনে। ${DT('194')}`},17:{c:'#f2e8cf',t:'Ureter',b:'',d:'পাশে।'}
};
const TERR={
 1:{c:'#b5179e',t:'Superior rectal artery',d:`IMA-র ধারাবাহিক; প্রধান artery: পুরো mucous membrane (anal valve পর্যন্ত) আর উপরের অংশের muscle। S3-এ recto-sigmoid-এর পেছনে ডান ও বাঁ শাখা, ডানটা আবার সামনে-পেছনে; দেয়াল ফুঁড়ে submucous plexus, সেখান থেকে anal column দিয়ে straight vessel নেমে pectinate-এ inferior rectal-এর সাথে মেশে। ${DT('196')}`},
 2:{c:'#e85d04',t:'Middle rectal artery',d:`Internal iliac-এর anterior division থেকে, lateral ligament দিয়ে; নিচের অংশ (muscle)। ${DT('197')}`},
 3:{c:'#3a0ca3',t:'Inferior rectal artery',d:`Internal pudendal থেকে, ischio-rectal fossa পেরিয়ে; perianal skin, sphincter; pectinate-এ superior rectal-এর সাথে মেশে। ${DT('197')}`}
};
const CH={
 peri:{1:{c:'#bde0fe',t:'সামনে ও পাশে peritoneum',d:`Upper third। ${DT('194')}`},2:{c:'#90e0ef',t:'শুধু সামনে peritoneum',d:`Middle third। এখান থেকে peritoneum male-এ bladder-এর ওপর উঠে recto-vesical pouch (তলা anus-এর ~৭.৫ সেমি উপরে); female-এ vagina ও uterus-এর ওপর recto-uterine pouch of Douglas (তলা anus-এর ~৫.৫ সেমি উপরে)। ${DT('194')}`},
       3:{c:'#9a6b4f',t:'Non-peritoneal',d:`Lower third (ampulla) আর anal canal। ${DT('194')}`}},
 dev:{1:{c:'#f4a261',t:'Hindgut (pre-allantoic) endoderm',d:`Houston-এর ৩য় valve-এর উপরের mucous membrane। উপরের chamber: faeces জমে থাকলেও defaecation শুরু হয় না। ${DT('196, 198')}`},
      2:{c:'#9d4edd',t:'Endodermal cloaca (dorsal part)',d:`৩য় valve থেকে anal valve পর্যন্ত; uro-rectal septum cloaca-কে সামনে urogenital sinus আর পেছনে rectum-এ ভাগ করে। নিচের chamber-এ faeces এলে defaecation শুরু হয়। ${DT('198–199')}`},
      3:{c:'#2a9d8f',t:'Ectodermal proctodeum',d:`Pectinate line-এর নিচে; anal membrane ফেটে যোগ। Anal membrane থেকে গেলে imperforate anus। ${DT('199–200')}`}},
 vein:{1:{c:'#4361ee',t:'Portal: superior rectal vein',d:`Plexus-এর উপরের অংশ থেকে ~৬টা vein anal column দিয়ে উঠে একসাথে, anus-এর ~৭.৫ সেমি উপরে পেছনের দেয়াল ফুঁড়ে IMV-তে। Valve নেই; portal hypertension-এ ফুলে internal piles। ${DT('197')}`},
       2:{c:'#00b4d8',t:'Systemic: middle rectal vein',d:`Plexus-এর মাঝ থেকে internal iliac vein-এ। ${DT('197')}`},
       3:{c:'#48cae4',t:'Systemic: inferior rectal vein',d:`নিচের অংশ থেকে ischio-rectal fossa পেরিয়ে internal pudendal vein-এ। Portal-systemic যোগাযোগের জায়গা। ${DT('197')}`}},
 lymph:{1:{c:'#70e000',t:'Left common iliac (+ para-rectal) node',d:`উপরের অংশ: superior rectal artery-র সাথে। ${DT('198')}`},
        2:{c:'#38b000',t:'Internal iliac node',d:`মাঝের অংশ ও anal valve পর্যন্ত নিচের অংশ। ${DT('198')}`},
        3:{c:'#ccff33',t:'Superficial inguinal node (horizontal set)',d:`Anal valve-এর নিচে। Rectum-এর lymph লম্বালম্বি চলে, তাই carcinoma-য় সাধারণত obstruction হয় না। ${DT('198, 200')}`}},
 nerve:{1:{c:'#ffb703',t:'Autonomic (সাধারণ চামড়ার অনুভূতি নেই)',d:`Sympathetic superior hypogastric plexus (L1, L2), parasympathetic pelvic splanchnic (S2–S4)। তাই internal piles-এ injection ব্যথাহীন। ${DT('198, 200')}`},
        2:{c:'#fb8500',t:'Somatic (inferior rectal nerve)',d:`Pectinate-এর নিচে সব ধরনের চামড়ার অনুভূতি; external piles আর anal fissure খুব ব্যথার। ${DT('200')}`}}
};
const ORG=(t,d='')=>({t,b:'',d});
const STR={
 rectum:ORG('Rectum ও anal canal'),
 aorta:{t:'Abdominal aorta',b:'',d:'L4-এ দুই common iliac-এ ভাগ; এখান থেকে IMA আর median sacral।',l:['স্ক্যান থেকে মাপা']},
 aIMA:{t:'Inferior mesenteric artery',b:'Origin: abdominal aorta (L3)',d:'Pelvic brim পেরিয়ে superior rectal হয়।',l:['শুরু স্ক্যানের; বাকি স্কিম্যাটিক']},
 aSR:{t:'Superior rectal artery',b:'Origin: inferior mesenteric artery',d:TERR[1].d,l:[SCHV]},
 aSRl:{t:'Superior rectal: left branch',b:'Origin: superior rectal artery',d:'দেয়াল ফুঁড়ে submucous plexus, straight vessel pectinate পর্যন্ত।',l:[SCHV]},
 aSRra:{t:'Superior rectal: right anterior branch',b:'Origin: superior rectal (right branch)',d:'ডান-সামনে।',l:[SCHV]},
 aSRrp:{t:'Superior rectal: right posterior branch',b:'Origin: superior rectal (right branch)',d:'ডান-পেছনে।',l:[SCHV]},
 aCIAR:{t:'Right common iliac artery',b:'Origin: abdominal aorta (L4)',d:'',l:['স্ক্যান থেকে']},aCIAL:{t:'Left common iliac artery',b:'Origin: abdominal aorta (L4)',d:'এর ভাগের সামনে sigmoid mesocolon-এর root-এর apex।',l:['স্ক্যান থেকে']},
 aIIAR:{t:'Right internal iliac artery',b:'Origin: right common iliac artery',d:'Anterior division থেকে middle rectal আর internal pudendal।',l:['স্ক্যান থেকে']},aIIAL:{t:'Left internal iliac artery',b:'Origin: left common iliac artery',d:'Anterior division থেকে middle rectal আর internal pudendal।',l:['স্ক্যান থেকে']},
 aMRR:{t:'Right middle rectal artery',b:'Origin: right internal iliac (anterior division)',d:TERR[2].d,l:[SCHV]},aMRL:{t:'Left middle rectal artery',b:'Origin: left internal iliac (anterior division)',d:TERR[2].d,l:[SCHV]},
 aIPR:{t:'Right internal pudendal artery',b:'Origin: right internal iliac (anterior division)',d:'Ischial spine-এর পাশ দিয়ে pudendal canal-এ।',l:[SCHV]},aIPL:{t:'Left internal pudendal artery',b:'Origin: left internal iliac (anterior division)',d:'Pudendal canal-এ।',l:[SCHV]},
 aIRR:{t:'Right inferior rectal artery',b:'Origin: right internal pudendal artery',d:TERR[3].d,l:[SCHV]},aIRL:{t:'Left inferior rectal artery',b:'Origin: left internal pudendal artery',d:TERR[3].d,l:[SCHV]},
 aMS:{t:'Median sacral artery',b:'Origin: abdominal aorta (ভাগের ঠিক উপরে, পেছনে)',d:`Sacrum-এর সামনে মধ্যরেখায়; rectum-এ সামান্য শাখা। ${DT('196')}`,l:[SCHV]},
 srDiv:{t:'Superior rectal artery-র ভাগ',b:'S3-এর লেভেলে',d:'Recto-sigmoid junction-এর পেছনে ডান ও বাঁ শাখা।',l:['জায়গা স্কিম্যাটিক']},
 anaPec:{t:'Superior–inferior rectal anastomosis',b:'Pectinate line-এ',d:'Anal column-এর straight vessel আর inferior rectal মেশে।',l:['জোড়া ০ মিমি']},
 hv1:{t:"Houston's valve 1",b:'Recto-sigmoid junction-এর কাছে',d:`Constant; anus থেকে ১২–১৪ সেমি উপরে, ডান বা বাঁ দেয়াল থেকে। ${DT('196')}`,l:[`এই স্ক্যানে anus থেকে ${M.hv.hv1} সেমি; ভাঁজ স্কিম্যাটিক`]},
 hv2:{t:"Houston's valve 2",b:'বাঁ দেয়াল',d:`Inconstant; ৩য় valve-এর ~২.৫ সেমি উপরে, upper lateral curve-এর অবতল দিকে। ${DT('196')}`,l:[`এই স্ক্যানে anus থেকে ${M.hv.hv2} সেমি; স্কিম্যাটিক`]},
 hv3:{t:"Houston's valve 3 (Kohlrausch)",b:'সবচেয়ে বড় ও constant, সামনে-ডান দেয়াল',d:`Middle lateral curve-এর অবতলে; কখনো পুরো ঘের জুড়ে (Nelaton's sphincter)। Ampulla-র ঠিক উপরে, যেখানে peritoneum সামনে থেকে উঠে যায়; rectum-কে উপর-নিচ দুই chamber-এ ভাগ করে। ${DT('196')}`,l:[`এই স্ক্যানে anus থেকে ${M.hv.hv3} সেমি (lower third-এর উপরের সীমা ধরে); স্কিম্যাটিক`]},
 hv4:{t:"Houston's valve 4",b:'বাঁ দেয়াল',d:`Inconstant; ৩য় valve-এর ~২.৫ সেমি নিচে। Valve-গুলো faeces-এর ভার রাখে; instrument সাবধানে ঢোকাতে হয়। ${DT('196')}`,l:[`এই স্ক্যানে anus থেকে ${M.hv.hv4} সেমি; স্কিম্যাটিক`]},
 pectinate:{t:'Pectinate (dentate) line',b:'Anal valve-এর রেখা, internal sphincter-এর মাঝ বরাবর',d:`Anal canal-এর watershed: উপরে endoderm, superior rectal artery, portal vein, internal iliac lymph, autonomic nerve; নিচে ectoderm, inferior rectal artery, systemic vein, superficial inguinal lymph, somatic nerve। Ano-rectal রোগের ~৮৫% এখান থেকে শুরু। ${DT('200')}`,l:[`এই স্ক্যানে anus থেকে ${M.pecFromAnus} সেমি (Datta-র অনুপাতে ভাগ); রেখা স্কিম্যাটিক`]},
 hilton:{t:"Hilton's white line",b:'Internal sphincter-এর নিচের প্রান্ত',d:`Intersphincteric groove-এর লেভেলে; anal intermuscular septum এখানে লাগে; ischio-rectal abscess সাধারণত এখানে বা নিচে খোলে। ${DT('200')}`,l:[`এই স্ক্যানে anus থেকে ${M.hilFromAnus} সেমি; স্কিম্যাটিক`]},
 col0:{t:'Anal columns (of Morgagni)',b:'৬–১০টা লম্বা ভাঁজ',d:`ভেতরে superior rectal vessel-এর শাখা আর muscularis mucosae; শিশুদের বেশি স্পষ্ট। ${DT('199')}`,l:['স্কিম্যাটিক']},
 av0:{t:'Anal valves (of Ball)',b:'Column-গুলোর নিচের মাথা জোড়া অর্ধচন্দ্র ভাঁজ',d:`উপরে anal sinus (ভেতরে anal gland-এর মুখ, infection থেকে fistula); শক্ত মলে valve ছিঁড়ে anal fissure, পাশে sentinel pile। ${DT('200')}`,l:['স্কিম্যাটিক']},
 ias0:{t:'Sphincter ani internus',b:'Involuntary',d:`Rectum-এর circular muscle মোটা হয়ে anal canal-এর উপরের তিন-চতুর্থাংশ ঘেরে; নিচের প্রান্ত Hilton's line, মাঝ pectinate line। Sympathetic উত্তেজিত করে, parasympathetic শিথিল করে। ${DT('201')}`,l:[`এই স্ক্যানে ${M.ias} সেমি; স্কিম্যাটিক আংটি`]},
 eas:{t:'Sphincter ani externus',b:'Voluntary, তিন অংশ',d:`Subcutaneous (anus ঘিরে চ্যাপ্টা ফিতা), superficial (coccyx ও ano-coccygeal raphe থেকে perineal body), deep (ano-rectal junction ঘিরে আংটি, হাড়ে লাগে না)। Nerve: pudendal-এর inferior rectal শাখা আর S4-এর perineal শাখা। ${DT('201')}`,l:[`স্ক্যানের মেশ, উচ্চতা ${M.eas} সেমি`]},
 prR:{t:'Puborectalis (right)',b:'',d:REG[13].d,l:['স্ক্যানের মেশ']},prL:{t:'Puborectalis (left)',b:'',d:REG[13].d,l:['স্ক্যানের মেশ']},
 arRing:{t:'Ano-rectal ring',b:'',d:`Internal sphincter-এর উপরের অংশ, external-এর deep অংশ আর puborectalis মিলে; কেটে ফেললে faecal incontinence। ${DT('202')}`},
 pile3:{t:'Primary internal pile: 3 o\'clock (left lateral)',b:'',d:`Lithotomy-তে নিচ থেকে দেখলে; এখানে superior rectal vein-এর শাখা আগে ফোলে। ${DT('197, 199')}`,l:['স্কিম্যাটিক']},
 pile7:{t:'Primary internal pile: 7 o\'clock (right posterior)',b:'',d:`${DT('197')}`,l:['স্কিম্যাটিক']},pile11:{t:'Primary internal pile: 11 o\'clock (right anterior)',b:'',d:`${DT('197')}`,l:['স্কিম্যাটিক']},
 ivp0:{t:'Internal rectal venous plexus',b:'Hilton\'s line-এর উপরে, mucosa আর internal sphincter-এর মাঝে',d:`উপরে superior rectal vein-এ, নিচে septum ফুঁড়ে external plexus-এ। ${DT('197')}`,l:['স্কিম্যাটিক']},
 evp0:{t:'External rectal venous plexus',b:'Anus ঘিরে, চামড়া আর subcutaneous external sphincter-এর মাঝে',d:`পাশে inferior rectal vein-এ। ${DT('197')}`,l:['স্কিম্যাটিক']},
 vSR:{t:'Superior rectal vein',b:'Drain: inferior mesenteric vein (portal)',d:CH.vein[1].d,l:['স্কিম্যাটিক']},vSRp:{t:'Superior rectal vein-এর দেয়াল ফোঁড়ার জায়গা',b:'anus থেকে ~৭.৫ সেমি',d:'দীর্ঘ কোষ্ঠকাঠিন্যে বারবার চাপ দিলে এর শাখা ফুলতে পারে।',l:['স্কিম্যাটিক']},
 lnPara:ORG('Para-rectal lymph nodes','Recto-sigmoid junction-এর দুই পাশে।'),lnII:ORG('Internal iliac lymph nodes',CH.lymph[2].d),lnCI:ORG('Left common iliac lymph nodes',CH.lymph[1].d),
 lnIng:ORG('Superficial inguinal lymph nodes (horizontal set)',CH.lymph[3].d),
 rvPouch:{t:'Recto-vesical pouch-এর তলা',b:'',d:CH.peri[2].d,l:[`এই স্ক্যানে anus থেকে ${M.rvp} সেমি (ampulla-র উপরের সীমা ধরে)`]},
 waldeyer:{t:"Fascia of Waldeyer",b:'',d:`Ano-rectal junction থেকে coccyx পর্যন্ত pelvic fascia-র মোটা চাদর; rectum-কে ধরে রাখে। ${DT('194, 198')}`,l:['স্কিম্যাটিক']},
 latLig:{t:'Lateral ligament of rectum',b:'',d:`Pelvic fascia-র ফিতা; middle rectal vessel বহন করে, rectum-কে ধরে রাখে। ${DT('194, 198')}`,l:['স্কিম্যাটিক']},
 colon:ORG('Sigmoid colon'),ileum:ORG('Ileum'),bladder:ORG('Urinary bladder'),prostate:ORG('Prostate'),sv:ORG('Seminal vesicle'),vd:ORG('Vas deferens'),urethra:ORG('Urethra'),
 sacrum:ORG('Sacrum'),hip:ORG('Hip bone'),L5:ORG('L5 vertebra'),piriformis:ORG('Piriformis'),coccygeus:ORG('Coccygeus'),pubococcygeus:ORG('Pubococcygeus (levator ani)'),
 iliococcygeus:ORG('Iliococcygeus (levator ani)'),iiv:ORG('Internal iliac vein','Middle rectal vein এখানে।'),eia:ORG('External iliac artery'),civ:ORG('Common iliac vein'),ureter:ORG('Ureter'),ivc:ORG('Inferior vena cava')
};
for(let i=0;i<24;i++){STR['col'+i]=STR.col0;STR['av'+i]=STR.av0;STR['ias'+i]=STR.ias0;STR['ivp'+i]=STR.ivp0;STR['evp'+i]=STR.evp0}
const LAT=M.lat||[];
const LMX={
 flexSac:['Sacral flexure (curve)',`পেছনে sacrum-এর খোঁদলের দিকে উত্তল। ${DT('194')}`,()=>[SCAN,'Rectum-এর সবচেয়ে পেছনের বিন্দু']],
 flexPer:['Perineal flexure (ano-rectal junction)',`Ano-rectal junction-এ সামনে উত্তল; puborectalis sling টেনে রাখে। Ampulla হঠাৎ সরু হয়; male-এ prostate-এর apex-এর লেভেলে; coccyx-এর tip-এর ২–৩ সেমি সামনে ও একটু নিচে। ${DT('193–194, 199')}`,()=>[`এই স্ক্যানে coccyx-এর কাছের sacrum-এর শেষ থেকে ${M.arFromCoccyx} সেমি; rectum আর anal canal-এর অক্ষের কোণ ${M.arAngle}°`]],
 rsJ:['Recto-sigmoid junction',`S3-এর সামনে, sigmoid mesocolon-এর শেষে; Datta মতে rectum ১২ সেমি, anal canal ৩.৮ সেমি। ${DT('193, 199')}`,()=>[`এই স্ক্যানে ${M.top}-এর সামনে; rectum ${M.len.rect} সেমি, anal canal ${M.len.anal} সেমি`]],
 anus:['Anus (anal orifice)',`দুই নিতম্বের খাঁজে, coccyx-এর tip-এর ~৪ সেমি নিচে-সামনে। ${DT('199')}`,()=>[SCAN]]};
['lat1','lat2','lat3'].forEach((k,i)=>{const o=LAT[i];if(!o)return;LMX[k]=[`Lateral curve ${i+1} (${o.side==='R'?'ডানে':'বাঁয়ে'} উত্তল)`,`Datta: তিনটা lateral curve: উপরেরটা ডানে উত্তল (S3–S4), মাঝেরটা সবচেয়ে স্পষ্ট বাঁয়ে উত্তল (sacro-coccygeal junction), নিচেরটা ডানে উত্তল (coccyx-এর tip)। অবতল দিকে Houston's valve। ${DT('194')}`,()=>[`এই স্ক্যানে ${o.level}-এর লেভেলে, মধ্যরেখা থেকে ${Math.abs(o.dx).toFixed(1)} সেমি (স্ক্যানের rectum পাশাপাশি প্রায় সোজা)`]]});
function lmInfo(id){
 let m=id.match(/^r~(\d+)$/);if(m){const o=REG[m[1]];return {inf:{...o,l:[SCAN,'Surface-এর বাইরের দিকে সোজা গেলে প্রথম যে structure']},lab:o.t,kind:'lm',type:'surf',quiz:true,quizName:o.t,show:['rel','relP']}}
 m=id.match(/^p~(\d+)$/);if(m){const o=PARTS[m[1]];return {inf:o,lab:o.t,kind:'lm',type:'part',quiz:true,quizName:o.t,show:'parts'}}
 if(LMX[id]){const o=LMX[id];return {inf:{t:o[0],b:'',d:o[1],l:o[2]()},lab:o[0],kind:'lm',type:'elev',quiz:true,quizName:o[0],show:id.startsWith('lat')||id==='flexSac'?'curves':['parts','curves']}}
 if(STR[id]){const o=STR[id];
  const ty=/^a[A-Z]/.test(id)||id==='aorta'||id==='srDiv'||id==='anaPec'?'art':id.startsWith('ln')?'node':id.startsWith('v')||id.startsWith('pile')||id.endsWith('vp0')?'ven':/^(hv|col|av|pect|hilt)/.test(id)?'open':/^(ias|eas|pr|arR)/.test(id)?'groove':'elev';
  const sh=/^(hv|col|av)/.test(id)?'inside':/^(pect|hilt)/.test(id)?['inside','dev','nerve']:/^(ias|eas|pr|arR)/.test(id)?'sph':id.startsWith('ln')?'lymph':/^(v|pile|ivp|evp)/.test(id)?['vein','inside']:/^(rvP|wald|latL)/.test(id)?'peri':'blood';
  return {inf:o,lab:o.t,kind:'lm',type:ty,quiz:true,quizName:o.t,show:sh}}
 return {inf:{t:id,b:'',d:''},lab:id,kind:'lm',type:'part',quiz:false,show:'none'};
}
const STYLE={art:['#e0443e',1],vein:['#4361ee',1],line:['#ff006e',1],col:['#c9184a',1],ias:['#e5989b',.9],pile:['#7209b7',1],lymph:['#70e000',1],valve:['#f4acb7',1],fascia:['#cdb4db',.45],
 colon:['#e2a98f',1],ileum:['#f0b7a4',1],bladder:['#ffd6a5',.85],prostate:['#b5838d',1],sv:['#e9c46a',1],vd:['#90be6d',1],urethra:['#f2e8cf',1],bone2:['#e8dfc9',1],artery:['#e0443e',1],ureter:['#f2e8cf',1]};
const VIEWS={ant:[0,.05,1],post:[0,.05,-1],rlat:[-1,.05,.0001],llat:[1,.05,.0001],inf:[0,-1,.05],sup:[0,1,.1],aobl:[-.6,.1,.8]};
const CUTS={
 sag:{t:'Mid-sagittal',n:[1,0,0],o:M.cut.x,view:[[-1,.05,.05],300],card:{t:'Mid-sagittal কাটা',b:'ডান অর্ধেক সরানো',d:'Houston-এর valve, anal column, anal valve, pectinate আর Hilton\'s line, internal sphincter।'}},
 cor:{t:'Coronal',n:[0,0,-1],o:-(M.c.ar[2]),view:[[0,.05,1],260,M.c.ar],card:{t:'Coronal কাটা',b:'সামনের অর্ধেক সরানো',d:'Anal canal-এর ভেতর সামনে থেকে।'}}};
const B={id:'rectum',startMode:'parts',PARTS,REG,TERR,CH,STR,STYLE,views:VIEWS,target:[0,0,0],dist:420,cuts:CUTS,minDist:30,maxDist:1100,innerP:false,
 baseColor:'#e2a08f',boneRough:.5,cutCap:'#b4675c',boneLook:{f:.35,b:.3,m:.15,tr:.3,cc:.55,sh:.3},peelBone:false,partLabel:'Part',regLabel:'Relation',terrLabel:'Artery',
 MK:[['part','Part'],['elev','Flexure, landmark'],['open','Valve, line'],['groove','Sphincter'],['surf','Relation'],['art','Artery'],['ven','Vein'],['node','Lymph node']],
 mkNote:'বিন্দুতে বা rectum-এর গায়ে ট্যাপ করলে নাম আসে। পাশের organ দুইবার ট্যাপে (বা চেপে ধরে) সরান।',
 modes:{
  parts:{paint:'parts',layers:{pelvis:1},view:['rlat',420],card:{t:'Rectum ও anal canal',b:'Rectum ১২ সেমি + anal canal ৩.৮ সেমি',d:`Large gut-এর নিচের ফোলা অংশ, pelvis-এ; taenia, sacculation, appendices epiploicae আর mesentery নেই। S3-এর সামনে শুরু, sacro-coccygeal বাঁক বরাবর নেমে coccyx-এর tip-এর ২–৩ সেমি সামনে হঠাৎ নিচে-পেছনে ঘুরে anal canal। মানুষে সোজা নয়, তাই নামটা ভুল। ${DT('193, 199')}`,l:[`এই স্ক্যানে rectum ${M.len.rect} সেমি, anal canal ${M.len.anal} সেমি`,'Ano-rectal junction = puborectalis sling-এর লেভেল; anal canal-এর তিন area Datta-র অনুপাতে (১৫:১৫:৮)']}},
  curves:{paint:'parts',layers:{pelvis:1},view:['rlat',420],card:{t:'বাঁক',b:'সামনে-পেছনে ২টা, পাশাপাশি ৩টা',d:`Sacral curve পেছনে উত্তল, perineal curve সামনে উত্তল। Lateral curve তিনটা: ডানে, বাঁয়ে (সবচেয়ে স্পষ্ট), ডানে; এগুলো rudimentary sacculation, অবতলে Houston's valve। ${DT('194')}`,l:[SCAN]}},
  rel:{paint:'reg',layers:{},view:['ant',420],card:{t:'সামনের সম্পর্ক',b:'রঙ = কী ছোঁয়',d:`${PARTS[3].d}`,l:[SCAN,'Organ দেখতে লেয়ার চালু করুন']}},
  relP:{paint:'reg',layers:{},view:['post',420],card:{t:'পেছনের ও পাশের সম্পর্ক',b:'রঙ = কী ছোঁয়',d:REG[9].d+' '+REG[10].d,l:[SCAN]}},
  peri:{paint:'ch',chan:'peri',chLabel:'Peritoneum',layers:{fascia:1},view:['rlat',420],card:{t:'Peritoneum ও support',b:'উপর থেকে নিচে কমে',d:`${CH.peri[2].d} Support: puborectalis sling, pelvic fascia (Waldeyer's fascia, lateral ligament), pelvi-rectal ও ischio-rectal fat। ${DT('194, 198')}`,l:['সীমা স্কিম্যাটিক (দেয়ালের দিক থেকে)']}},
  blood:{paint:'terr',layers:{art:1},boneOp:.65,view:['aobl',480],card:{t:'Artery',b:'Aorta থেকে: IMA → superior rectal; common iliac → internal iliac → middle rectal, internal pudendal → inferior rectal; median sacral',d:`পাঁচটা rectal artery: একটা superior, দুটো middle, দুটো inferior। ${TERR[1].d}`,l:[SCHV,'প্রতিটা artery-তে ট্যাপ করলে origin; সব জোড়া ০ মিমি']}},
  vein:{paint:'ch',chan:'vein',chLabel:'Vein',layers:{vein:1},boneOp:.8,view:['inf',300],card:{t:'Vein ও piles',b:'Portal-systemic যোগাযোগ',d:`Annulus haemorrhoidalis: internal আর external plexus। Pectinate-এর উপরে ফোলা vein = internal piles (উজ্জ্বল লাল রক্তপাত, ব্যথাহীন), নিচে = external piles (চামড়ায় ঢাকা, ব্যথা)। Primary internal piles ৩, ৭, ১১ টায় (নিচ থেকে দেখে)। ${DT('197, 199–200')}`,l:['Plexus ও piles স্কিম্যাটিক']}},
  lymph:{paint:'ch',chan:'lymph',chLabel:'Lymph',layers:{lymph:1,art:1},view:['aobl',520],card:{t:'Lymph drainage',b:'উপর, মাঝ, নিচ',d:`${CH.lymph[1].d} ${CH.lymph[2].d} ${CH.lymph[3].d}`,l:['Node স্কিম্যাটিক']}},
  nerve:{paint:'ch',chan:'nerve',chLabel:'Nerve',view:['rlat',380],card:{t:'Nerve',b:'Pectinate line সীমা',d:`${CH.nerve[1].d} ${CH.nerve[2].d}`}},
  dev:{paint:'ch',chan:'dev',chLabel:'Development',view:['rlat',380],card:{t:'Development',b:'তিন উৎস',d:`${CH.dev[1].d} ${CH.dev[2].d} ${CH.dev[3].d} Anomaly: imperforate anus, recto-vesical / recto-urethral / recto-vaginal fistula, ectopic anus, undivided cloaca। ${DT('198–199')}`}},
  inside:{paint:'parts',layers:{inside:1},cuts:['sag','cor'],markers:true,clipLayers:['inside'],view:null,card:CUTS.sag.card},
  sph:{paint:'parts',layers:{sph:1,lev:1},view:['aobl',300,M.c.ar],card:{t:'Sphincter ও pelvic floor',b:'Internal, external, puborectalis',d:`${STR.ias0.d} ${STR.eas.d} ${STR.arRing.d}`,l:['Internal sphincter স্কিম্যাটিক; external sphincter, puborectalis, levator ani স্ক্যানের মেশ']}},
  quiz:{paint:'parts'}
 },relLegend:[],relLabels:[],muscleLabels:[],mkLift:2};
B.lmInfo=lmInfo;window.BONE=B;
}
