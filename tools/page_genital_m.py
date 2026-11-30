"""Male genital organs পেজ। ব্যবহার: python tools/page_genital_m.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import limbpage
from limbpage import page, sec, viva, credit
limbpage.MODE_NAMES.update({'parts': 'Parts', 'testis': 'Testis-এর ভেতর', 'cover': 'Scrotum-এর স্তর', 'cord': 'Spermatic cord', 'rel': 'Relations', 'vas': 'Vas ও seminal vesicle',
                            'prostate': 'Prostate lobe', 'zone': 'Prostate zone', 'penis': 'Penis', 'blood': 'Artery ও lymph', 'vein': 'Vein', 'quiz': 'Quiz'})
limbpage.VIEW_NAMES.update({'ant': 'সামনে', 'post': 'পেছনে', 'sup': 'উপরে', 'inf': 'নিচে', 'rlat': 'ডান পাশ', 'llat': 'বাঁ পাশ', 'aobl': 'সামনে-ডানে'})
limbpage.LAYER_ROWS.update({'art': ('#e0443e', 'Aorta থেকে artery'), 'vein': ('#4361ee', 'Pampiniform plexus, testicular vein, deep dorsal vein'), 'lymph': ('#70e000', 'Lymph node'),
                            'inside': ('#2a9d8f', 'Ejaculatory duct, urethra, utricle, transition zone'), 'zone': ('#4361ee', 'Prostate-এর zone (নিরেট খণ্ড)'), 'testin': ('#f2e8cf', 'Mediastinum, septula, efferent ductule'),
                            'scr': ('#d9a38a', 'Scrotum ও testis-এর আবরণ'), 'cordcov': ('#9b2226', 'Spermatic cord-এর আবরণ'),
                            'pel': ('#e8b4a0', 'Bladder, rectum, urethra, ureter'), 'mus': ('#8e2a23', 'Levator ani, puborectalis, anal sphincter'),
                            'bone': ('#e8dfc9', 'Hip bone, sacrum'), 'vmesh': ('#4361ee', 'Iliac vessel, IVC, renal vein'), 'post': ('#8e2a23', 'Psoas'), 'wall': ('#8e2a23', 'Rectus abdominis')})
s = sec('s-sum', '''  <h2>এক নজরে</h2>
  <table class="cmp"><thead><tr><th>Organ</th><th>মাপ (Datta)</th><th>Artery</th><th>Lymph</th></tr></thead><tbody>
   <tr><td>Testis</td><td>5 × 2.5 × 3 সেমি, 10.5–14 গ্রাম</td><td>Testicular (aorta)</td><td>Para-aortic</td></tr>
   <tr><td>Epididymis</td><td>Canal ~6 মিটার</td><td>Testicular, artery to vas</td><td>Para-aortic</td></tr>
   <tr><td>Vas deferens</td><td>~45 সেমি</td><td>Artery to vas</td><td>External ও internal iliac</td></tr>
   <tr><td>Seminal vesicle</td><td>5 × 2–3 সেমি</td><td>Inferior vesical, middle rectal</td><td>Internal iliac</td></tr>
   <tr><td>Prostate</td><td>4 × 3 × 2 সেমি, 8 গ্রাম</td><td>Inferior vesical, middle rectal, internal pudendal</td><td>Internal iliac, sacral</td></tr>
   <tr><td>Penis</td><td>—</td><td>Internal pudendal (bulb, deep, dorsal)</td><td>Superficial ও deep inguinal</td></tr>
  </tbody></table><p class="ref">Datta I, পৃ. 284–299</p>''', '''  <h2>Testis-এর descent</h2>
  <ul>
   <li>৪র্থ মাস: iliac fossa; ৭ম মাস: deep ring; ৮ম মাস: inguinal canal; জন্মের সময় scrotum। (পৃ. 289–290)</li>
   <li>Gubernaculum পথ দেখায়; androgen, intra-abdominal pressure সাহায্য করে।</li>
   <li>Undescended বা ectopic testis (perineum, thigh-এর saphenous opening, penis-এর গোড়া)।</li>
  </ul>''')
s += sec('s-viva', '''  <h2>Applied</h2>
  <ul>
   <li>Varicocele বাঁ দিকে বেশি: left testicular vein সমকোণে left renal vein-এ। (পৃ. 288)</li>
   <li>Hydrocele: tunica vaginalis-এ তরল; encysted hydrocele of cord। (পৃ. 290)</li>
   <li>Vasectomy: funicular অংশে দুই পাশের vas বাঁধা। (পৃ. 291)</li>
   <li>BPH transition zone থেকে, carcinoma peripheral zone থেকে; Batson plexus দিয়ে vertebra-য়। (পৃ. 294–295)</li>
   <li>Testis-এর ব্যথা T10 dermatome-এ (umbilicus-এর চারপাশে)।</li>
  </ul>''', '''  <h2>Viva</h2>
''' + viva([
    ('Testis-এর আবরণ কী কী?', 'Tunica vaginalis-এর visceral layer, tunica albuginea, tunica vasculosa।'),
    ('Scrotum-এর স্তর?', 'Skin, dartos, external spermatic fascia, cremasteric, internal spermatic fascia, parietal tunica vaginalis।'),
    ('Spermatic cord-এর উপাদান?', 'Vas, তিন artery (testicular, cremasteric, artery to vas), pampiniform plexus, lymph, genital branch of genito-femoral nerve, sympathetic plexus, processus vaginalis-এর অবশেষ।'),
    ('Prostate-এর zone?', 'Peripheral ৭০%, central ২৫%, transition ৫%, আর anterior fibro-muscular stroma।'),
    ('Ejaculatory duct কোথায় খোলে?', 'Colliculus seminalis-এ, prostatic utricle-এর দুই পাশে।'),
    ('Testis-এর lymph কোথায় যায়?', 'Para-aortic ও pre-aortic node-এ, inguinal-এ নয়।'),
]))
page(os.path.join(os.path.dirname(__file__), '..', 'bones', 'genital-m', 'index.html'), 'Male genital organs 3D অ্যাটলাস',
     'Male genital organs <span style="font-weight:500;opacity:.8">· 3D অ্যাটলাস</span>',
     'Testis, epididymis, vas, seminal vesicle, prostate (lobe ও zone), penis; scrotum ও cord-এর স্তর, aorta থেকে artery, vein, lymph; স্ক্যান থেকে মাপা।',
     ['parts', 'testis', 'cover', 'cord', 'rel', 'vas', 'prostate', 'zone', 'penis', 'blood', 'vein', 'quiz'], ['ant', 'post', 'sup', 'inf', 'rlat', 'llat', 'aobl'],
     ['art', 'vein', 'lymph', 'inside', 'zone', 'testin', 'scr', 'cordcov', 'pel', 'mus', 'bone', 'vmesh', 'post', 'wall'],
     [('s-sum', 'এক নজরে'), ('s-viva', 'Applied ও viva'), ('s-credit', 'সূত্র')], s, start='parts',
     credit=credit('A.K. Datta, <i>Essentials of Human Anatomy</i>, Part I, The Genital System: Male, পৃ. 284–299। নিজের ভাষায় লেখা।',
                   'Testis, epididymis, vas, seminal vesicle, prostate, corpus cavernosum, corpus spongiosum, glans, urethra আর পাশের organ স্ক্যানের (BodyParts3D); অংশ, ring, সম্পর্ক মাপা। Scrotum ও cord-এর স্তর, testis-এর ভেতর, lobe ও zone-এর সীমা, ejaculatory duct, utricle, সব artery-র শাখা, plexus ও lymph node স্কিম্যাটিক।'))
