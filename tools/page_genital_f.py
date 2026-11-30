"""Female genital organs পেজ। ব্যবহার: python tools/page_genital_f.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import limbpage
from limbpage import page, sec, viva, credit
limbpage.MODE_NAMES.update({'parts': 'Parts', 'ovary': 'Ovary', 'tube': 'Uterine tube', 'uterus': 'Uterus', 'surf': 'Uterus-এর surface', 'section': 'Section (কাটা)',
                            'vagina': 'Vagina', 'rel': 'Relations', 'lig': 'Ligament ও সাপোর্ট', 'blood': 'Artery', 'vein': 'Vein', 'lymph': 'Lymph', 'vulva': 'Vulva', 'quiz': 'Quiz'})
limbpage.VIEW_NAMES.update({'ant': 'সামনে', 'post': 'পেছনে', 'sup': 'উপরে', 'inf': 'নিচে', 'rlat': 'ডান পাশ', 'llat': 'বাঁ পাশ', 'aobl': 'সামনে-ডানে', 'pobl': 'পেছনে-ডানে'})
limbpage.LAYER_ROWS.update({'art': ('#e0443e', 'Aorta থেকে artery'), 'vein': ('#4361ee', 'Ovarian vein, uterine plexus'), 'lymph': ('#70e000', 'Lymph node'),
                            'inside': ('#ff8fab', 'Uterine cavity ও cervical canal'), 'lig': ('#d8c3a5', 'Round, ovarian, suspensory, Mackenrodt, utero-sacral, pubo-cervical ligament'),
                            'broad': ('#f0c8b8', 'Broad ligament'), 'vulva': ('#d9a38a', 'Vulva'),
                            'pel': ('#e8b4a0', 'Bladder, rectum, sigmoid, ureter, urethra'), 'mus': ('#8e2a23', 'Levator ani, obturator internus, piriformis'),
                            'bone': ('#e8dfc9', 'Hip bone, sacrum'), 'vmesh': ('#4361ee', 'Iliac vessel, IVC, renal vein'), 'post': ('#8e2a23', 'Psoas')})
s = sec('s-sum', '''  <h2>এক নজরে</h2>
  <table class="cmp"><thead><tr><th>Organ</th><th>মাপ (Datta)</th><th>Artery</th><th>Lymph</th></tr></thead><tbody>
   <tr><td>Ovary</td><td>3 × 1.5 × 1 সেমি</td><td>Ovarian (aorta)</td><td>Para-aortic</td></tr>
   <tr><td>Uterine tube</td><td>~10 সেমি (1 + 3 + 5 + 1)</td><td>Uterine (ভেতরের ২/৩), ovarian</td><td>Para-aortic</td></tr>
   <tr><td>Uterus</td><td>7.5 × 5 × 2.5 সেমি, 30–40 গ্রাম</td><td>Uterine, ovarian</td><td>External iliac, para-aortic, superficial inguinal</td></tr>
   <tr><td>Vagina</td><td>সামনে 7.5, পেছনে 9 সেমি</td><td>Vaginal, uterine, middle rectal, internal pudendal</td><td>Iliac, superficial inguinal</td></tr>
  </tbody></table><p class="ref">Datta I, পৃ. 300–321</p>''', '''  <h2>এই মডেল সম্পর্কে</h2>
  <ul>
   <li>BodyParts3D-এ নারী দেহ নেই; সব নারী organ স্কিম্যাটিক নিরেট মডেল, Datta-র মাপে।</li>
   <li>জায়গা মাপা স্ক্যানের pelvis থেকে: ureter, iliac vessel, deep ও superficial ring, sacrum, pelvic wall।</li>
   <li>স্ক্যানটা পুরুষের: pelvis সরু, তাই bladder-এর পেছন-উপর আর rectum-এর সামনের দেয়াল চাপা।</li>
  </ul>''')
s += sec('s-viva', '''  <h2>Applied</h2>
  <ul>
   <li>Hysterectomy-তে uterine artery বাঁধতে গিয়ে ureter কাটা পড়তে পারে (cervix-এর ২ সেমি বাইরে)। (পৃ. 311)</li>
   <li>Mackenrodt ligament ছিঁড়লে বা ঢিলে হলে uterine prolapse। (পৃ. 313, 316)</li>
   <li>Pouch of Douglas-এর pus posterior fornix দিয়ে বের (posterior colpotomy)। (পৃ. 315)</li>
   <li>Ectopic pregnancy বেশি ampulla-য়। Ovary-র রোগে obturator nerve-এর জন্য উরুর ভেতরে ব্যথা।</li>
  </ul>''', '''  <h2>Viva</h2>
''' + viva([
    ('Ovarian fossa-র সীমা?', 'সামনে-উপরে obliterated umbilical artery, উপরে external iliac vein, পেছনে ureter ও internal iliac vessel; মেঝেতে obturator nerve ও vessel।'),
    ('Uterine tube-এর অংশ ও দৈর্ঘ্য?', 'Intramural ১, isthmus ৩, ampulla ৫, infundibulum ১ সেমি।'),
    ('Anteversion আর anteflexion?', 'Cervix ও vagina-র মাঝে ~৯০°; body ও cervix-এর মাঝে ~১২৫°।'),
    ('Uterus-এর প্রধান সাপোর্ট?', 'Pelvic floor আর Mackenrodt, utero-sacral, pubo-cervical ligament।'),
    ('Uterine artery আর ureter-এর সম্পর্ক?', 'Cervix-এর ~২ সেমি বাইরে uterine artery ureter-এর উপর দিয়ে-সামনে পার হয়।'),
    ('Fornix কয়টা, কোনটা সবচেয়ে গভীর?', 'চারটা; posterior।'),
]))
page(os.path.join(os.path.dirname(__file__), '..', 'bones', 'genital-f', 'index.html'), 'Female genital organs 3D অ্যাটলাস',
     'Female genital organs <span style="font-weight:500;opacity:.8">· 3D অ্যাটলাস</span>',
     'Ovary, uterine tube, uterus, vagina, vulva; section, ligament ও সাপোর্ট, aorta থেকে artery, vein, lymph; স্কিম্যাটিক মডেল, স্ক্যানের pelvis-এ মাপা জায়গায়।',
     ['parts', 'ovary', 'tube', 'uterus', 'surf', 'section', 'vagina', 'rel', 'lig', 'blood', 'vein', 'lymph', 'vulva', 'quiz'], ['ant', 'post', 'sup', 'inf', 'rlat', 'llat', 'aobl', 'pobl'],
     ['art', 'vein', 'lymph', 'inside', 'lig', 'broad', 'vulva', 'pel', 'mus', 'bone', 'vmesh', 'post'],
     [('s-sum', 'এক নজরে'), ('s-viva', 'Applied ও viva'), ('s-credit', 'সূত্র')], s, start='parts',
     credit=credit('A.K. Datta, <i>Essentials of Human Anatomy</i>, Part I, The Genital System: Female, পৃ. 300–321। নিজের ভাষায় লেখা।',
                   'Ovary, tube, uterus, vagina, ligament, vulva, সব শাখা artery, vein ও lymph node স্কিম্যাটিক। Pelvis, ureter, iliac vessel, aorta, bladder, rectum, sigmoid আর pelvic muscle BodyParts3D স্ক্যানের (পুরুষ); bladder ও rectum চাপা।'))
