/* Caecum, vermiform appendix ও colon: লেখা ও কনফিগারেশন। রেফারেন্স: A.K. Datta, Essentials of Human Anatomy, Part-I, The Alimentary System: Large gut, পৃ. 183–193।
   PARTS = caecum থেকে sigmoid + appendix-এর base/body/tip, REG = সম্পর্ক, TERR = artery territory, CH.peri = peritoneum, CH.dev = midgut/hindgut। medical term সবসময় English। */
{
const D=window.DATA,M=D.meas;
const SCAN='স্ক্যান থেকে মাপা';const DT=p=>`Datta I, পৃ. ${p}`;
const SCHV='স্কিম্যাটিক পথ: স্ক্যানে এই vessel নেই; Datta-র বর্ণনা (Fig. 2.33, 2.35, 2.38) মেনে মাপা colon-এর mesocolic border আর scan-এর SMA/IMA থেকে আঁকা';
const dx=o=>o.dx<0?`মধ্যরেখার ${(-o.dx).toFixed(1)} সেমি ডানে`:o.dx>0?`মধ্যরেখার ${o.dx.toFixed(1)} সেমি বাঁয়ে`:'মধ্যরেখায়';
const L=M.len;
const CLOCK={12:'Retro-caecal / retro-colic (12 o\'clock)',11:'Sub-caecal / paracolic (11 o\'clock)',1:'Retro-caecal দিকে (12–2 o\'clock-এর মাঝে)',2:'Splenic (2 o\'clock)',3:'Promontoric (3 o\'clock)',4:'Pelvic (4 o\'clock)',5:'Pelvic থেকে mid-inguinal-এর মাঝে',6:'Mid-inguinal (6 o\'clock)',7:'Mid-inguinal দিকে',8:'Paracolic দিকে',9:'Paracolic দিকে',10:'Sub-caecal / paracolic দিকে'};
const PARTS={
 1:{c:'#f7b267',t:'Caecum',b:'Large gut-এর শুরু, right iliac fossa',d:`Taeniae coli-সহ অসমান থলি (cul-de-sac); দৈর্ঘ্য ৬ সেমি, প্রস্থ ৭.৫ সেমি (প্রস্থ বেশি)। সাধারণত চারদিকেই peritoneum। Transtubercular plane-এ ascending colon-এ চলে যায়, নিচে inguinal ligament-এর lateral অর্ধেকের ওপর থাকে। চার ধরন: foetal (conical, ২%), infantile (quadrate, ৩%), adult (ডান saccule বড়, ৯০%), exaggerated (৪–৫%)। ${DT('185')}`,l:[`এই স্ক্যানে ileo-caecal junction-এর নিচের অংশ: উচ্চতা ${M.caeSize.L} সেমি, প্রস্থ ${M.caeSize.B} সেমি (স্ক্যানের caecum ছোট)`]},
 2:{c:'#f4845f',t:'Ascending colon',b:'~১৫ সেমি, ব্যাস ৫ সেমি',d:`Transtubercular plane থেকে right colic flexure পর্যন্ত উঠে, right lateral plane-এর ঠিক বাইরে। সামনে ও দুই পাশে peritoneum, পেছন non-peritoneal: fascia iliaca (right ilio-psoas), ilio-lumbar ligament, quadratus lumborum, thoraco-lumbar fascia, right kidney-র lower pole, ilio-inguinal ও ilio-hypogastric nerve। ${DT('190')}`,l:[`এই স্ক্যানে কেন্দ্ররেখা বরাবর ${L.asc} সেমি`]},
 3:{c:'#c44536',t:'Right colic (hepatic) flexure',b:'Ascending → transverse',d:`Right lumbar region-এ; transpyloric plane-এর ~২.৫ সেমি নিচে, মধ্যরেখার ~১০ সেমি ডানে। সামনে-উপরে liver-এর colic impression, পেছনে right kidney-র lower pole (non-peritoneal), medially duodenum-এর second part আর gall bladder-এর fundus। ${DT('190')}`,l:[`এই স্ক্যানে ${M.rf.level}, ${dx(M.rf)}`]},
 4:{c:'#9d4edd',t:'Transverse colon',b:'~৫০ সেমি, ঝুলে থাকা লুপ',d:`Right থেকে left flexure পর্যন্ত নিচে-সামনে উত্তল বাঁক; transverse mesocolon দিয়ে pancreas-এর body-র anterior border থেকে ঝোলে। ব্যাস ডান দিকে ৫, বাঁ দিকে ৩.৫–৪ সেমি। উপরে liver, gall bladder, stomach-এর greater curvature, spleen; নিচে small gut-এর coil; সামনে greater omentum ও anterior abdominal wall; পেছনে duodenum-এর second part, pancreas-এর head, DJ flexure, root of mesentery, jejunum। ${DT('190–191')}`,l:[`এই স্ক্যানে ${L.tra} সেমি (স্ক্যানের লুপ টানটান, বইয়ের চেয়ে খাটো)`]},
 5:{c:'#4361ee',t:'Left colic (splenic) flexure',b:'Transverse → descending',d:`Left hypochondrium-এ; transpyloric plane-এর ~২.৫ সেমি উপরে, মধ্যরেখার ~১০ সেমি বাঁয়ে। Right flexure-এর চেয়ে বেশি তীক্ষ্ণ, গভীরে ও উঁচুতে। Phrenico-colic ligament দিয়ে diaphragm থেকে ঝোলে (spleen-এর lateral end-এর নিচে)। উপরে spleen ও pancreas-এর tail, সামনে stomach, পেছনে-medially left kidney, পেছনে-laterally diaphragm। ${DT('191')}`,l:[`এই স্ক্যানে ${M.lf.level}, ${dx(M.lf)}; right flexure-এর চেয়ে ${M.lfHigher} সেমি উঁচু`]},
 6:{c:'#2a9d8f',t:'Descending colon',b:'~২৫ সেমি, ব্যাস ৩.৫ সেমি',d:`Left colic flexure থেকে left pelvic brim পর্যন্ত; নিচের অংশকে iliac colon বলে। সামনে ও পাশে peritoneum, পেছন সাধারণত non-peritoneal: left kidney-র lower pole, left ilio-psoas, quadratus lumborum, subcostal, ilio-hypogastric, ilio-inguinal nerve, left gonadal vessel, femoral nerve, left external iliac vessel। ${DT('192')}`,l:[`এই স্ক্যানে ${L.desc} সেমি`]},
 7:{c:'#d81159',t:'Sigmoid colon',b:'গড়ে ৪০ সেমি, ব্যাস ৩.৫ সেমি',d:`Left pelvic brim থেকে S3-এর সামনে recto-sigmoid junction পর্যন্ত; sigmoid mesocolon দিয়ে ঝোলা "∽" লুপ। তিন অংশ: first খাড়া (left pelvic wall বরাবর), second আড়াআড়ি (bladder/uterus আর rectum-এর মাঝে), third তেরছা S3-এ। লম্বা লুপ আর খাটো mesocolon হলে পেঁচিয়ে volvulus। ${DT('192–193')}`,l:[`এই স্ক্যানে ${L.sig} সেমি (rectum-এর ছোঁয়া পর্যন্ত)`]},
 11:{c:'#ffd166',t:'Appendix: base',b:'Caecum-এর posteromedial দেয়ালে',d:`Ileo-caecal junction-এর ~২ সেমি নিচে; caecum-এর তিনটা taenia এখানে মেলে, তাই operation-এ appendix খোঁজার পথপ্রদর্শক। Surface-এ: transtubercular আর right lateral plane-এর ছেদবিন্দুর ~২ সেমি নিচে। ${DT('185, 187')}`,l:[`এই স্ক্যানে ileo-caecal junction-এর ${M.appBaseBelowIC} সেমি নিচে`]},
 12:{c:'#06d6a0',t:'Appendix: body',b:'সরু নল, worm-এর মতো',d:`ভেতরের canal caecum-এ খোলে (valve of Gerlach)। Meso-appendix-এর মুক্ত কিনারা যেখানে শেষ সেখানে body বেঁকে যায়, তাই "vermiform"। Taeniae, sacculation, appendices epiploicae নেই। দৈর্ঘ্য ২–২০ সেমি, গড়ে ৯ সেমি। ${DT('187')}`,l:[`এই স্ক্যানে দৈর্ঘ্য ${M.appLen} সেমি`]},
 13:{c:'#118ab2',t:'Appendix: tip',b:'সবচেয়ে কম রক্ত',d:`Appendicular artery end artery, tip সবচেয়ে কম vascular: artery বন্ধ হলে tip-এ gangrene। Tip-এর দিক অনুযায়ী ধরন (Fig. 2.41): retro-caecal ১২ টা (৬০%+), pelvic ৪ টা (৩০%+), sub-caecal/paracolic ১১ টা (~২%), splenic ২ টা (১–২%; pre-ileal সবচেয়ে বিপজ্জনক), promontoric ৩ টা, mid-inguinal ৬ টা (খুব কম)। ${DT('187–188')}`,l:[`এই স্ক্যানে tip ${M.appAng}° দিকে (সামনে থেকে ঘড়ি): ${CLOCK[M.appClock]}`]}
};
const REG={
 1:{c:'#f6c7b6',t:'সামনের পৃষ্ঠ (মুক্ত)',b:'',d:'সামনে peritoneal cavity বা greater omentum।'},2:{c:'#d8a7b1',t:'পেছনের পৃষ্ঠ (মুক্ত)',b:'',d:'Fat ও fascia।'},
 3:{c:'#8d5a3c',t:'Liver (colic impression)',b:'',d:`Right colic flexure আর transverse colon-এর ডান অংশের উপরে-সামনে। ${DT('190')}`},
 4:{c:'#5f9e4a',t:'Gall bladder',b:'',d:`Right flexure-এর medially fundus; transverse colon-এর উপরে fundus ও body। ${DT('190')}`},
 5:{c:'#e8a87c',t:'Stomach',b:'',d:`Transverse colon-এর উপরে greater curvature; left flexure-এর সামনে (lesser sac দিয়ে আলাদা)। ${DT('190–191')}`},
 6:{c:'#7b2d26',t:'Spleen',b:'',d:`Transverse colon-এর বাঁ মাথা আর left flexure-এর উপরে lateral end। ${DT('190–191')}`},
 7:{c:'#e6c27a',t:'Pancreas',b:'',d:`Transverse colon-এর পেছনে head; left flexure-এর উপরে tail; mesocolon-এর root body-র anterior border-এ। ${DT('190–191')}`},
 9:{c:'#c9a227',t:'Duodenum',b:'',d:`Right flexure-এর medially আর transverse colon-এর পেছনে second part; mesocolon-এর নিচে third ও fourth part। ${DT('190–191')}`},
 10:{c:'#b0413e',t:'Right kidney',b:'',d:`Ascending colon আর right flexure-এর পেছনে lower pole। ${DT('190')}`},
 11:{c:'#c75b55',t:'Left kidney',b:'',d:`Left flexure-এর পেছনে-medially আর descending colon-এর পেছনে lower pole। ${DT('191–192')}`},
 12:{c:'#6a994e',t:'Psoas major',b:'',d:`Caecum, ascending ও descending colon-এর পেছনে (fascia iliaca দিয়ে ঢাকা ilio-psoas)। Retro-caecal appendicitis-এ hip extend করলে ব্যথা (psoas test)। ${DT('185, 189')}`},
 13:{c:'#a7c957',t:'Iliacus (iliac fossa)',b:'',d:`Caecum-এর পেছনে fascia iliaca-র নিচে; lateral femoral cutaneous nerve, femoral nerve। ${DT('185')}`},
 14:{c:'#90be6d',t:'Quadratus lumborum',b:'',d:`Ascending ও descending colon-এর পেছনে। ${DT('190, 192')}`},
 15:{c:'#f0b7a4',t:'Small gut (ileum, jejunum)',b:'',d:`Caecum খালি থাকলে সামনে ileum-এর coil; transverse colon-এর নিচে; sigmoid-এর চারপাশে। ${DT('185, 191–192')}`},
 16:{c:'#8e2a23',t:'Anterior abdominal wall',b:'',d:`Caecum আর transverse colon-এর সামনে। ${DT('185, 191')}`},
 17:{c:'#b5838d',t:'Diaphragm',b:'',d:`Left flexure-এর পেছনে-laterally; phrenico-colic ligament এখান থেকে। ${DT('191')}`},
 18:{c:'#ffd6a5',t:'Urinary bladder',b:'',d:`Sigmoid-এর second part-এর নিচে (female-এ uterus)। ${DT('192')}`},
 19:{c:'#f2e8cf',t:'Ureter',b:'',d:`Sigmoid mesocolon-এর root-এর apex-এর পেছনে left ureter (intersigmoid recess)। ${DT('192–193')}`}
};
const TERR={
 1:{c:'#2a9d8f',t:'Ileocolic artery',d:`SMA-র শেষ শাখা। Inferior division: anterior caecal (superior ileo-caecal fold দিয়ে), posterior caecal (caecum আর appendix-এর base), appendicular, ileal; superior division: ascending colon-এর নিচের অংশ। ${DT('185–186, 189–190')}`},
 2:{c:'#e76f51',t:'Right colic artery',d:`SMA থেকে; ascending colon-এর উপরের অংশ ও right flexure; ileocolic-এর সাথে মিলে marginal artery। ${DT('190')}`},
 3:{c:'#f4a261',t:'Middle colic artery',d:`SMA থেকে transverse mesocolon-এ; right ও left শাখা transverse colon-এর ডান দুই-তৃতীয়াংশ। ${DT('191')}`},
 4:{c:'#4361ee',t:'Left colic artery',d:`IMA থেকে; ascending শাখা transverse colon-এর বাঁ এক-তৃতীয়াংশ আর left flexure, descending শাখা descending colon। ${DT('191–192')}`},
 5:{c:'#7209b7',t:'Sigmoid arteries',d:`IMA থেকে ৩–৪টা; sigmoid-এর বেশিরভাগ আর descending colon-এর নিচের অংশ; নিচের অংশে superior rectal-এর recurrent শাখা। ${DT('192')}`},
 6:{c:'#06d6a0',t:'Appendicular artery',d:`Ileocolic-এর inferior division থেকে, terminal ileum-এর পেছন দিয়ে meso-appendix-এর মুক্ত কিনারায়; পুরো appendix; recurrent শাখা base-এ posterior caecal-এর সাথে মেশে। End artery। ${DT('189')}`}
};
const CH={
 peri:{1:{c:'#bde0fe',t:'Peritoneum দিয়ে ঢাকা',d:`Caecum সাধারণত চারদিকে; ascending ও descending colon-এর সামনে ও পাশে; transverse ও sigmoid প্রায় পুরোটা। ${DT('185, 190–192')}`},
       2:{c:'#9a6b4f',t:'Non-peritoneal (retroperitoneal)',d:`Ascending, descending colon আর দুই flexure-এর পেছন posterior abdominal wall-এ আটকানো। ${DT('190–192')}`},
       3:{c:'#ff006e',t:'Mesocolon লাগার রেখা',d:`Transverse colon-এ taenia mesocolica বরাবর transverse mesocolon; sigmoid-এ sigmoid mesocolon। এখানে vessel ঢোকে-বেরোয়। ${DT('190–192')}`}},
 dev:{1:{c:'#f4a261',t:'Midgut',d:`Caecum, appendix, ascending colon আর transverse colon-এর ডান দুই-তৃতীয়াংশ: midgut-এর U-loop-এর distal limb থেকে; artery SMA, nerve superior mesenteric plexus (T10–L1 ও vagus)। ${DT('186, 191')}`},
      2:{c:'#4361ee',t:'Hindgut',d:`Transverse colon-এর বাঁ এক-তৃতীয়াংশ থেকে sigmoid: hindgut-এর proximal অংশ; artery IMA, parasympathetic pelvic splanchnic (S2–S4)। মাঝের সীমা posterior intestinal portal (কখনো mid-colic sphincter)। ${DT('191')}`}}
};
const ORG=(t,d='')=>({t,b:'',d});
const STR={
 colon:ORG('Colon'),appendix:ORG('Vermiform appendix'),
 aorta:{t:'Abdominal aorta',b:'',d:'এখান থেকে SMA (L1) আর IMA (L3)।',l:['স্ক্যান থেকে মাপা']},
 aSMA:{t:'Superior mesenteric artery',b:'Origin: abdominal aorta (L1)',d:'Midgut-এর artery; ডান দিক থেকে middle colic, right colic, ileocolic।',l:['শুরুর অংশ স্ক্যানের; root of mesentery-র ভেতরের পথ স্কিম্যাটিক']},
 aIMA:{t:'Inferior mesenteric artery',b:'Origin: abdominal aorta (L3)',d:'Hindgut-এর artery; left colic, sigmoid arteries, শেষে superior rectal।',l:['শুরুর অংশ স্ক্যানের; বাকি স্কিম্যাটিক']},
 aMC:{t:'Middle colic artery',b:'Origin: superior mesenteric artery',d:TERR[3].d,l:[SCHV]},
 aMCr:{t:'Middle colic: right branch',b:'Origin: middle colic artery',d:'Right colic-এর সাথে marginal artery-তে মেশে।',l:[SCHV]},
 aMCl:{t:'Middle colic: left branch',b:'Origin: middle colic artery',d:'Left colic-এর ascending শাখার সাথে মেশে (transverse mesocolon-এ; midgut-hindgut সীমা)।',l:[SCHV]},
 aRC:{t:'Right colic artery',b:'Origin: superior mesenteric artery',d:TERR[2].d,l:[SCHV]},
 aRCu:{t:'Right colic: ascending branch',b:'Origin: right colic artery',d:'Middle colic-এর right branch-এর সাথে মেশে।',l:[SCHV]},
 aRCd:{t:'Right colic: descending branch',b:'Origin: right colic artery',d:'Ileocolic-এর colic শাখার সাথে মেশে।',l:[SCHV]},
 aIC:{t:'Ileocolic artery',b:'Origin: superior mesenteric artery',d:TERR[1].d,l:[SCHV]},
 aICc:{t:'Ileocolic: colic branch',b:'Origin: ileocolic artery',d:'Ascending colon-এর নিচের অংশ; right colic-এর সাথে মেশে।',l:[SCHV]},
 aICi:{t:'Ileocolic: ileal branch',b:'Origin: ileocolic artery',d:'Terminal ileum; SMA-র শেষ ileal শাখার সাথে মেশে।',l:[SCHV]},
 aCA:{t:'Anterior caecal artery',b:'Origin: ileocolic artery (inferior division)',d:`Superior ileo-caecal fold দিয়ে caecum-এর সামনে। ${DT('185')}`,l:[SCHV]},
 aCP:{t:'Posterior caecal artery',b:'Origin: ileocolic artery (inferior division)',d:`Caecum-এর পেছন আর appendix-এর base। ${DT('185–186')}`,l:[SCHV]},
 aApp:{t:'Appendicular artery',b:'Origin: ileocolic artery (inferior division)',d:TERR[6].d,l:[SCHV]},
 aAppR:{t:'Appendicular artery: recurrent branch',b:'Origin: appendicular artery',d:`Base-এর দিকে ফিরে posterior caecal artery-র সাথে মেশে। ${DT('189')}`,l:[SCHV]},
 aLC:{t:'Left colic artery',b:'Origin: inferior mesenteric artery',d:TERR[4].d,l:[SCHV]},
 aLCa:{t:'Left colic: ascending branch',b:'Origin: left colic artery',d:'Transverse colon-এর বাঁ এক-তৃতীয়াংশ ও left flexure; middle colic-এর সাথে মেশে।',l:[SCHV]},
 aLCd:{t:'Left colic: descending branch',b:'Origin: left colic artery',d:'Descending colon; সবচেয়ে উপরের sigmoid artery-র সাথে মেশে।',l:[SCHV]},
 aSG0:{t:'Sigmoid artery (1st)',b:'Origin: inferior mesenteric artery',d:TERR[5].d,l:[SCHV]},aSG1:{t:'Sigmoid artery (2nd)',b:'Origin: inferior mesenteric artery',d:TERR[5].d,l:[SCHV]},
 aSG2:{t:'Sigmoid artery (lowest)',b:'Origin: inferior mesenteric artery',d:'Superior rectal-এর recurrent শাখার সাথে মেশে।',l:[SCHV]},
 aSR:{t:'Superior rectal artery',b:'Origin: inferior mesenteric artery (শেষ অংশ)',d:'Pelvis-এ নেমে rectum-এ।',l:[SCHV]},
 aSRr:{t:'Superior rectal: recurrent branch',b:'Origin: superior rectal artery',d:`Sigmoid-এর নিচের অংশ; সবচেয়ে নিচের sigmoid artery-র সাথে মেশে। ${DT('192')}`,l:[SCHV]},
 aMarg:{t:'Marginal artery of Drummond',b:'Ileocolic থেকে sigmoid পর্যন্ত সব colic শাখার মিলন',d:`Colon-এর mesocolic border-এর পাশে টানা অবিচ্ছিন্ন artery: ileocolic, right colic, middle colic (SMA) আর left colic, sigmoid (IMA)-এর শাখা পরপর মিলে তৈরি। এখান থেকে vasa longa ও vasa brevia। ${DT('184, 190–192')}`,l:[SCHV,'প্রতিটা শাখা ঠিক এই রেখায় এসে মেশে (জোড়ার দূরত্ব ০ মিমি)']},
 phrenicocolic:{t:'Phrenico-colic ligament',b:'',d:`Left colic flexure থেকে diaphragm পর্যন্ত ত্রিকোণ peritoneal fold, spleen-এর lateral end-এর নিচ দিয়ে; spleen-এর নিচের ঠেকনা। ${DT('191')}`,l:['স্কিম্যাটিক']},
 mesoApp:{t:'Meso-appendix',b:'',d:`ত্রিকোণ peritoneal fold, ileum-এর mesentery-র পেছনের (বাঁ) স্তর থেকে; পুরো appendix ঢাকে, মুক্ত কিনারায় appendicular vessel। প্রস্থ appendix-এর দৈর্ঘ্যের চেয়ে কম, তাই appendix বাঁকা। ${DT('187–189')}`,l:['স্কিম্যাটিক পর্দা: terminal ileum থেকে appendix পর্যন্ত']},
 tLib:{t:'Taenia libera',b:'',d:`Vertical colon-এ সামনের পৃষ্ঠে; transverse colon-এ নিচের পৃষ্ঠে। ${DT('184, 190–191')}`,l:['স্কিম্যাটিক রেখা: প্রতিটা কাটায় নির্দিষ্ট দিকের সবচেয়ে বাইরের বিন্দু']},
 tMes:{t:'Taenia mesocolica',b:'',d:`Vertical colon-এ posteromedial; transverse colon-এ পেছনে, transverse mesocolon লাগার রেখায়। ${DT('184, 191')}`,l:['স্কিম্যাটিক রেখা']},
 tOmt:{t:'Taenia omentalis',b:'',d:`Vertical colon-এ posterolateral; transverse colon-এ সামনে-উপরে, greater omentum-এর পেছনের দুই স্তর লাগার রেখায়। ${DT('184, 191')}`,l:['স্কিম্যাটিক রেখা']},
 epiploic:{t:'Appendices epiploicae',b:'',d:`Fat-ভরা peritoneal থলি; caecum, appendix আর rectum ছাড়া পুরো large gut-এ, transverse ও sigmoid-এ বেশি, সাধারণত taenia libera আর mesocolica-র মাঝে। ${DT('184')}`,l:['স্কিম্যাটিক']},
 icValve:{t:'Ileo-caecal orifice (valve)',b:'',d:`Caecum আর ascending colon-এর সংযোগে posteromedial দেয়ালে; উপরের ঠোঁট আনুভূমিক, নিচেরটা উপরে অবতল, দুই মাথায় মিলে frenula। আড়াআড়ি ~২.৫ সেমি; ileum থেকে caecum-এ প্রবাহ নিয়ন্ত্রণ করে, উল্টো প্রবাহ ঠেকায়। Transtubercular আর right lateral plane-এর ছেদে। ${DT('186')}`,l:['জায়গা: ileum-এর ছোঁয়া থেকে মাপা; ভাঁজ স্কিম্যাটিক']},
 appOrifice:{t:'Appendicular orifice (valve of Gerlach)',b:'',d:`Ileo-caecal orifice-এর ~২ সেমি নিচে, সামান্য পেছনে; নিচের কিনারায় লাগা অর্ধচন্দ্র mucous fold। ${DT('186')}`,l:['জায়গা: appendix-এর base থেকে মাপা']},
 mcburney:{t:"McBurney's point",b:'',d:`Umbilicus থেকে right ASIS-এর রেখার medial দুই-তৃতীয়াংশ আর lateral এক-তৃতীয়াংশের সংযোগ; appendicitis-এ সবচেয়ে বেশি tenderness। ${DT('187')}`,l:[`এই স্ক্যানে appendix-এর base থেকে সামনে থেকে দেখা দূরত্ব ${M.mcbDist} সেমি`,'Umbilicus স্কিম্যাটিক: L3/L4 disc-এর লেভেলে মধ্যরেখায় rectus-এর সামনে']},
 spinoUmb:{t:'Spino-umbilical line',b:'',d:"Umbilicus থেকে right anterior superior iliac spine; McBurney's point এর ওপর।",l:['স্কিম্যাটিক']},
 lnPara:{t:'Paracolic lymph nodes',b:'',d:`Marginal artery বরাবর; সেখান থেকে intermediate (শাখা বরাবর) আর main node-এ। ডান দুই-তৃতীয়াংশ → superior mesenteric, বাঁ এক-তৃতীয়াংশ → inferior mesenteric pre-aortic node। ${DT('186, 191, 193')}`,l:['স্কিম্যাটিক']},
 lnInt:{t:'Intermediate colic lymph nodes',b:'',d:'Colic artery-র শাখা বরাবর (ileocolic node এর মধ্যে)।',l:['স্কিম্যাটিক']},
 lnMain:{t:'Pre-aortic lymph nodes (superior / inferior mesenteric)',b:'',d:'SMA আর IMA-র গোড়ায়।',l:['স্কিম্যাটিক']},
 ileum:ORG('Ileum / jejunum','Terminal ileum ileo-caecal junction-এ caecum-এ খোলে।'),rectum:ORG('Rectum','S3-এর সামনে sigmoid থেকে শুরু; taeniae, sacculation, appendices epiploicae আর mesentery নেই।'),
 liver:ORG('Liver'),gb:ORG('Gall bladder'),stomach:ORG('Stomach'),spleen:ORG('Spleen'),panc:ORG('Pancreas'),duo:ORG('Duodenum'),kidney:ORG('Kidney'),
 psoas:ORG('Psoas major'),iliacus:ORG('Iliacus'),ql:ORG('Quadratus lumborum'),rectus:ORG('Rectus abdominis'),dia:ORG('Diaphragm'),bladder:ORG('Urinary bladder'),ureter:ORG('Ureter'),
 ivc:ORG('Inferior vena cava'),sma:ORG('Superior mesenteric artery (মেশ)'),ima:ORG('Inferior mesenteric artery (মেশ)'),smv:ORG('Superior mesenteric vein','Caecum, appendix, ডান colon-এর vein এতে, তারপর portal vein।'),
 hip:ORG('Hip bone'),sacrum:ORG('Sacrum'),cia:ORG('Common iliac artery','Sigmoid mesocolon-এর root-এর apex left common iliac-এর ভাগ হওয়ার জায়গার সামনে।'),
 umbilicus:ORG('Umbilicus'),asis:ORG('Right anterior superior iliac spine'),
 anaApp:{t:'Appendicular–posterior caecal anastomosis',b:'Recurrent branch + posterior caecal',d:`Appendix-এর base-এ মেশে। ${DT('189')}`,l:['জোড়া ০ মিমি']},
 sudeck:{t:'Critical point of Sudeck',b:'Superior rectal-এর recurrent শাখা + সবচেয়ে নিচের sigmoid artery',d:`সাধারণত এখানে দুটো মেশে; কখনো না মিশলে এই জায়গা anastomosis-বিহীন থাকে। ${DT('192')}`,l:['স্কিম্যাটিক জায়গা']}
};
for(let i=0;i<60;i++)for(const s of ['a','b'])STR['vl'+i+s]={t:i%2?'Vasa brevia':'Vasa longa',b:'Origin: marginal artery of Drummond',d:i%2?`ছোট, gut-এর ভেতরের (mesocolic) এক-তৃতীয়াংশ। ${DT('184')}`:`লম্বা, সামনে ও পেছনে শাখা হয়ে বাইরের দুই-তৃতীয়াংশ। ${DT('184')}`,l:[SCHV]};
for(const k of ['T12','L1','L2','L3','L4','L5'])STR[k]=ORG(k+' vertebra');
const LMX={
 rfFlex:['Right colic (hepatic) flexure',PARTS[3].d,()=>[`এই স্ক্যানে ${M.rf.level}, ${dx(M.rf)}`],['parts']],
 lfFlex:['Left colic (splenic) flexure',PARTS[5].d,()=>[`এই স্ক্যানে ${M.lf.level}, ${dx(M.lf)}`],['parts']],
 icJ:['Ileo-caecal junction',`Terminal ileum caecum আর ascending colon-এর সংযোগে খোলে; intussusception এখানে হয়। ${DT('186–187')}`,()=>[`এই স্ক্যানে ${M.ic}`]],
 appBase:['Appendix-এর base',PARTS[11].d,()=>[`Ileo-caecal junction-এর ${M.appBaseBelowIC} সেমি নিচে`]],
 appTip:['Appendix-এর tip',PARTS[13].d,()=>[`এই স্ক্যানে: ${CLOCK[M.appClock]}`]]};
function lmInfo(id){
 let m=id.match(/^r~(\d+)$/);if(m){const o=REG[m[1]];return {inf:{...o,l:[SCAN,'Surface-এর বাইরের দিকে সোজা গেলে প্রথম যে structure']},lab:o.t,kind:'lm',type:'surf',quiz:true,quizName:o.t,show:['rel','relP']}}
 m=id.match(/^p~(\d+)$/);if(m){const o=PARTS[m[1]];return {inf:o,lab:o.t,kind:'lm',type:'part',quiz:true,quizName:o.t,show:+m[1]>10?['parts','appendix']:'parts'}}
 if(LMX[id]){const o=LMX[id];return {inf:{t:o[0],b:'',d:o[1],l:o[2]()},lab:o[0],kind:'lm',type:'elev',quiz:true,quizName:o[0],show:id.startsWith('app')||id==='icJ'?['parts','appendix']:'parts'}}
 if(STR[id]){const o=STR[id];
  const ty=id.startsWith('a')&&/^a[A-Z]/.test(id)||id==='aorta'?'art':id.startsWith('ln')?'node':id==='icValve'||id==='appOrifice'?'open':id.startsWith('t')?'groove':'elev';
  const sh=id==='icValve'||id==='appOrifice'?'inside':['mcburney','umbilicus','asis','mesoApp'].includes(id)?'appendix':id.startsWith('t')||id==='epiploic'?'taenia':id==='phrenicocolic'?'parts':id==='anaApp'?['blood','appendix']:'blood';
  return {inf:o,lab:o.t,kind:'lm',type:ty,quiz:true,quizName:o.t,show:sh}}
 return {inf:{t:id,b:'',d:''},lab:id,kind:'lm',type:'part',quiz:false,show:'none'};
}
const STYLE={art:['#e0443e',1],taenia:['#f1e3c2',1],fat:['#f6d365',1],pap:['#ffd166',1],lymph:['#9be15d',1],mark:['#ff4d6d',1],fold:['#cdb4db',.8],mesentery:['#ffd59e',.7],
 ileum:['#f0b7a4',1],rectum:['#d4877a',1],liver:['#8d5a3c',1],gb:['#5f9e4a',1],stomach:['#e8a87c',1],spleen:['#7b2d26',1],panc:['#e6c27a',1],duo:['#c9a227',1],kidney:['#b0413e',1],
 bladder:['#ffd6a5',.8],ureter:['#f2e8cf',1],artery:['#e0443e',1],vein:['#4a78e0',1],bone2:['#e8dfc9',1]};
const VIEWS={ant:[0,.05,1],post:[0,.05,-1],sup:[0,1,.12],inf:[0,-1,.12],rlat:[-1,.1,.0001],llat:[1,.1,.0001],rif:[-.55,-.15,1]};
const CUTS={
 cae:{t:'Coronal (caecum দিয়ে)',n:[0,0,-1],o:-M.cut.cz,view:[[-.3,.05,1],200,M.appC],card:{t:'Caecum-এর ভেতর',b:'সামনের অর্ধেক সরানো',d:`${STR.icValve.d} নিচে appendicular orifice। ${DT('186')}`}}};
const B={id:'colon',startMode:'parts',PARTS,REG,TERR,CH,STR,STYLE,views:VIEWS,target:[0,0,0],dist:520,cuts:CUTS,minDist:40,maxDist:1400,innerP:false,
 baseColor:'#e2a98f',boneRough:.5,cutCap:'#b4675c',boneLook:{f:.3,b:.35,m:.15,tr:.3,cc:.55,sh:.3},peelBone:false,partLabel:'Part',regLabel:'Relation',terrLabel:'Artery',
 MK:[['part','Part'],['elev','Flexure, landmark'],['open','Orifice'],['groove','Taenia'],['surf','Relation'],['art','Artery'],['node','Lymph node']],
 mkNote:'বিন্দুতে বা colon-এর গায়ে ট্যাপ করলে নাম আসে। পাশের organ দুইবার ট্যাপে (বা চেপে ধরে) সরান।',
 modes:{
  parts:{paint:'parts',layers:{fold:1},view:['ant',520],card:{t:'Large gut-এর অংশ',b:'Caecum → ascending → transverse → descending → sigmoid',d:`Large gut ~১.৫ মিটার, small gut-এর চেয়ে চওড়া ও স্থির; small gut-এর coil-কে তিন দিক থেকে ঘিরে রাখে। Colon: ascending ১৫, transverse ৫০, descending ২৫, sigmoid ৪০ সেমি; তারপর rectum ১২ আর anal canal ৩.৮ সেমি। ${DT('183–184, 189–192')}`,l:[`এই স্ক্যানে caecum থেকে sigmoid-এর শেষ ${L.total} সেমি (${L.cae} + ${L.asc} + ${L.tra} + ${L.desc} + ${L.sig}); স্ক্যানের colon টানটান ও খাটো, তাই বইয়ের চেয়ে কম`,'সীমা: কেন্দ্ররেখার দিক থেকে (উপরে ওঠার পর বাঁয়ে ঘোরা, তারপর নিচে নামা, তারপর মধ্যরেখার দিকে ঘোরা); flexure = ৩ সেমি অংশ']}},
  taenia:{paint:'parts',layers:{taenia:1},view:['ant',520],card:{t:'Taeniae coli, sacculation, appendices epiploicae',b:'Large gut-এর তিন বৈশিষ্ট্য',d:`Longitudinal muscle জমে তিনটা ফিতা (taeniae coli), প্রতিটা ~৪ ফুট; তার ওপর ৬ ফুট gut বসানো, তাই sacculation (haustration)। Vertical colon-এ libera সামনে, mesocolica posteromedial, omentalis posterolateral; transverse colon-এ libera নিচে, mesocolica পেছনে, omentalis সামনে-উপরে। পেছনে সব taenia appendix-এর base-এ মেলে; recto-sigmoid junction-এর ৫ সেমি উপরে দুই ফিতা হয়। Appendix আর rectum-এ taenia নেই। ${DT('184')}`,l:['Taenia আর appendices epiploicae স্কিম্যাটিক: স্ক্যানে নেই, মাপা কেন্দ্ররেখা থেকে দিক ধরে বসানো']}},
  appendix:{paint:'parts',layers:{appx:1,surface:1,art:1},boneOp:.8,view:['rif',230,M.appC],card:{t:'Caecum ও vermiform appendix',b:'Base, body, tip, meso-appendix, McBurney\'s point',d:`${PARTS[12].d} Appendicitis: ব্যথা প্রথমে umbilicus-এর চারপাশে (T10 dermatome, referred), পরে right iliac fossa-য়। কারণ: অন্ধ নল (faecolith), end artery, hiatus muscularis, অনেক lymphatic follicle ("abdominal tonsil")। ${DT('187, 189')}`,l:[`এই স্ক্যানে appendix ${M.appLen} সেমি, tip: ${CLOCK[M.appClock]}`]}},
  rel:{paint:'reg',layers:{},view:['ant',520],card:{t:'সামনের সম্পর্ক',b:'রঙ = কী ছোঁয়',d:`Liver, gall bladder, stomach, spleen, small gut, anterior abdominal wall। ${DT('185, 190–192')}`,l:[SCAN,'Organ দেখতে লেয়ার চালু করুন']}},
  relP:{paint:'reg',layers:{},view:['post',520],card:{t:'পেছনের সম্পর্ক',b:'রঙ = কী ছোঁয়',d:`Psoas, iliacus, quadratus lumborum, দুই kidney, duodenum, pancreas, diaphragm। ${DT('185, 190–192')}`,l:[SCAN]}},
  blood:{paint:'terr',layers:{art:1,lymph:1},boneOp:.7,view:['ant',540],card:{t:'Artery',b:'Aorta থেকে: SMA (ডান দুই-তৃতীয়াংশ) আর IMA (বাঁ এক-তৃতীয়াংশ)',d:`SMA → ileocolic, right colic, middle colic; IMA → left colic, sigmoid, superior rectal। শাখাগুলো পরপর মিলে mesocolic border বরাবর marginal artery of Drummond; সেখান থেকে vasa longa (বাইরের দুই-তৃতীয়াংশ) ও vasa brevia (ভেতরের এক-তৃতীয়াংশ), প্রতিটা সামনে-পেছনে ভাগ হয়। Vein: superior ও inferior mesenteric vein → portal। Lymph: epicolic → paracolic → intermediate → pre-aortic। Nerve: ডান দুই-তৃতীয়াংশ superior mesenteric plexus ও vagus; বাঁ এক-তৃতীয়াংশ superior hypogastric plexus (L1–L2) ও pelvic splanchnic (S2–S4)। ${DT('184, 189–193')}`,l:[SCHV,'প্রতিটা artery-তে ট্যাপ করলে origin দেখায়; সব জোড়া ০ মিমি']}},
  peri:{paint:'ch',chan:'peri',chLabel:'Peritoneum',view:['ant',520],card:{t:'Peritoneum',b:'Mobile বনাম fixed',d:`Transverse আর sigmoid colon-এর mesocolon আছে (mobile); ascending, descending colon retroperitoneal (fixed)। Caecum সাধারণত পুরোটা ঢাকা (৫%-এ পেছনের উপরের অংশ খালি)। Sigmoid mesocolon-এর root উল্টো V: apex left common iliac-এর ভাগের সামনে, পেছনে left ureter (intersigmoid recess)। ${DT('185, 190–193')}`,l:['সীমা: mesocolic দিকে মুখ করা পৃষ্ঠ = non-peritoneal বা mesocolon-এর রেখা (স্কিম্যাটিক)']}},
  dev:{paint:'ch',chan:'dev',chLabel:'Development',view:['ant',520],card:{t:'Development',b:'Midgut আর hindgut',d:`Caecum ও appendix midgut loop-এর distal limb-এর একটা diverticulum থেকে (উপরের চওড়া অংশ caecum, নিচের সরু অংশ appendix); SMA-র অক্ষের চারদিকে ২৭০° ঘুরে left iliac fossa → umbilical → subhepatic → right lumbar → right iliac fossa। ঘোরা ভুল হলে caecum বা appendix অন্য জায়গায় (ectopic)। ${DT('186, 189, 191')}`,l:['সীমা: transverse colon-এর ডান দুই-তৃতীয়াংশ']}},
  inside:{paint:'parts',layers:{inside:1},cuts:['cae'],markers:true,clipLayers:['inside'],view:null,card:CUTS.cae.card},
  quiz:{paint:'parts'}
 },relLegend:[],relLabels:[],muscleLabels:[],mkLift:2};
B.lmInfo=lmInfo;window.BONE=B;
}
