"""Urinary bladder পেজ। ব্যবহার: python tools/page_bladder.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import limbpage
from limbpage import page, sec, viva, credit
limbpage.MODE_NAMES.update({'parts': 'Parts', 'rel': 'Relations', 'peri': 'Peritoneum', 'inside': 'ভেতর ও trigone', 'blood': 'Blood supply', 'lig': 'Ligaments', 'quiz': 'Quiz'})
limbpage.VIEW_NAMES.update({'ant': 'সামনে', 'post': 'পেছনে', 'sup': 'উপরে', 'inf': 'নিচে', 'rlat': 'ডান পাশ', 'llat': 'বাঁ পাশ', 'aobl': 'সামনে-ডানে'})
limbpage.LAYER_ROWS.update({'art': ('#e0443e', 'Aorta থেকে artery'), 'vein': ('#4361ee', 'Vesical plexus'), 'inside': ('#ffafcc', 'Trigone, orifice, rugae'), 'lig': ('#cdb4db', 'Ligament'),
                            'uro': ('#b5838d', 'Prostate, urethra, seminal vesicle, vas, ureter'), 'gi': ('#d4877a', 'Rectum, colon, ileum'), 'mus': ('#8e2a23', 'Levator ani, obturator internus'),
                            'bone': ('#e8dfc9', 'Hip bone, sacrum'), 'vmesh': ('#4361ee', 'External iliac artery, internal iliac vein')})
s = sec('s-sum', '''  <h2>এক নজরে</h2>
  <table class="cmp"><thead><tr><th>অংশ</th><th>Peritoneum</th><th>সম্পর্ক (male)</th></tr></thead><tbody>
   <tr><td>Apex</td><td>—</td><td>Median umbilical ligament</td></tr>
   <tr><td>Superior surface</td><td>আছে</td><td>Sigmoid colon, ileum</td></tr>
   <tr><td>Base</td><td>উপরের অংশে</td><td>Seminal vesicle, vas, rectum</td></tr>
   <tr><td>Infero-lateral</td><td>নেই</td><td>Pubis, levator ani, obturator internus (Retzius)</td></tr>
   <tr><td>Neck</td><td>নেই</td><td>Prostate-এর base</td></tr>
  </tbody></table><p class="ref">Datta I, পৃ. 267–268</p>''', '''  <h2>Trigone</h2>
  <ul>
   <li>Apex: internal urethral orifice; base: inter-ureteric ridge; কোণে ureteric orifice।</li>
   <li>Submucosa নেই, mucosa মসৃণ; mesoderm থেকে।</li>
   <li>স্তর (ভেতর থেকে): mucosa, trigonal muscle of Bell, fascia of Waldeyer, detrusor। (পৃ. 270)</li>
  </ul>''')
s += sec('s-viva', '''  <h2>Applied</h2>
  <ul>
   <li>ভরা bladder-এ symphysis-এর উপর দিয়ে peritoneum না খুলে suprapubic access। (পৃ. 266, 268)</li>
   <li>Prostate-এর median lobe বড় হলে uvula ball-valve-এর মতো urine আটকায়। (পৃ. 270)</li>
   <li>Kidney-র tuberculosis-এ "golf-hole" ureteric orifice। (পৃ. 271)</li>
  </ul>''', '''  <h2>Viva</h2>
''' + viva([
    ('Bladder-এর ধারণক্ষমতা?', '১২০–৩২০ মিলি, গড় ২২০ মিলি।'),
    ('Trigone-এর বৈশিষ্ট্য?', 'Submucosa নেই, মসৃণ, স্থির, mesoderm থেকে।'),
    ('Bladder-এর artery?', 'Superior আর inferior vesical (internal iliac থেকে), obturator, female-এ uterine ও vaginal।'),
    ('Space of Retzius-এ কী থাকে?', 'Retro-pubic fat আর vesical venous plexus।'),
    ('আসল ligament কয়টা?', '৯টা: median umbilical ১, pubo-prostatic ৪, lateral ২, posterior ২।'),
]))
page(os.path.join(os.path.dirname(__file__), '..', 'bones', 'bladder', 'index.html'), 'Urinary bladder 3D অ্যাটলাস',
     'Urinary bladder <span style="font-weight:500;opacity:.8">· 3D অ্যাটলাস</span>',
     'Apex, surface, base, neck; সম্পর্ক, peritoneum, trigone ও ভেতর, aorta থেকে artery, ligament ও space of Retzius; স্ক্যান থেকে মাপা।',
     ['parts', 'rel', 'peri', 'inside', 'blood', 'lig', 'quiz'], ['ant', 'post', 'sup', 'inf', 'rlat', 'llat', 'aobl'],
     ['art', 'vein', 'inside', 'lig', 'uro', 'gi', 'mus', 'bone', 'vmesh'],
     [('s-sum', 'এক নজরে'), ('s-viva', 'Applied ও viva'), ('s-credit', 'সূত্র')], s, start='parts',
     credit=credit('A.K. Datta, <i>Essentials of Human Anatomy</i>, Part I, The Urinary System: Urinary bladder, পৃ. 266–273। নিজের ভাষায় লেখা।',
                   'Bladder (male), urethra, prostate, ureter, iliac vessel, pelvic muscle আর হাড় স্ক্যানের; অংশ, সম্পর্ক, orifice-এর জায়গা মাপা। Trigone, ridge, fold, rugae, vesical artery, plexus আর ligament স্কিম্যাটিক।'))
