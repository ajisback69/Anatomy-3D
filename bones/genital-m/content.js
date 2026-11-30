/* Male genital organs: লেখা ও কনফিগারেশন। রেফারেন্স: A.K. Datta, Essentials of Human Anatomy, Part-I, The Genital System: Male, পৃ. 284–300।
   PARTS = testis, epididymis, vas, seminal vesicle, prostate, penis-এর অংশ; REG = সম্পর্ক; TERR = artery; CH.lobe, CH.zone (prostate)। medical term সবসময় English। */
{
const D=window.DATA,M=D.meas;
const SCAN='স্ক্যান থেকে মাপা';const DT=p=>`Datta I, পৃ. ${p}`;const SCH='স্কিম্যাটিক';
const SCHV='স্কিম্যাটিক পথ: শুরু scan-এর aorta, common, internal ও external iliac artery থেকে';
const tR=M.testR,vR=M.vasR,P=M.pros;
const PARTS={
 1:{c:'#e76f51',t:'Upper pole of testis',b:'Epididymis-এর head ঢেকে রাখে',d:`Appendix of testis (paramesonephric duct-এর অবশেষ) এখানে লাগানো থাকতে পারে। ${DT('284')}`},
 2:{c:'#f4a261',t:'Lower pole of testis',b:'',d:`Epididymis-এর tail-এর সঙ্গে areolar tissue দিয়ে যুক্ত; scrotal ligament (gubernaculum-এর অবশেষ) নিচে scrotum-এ। ${DT('284')}`},
 3:{c:'#90be6d',t:'Anterior border of testis',b:'উত্তল, মসৃণ',d:`পুরোটা tunica vaginalis-এ ঢাকা। ${DT('284')}`},
 4:{c:'#43aa8b',t:'Posterior border of testis',b:'সোজা',d:`উপরের অংশে spermatic cord লাগে; বাইরের দিকে epididymis, ভেতরে-পেছনে vas। এখানে tunica vaginalis নেই (vessel ঢোকে)। ${DT('284')}`},
 5:{c:'#577590',t:'Medial surface of testis',b:'উত্তল, মসৃণ',d:`${DT('284')}`},
 6:{c:'#4d908e',t:'Lateral surface of testis',b:'',d:`পেছনের অংশ epididymis-এর body-তে ঢাকা; মাঝে sinus of epididymis (tunica vaginalis-এর খাঁজ), কোন পাশের testis চেনার সূত্র। ${DT('284')}`},
 11:{c:'#ffd166',t:'Head of epididymis',b:'Upper pole-এর ওপর',d:`Efferent ductule-এর পেঁচানো lobule (১২–২০টা) দিয়ে তৈরি; appendix of epididymis (mesonephric duct-এর অবশেষ) থাকতে পারে। ${DT('284–286')}`},
 12:{c:'#f9c74f',t:'Body of epididymis',b:'Posterior border-এর বাইরের দিকে',d:`Canal of epididymis (একটাই নল, খুললে ~৬ মিটার, ২০ ফুট) পেঁচিয়ে body আর tail। ${DT('286')}`},
 13:{c:'#f8961e',t:'Tail of epididymis',b:'Lower pole-এ',d:`এখান থেকে canal-টা vas deferens হয়ে উপরে ওঠে। ${DT('284, 290')}`},
 21:{c:'#b5e48c',t:'Vas: scrotal part',b:'Testis-এর পেছনে, epididymis-এর ভেতরের দিকে',d:`Tail থেকে শুরু, একটু আঁকাবাঁকা। ${DT('290')}`,l:[`এই স্ক্যানে ${vR.scr} সেমি`]},
 22:{c:'#99d98c',t:'Vas: funicular part (spermatic cord)',b:'Cord-এর পেছনের অংশে',d:`আঙুলে ধরলে শক্ত দড়ির মতো লাগে; vasectomy এখানে। ${DT('290–291')}`,l:[`এই স্ক্যানে ${vR.cord} সেমি`]},
 23:{c:'#76c893',t:'Vas: inguinal part',b:'Superficial থেকে deep inguinal ring',d:`${DT('290')}`,l:[`এই স্ক্যানে ${vR.ing} সেমি`]},
 24:{c:'#52b69a',t:'Vas: pelvic part',b:'Deep ring থেকে bladder-এর base',d:`Deep ring-এ inferior epigastric artery-র বাইরে দিয়ে আংটার মতো ঘুরে নামে; পার হয় external iliac vessel, obliterated umbilical artery, obturator nerve ও vessel; ureter-এর উপর দিয়ে-ভেতরে পার হয়ে bladder-এর পেছনে, seminal vesicle-এর ভেতরের দিকে। ${DT('290–291')}`,l:[`এই স্ক্যানে ${vR.pel} সেমি`]},
 25:{c:'#34a0a4',t:'Ampulla of vas',b:'শেষ অংশ, মোটা ও আঁকাবাঁকা',d:`Prostate-এর base-এর কাছে সরু হয়ে seminal vesicle-এর duct-এর সঙ্গে মিলে ejaculatory duct। ${DT('291')}`,l:[`শেষ ${vR.amp} সেমি ধরা হয়েছে`]},
 31:{c:'#e9c46a',t:'Upper end of seminal vesicle',b:'Ureter-এর কাছে, peritoneum-এ ঢাকা',d:`${DT('291–292')}`},
 32:{c:'#ddb85a',t:'Body of seminal vesicle',b:'Bladder-এর base আর rectum-এর মাঝে',d:`Lobulated থলি, আসলে একটা পেঁচানো নল (খুললে ১০–১৫ সেমি)। সামনে bladder, পেছনে recto-vesical fascia আর rectum, ভেতরে ampulla of vas। ${DT('291–292')}`},
 33:{c:'#c9a227',t:'Lower end (duct) of seminal vesicle',b:'',d:`সরু duct, vas-এর সঙ্গে মিলে ejaculatory duct। ${DT('291–292')}`},
 41:{c:'#b5838d',t:'Base of prostate',b:'উপরে, bladder-এর neck-এর সঙ্গে',d:`Urethra ঢোকে মাঝখান দিয়ে। ${DT('293')}`},
 42:{c:'#e5989b',t:'Apex of prostate',b:'নিচে, urogenital diaphragm-এর ওপর',d:`Urethra এখান দিয়ে বেরোয়। ${DT('293')}`},
 43:{c:'#6d597a',t:'Posterior surface of prostate',b:'সমতল, rectum-এর দিকে',d:`Anus থেকে ~৪ সেমি; ejaculatory duct-এর প্রবেশের নিচে আড়াআড়ি খাঁজ, মাঝে median sulcus। Denonvilliers fascia (recto-vesical) দিয়ে rectum থেকে আলাদা; per-rectal পরীক্ষায় এই পৃষ্ঠ ছোঁয়া যায়। ${DT('293')}`},
 44:{c:'#ffcdb2',t:'Anterior surface of prostate',b:'সরু, উত্তল',d:`Symphysis-এর ~২ সেমি পেছনে, মাঝে retro-pubic fat আর venous plexus; উপরের অংশে pubo-prostatic ligament। ${DT('293')}`},
 45:{c:'#b56576',t:'Right infero-lateral surface of prostate',b:'',d:`Levator ani-র anterior fibre (levator prostatae)-এর ওপর, মাঝে prostatic sheath ও venous plexus। ${DT('293')}`},
 46:{c:'#915f78',t:'Left infero-lateral surface of prostate',b:'',d:'দেখুন right।'},
 51:{c:'#9a031e',t:'Crus penis',b:'Root, ischio-pubic ramus-এ লাগানো',d:`Ischio-cavernosus-এ ঢাকা; সামনে গিয়ে corpus cavernosum হয়। ${DT('297')}`},
 52:{c:'#c9184a',t:'Corpus cavernosum (body)',b:'জোড়া, পিঠের দিকে',d:`দুটো পাশাপাশি জোড়া লাগা, মাঝে septum penis; ভেতরে deep artery। Tunica albuginea-য় মোড়া। ${DT('297–298')}`},
 53:{c:'#ff758f',t:'Bulb of penis',b:'Root-এর মাঝে, perineal membrane-এ',d:`Bulbo-spongiosus-এ ঢাকা; উপরের পৃষ্ঠ দিয়ে urethra ঢোকে। ${DT('297')}`},
 54:{c:'#ff8fa3',t:'Corpus spongiosum (body)',b:'নিচের দিকে, মাঝখানে',d:`ভেতর দিয়ে spongy (penile) urethra। ${DT('297–298')}`},
 55:{c:'#ffb3c1',t:'Glans penis',b:'Corpus spongiosum-এর সামনের ফোলা মাথা',d:`শিখরে external urethral orifice; prepuce দিয়ে কম-বেশি ঢাকা, নিচে frenulum। ${DT('297–298')}`},
 56:{c:'#ff4d6d',t:'Corona glandis',b:'Glans-এর পেছনের উঁচু কিনারা',d:`পেছনে neck (খাঁজ); preputial gland, smegma জমে। ${DT('298')}`}
};
const REG={
 1:{c:'#e8d6cb',t:'মুক্ত / fat / scrotal tissue',b:'',d:''},
 3:{c:'#e8b4a0',t:'Urinary bladder',b:'',d:PARTS[32].d},4:{c:'#d4877a',t:'Rectum',b:'',d:PARTS[43].d},5:{c:'#8e2a23',t:'Levator ani',b:'',d:PARTS[45].d},
 6:{c:'#e8dfc9',t:'Hip bone (pubis, ischio-pubic ramus)',b:'',d:PARTS[51].d},7:{c:'#f2e8cf',t:'Urethra',b:'',d:''},9:{c:'#b5838d',t:'Prostate',b:'',d:PARTS[41].d},
 10:{c:'#e9c46a',t:'Seminal vesicle',b:'',d:PARTS[32].d},11:{c:'#90be6d',t:'Vas deferens',b:'',d:PARTS[32].d},12:{c:'#ffe5b4',t:'Ureter',b:'',d:PARTS[24].d},
 13:{c:'#f6bd60',t:'Testis',b:'',d:''},14:{c:'#ffd166',t:'Epididymis',b:'',d:''},15:{c:'#e0443e',t:'External iliac vessels',b:'',d:PARTS[24].d},
 16:{c:'#c9184a',t:'Corpus cavernosum',b:'',d:''},17:{c:'#ff8fa3',t:'Corpus spongiosum',b:'',d:''}
};
const TERR={
 1:{c:'#e63946',t:'Testicular artery',d:`Aorta থেকে (L2, renal artery-র নিচে); psoas-এর ওপর দিয়ে নেমে deep ring দিয়ে cord-এ, posterior border-এ testis-এ ঢোকে; epididymis-এর head-ও। ${DT('288')}`,l:['এলাকা স্কিম্যাটিক']},
 2:{c:'#ff8fab',t:'Artery to the vas',d:`Superior বা inferior vesical থেকে; vas বরাবর testis পর্যন্ত, testicular artery-র সঙ্গে anastomosis; epididymis-এর body ও tail। ${DT('288, 291')}`,l:['এলাকা স্কিম্যাটিক']},
 3:{c:'#b5179e',t:'Inferior vesical ও middle rectal artery',d:`Seminal vesicle আর prostate (internal pudendal-ও prostate-এ)। ${DT('292, 295')}`,l:['এলাকা স্কিম্যাটিক']},
 4:{c:'#e85d04',t:'Deep artery of penis',d:`Internal pudendal থেকে; crus দিয়ে corpus cavernosum-এর ভেতরে; helicine artery দিয়ে cavernous space-এ রক্ত, erection। ${DT('299')}`,l:['এলাকা স্কিম্যাটিক']},
 5:{c:'#f4a261',t:'Artery to the bulb',d:`Internal pudendal থেকে; bulb ও corpus spongiosum। ${DT('299')}`,l:['এলাকা স্কিম্যাটিক']},
 6:{c:'#d00000',t:'Dorsal artery of penis',d:`Internal pudendal থেকে; পিঠে deep dorsal vein-এর দুই পাশে, glans আর চামড়া। ${DT('299')}`,l:['এলাকা স্কিম্যাটিক']}
};
const CH={
 lobe:{1:{c:'#e76f51',t:'Median lobe',d:`Urethra-র পেছনে, দুই ejaculatory duct-এর উপরে-মাঝে; বাড়লে bladder-এর neck-এ uvula vesicae উঁচু করে urine আটকায়। ${DT('294–295')}`},
  2:{c:'#577590',t:'Right lateral lobe',d:`Urethra-র দুই পাশে; পেছনে posterior median sulcus দিয়ে আলাদা, সামনে fibro-muscular isthmus দিয়ে যুক্ত। ${DT('294')}`},
  3:{c:'#43aa8b',t:'Left lateral lobe',d:'দেখুন right lateral lobe।'},
  4:{c:'#f9c74f',t:'Anterior lobe (isthmus)',d:`Urethra-র সামনে, প্রায় gland নেই (fibro-muscular)। Surgical ৫ lobe-এর একটা। ${DT('294')}`},
  5:{c:'#9d4edd',t:'Posterior lobe',d:`Ejaculatory duct-এর নিচে, urethra-র পেছনে; per-rectal পরীক্ষায় ছোঁয়া যায়, carcinoma বেশি এখানে। Surgical lobe। ${DT('294–295')}`}},
 zone:{1:{c:'#4361ee',t:'Peripheral zone (৭০%)',d:`পেছনে-পাশে-নিচে কাপের মতো, central ও transition zone ঘিরে; ducts colliculus-এর নিচে খোলে। Carcinoma বেশিরভাগ এখানে। ${DT('293–294')}`},
  2:{c:'#e9c46a',t:'Central zone (২৫%)',d:`Ejaculatory duct ঘিরে, base-এর দিকে চওড়া cone, apex colliculus-এ। প্রায় কোনো রোগ হয় না; mesonephric (Wolffian) duct থেকে বলে ধরা হয়। ${DT('293–294')}`},
  3:{c:'#ef476f',t:'Transition zone (৫%)',d:`Pre-prostatic urethra-র দুই পাশে দুটো ছোট lobe; benign prostatic hypertrophy (BPH) এখান থেকে, বাড়লে peripheral zone-কে চেপে false capsule বানায়। ${DT('293–294')}`},
  4:{c:'#adb5bd',t:'Anterior fibro-muscular stroma',d:`সামনের অংশ, gland নেই; bladder-এর detrusor আর sphincter-এর smooth muscle-এর সঙ্গে চলমান। ${DT('293–294')}`}}
};
const ORG=(t,d='')=>({t,b:'',d,l:['স্ক্যান থেকে']});
const SC=(t,b,d)=>({t,b,d,l:[SCH]});
const STR={
 testR:{t:'Right testis',b:'Ovoid, scrotum-এ ঝুলে থাকে',d:`৫ × ২.৫ × ৩ সেমি, ওজন ১০.৫–১৪ গ্রাম; upper pole সামনে-বাইরে হেলানো। বাঁ testis ~১ সেমি নিচে। আবরণ (ভেতরের): tunica vaginalis-এর visceral layer, tunica albuginea, tunica vasculosa। ${DT('284')}`,l:[`এই স্ক্যানে ${tR.L} × ${tR.B} × ${tR.T} সেমি, ${tR.vol} মিলি (Datta-র চেয়ে ছোট)`,M.leftLower>0.3?`বাঁটা ${M.leftLower} সেমি নিচে`:'এই স্ক্যানে দুটো প্রায় একই উচ্চতায়']},
 epiR:{t:'Right epididymis',b:'কমা-আকৃতি, head-body-tail',d:PARTS[12].d},
 vasR:{t:'Right vas deferens (ductus deferens)',b:'মোটা দেয়াল, সরু lumen',d:`~৪৫ সেমি; epididymis-এর tail থেকে ejaculatory duct পর্যন্ত। চার অংশ: scrotal, funicular, inguinal, pelvic (+ ampulla)। ${DT('290–291')}`,l:[`এই স্ক্যানে ${vR.total} সেমি (BodyParts3D-এর vas কম আঁকাবাঁকা)`]},
 svR:{t:'Right seminal vesicle',b:'',d:`~৫ সেমি লম্বা, ২–৩ সেমি চওড়া; secretion (fructose) semen-এর বড় অংশ। ${DT('291–292')}`,l:[`এই স্ক্যানে ${M.svR.L} × ${M.svR.W} সেমি`]},
 prostate:{t:'Prostate',b:'উল্টানো cone, chestnut-এর মতো',d:`৪ সেমি (আড়াআড়ি) × ৩ (উচ্চতা) × ২ (সামনে-পেছনে), ওজন ~৮ গ্রাম। Bladder-এর neck আর urogenital diaphragm-এর মাঝে, symphysis-এর পেছনে আর rectum-এর সামনে। ভেতর দিয়ে prostatic urethra আর দুই ejaculatory duct। Capsule: ভেতরের true capsule আর বাইরের false capsule (pelvic fascia, prostatic sheath); মাঝে prostatic venous plexus, তাই operation true capsule-এর ভেতর দিয়ে। ${DT('292–294')}`,l:[`এই স্ক্যানে ${P.tr} × ${P.vt} × ${P.ap} সেমি, ${P.vol} মিলি`]},
 cc:{t:'Corpora cavernosa',b:'',d:PARTS[52].d},cs:{t:'Corpus spongiosum',b:'',d:PARTS[54].d},glans:{t:'Glans penis',b:'',d:PARTS[55].d},
 coll:{t:'Colliculus seminalis (verumontanum)',b:'Prostatic urethra-র পেছনের দেয়ালে উঁচু',d:`Urethral crest-এর মাঝখানে; চূড়ায় prostatic utricle, তার দুই পাশে ejaculatory duct-এর মুখ; চারপাশে prostatic sinus-এ gland-এর duct। ${DT('292, 295')}`,l:[SCH]},
 utricle:SC('Prostatic utricle','~৬ মিমি অন্ধ থলি',`Colliculus থেকে উপরে-পেছনে; paramesonephric duct-এর অবশেষ (female-এর uterus ও vagina-র সমতুল্য)। ${DT('295')}`),
 pUrethra:{t:'Prostatic urethra',b:'৩ সেমি, সবচেয়ে চওড়া অংশ',d:`পেছনের দেয়ালে urethral crest, colliculus, prostatic sinus। ${DT('295')}`,l:['স্ক্যানের urethra-র কেন্দ্ররেখা']},
 dEJR:SC('Ejaculatory duct','~২ সেমি',`Vas-এর ampulla আর seminal vesicle-এর duct মিলে; prostate-এর base-এর পেছন দিয়ে ঢুকে colliculus-এ utricle-এর পাশে খোলে। ${DT('291–292')}`),
 dVAR:SC('Ampulla → ejaculatory duct','',''),dSVR:SC('Duct of seminal vesicle','',''),
 zP:SC(CH.zone[1].t,'নিরেট খণ্ড',CH.zone[1].d),zC:SC(CH.zone[2].t,'নিরেট খণ্ড',CH.zone[2].d),zT:SC(CH.zone[3].t,'নিরেট খণ্ড',CH.zone[3].d),zA:SC(CH.zone[4].t,'নিরেট খণ্ড',CH.zone[4].d),
 mediastR:SC('Mediastinum testis','Posterior border-এর ভেতরে, tunica albuginea-র ঘন অংশ',`এখান থেকে septula (fibrous septum) ভেতরে ছড়িয়ে ২০০–৩০০ lobule; প্রতি lobule-এ ১–৩টা seminiferous tubule। Tubule → straight tubule → rete testis (mediastinum-এ জাল) → ১২–২০ efferent ductule → epididymis-এর head। ${DT('285–286')}`),
 septum:SC('Septula testis','Lobule-এর দেয়াল',`Mediastinum থেকে tunica albuginea পর্যন্ত। ${DT('285')}`),
 effR:SC('Efferent ductules','১২–২০টা',`Rete testis থেকে upper pole দিয়ে বেরিয়ে epididymis-এর head-এ প্রতিটা একটা cone-আকৃতি lobule। ${DT('285–286')}`),
 scrSkin:SC('Skin of scrotum','পাতলা, ভাঁজ, রোম, sebaceous gland',`মাঝে median raphe; ভেতরে septum দিয়ে দুই compartment। Fat নেই। ${DT('296')}`),
 dartos:SC('Dartos muscle','Subcutaneous smooth muscle',`ঠান্ডায় কুঁচকে চামড়া ভাঁজ করে, তাপ ধরে রাখে; sympathetic। Septum of scrotum এর থেকেই। ${DT('296')}`),
 extSp:SC('External spermatic fascia','External oblique-এর aponeurosis থেকে',`Superficial ring-এর কিনারা থেকে। ${DT('296')}`),
 crem:SC('Cremasteric muscle ও fascia','Internal oblique থেকে',`Genital branch of genito-femoral nerve (L1, L2); cremasteric reflex (উরুর ভেতরে চামড়া ছুঁলে testis উপরে ওঠে)। ${DT('296')}`),
 intSp:SC('Internal spermatic fascia','Fascia transversalis থেকে',`Deep ring-এর কিনারা থেকে। ${DT('296')}`),
 tvPar:SC('Tunica vaginalis (parietal layer)','Processus vaginalis-এর অবশেষ',`Visceral layer testis-এর posterior border ছাড়া সব ঢাকে; মাঝে ফাঁকা জায়গায় তরল জমলে hydrocele। ${DT('284, 290')}`),
 cIntSp:SC('Internal spermatic fascia (cord)','Deep ring থেকে শুরু, সবচেয়ে লম্বা',STR_CORD()),
 cCrem:SC('Cremasteric fascia (cord)','Inguinal canal-এর মাঝ থেকে',STR_CORD()),
 cExtSp:SC('External spermatic fascia (cord)','Superficial ring থেকে, সবচেয়ে ছোট',STR_CORD()),
 deepRingR:{t:'Deep inguinal ring',b:'Fascia transversalis-এর ফুটো',d:`Inguinal ligament-এর মাঝখানের ১.২ সেমি উপরে; ভেতরের দিকে inferior epigastric artery। Cord এখানে শুরু। ${DT('296')}`,l:['এখানে vas সবচেয়ে উঁচু (স্ক্যান)']},
 supRingR:{t:'Superficial inguinal ring',b:'External oblique aponeurosis-এর ফাঁক',d:`Pubic tubercle-এর উপরে-বাইরে। Cord-এর ৪টা vein এখান থেকে ২টা হয়ে deep ring-এ যায়। ${DT('288, 296')}`,l:['Pubic tubercle-এর সবচেয়ে কাছের vas বিন্দু']},
 xUreR:{t:'Vas crosses the ureter',b:'Ureter-এর উপর দিয়ে, ভেতরে',d:`Pelvis-এ vas ureter-এর উপর দিয়ে সামনে থেকে ভেতরে পার হয় (female-এ uterine artery একই জায়গায়)। ${DT('290')}`,l:[SCAN]},
 extOr:{t:'External urethral orifice',b:'Glans-এর শিখরে, খাড়া ফাটল',d:`Urethra-র সবচেয়ে সরু অংশ। ${DT('298')}`},
 aorta:{t:'Abdominal aorta',b:'',d:'',l:['স্ক্যান থেকে']},
 aTAR:{t:'Right testicular artery',b:'Origin: abdominal aorta',d:TERR[1].d,l:[SCHV]},aTAL:{t:'Left testicular artery',b:'Origin: abdominal aorta',d:TERR[1].d,l:[SCHV]},
 aCIAR:{t:'Right common iliac artery',b:'Origin: abdominal aorta',d:'',l:['স্ক্যান থেকে']},aCIAL:{t:'Left common iliac artery',b:'Origin: abdominal aorta',d:'',l:['স্ক্যান থেকে']},
 aIIAR:{t:'Right internal iliac artery',b:'Origin: right common iliac',d:'',l:['স্ক্যান থেকে']},aIIAL:{t:'Left internal iliac artery',b:'Origin: left common iliac',d:'',l:['স্ক্যান থেকে']},
 aEIAR:{t:'Right external iliac artery',b:'Origin: right common iliac',d:'',l:['স্ক্যান থেকে']},aEIAL:{t:'Left external iliac artery',b:'Origin: left common iliac',d:'',l:['স্ক্যান থেকে']},
 aAVR:{t:'Right artery to the vas',b:'Origin: right internal iliac (superior vesical)',d:TERR[2].d,l:[SCHV]},aAVL:{t:'Left artery to the vas',b:'Origin: left internal iliac (superior vesical)',d:TERR[2].d,l:[SCHV]},
 aAVuR:{t:'Artery to the vas (along the vas)',b:'',d:TERR[2].d,l:[SCHV]},aAVuL:{t:'Artery to the vas (along the vas)',b:'',d:TERR[2].d,l:[SCHV]},
 aIVR:{t:'Right inferior vesical artery',b:'Origin: right internal iliac',d:TERR[3].d,l:[SCHV]},aIVL:{t:'Left inferior vesical artery',b:'Origin: left internal iliac',d:TERR[3].d,l:[SCHV]},
 aSVbR:{t:'Branch to seminal vesicle',b:'Origin: inferior vesical',d:TERR[3].d,l:[SCHV]},aSVbL:{t:'Branch to seminal vesicle',b:'Origin: inferior vesical',d:TERR[3].d,l:[SCHV]},
 aIER:{t:'Right inferior epigastric artery',b:'Origin: right external iliac',d:'Deep ring-এর ভেতরের দিকে উঠে যায়।',l:[SCHV]},aIEL:{t:'Left inferior epigastric artery',b:'Origin: left external iliac',d:'',l:[SCHV]},
 aCRR:{t:'Right cremasteric artery',b:'Origin: inferior epigastric',d:`Cremaster আর cord-এর আবরণ; testicular artery-র সঙ্গে anastomosis। ${DT('288, 296')}`,l:[SCHV]},aCRL:{t:'Left cremasteric artery',b:'Origin: inferior epigastric',d:`${DT('296')}`,l:[SCHV]},
 aIPR:{t:'Right internal pudendal artery',b:'Origin: right internal iliac (anterior division)',d:`Greater sciatic foramen দিয়ে বেরিয়ে ischial spine ঘুরে lesser sciatic foramen দিয়ে pudendal canal-এ, তারপর deep perineal pouch-এ শেষ শাখা। ${DT('299')}`,l:[SCHV]},
 aIPL:{t:'Left internal pudendal artery',b:'Origin: left internal iliac (anterior division)',d:`${DT('299')}`,l:[SCHV]},
 aBUR:{t:'Right artery to the bulb',b:'Origin: internal pudendal',d:TERR[5].d,l:[SCHV]},aBUL:{t:'Left artery to the bulb',b:'Origin: internal pudendal',d:TERR[5].d,l:[SCHV]},
 aDPR:{t:'Right deep artery of penis',b:'Origin: internal pudendal',d:TERR[4].d,l:[SCHV]},aDPL:{t:'Left deep artery of penis',b:'Origin: internal pudendal',d:TERR[4].d,l:[SCHV]},
 aDOR:{t:'Right dorsal artery of penis',b:'Origin: internal pudendal',d:TERR[6].d,l:[SCHV]},aDOL:{t:'Left dorsal artery of penis',b:'Origin: internal pudendal',d:TERR[6].d,l:[SCHV]},
 vPP0R:{t:'Pampiniform plexus',b:'১৫–২০টা vein, cord-এর সামনে',d:`Testis আর epididymis থেকে; artery ঘিরে থেকে রক্ত ঠান্ডা করে (counter-current)। Superficial ring-এ ৪টা, deep ring-এ ২টা, পরে ১টা testicular vein। বড় ও পেঁচানো হলে varicocele (বাঁ দিকে বেশি)। ${DT('288')}`,l:[SCH+' (৬টা দেখানো)']},
 vTV2R:SC('Testicular veins (২টা)','Inguinal canal-এ','Deep ring পর্যন্ত দুটো, তারপর একটা।'),
 vTVR:{t:'Right testicular vein',b:'Drain: IVC (সূক্ষ্ম কোণে)',d:`${DT('288')}`,l:[SCH]},vTVL:{t:'Left testicular vein',b:'Drain: left renal vein (সমকোণে)',d:`সমকোণে ঢোকে, valve কম, sigmoid colon চাপ দেয়, তাই varicocele বাঁ দিকে বেশি। ${DT('288')}`,l:[SCH]},
 vDDV:{t:'Deep dorsal vein of penis',b:'Drain: prostatic venous plexus',d:`দুই dorsal artery-র মাঝে, symphysis-এর নিচ দিয়ে pelvis-এ। Superficial dorsal vein → great saphenous vein। ${DT('299')}`,l:[SCH]},
 vPPlex:{t:'Prostatic venous plexus',b:'True আর false capsule-এর মাঝে',d:`Deep dorsal vein এখানে আসে; internal iliac vein-এ যায়, আর vertebral venous plexus (Batson)-এর সঙ্গে যোগ, তাই prostate-এর carcinoma vertebra-য় ছড়ায়। ${DT('295')}`,l:[SCH]},
 lnPA:SC('Para-aortic (lateral aortic) lymph node','Testis-এর lymph',`Testis-এর lymph testicular vessel ধরে সরাসরি para-aortic ও pre-aortic node-এ (scrotum-এর মতো inguinal-এ নয়)। ${DT('288')}`),
 lnII:SC('Internal iliac lymph node','Prostate, seminal vesicle, vas',`Prostate-এর lymph: internal iliac, sacral, কিছু external iliac। ${DT('292, 295')}`),
 lnIng:SC('Superficial inguinal lymph node','Scrotum আর penis-এর চামড়া',`Glans-এর lymph deep inguinal-এ। ${DT('296, 299')}`),
 bladder:ORG('Urinary bladder'),rectum:ORG('Rectum'),urethra:ORG('Urethra'),levator:ORG('Levator ani'),puborectalis:ORG('Puborectalis'),eas:ORG('External anal sphincter'),
 hip:ORG('Hip bone'),sacrum:ORG('Sacrum'),ureter:ORG('Ureter'),eia:ORG('External iliac artery'),iiv:ORG('Internal iliac vein'),ivc:ORG('Inferior vena cava'),
 lrv:ORG('Left renal vein'),psoas:ORG('Psoas major'),rectus:ORG('Rectus abdominis')
};
function STR_CORD(){return `Spermatic cord (~৭.৫ সেমি, deep ring থেকে testis-এর posterior border): ভেতরে vas, artery to vas, testicular ও cremasteric artery, pampiniform plexus, lymph vessel, genital branch of genito-femoral nerve, sympathetic plexus, processus vaginalis-এর অবশেষ। আবরণ (ভেতর থেকে বাইরে): internal spermatic fascia, cremasteric fascia, external spermatic fascia; শেষেরটা superficial ring-এর পরে। ${DT('296')}`}
STR.cIntSp.d=STR_CORD();STR.cCrem.d=STR_CORD();STR.cExtSp.d=STR_CORD();
const L2R=(k,t)=>{STR[k+'L']={...STR[k+'R'],t:(t||STR[k+'R'].t).replace(/^Right/,'Left')}};
['test','epi','vas','sv','deepRing','supRing','xUre','dEJ','dVA','dSV','mediast','eff','vPP0','vTV2'].forEach(k=>L2R(k));
for(let j=0;j<6;j++)for(const s of 'RL')STR[`vPP${j}${s}`]=STR.vPP0R;
for(let j=0;j<5;j++)for(const s of 'RL')STR[`eff${j}${s}`]=STR.effR;
STR.septumR=STR.septumL=STR.septum;
const SH={};for(const o of D.lm)SH[o.id]=o.show;
function lmInfo(id){
 let m=id.match(/^p~(\d+)/);if(m){const o=PARTS[m[1]];return {inf:o,lab:o.t,kind:'lm',type:'part',quiz:true,quizName:o.t,show:SH[id]||'parts'}}
 m=id.match(/^lobe~(\d+)$/);if(m){const o=CH.lobe[m[1]];return {inf:o,lab:o.t,kind:'lm',type:'part',quiz:true,quizName:o.t,show:'prostate'}}
 m=id.match(/^zone~(\d+)$/);if(m){const o=CH.zone[m[1]];return {inf:o,lab:o.t,kind:'lm',type:'surf',quiz:true,quizName:o.t,show:'zone'}}
 if(STR[id]){const o=STR[id];
  const ty=/^a[A-Z]/.test(id)||id==='aorta'?'art':/^v[A-Z]/.test(id)?'ven':/^ln/.test(id)?'node':/^(coll|extOr|deepRing|supRing|utricle)/.test(id)?'open':/^(d[A-Z]|pUrethra|eff|xUre)/.test(id)?'groove':'elev';
  return {inf:o,lab:o.t,kind:'lm',type:ty,quiz:true,quizName:o.t,show:SH[id]||'blood'}}
 return {inf:{t:id,b:'',d:''},lab:id,kind:'lm',type:'part',quiz:false,show:'none'};
}
const STYLE={art:['#e0443e',1],vein:['#4361ee',1],duct:['#2a9d8f',1],testin:['#f2e8cf',1],zP:[CH.zone[1].c,1],zC:[CH.zone[2].c,1],zT:[CH.zone[3].c,1],zA:[CH.zone[4].c,1],lymph:['#70e000',1],
 scrSkin:['#d9a38a',1],dartos:['#b5523a',1],extSp:['#e9d8a6',1],crem:['#9b2226',1],intSp:['#cdb4db',1],tvPar:['#bde0fe',1],cIntSp:['#cdb4db',1],cCrem:['#9b2226',1],cExtSp:['#e9d8a6',1],
 bladder:['#e8b4a0',1],rectum:['#d4877a',1],urethra:['#f2e8cf',1],ureter:['#ffe5b4',1],bone2:['#e8dfc9',1],artery:['#e0443e',1]};
const VIEWS={ant:[0,.1,1],post:[0,.1,-1],sup:[0,1,.2],inf:[0,-1,.15],rlat:[-1,.05,.0001],llat:[1,.05,.0001],aobl:[-.6,.3,.8]};
const tc=tR.c,pc=M.c.pros,pn=M.c.pen;
const CUTS={
 tcor:{t:'Testis-এর coronal কাটা',n:[0,0,-1],o:-tc[2],view:[[0,.15,1],140,tc],card:{t:'Testis-এর ভেতর',b:'সামনের অর্ধেক সরানো',d:STR.mediastR.d}},
 sag:{t:'Mid-sagittal',n:[1,0,0],o:M.cut.x,view:[[-1,.1,.05],130,pc],card:{t:'Prostate-এর mid-sagittal কাটা',b:'ডান অর্ধেক সরানো',d:'Zone, prostatic urethra, colliculus, utricle, ejaculatory duct।'}}
};
const B={id:'genital-m',startMode:'parts',PARTS,REG,TERR,CH,STR,STYLE,views:VIEWS,target:[0,-15,0],dist:420,cuts:CUTS,minDist:30,maxDist:1100,innerP:false,capAll:true,
 baseColor:'#e8b4a0',boneRough:.5,cutCap:'#c98a78',boneLook:{f:.35,b:.3,m:.15,tr:.3,cc:.55,sh:.3},peelBone:false,partLabel:'Part',regLabel:'Relation',terrLabel:'Artery',
 MK:[['part','Part, lobe'],['surf','Zone'],['open','Ring, orifice'],['groove','Duct'],['elev','Covering, structure'],['art','Artery'],['ven','Vein'],['node','Lymph node']],
 mkNote:'বিন্দুতে বা organ-এর গায়ে ট্যাপ করলে নাম আসে। পাশের organ বা আবরণ দুইবার ট্যাপে (বা চেপে ধরে) সরান।',
 modes:{
  parts:{paint:'parts',layers:{},view:['aobl',420],card:{t:'Male genital organs',b:'Testis, epididymis, vas, seminal vesicle, prostate, penis',d:`Internal: জোড়া testis, epididymis, vas deferens, seminal vesicle, ejaculatory duct; বিজোড় prostate; bulbo-urethral gland। External: scrotum ও penis। ${DT('284')}`,l:[SCAN]}},
  testis:{paint:'parts',layers:{testin:1},cuts:['tcor'],markers:true,clipLayers:[],view:null,card:{t:'Testis ও epididymis',b:'Pole, border, surface; ভেতরে lobule',d:`${STR.testR.d} ${STR.mediastR.d}`,l:STR.testR.l.concat(['Mediastinum, septula, efferent ductule স্কিম্যাটিক'])}},
  cover:{paint:'parts',layers:{scr:1},view:['ant',200,tc],card:{t:'Scrotum ও testis-এর আবরণ',b:'বাইরে থেকে ভেতরে ৬ স্তর',d:`Skin → dartos → external spermatic fascia → cremasteric muscle ও fascia → internal spermatic fascia → tunica vaginalis-এর parietal layer; তারপর visceral layer, tunica albuginea, tunica vasculosa। Scrotum-এর artery: external pudendal (femoral), posterior scrotal (internal pudendal), cremasteric; nerve: সামনের ১/৩ L1 (ilio-inguinal, genital branch), পেছনের ২/৩ S3 (posterior scrotal, perineal branch of posterior cutaneous nerve of thigh)। ${DT('284, 296')}`,l:['স্তরগুলো স্কিম্যাটিক, সিঁড়ির মতো কেটে খোলা; দুইবার ট্যাপে একটা একটা স্তর সরান']}},
  cord:{paint:'parts',layers:{cordcov:1,vein:1},view:['ant',300,[0,-30,15]],card:{t:'Spermatic cord',b:`Deep ring → testis`,d:STR_CORD(),l:[`এই স্ক্যানে deep ring থেকে testis-এর upper pole পর্যন্ত সোজা দূরত্ব ${M.cordLen} সেমি`,'আবরণ ও plexus স্কিম্যাটিক']}},
  rel:{paint:'reg',layers:{pel:1,bone:1},view:['aobl',380,pc],card:{t:'সম্পর্ক',b:'রঙ = কী ছোঁয়',d:`${PARTS[32].d} ${PARTS[43].d}`,l:[SCAN,'Organ দেখতে লেয়ার চালু করুন']}},
  vas:{paint:'parts',layers:{pel:1,bone:1},view:['aobl',460],card:{t:'Vas deferens ও seminal vesicle',b:'Epididymis-এর tail → ejaculatory duct',d:`${PARTS[24].d} ${STR.svR.d} Seminal vesicle-এর artery inferior vesical ও middle rectal। ${DT('290–292')}`,l:STR.vasR.l}},
  prostate:{paint:'ch',chan:'lobe',chLabel:'Lobe',layers:{},view:['post',220,pc],card:{t:'Prostate-এর lobe',b:'Anatomical ৩ (median + ২ lateral); surgical ৫ (+ anterior, posterior)',d:`${STR.prostate.d}`,l:STR.prostate.l.concat(['Lobe-এর সীমা স্কিম্যাটিক: urethra (স্ক্যান) আর ejaculatory duct থেকে'])}},
  zone:{paint:'ch',chan:'zone',chLabel:'Zone (McNeal)',layers:{inside:1,zone:1},hideBone:['prostate'],cuts:['sag'],markers:true,clipLayers:['zone'],view:null,card:{t:'Prostate-এর zone',b:'Peripheral ৭০%, central ২৫%, transition ৫%',d:`${CH.zone[1].d} ${CH.zone[3].d}`,l:['Zone-এর সীমা স্কিম্যাটিক (urethra আর ejaculatory duct থেকে মাপা নিয়মে); কাটা পৃষ্ঠে রঙ = zone',`আয়তন: peripheral ${M.zoneVol.zP}, central ${M.zoneVol.zC}, transition ${M.zoneVol.zT}, stroma ${M.zoneVol.zA} মিলি`]}},
  penis:{paint:'parts',layers:{},view:['aobl',260,pn],card:{t:'Penis',b:'Root (দুই crus + bulb), body (দুই corpus cavernosum + corpus spongiosum), glans',d:`Body-র উপরের পৃষ্ঠ dorsum। Fundiform ligament (abdominal wall-এর membranous layer থেকে) আর suspensory ligament (symphysis থেকে)। Artery: internal pudendal-এর তিন শাখা; vein: superficial dorsal → great saphenous, deep dorsal → prostatic plexus; nerve: dorsal nerve of penis (pudendal), erection-এ pelvic splanchnic (S2–S4, nervi erigentes)। ${DT('297–299')}`,l:[`এই স্ক্যানে penis (flaccid) ~${M.penis.len} সেমি`]}},
  blood:{paint:'terr',layers:{art:1,lymph:1},boneOp:.8,view:['ant',440,[0,10,0]],card:{t:'Artery ও lymph',b:'Aorta থেকে সব artery',d:`${TERR[1].d} ${TERR[2].d} Lymph: testis → para-aortic; prostate, seminal vesicle → internal iliac; scrotum, penis-এর চামড়া → superficial inguinal। ${DT('288, 295–296')}`,l:[SCHV,'সব জোড়া ০ মিমি']}},
  vein:{paint:'terr',layers:{vein:1},boneOp:.8,view:['ant',440,[0,10,0]],card:{t:'Vein',b:'Pampiniform plexus → testicular vein',d:`${STR.vPP0R.d} ${STR.vTVL.d} ${STR.vPPlex.d}`,l:[SCH]}},
  quiz:{paint:'parts'}
 },relLegend:[],relLabels:[],muscleLabels:[],mkLift:2};
B.lmInfo=lmInfo;window.BONE=B;
}
