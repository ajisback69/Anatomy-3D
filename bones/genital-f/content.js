/* Female genital organs: লেখা ও কনফিগারেশন। রেফারেন্স: A.K. Datta, Essentials of Human Anatomy, Part-I, The Genital System: Female, পৃ. 300–321।
   সব organ স্কিম্যাটিক নিরেট মডেল (BodyParts3D-এ নারী দেহ নেই), স্ক্যানের pelvis-এ মাপা জায়গায় বসানো। medical term সবসময় English। */
{
const D=window.DATA,M=D.meas;
const SCAN='স্ক্যানের পাশের organ থেকে মাপা';const DT=p=>`Datta I, পৃ. ${p}`;const SCH='স্কিম্যাটিক মডেল';
const SCHV='স্কিম্যাটিক পথ: শুরু scan-এর aorta, common ও internal iliac artery থেকে';
const A=M.ang,U=M.ut,V=M.vag,tR=M.tubeR;
const SQN=`স্ক্যানটা পুরুষের: জায়গা করতে bladder-এর পেছন ও উপরের দিক আর rectum-এর সামনের দেয়াল চাপা (bladder এখন ~${M.squeeze.vol} মিলি)`;
const PARTS={
 1:{c:'#e76f51',t:'Tubal end of ovary',b:'উপরে',d:`Uterine tube এর ওপর দিয়ে বাঁকা হয়ে যায়; ovarian fimbria লাগে; suspensory ligament of ovary এখান থেকে pelvic brim পর্যন্ত। ${DT('300')}`},
 2:{c:'#f4a261',t:'Uterine end of ovary',b:'নিচে, pelvic floor-এর দিকে',d:`Ligament of ovary দিয়ে uterus-এর lateral angle-এর সঙ্গে যুক্ত। ${DT('300')}`},
 3:{c:'#90be6d',t:'Mesovarian (anterior) border',b:'Hilum',d:`Broad ligament-এর posterior layer-এ mesovarium দিয়ে লাগানো; ovarian vessel ও nerve এখান দিয়ে ঢোকে। White line of Farre: broad ligament-এর mesothelium আর germinal epithelium-এর সীমা। ${DT('300')}`},
 4:{c:'#43aa8b',t:'Free (posterior) border',b:'উত্তল',d:`উপরে uterine tube, পেছনে peritoneum-এর নিচে ureter আর internal iliac vessel। ${DT('300')}`},
 5:{c:'#577590',t:'Medial surface of ovary',b:'',d:`Tube-এর শেষ অংশ, মাঝে bursa ovarica (mesosalpinx আর ovary-র মাঝের খাঁজ)। ${DT('300')}`},
 6:{c:'#4d908e',t:'Lateral surface of ovary',b:'Ovarian fossa-য় বসে',d:`Ovarian fossa: সামনে-উপরে obliterated umbilical artery, উপরে external iliac vein, পেছনে ureter ও internal iliac vessel; মেঝের peritoneum-এর নিচে obturator nerve ও vessel (তাই ovary-র রোগে উরুর ভেতরে ব্যথা)। ${DT('300–301')}`},
 61:{c:'#e5989b',t:'Fundus of uterus',b:'দুই tube-এর মুখের রেখার উপরে',d:`উত্তল, সামনে হেলানো, peritoneum-এ ঢাকা। ${DT('309')}`},
 62:{c:'#b5838d',t:'Body of uterus',b:'Fundus থেকে isthmus',d:`সামনে vesical surface (bladder-এর ওপর, utero-vesical pouch), পেছনে intestinal surface (sigmoid colon, ileum, pouch of Douglas); দুই lateral border-এ broad ligament, uterine artery। Body : cervix = ২ : ১ (বড়দের), ১ : ২ (শিশুর)। ${DT('308–309')}`},
 63:{c:'#6d597a',t:'Isthmus of uterus',b:'Body ও cervix-এর মাঝে সরু অংশ',d:`Internal os-এর লেভেল; গর্ভাবস্থায় lower uterine segment হয়। Anteflexion এখানে। ${DT('308')}`},
 64:{c:'#9d4edd',t:'Supravaginal part of cervix',b:'Vagina-র উপরে',d:`সামনে bladder (মাঝে শুধু fascia), পেছনে pouch of Douglas; পাশে Mackenrodt ligament আর ~২ সেমি বাইরে ureter, যার উপর দিয়ে-সামনে uterine artery পার হয়। ${DT('310–311')}`},
 65:{c:'#c77dff',t:'Vaginal part of cervix',b:'Vagina-র vault-এ ঢোকা অংশ',d:`শিখরে external os (nulliparous-এ গোল, parous-এ আড়াআড়ি ফাটল); চারপাশে fornix। ${DT('310')}`},
 71:{c:'#ffb3c1',t:'Intramural part (pars uterina)',b:'~১ সেমি, uterus-এর দেয়ালের ভেতর',d:`Uterine ostium দিয়ে cavity-র cornu-তে খোলে। ${DT('307')}`,l:[`এই মডেলে ${tR.intra} সেমি`]},
 72:{c:'#ff8fa3',t:'Isthmus of tube',b:'~৩ সেমি, সরু, দড়ির মতো',d:`Tubal ligation সাধারণত এখানে; isthmic sphincter। ${DT('307')}`,l:[`এই মডেলে ${tR.isth} সেমি`]},
 73:{c:'#ff758f',t:'Ampulla of tube',b:'~৫ সেমি, পাতলা দেয়াল, আঁকাবাঁকা, চওড়া',d:`Fertilization সাধারণত এখানে; ectopic pregnancy-ও বেশি। ${DT('307')}`,l:[`এই মডেলে ${tR.amp} সেমি`]},
 74:{c:'#ff4d6d',t:'Infundibulum',b:'~১ সেমি, শিঙার মতো',d:`তলায় pelvic (abdominal) ostium, peritoneal cavity-তে খোলা। ${DT('307')}`},
 75:{c:'#c9184a',t:'Fimbriae',b:'আঙুলের মতো',d:`একটা লম্বা ovarian fimbria ovary-র tubal end-এ লাগে; ovulation-এর সময় fimbria ovary-কে হাতের তালুর মতো ধরে। ${DT('306–307')}`},
 81:{c:'#ffcdb2',t:'Anterior wall of vagina',b:'~৭.৫ সেমি',d:`উপরে bladder-এর base আর ureter-এর শেষ অংশ, নিচে urethra (মাঝে vesico-vaginal space)। ${DT('317–318')}`,l:[`এই মডেলে ~${V.ant} সেমি`]},
 82:{c:'#e5989b',t:'Posterior wall of vagina',b:'~৯ সেমি',d:`উপরের ১/৪ pouch of Douglas, মাঝের ২/৪ rectum (recto-vaginal septum), নিচের ১/৪ perineal body। ${DT('318')}`,l:[`এই মডেলে ~${V.post} সেমি`]},
 83:{c:'#b5838d',t:'Lateral wall of vagina',b:'',d:`উপরে Mackenrodt ligament, ureter, uterine artery; নিচে levator ani, urogenital diaphragm, bulb of vestibule, greater vestibular gland। ${DT('318')}`},
 84:{c:'#6d597a',t:'Vault ও fornix',b:'Cervix ঘিরে চার fornix',d:`Anterior, posterior (সবচেয়ে গভীর, pouch of Douglas-এর সঙ্গে লাগানো) আর দুই lateral। Lateral fornix-এ Mackenrodt ligament, কাছে ureter আর uterine artery-র crossing। ${DT('317–318')}`},
 85:{c:'#ffb4a2',t:'Lower end of vagina',b:'Vestibule-এ orifice',d:`Hymen দিয়ে আংশিক ঢাকা। Lumen: নিচে H-আকৃতি, মাঝে আড়াআড়ি ফাটল, উপরে গোল। ${DT('317')}`}
};
const REG={1:{c:'#e8d6cb',t:'মুক্ত / peritoneal cavity',b:'',d:''},3:{c:'#e8b4a0',t:'Urinary bladder',b:'',d:PARTS[62].d},4:{c:'#d4877a',t:'Rectum',b:'',d:PARTS[82].d},
 5:{c:'#8e2a23',t:'Levator ani',b:'',d:PARTS[83].d},6:{c:'#e8dfc9',t:'Pelvic wall (hip bone, obturator internus)',b:'',d:PARTS[6].d},12:{c:'#ffe5b4',t:'Ureter',b:'',d:PARTS[64].d},
 18:{c:'#9cc5a1',t:'Sigmoid colon',b:'',d:PARTS[62].d},19:{c:'#ffcdb2',t:'Vagina',b:'',d:''},20:{c:'#b5838d',t:'Uterus',b:'',d:''}};
const TERR={1:{c:'#e63946',t:'Ovarian artery',d:`Aorta থেকে (L2); suspensory ligament → mesovarium → ovary; বাকিটা tube-এর পাশের অংশ আর fundus, uterine artery-র সঙ্গে anastomosis। ${DT('301, 307')}`,l:['এলাকা স্কিম্যাটিক']},
 2:{c:'#ff006e',t:'Uterine artery',d:`Internal iliac (anterior division) থেকে; broad ligament-এর গোড়ায় ভেতরে, ureter-এর উপর দিয়ে-সামনে পার হয়ে isthmus-এ, তারপর পাশ দিয়ে আঁকাবাঁকা উপরে; tube-এর ভেতরের ২/৩, uterus, cervix, vagina-র উপরের অংশ। ${DT('307, 311–312')}`,l:['এলাকা স্কিম্যাটিক']},
 3:{c:'#b5179e',t:'Vaginal artery',d:`Internal iliac থেকে; vagina-র মাঝের অংশ। Uterine artery-র cervico-vaginal শাখার সঙ্গে মিলে সামনে-পেছনে azygos artery। ${DT('319')}`,l:['এলাকা স্কিম্যাটিক']},
 4:{c:'#7209b7',t:'Middle rectal ও internal pudendal',d:`Vagina-র নিচের অংশ। ${DT('319')}`,l:['এলাকা স্কিম্যাটিক']}};
const CH={surf:{1:{c:'#f4a261',t:'Anterior (vesical) surface',d:`Bladder-এর ওপর, utero-vesical pouch দিয়ে আলাদা। ${DT('309')}`},2:{c:'#577590',t:'Posterior (intestinal) surface',d:`Sigmoid colon আর ileum-এর coil, pouch of Douglas। ${DT('309')}`},
 3:{c:'#e63946',t:'Right lateral border',d:`Broad ligament লাগে; uterine artery উপরে ওঠে; উপরের কোণে tube, তার নিচে-সামনে round ligament, নিচে-পেছনে ligament of ovary। ${DT('309')}`},4:{c:'#9d0208',t:'Left lateral border',d:'দেখুন right।'}}};
const ORG=(t,d='')=>({t,b:'',d,l:['স্ক্যান থেকে']});
const SC=(t,b,d)=>({t,b,d,l:[SCH]});
const STR={
 uterus:{t:'Uterus',b:'উল্টানো নাশপাতি (pyriform), ফাঁপা muscular organ',d:`৭.৫ × ৫ × ২.৫ সেমি, ওজন ৩০–৪০ গ্রাম; body+fundus ৫ সেমি, cervix ২.৫ সেমি; cavity ও canal মিলে ~৬ সেমি। Anteversion (cervix আর vagina-র অক্ষের মাঝে ~৯০°) আর anteflexion (body আর cervix-এর মাঝে ~১২৫°), bladder ও rectum খালি থাকলে। Anteversion বজায় থাকে round ligament-এর সামনের টান আর utero-sacral-এর পেছনের টানে। ${DT('308–309')}`,l:[SCH,`এই মডেলে ${U.L} × ${U.B} × ${U.T} সেমি, ${U.vol} মিলি`,`কোণ: version ${A.version}°, flexion ${A.flexion}° (স্ক্যানের bladder-এ জায়গা কম, তাই version ৯০°-এর কম)`]},
 vagina:{t:'Vagina',b:'Vestibule থেকে cervix, fibro-muscular নল',d:`Pelvic outlet-এর অক্ষ বরাবর, উপরে-পেছনে; সামনের দেয়াল ~৭.৫, পেছনের ~৯ সেমি। Cervix সামনের দেয়াল ফুঁড়ে ঢোকে, তাই চার fornix। ${DT('317')}`,l:[SCH,`এই মডেলে অক্ষ অনুভূমিক থেকে ${V.ang}°`]},
 ovR:{t:'Right ovary',b:'বাদাম-আকৃতি, intra-peritoneal',d:`৩ × ১.৫ × ১ সেমি (খাড়া × সামনে-পেছনে × আড়াআড়ি); ধূসর, germinal epithelium-এ ঢাকা; puberty-র পর ovulation-এর দাগে অসমান। Nulliparous-এ ovarian fossa-য়, অক্ষ খাড়া; নবজাতকে brim-এর উপরে; বারবার গর্ভের পর pouch of Douglas-এ নেমে যেতে পারে। ${DT('300')}`,l:[SCH,`এই মডেলে ureter থেকে ${M.ovR.ure} সেমি সামনে-বাইরে`]},
 tubeR:{t:'Right uterine tube (Fallopian tube)',b:'~১০ সেমি, broad ligament-এর উপরের কিনারায়',d:`Uterus-এর cornu থেকে বাইরে, ovary-র uterine end পর্যন্ত, তারপর mesovarian border বরাবর উপরে, tubal end-এর ওপর দিয়ে বেঁকে free border বরাবর নেমে medial surface-এ শেষ। চার অংশ: intramural, isthmus, ampulla, infundibulum। ${DT('306–307')}`,l:[SCH,`এই মডেলে ${tR.total} সেমি`]},
 cav:SC('Uterine cavity ও cervical canal','Cavity coronal কাটায় ত্রিকোণ, sagittal-এ ফাটল',`উপরের দুই কোণে tube, নিচের কোণে internal os; cervical canal মাকুর মতো (internal os থেকে external os), ভেতরে arbor vitae। ${DT('309–310')}`),
 extOs:SC('External os','Cervix-এর শিখরে','Nulliparous-এ গোল, parous-এ আড়াআড়ি ফাটল (anterior ও posterior lip)।'),
 intOs:SC('Internal os','Isthmus-এর লেভেলে','Cervical canal আর uterine cavity-র সংযোগ।'),
 cavity:SC('Uterine cavity','ত্রিকোণ',''),canal:SC('Cervical canal','মাকু-আকৃতি','Arbor vitae (plicae palmatae)।'),
 fornA:SC('Anterior fornix','অগভীর',PARTS[84].d),fornP:SC('Posterior fornix','সবচেয়ে গভীর',`Pouch of Douglas-এর সঙ্গে লাগানো; posterior colpotomy-তে এখান দিয়ে pus বা রক্ত বের করা হয়। ${DT('315, 318')}`),fornL:SC('Lateral fornix','',PARTS[84].d),
 pouchD:SC('Recto-uterine pouch (pouch of Douglas)','Peritoneal cavity-র সবচেয়ে নিচু অংশ',`সামনে supravaginal cervix আর posterior fornix, পেছনে rectum-এর মাঝের ১/৩, পাশে recto-uterine fold; মেঝে anus-এর ৫.৫ সেমি আর vaginal orifice-এর ৭.৫ সেমি উপরে। ${DT('315')}`),
 pouchUV:SC('Utero-vesical pouch','Uterus আর bladder-এর মাঝে','অগভীর, isthmus-এর লেভেলে।'),
 broad:SC('Broad ligament','Peritoneum-এর দুই স্তরের ভাঁজ, uterus-এর পাশ থেকে pelvic wall',`উপরের মুক্ত কিনারায় tube; তিন অংশ: mesosalpinx (tube আর ovary-র মাঝে), mesovarium (ovary লাগায়), mesometrium (বাকি বড় অংশ)। পাশের অংশ (tube-এর শেষ থেকে brim) = suspensory ligament। ভেতরে: tube, round ligament, ligament of ovary, ovarian ও uterine vessel, epoophoron, paroophoron, lymph, nerve। ${DT('314–315')}`),
 broadR:SC('Broad ligament (mesometrium)','',''),mesoR:SC('Mesosalpinx','Tube আর ovary-র মাঝে',''),
 mack:SC("Mackenrodt's (cardinal / transverse cervical) ligament",'Cervix ও lateral fornix থেকে pelvic wall',`Uterus-এর প্রধান সাপোর্ট, cervix মাঝখানে ধরে রাখে; ওপর দিয়ে ureter আর uterine artery। প্রসবে ছিঁড়লে prolapse। ${DT('313, 316')}`),
 mackR:SC("Mackenrodt's ligament",'',''),
 lUSR:SC('Utero-sacral ligament','Cervix-এর পেছন থেকে rectum-এর পাশ দিয়ে sacrum (S2–S3)',`Cervix-কে পেছনে-উপরে টানে, anteversion বজায় রাখে; recto-uterine fold-এর ভেতরে। ${DT('313')}`),
 lPCR:SC('Pubo-cervical ligament','Cervix থেকে bladder neck-এর পাশ দিয়ে pubis',`${DT('313')}`),
 lRndR:{t:'Round ligament of uterus',b:'১০–১২ সেমি fibro-muscular ফিতা',d:`Uterus-এর কোণ (tube-এর নিচে-সামনে) → broad ligament-এর ভেতর দিয়ে → deep inguinal ring → inguinal canal → labium majus। Gubernaculum-এর অবশেষ; fundus-কে সামনে টেনে anteversion রাখে। Cornu-র lymph এর বরাবর superficial inguinal node-এ। ${DT('313')}`,l:[SCH,`এই মডেলে ${M.rndR} সেমি; deep ও superficial ring স্ক্যান থেকে`]},
 lOvR:SC('Ligament of ovary','Ovary-র uterine end → uterus-এর কোণ (tube-এর নিচে-পেছনে)',`Gubernaculum-এর উপরের অংশ। ${DT('300, 313')}`),
 lSusR:SC('Suspensory ligament of ovary (infundibulo-pelvic)','Tubal end → pelvic brim',`ভেতরে ovarian vessel, nerve, lymph। ${DT('300, 314')}`),
 urethraF:SC('Female urethra','~৪ সেমি',`Bladder neck থেকে নিচে-সামনে, vagina-র সামনের দেয়ালে লাগানো; vestibule-এ vaginal orifice-এর সামনে খোলে। ${DT('321')}`),
 extUo:SC('External urethral orifice','Clitoris-এর ~২.৫ সেমি পেছনে, vaginal orifice-এর সামনে',''),vagOr:SC('Vaginal orifice','Vestibule-এর পেছনের অংশে',''),
 hymen:SC('Hymen','Vaginal orifice-এর পাতলা mucous ভাঁজ',''),
 mons:SC('Mons pubis','Symphysis-এর সামনে চর্বির ঢিবি',`Puberty-তে লোম, উপরের সীমা অনুভূমিক। ${DT('320')}`),
 labMaj:SC('Labium majus','লম্বা চামড়ার ভাঁজ, ভেতরে fat ও dartos-এর মতো smooth muscle',`দুটোর মাঝে pudendal cleft; সামনে anterior, পেছনে posterior commissure; round ligament-এর শেষ এখানে। Scrotum-এর সমতুল্য (genital swelling)। ${DT('320')}`),
 labMin:SC('Labium minus','পাতলা, fat-বিহীন ভাঁজ',`মাঝের ফাঁক = vestibule; সামনে দুই ভাগ হয়ে clitoris-এর prepuce ও frenulum, পেছনে frenulum of labia (fourchette)। ${DT('320–321')}`),
 clitBody:SC('Body of clitoris','দুই corpus cavernosum',`Penis-এর সমতুল্য, কিন্তু urethra নেই। ${DT('321')}`),clitGlans:SC('Glans clitoridis','',''),clitCrus:SC('Crus of clitoris','Ischio-pubic ramus-এ, ischio-cavernosus-এ ঢাকা',''),
 bulb:SC('Bulb of vestibule','Vaginal orifice-এর দুই পাশে erectile tissue',`Bulbo-spongiosus-এ ঢাকা; penis-এর bulb-এর সমতুল্য। ${DT('321')}`),
 gvg:SC("Greater vestibular gland (Bartholin's)",'মটরদানার মতো, bulb-এর পেছনের মাথায়',`Duct vaginal orifice আর hymen-এর মাঝে খোলে; bulbo-urethral gland-এর সমতুল্য; সংক্রমণে Bartholin abscess। ${DT('321')}`),
 perBody:SC('Perineal body (gynaecological perineum)','Vaginal orifice আর anus-এর মাঝে',`প্রসবে ছিঁড়তে পারে (episiotomy)। এই মডেলে vaginal orifice থেকে anus ${M.perineum} সেমি।`),
 fossaR:SC('Ovarian fossa',`সামনে obliterated umbilical artery, উপরে external iliac vein, পেছনে ureter ও internal iliac`,PARTS[6].d),
 ureXR:{t:'Ureter (ovarian fossa-র পেছনের সীমা)',b:'',d:'',l:['স্ক্যান থেকে (নিচের অংশ চাপা)']},
 xingR:{t:'Uterine artery crosses the ureter',b:'Ureter-এর উপর দিয়ে, সামনে',d:`Cervix-এর ~২ সেমি বাইরে, Mackenrodt ligament-এর উপরে, lateral fornix-এর কাছে ("water under the bridge")। Hysterectomy-তে ureter কাটা পড়ার ঝুঁকি। ${DT('311–312')}`,l:[`এই মডেলে cervix-এর মধ্যরেখা থেকে ${M.xingR.lat} সেমি বাইরে (ureter স্ক্যানের)`]},
 aorta:{t:'Abdominal aorta',b:'',d:'',l:['স্ক্যান থেকে']},
 aOVR:{t:'Right ovarian artery',b:'Origin: abdominal aorta',d:TERR[1].d,l:[SCHV,'Uterine artery-র সঙ্গে anastomosis ০ মিমি']},aOVL:{t:'Left ovarian artery',b:'Origin: abdominal aorta',d:TERR[1].d,l:[SCHV]},
 aCIAR:{t:'Right common iliac artery',b:'Origin: abdominal aorta',d:'',l:['স্ক্যান থেকে']},aCIAL:{t:'Left common iliac artery',b:'Origin: abdominal aorta',d:'',l:['স্ক্যান থেকে']},
 aIIAR:{t:'Right internal iliac artery',b:'Origin: right common iliac',d:'',l:['স্ক্যান থেকে']},aIIAL:{t:'Left internal iliac artery',b:'Origin: left common iliac',d:'',l:['স্ক্যান থেকে']},
 aUTR:{t:'Right uterine artery',b:'Origin: right internal iliac (anterior division)',d:TERR[2].d,l:[SCHV]},aUTL:{t:'Left uterine artery',b:'Origin: left internal iliac (anterior division)',d:TERR[2].d,l:[SCHV]},
 aUTtR:{t:'Tubal branch of uterine artery',b:'Origin: uterine artery',d:'',l:[SCHV]},aUToR:{t:'Ovarian branch of uterine artery',b:'Origin: uterine artery',d:'Ligament of ovary বরাবর।',l:[SCHV]},
 aUTdR:{t:'Descending (cervico-vaginal) branch',b:'Origin: uterine artery',d:'Cervix আর vagina-র উপরের অংশ।',l:[SCHV]},
 aARCR:{t:'Arcuate branches',b:'Origin: uterine artery',d:'দেয়ালের ভেতরে সামনে-পেছনে; সেখান থেকে radial, তারপর endometrium-এ spiral artery।',l:[SCHV]},
 aVGR:{t:'Right vaginal artery',b:'Origin: right internal iliac',d:TERR[3].d,l:[SCHV]},aVGL:{t:'Left vaginal artery',b:'Origin: left internal iliac',d:TERR[3].d,l:[SCHV]},
 aIPR:{t:'Right internal pudendal artery',b:'Origin: right internal iliac',d:'Vulva: labial শাখা, artery to bulb of vestibule, deep ও dorsal artery of clitoris।',l:[SCHV]},aIPL:{t:'Left internal pudendal artery',b:'Origin: left internal iliac',d:'',l:[SCHV]},
 vPP0R:SC('Pampiniform plexus (ovary)','Hilum থেকে','Suspensory ligament-এ একটা ovarian vein হয়।'),
 vOVR:{t:'Right ovarian vein',b:'Drain: IVC (সূক্ষ্ম কোণে)',d:`${DT('301')}`,l:[SCH]},vOVL:{t:'Left ovarian vein',b:'Drain: left renal vein (প্রায় সমকোণে)',d:`${DT('301')}`,l:[SCH]},
 vUPR:SC('Uterine venous plexus','Uterus-এর পাশে, broad ligament-এ','Vaginal plexus-এর সঙ্গে যুক্ত।'),vUTR:{t:'Uterine vein',b:'Drain: internal iliac vein',d:'',l:[SCH]},
 lnPA:SC('Para-aortic (lateral aortic) lymph node','Ovary, tube, fundus',`${DT('301, 312')}`),lnEI:SC('External iliac lymph node','Body-র নিচের অংশ, cervix',`বেশিরভাগ uterine lymph এখানে। ${DT('312')}`),
 lnII:SC('Internal iliac lymph node','Cervix, vagina-র উপরের অংশ',`${DT('312')}`),lnSac:SC('Sacral lymph node','Utero-sacral ligament বরাবর cervix থেকে',`${DT('312')}`),
 lnSI:SC('Superficial inguinal lymph node','Cornu (round ligament বরাবর), vagina-র নিচের অংশ, vulva',`${DT('307, 312')}`),
 lnPC:SC('Para-cervical lymph node','Ureter আর uterine artery-র crossing-এ',`${DT('311, 312')}`),
 bladder:{t:'Urinary bladder',b:'',d:'',l:['স্ক্যান থেকে, '+SQN]},rectum:{t:'Rectum',b:'',d:'',l:['স্ক্যান থেকে, সামনের দেয়াল চাপা']},
 ureter:{t:'Ureter',b:'',d:'',l:['স্ক্যান থেকে, নিচের অংশ চাপা']},sigmoid:ORG('Sigmoid colon'),levator:ORG('Levator ani'),puborectalis:ORG('Puborectalis'),eas:ORG('External anal sphincter'),
 oi:ORG('Obturator internus'),piri:ORG('Piriformis'),hip:ORG('Hip bone (male pelvis)'),sacrum:ORG('Sacrum'),eia:ORG('External iliac artery'),eiv:ORG('External iliac vein'),
 iiv:ORG('Internal iliac vein'),ivc:ORG('Inferior vena cava'),lrv:ORG('Left renal vein'),psoas:ORG('Psoas major')
};
const L2R=k=>{STR[k+'L']={...STR[k+'R'],t:STR[k+'R'].t.replace(/^Right/,'Left')}};
['ov','tube','broad','meso','mack','lUS','lPC','lRnd','lOv','lSus','fossa','ureX','xing','aUTt','aUTo','aUTd','aARC','vPP0','vUP','vUT'].forEach(L2R);
for(let j=0;j<4;j++)for(const s of 'RL')STR[`vPP${j}${s}`]=STR.vPP0R;
STR.xingL.l=[`এই মডেলে ${M.xingL.lat} সেমি বাইরে`];
const SH={};for(const o of D.lm)SH[o.id]=o.show;
function lmInfo(id){
 let m=id.match(/^p~(\d+)/);if(m){const o=PARTS[m[1]];return {inf:o,lab:o.t,kind:'lm',type:'part',quiz:true,quizName:o.t,show:SH[id]||'parts'}}
 m=id.match(/^surf~(\d+)$/);if(m){const o=CH.surf[m[1]];return {inf:o,lab:o.t,kind:'lm',type:'surf',quiz:true,quizName:o.t,show:'uterus'}}
 if(STR[id]){const o=STR[id];
  const ty=/^a[A-Z]/.test(id)||id==='aorta'?'art':/^v[A-Z]/.test(id)?'ven':/^ln/.test(id)?'node':/^(extOs|intOs|extUo|vagOr|forn|pouch|fossa)/.test(id)?'open':/^(l[A-Z]|broad|meso|mack)/.test(id)?'joint':/^(cavity|canal|urethraF)/.test(id)?'groove':'elev';
  return {inf:o,lab:o.t,kind:'lm',type:ty,quiz:true,quizName:o.t,show:SH[id]||'blood'}}
 return {inf:{t:id,b:'',d:''},lab:id,kind:'lm',type:'part',quiz:false,show:'none'};
}
const STYLE={art:['#e0443e',1],vein:['#4361ee',1],lig:['#d8c3a5',1],mack:['#c9ad8a',1],broad:['#f0c8b8',1],cav:['#ff8fab',1],lymph:['#70e000',1],
 mons:['#e3b598',1],labMaj:['#d9a38a',1],labMin:['#e58f8f',1],clitBody:['#c9184a',1],clitGlans:['#ff8fa3',1],clitCrus:['#a4133c',1],bulb:['#9d0208',1],gvg:['#ffd166',1],
 bladder:['#e8b4a0',1],rectum:['#d4877a',1],colon:['#9cc5a1',1],ureter:['#ffe5b4',1],bone2:['#e8dfc9',1],artery:['#e0443e',1],pel:['#f2e8cf',1]};
const VIEWS={ant:[0,.1,1],post:[0,.1,-1],sup:[0,1,.2],inf:[0,-1,.15],rlat:[-1,.05,.0001],llat:[1,.05,.0001],aobl:[-.6,.4,.7],pobl:[-.5,.5,-.7]};
const cu=M.c.ut,cx=M.c.cx,ov=M.ovR.c,vu=M.c.vul;
const CUTS={sag:{t:'Mid-sagittal',n:[1,0,0],o:M.cut.x,view:[[-1,.1,.05],240,cx],card:{t:'Mid-sagittal কাটা',b:'ডান অর্ধেক সরানো',d:'Uterine cavity, cervical canal, internal ও external os, vagina-র lumen, anterior ও posterior fornix, pouch-এর জায়গা।'}},
 cor:{t:'Coronal (uterus)',n:[0,0,-1],o:-(cu[2]),view:[[0,.15,1],220,cu],card:{t:'Coronal কাটা',b:'সামনের অর্ধেক সরানো',d:'ত্রিকোণ cavity, cornu-তে tube-এর intramural অংশ।'}}};
const B={id:'genital-f',startMode:'parts',PARTS,REG,TERR,CH,STR,STYLE,views:VIEWS,target:[0,10,0],dist:380,cuts:CUTS,minDist:30,maxDist:1100,innerP:false,capAll:true,
 baseColor:'#e8b4a0',boneRough:.5,cutCap:'#c98a78',boneLook:{f:.35,b:.3,m:.15,tr:.3,cc:.55,sh:.3},peelBone:false,partLabel:'Part',regLabel:'Relation',terrLabel:'Artery',
 MK:[['part','Part'],['surf','Surface, border'],['open','Os, fornix, pouch, orifice'],['groove','Cavity, canal'],['joint','Ligament'],['elev','Structure'],['art','Artery'],['ven','Vein'],['node','Lymph node']],
 mkNote:'বিন্দুতে বা organ-এর গায়ে ট্যাপ করলে নাম আসে। Ligament বা পাশের organ দুইবার ট্যাপে (বা চেপে ধরে) সরান। সব organ স্কিম্যাটিক।',
 modes:{
  parts:{paint:'parts',layers:{},view:['aobl',330,cu],card:{t:'Female genital organs',b:'Ovary, uterine tube, uterus, vagina; বাইরে vulva',d:`Internal: জোড়া ovary ও tube, uterus, vagina। External (vulva): mons pubis, labia majora ও minora, vestibule, clitoris, bulb of vestibule, greater vestibular gland। ${DT('300, 320')}`,l:[SCH+': BodyParts3D-এ নারী দেহ নেই; organ নিজের বানানো, স্ক্যানের pelvis-এ মাপা জায়গায়',SQN]}},
  ovary:{paint:'parts',layers:{lig:1},view:['aobl',200,ov],card:{t:'Ovary',b:'দুই end, দুই border, দুই surface',d:`${STR.ovR.d} Artery: ovarian (aorta), কিছুটা uterine; vein: pampiniform plexus → ovarian vein; lymph: pre-aortic ও para-aortic; nerve: sympathetic T10–T11। ${DT('301')}`,l:STR.ovR.l}},
  tube:{paint:'parts',layers:{},view:['pobl',220,ov],card:{t:'Uterine tube',b:'Intramural, isthmus, ampulla, infundibulum',d:`${STR.tubeR.d} দুই tube-এর দৈর্ঘ্য আর uterus-এর চওড়া মিলে ~২৫ সেমি। Artery: ভেতরের ২/৩ uterine, বাইরের ১/৩ ovarian। ${DT('306–307')}`,l:STR.tubeR.l}},
  uterus:{paint:'parts',layers:{},view:['aobl',220,cu],card:{t:'Uterus',b:'Fundus, body, isthmus, cervix',d:STR.uterus.d,l:STR.uterus.l}},
  surf:{paint:'ch',chan:'surf',chLabel:'Surface',layers:{pel:1},view:['rlat',260,cu],card:{t:'Uterus-এর surface ও border',b:'',d:`${CH.surf[1].d} ${CH.surf[2].d} ${CH.surf[3].d}`,l:[SCH]}},
  section:{paint:'parts',layers:{inside:1},cuts:['sag','cor'],markers:true,clipLayers:['inside'],view:null,card:{t:'Section',b:'Cavity, canal, fornix',d:`${STR.cav.d} ${PARTS[84].d}`,l:[SCH,'কাটা পৃষ্ঠে গোলাপি = cavity']}},
  vagina:{paint:'parts',layers:{},view:['rlat',260,cx],card:{t:'Vagina',b:'সামনের দেয়াল ৭.৫, পেছনের ৯ সেমি',d:`${STR.vagina.d} ${PARTS[82].d}`,l:STR.vagina.l}},
  rel:{paint:'reg',layers:{pel:1},view:['aobl',320,cx],card:{t:'সম্পর্ক',b:'রঙ = কী ছোঁয়',d:`${PARTS[62].d} ${PARTS[64].d} ${STR.pouchD.d}`,l:[SCAN,SQN]}},
  lig:{paint:'parts',layers:{lig:1,broad:1,bone:1},view:['aobl',360,cu],card:{t:'Ligament ও সাপোর্ট',b:'True ও false ligament',d:`True: round, Mackenrodt, utero-sacral, pubo-cervical, ligament of ovary। False (peritoneal ভাঁজ): broad, utero-vesical, recto-uterine। প্রধান সাপোর্ট: pelvic floor (levator ani, perineal body, urogenital diaphragm) আর cervix-এর তিন জোড়া ligament (Mackenrodt, utero-sacral, pubo-cervical); round ও utero-sacral anteversion রাখে। ${DT('313–316')}`,l:['সব ligament স্কিম্যাটিক; broad ligament অস্বচ্ছ, দুইবার ট্যাপে সরান']}},
  blood:{paint:'terr',layers:{art:1},boneOp:.85,view:['ant',420,[0,20,0]],card:{t:'Artery',b:'Ovarian (aorta) ও uterine (internal iliac) মিলে arch',d:`${TERR[1].d} ${TERR[2].d}`,l:[SCHV,'সব জোড়া আর দুই anastomosis ০ মিমি']}},
  vein:{paint:'terr',layers:{vein:1},boneOp:.85,view:['ant',420,[0,20,0]],card:{t:'Vein',b:'',d:`Ovary: pampiniform plexus → ovarian vein → ডান IVC, বাঁ left renal vein। Uterus: uterine plexus → uterine vein → internal iliac vein। ${DT('301, 312')}`,l:[SCH]}},
  lymph:{paint:'parts',layers:{lymph:1,art:1},boneOp:.85,view:['ant',420,[0,20,0]],card:{t:'Lymph',b:'',d:`Ovary, tube, fundus → para-aortic; cornu → superficial inguinal (round ligament বরাবর); body ও cervix → external iliac (প্রধান), internal iliac, obturator, sacral; para-cervical node ureter-uterine artery crossing-এ। ${DT('301, 307, 312')}`,l:[SCH]}},
  vulva:{paint:'parts',layers:{vulva:1,bone:1},view:['inf',260,vu],card:{t:'Vulva (external genitalia)',b:'',d:`Mons pubis, labia majora, labia minora, vestibule (urethral ও vaginal orifice), clitoris, bulb of vestibule, greater vestibular gland। ${DT('320–321')}`,l:[SCH,`Female urethra এই মডেলে ${M.urethra} সেমি`]}},
  quiz:{paint:'parts'}
 },relLegend:[],relLabels:[],muscleLabels:[],mkLift:2};
B.lmInfo=lmInfo;window.BONE=B;
}
