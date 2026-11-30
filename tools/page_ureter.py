"""Ureter পেজ। ব্যবহার: python tools/page_ureter.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import limbpage
from limbpage import page, sec, viva, credit
limbpage.MODE_NAMES.update({'parts': 'Parts', 'cons': 'Constrictions', 'rel': 'Relations', 'blood': 'Blood supply', 'quiz': 'Quiz'})
limbpage.VIEW_NAMES.update({'ant': 'সামনে', 'post': 'পেছনে', 'rlat': 'ডান পাশ', 'llat': 'বাঁ পাশ', 'aobl': 'সামনে-ডানে', 'pel': 'উপর থেকে pelvis'})
limbpage.LAYER_ROWS.update({'art': ('#e0443e', 'Aorta থেকে artery'), 'kid': ('#8d3b2f', 'Kidney'), 'pel': ('#ffd6a5', 'Bladder, rectum, prostate, vas, seminal vesicle, levator ani'),
                            'gi': ('#9cc5a1', 'Duodenum, colon, ileum'), 'post': ('#8e2a23', 'Psoas'), 'vmesh': ('#4361ee', 'External iliac, internal iliac vein, IVC'),
                            'bone': ('#e8dfc9', 'Lumbar vertebrae, sacrum, hip bone')})
s = sec('s-sum', '''  <h2>এক নজরে</h2>
  <table class="cmp"><thead><tr><th>অংশ</th><th>পথ</th></tr></thead><tbody>
   <tr><td>Pelvis</td><td>Renal sinus → hilum → kidney-র lower end</td></tr>
   <tr><td>Abdominal</td><td>Psoas-এর ওপর → iliac artery পার</td></tr>
   <tr><td>Pelvic (vertical)</td><td>Lateral pelvic wall → ischial spine</td></tr>
   <tr><td>Pelvic (oblique)</td><td>সামনে-ভেতরে → bladder-এর কোণ</td></tr>
   <tr><td>Intra-vesical</td><td>~২ সেমি তেরছা → ureteric orifice</td></tr>
  </tbody></table><p class="ref">Datta I, পৃ. 262–264</p>''', '''  <h2>ডান বনাম বাঁ (সামনে)</h2>
  <ul>
   <li><b>ডান:</b> peritoneum, right gonadal vessel, duodenum (২য়, ৩য়), right colic ও ileocolic vessel, root of mesentery, terminal ileum।</li>
   <li><b>বাঁ:</b> peritoneum, left gonadal vessel, left colic ও sigmoid vessel, sigmoid mesocolon-এর apex (intersigmoid recess)। (পৃ. 263)</li>
  </ul>''')
s += sec('s-viva', '''  <h2>Applied</h2>
  <ul>
   <li>Constriction-এ পাথর আটকে renal colic। (পৃ. 265)</li>
   <li>Hysterectomy-তে uterine artery বাঁধার সময় নিচের ureter-এ আঘাত। (পৃ. 264–265)</li>
   <li>Peritoneum থেকে ureter অযথা ছাড়ালে ischaemic necrosis। (পৃ. 265)</li>
  </ul>''', '''  <h2>Viva</h2>
''' + viva([
    ('Ureter-এর দৈর্ঘ্য ও ব্যাস?', '~২৫ সেমি, ৩ মিমি।'),
    ('তিন constriction?', 'Pelvi-ureteric junction, pelvic brim, bladder-এর দেয়াল (সবচেয়ে সরু)।'),
    ('Reflux কেন হয় না?', 'তেরছা intra-vesical পথ (flap valve), muscle of Bell, চাপের পার্থক্য।'),
    ('Ureter-এর ওপর দিয়ে কী পার হয়?', 'Male-এ vas deferens, female-এ uterine artery ("water under the bridge")।'),
    ('Ureter-এর artery?', 'Renal, gonadal, lumbar, common ও internal iliac, inferior vesical (female-এ uterine, vaginal)।'),
]))
page(os.path.join(os.path.dirname(__file__), '..', 'bones', 'ureter', 'index.html'), 'Ureter 3D অ্যাটলাস',
     'Ureter <span style="font-weight:500;opacity:.8">· 3D অ্যাটলাস</span>',
     'দুই ureter: পাঁচ অংশ, তিন constriction, সম্পর্ক, aorta থেকে artery ও লম্বা anastomosis; স্ক্যান থেকে মাপা।',
     ['parts', 'cons', 'rel', 'blood', 'quiz'], ['ant', 'post', 'rlat', 'llat', 'aobl', 'pel'],
     ['art', 'kid', 'pel', 'gi', 'post', 'vmesh', 'bone'],
     [('s-sum', 'এক নজরে'), ('s-viva', 'Applied ও viva'), ('s-credit', 'সূত্র')], s, start='parts',
     credit=credit('A.K. Datta, <i>Essentials of Human Anatomy</i>, Part I, The Urinary System: Ureters, পৃ. 262–265। নিজের ভাষায় লেখা।',
                   'দুই ureter, kidney, bladder, iliac vessel আর চারপাশের organ স্ক্যানের; অংশ, দৈর্ঘ্য, constriction-এর জায়গা আর সম্পর্ক মাপা। Gonadal, inferior vesical, ureteric শাখা আর লম্বা anastomosis স্কিম্যাটিক।'))
