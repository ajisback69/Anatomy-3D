"""Peritoneum পেজ। ব্যবহার: python tools/page_peritoneum.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import limbpage
from limbpage import page, sec, viva, credit
limbpage.MODE_NAMES.update({'class': 'Organ-এর শ্রেণি', 'cover': 'কোন sac-এ ঢাকা', 'folds': 'Fold', 'omentum': 'Omentum', 'lesser': 'Lesser sac', 'spaces': 'Space ও pouch',
                            'sagL': 'Section: sagittal', 'sagR': 'Section: sagittal (ডান)', 'traF': 'Section: foramen-এর লেভেল', 'traB': 'Section: colon-এর নিচে',
                            'wall': 'Anterior wall-এর fold', 'quiz': 'Quiz'})
limbpage.VIEW_NAMES.update({'ant': 'সামনে', 'post': 'পেছনে', 'sup': 'উপরে', 'inf': 'নিচে', 'rlat': 'ডান পাশ', 'llat': 'বাঁ পাশ', 'aobl': 'সামনে-ডানে'})
limbpage.LAYER_ROWS.update({'fold': ('#f2cc8f', 'Omentum, mesentery, mesocolon, ligament'), 'mes': ('#f6d6a8', 'Mesentery'), 'fm': ('#3a0ca3', 'Free margin: portal vein, bile duct, hepatic artery'),
                            'ls': ('#9d4edd', 'Lesser sac (নিরেট)'), 'space': ('#00b4d8', 'অন্য space ও pouch (নিরেট)'), 'tr_sagL': ('#e63946', 'Section-এর রেখা (sagittal)'), 'tr_sagR': ('#e63946', 'Section-এর রেখা (ডান sagittal)'),
                            'tr_traF': ('#e63946', 'Section-এর রেখা (foramen)'), 'tr_traB': ('#e63946', 'Section-এর রেখা (colon-এর নিচে)'),
                            'wall': ('#8e2a23', 'Diaphragm'), 'awall': ('#8e2a23', 'Rectus abdominis, umbilical fold'), 'bone': ('#e8dfc9', 'Vertebra, hip bone, sacrum')})
s = sec('s-sum', '''  <h2>এক নজরে</h2>
  <table class="cmp"><thead><tr><th>শ্রেণি</th><th>Organ</th></tr></thead><tbody>
   <tr><td>Intra-peritoneal</td><td>Stomach, duodenum-এর প্রথম ২ সেমি, jejunum, ileum, caecum, appendix, transverse ও sigmoid colon, liver, spleen, pancreas-এর tail</td></tr>
   <tr><td>Primary retro-peritoneal</td><td>Kidney, suprarenal, ureter, aorta, IVC</td></tr>
   <tr><td>Secondarily retro-peritoneal</td><td>Duodenum (২য়–৪র্থ অংশ), pancreas, ascending ও descending colon</td></tr>
   <tr><td>Sub-peritoneal</td><td>Urinary bladder, rectum-এর নিচের অংশ</td></tr>
  </tbody></table><p class="ref">Datta I, পৃ. 236–238</p>''', '''  <h2>Greater sac আর lesser sac-এর মাঝের fold</h2>
  <ul>
   <li>Lesser omentum, greater omentum, transverse mesocolon, gastro-splenic ও lieno-renal ligament। (পৃ. 236)</li>
   <li>দুই sac-এর একমাত্র যোগ: epiploic foramen (T12)। (পৃ. 242)</li>
   <li>এই মডেলে peritoneum কোনো স্বচ্ছ খোলস নয়: স্ক্যানের ফাঁক মেপে space নিরেট, fold অস্বচ্ছ, section-এ রেখা।</li>
  </ul>''')
s += sec('s-viva', '''  <h2>Applied</h2>
  <ul>
   <li>Stomach-এর সামনের দেয়ালের ulcer ফুটো হলে রস free margin ঘুরে Morison pouch আর right supra-hepatic recess-এ জমে; পেছনের দেয়ালের ulcer lesser sac-এ। (পৃ. 244)</li>
   <li>Right paracolic gutter দিয়ে ulcer-এর রস pelvis-এ নামে। (পৃ. 244)</li>
   <li>Parietal peritoneum-এর প্রদাহে নির্দিষ্ট জায়গায় ব্যথা, পেশি শক্ত (board-like rigidity)। (পৃ. 245)</li>
   <li>প্রায় ১৫০০ মিলি তরল জমলে ascites ধরা পড়ে। Peritoneal dialysis, ventriculo-peritoneal shunt। (পৃ. 245)</li>
  </ul>''', '''  <h2>Viva</h2>
''' + viva([
    ('Epiploic foramen-এর সীমা?', 'সামনে lesser omentum-এর free margin, পেছনে IVC, উপরে caudate process, নিচে duodenum-এর প্রথম অংশ।'),
    ('Lesser omentum-এর free margin-এ কী থাকে?', 'Portal vein (পেছনে), bile duct (ডানে), hepatic artery proper (বাঁয়ে)।'),
    ('Mesentery-র root কোথা থেকে কোথায়?', 'L2-এর বাঁয়ে DJ flexure থেকে ডান sacro-iliac joint; ~১৫ সেমি।'),
    ('Morison pouch-এর সীমা?', 'সামনে liver-এর right lobe, পেছনে ডান kidney ও suprarenal আর right colic flexure, উপরে coronary-র নিচের স্তর।'),
    ('Greater omentum-এর স্তর?', 'চার; ১ ও ৪ greater sac-এর, ২ ও ৩ lesser sac-এর।'),
    ('Subphrenic space কয়টা?', 'ছয়টা: তিন ডানে, তিন বাঁয়ে; দুটো extra-peritoneal।'),
]))
page(os.path.join(os.path.dirname(__file__), '..', 'bones', 'peritoneum', 'index.html'), 'Peritoneum 3D অ্যাটলাস',
     'Peritoneum <span style="font-weight:500;opacity:.8">· 3D অ্যাটলাস</span>',
     'Organ-এর শ্রেণি, কোন sac-এ ঢাকা, omentum, mesentery, ligament, lesser sac, space ও pouch, চারটা section-এ peritoneum-এর রেখা; স্ক্যান থেকে মাপা।',
     ['class', 'cover', 'folds', 'omentum', 'lesser', 'spaces', 'sagL', 'sagR', 'traF', 'traB', 'wall', 'quiz'], ['ant', 'post', 'sup', 'inf', 'rlat', 'llat', 'aobl'],
     ['fold', 'mes', 'fm', 'ls', 'space', 'tr_sagL', 'tr_sagR', 'tr_traF', 'tr_traB', 'wall', 'awall', 'bone'],
     [('s-sum', 'এক নজরে'), ('s-viva', 'Applied ও viva'), ('s-credit', 'সূত্র')], s, start='class',
     credit=credit('A.K. Datta, <i>Essentials of Human Anatomy</i>, Part I, The Alimentary System: The peritoneum, পৃ. 235–245। নিজের ভাষায় লেখা।',
                   'সব organ আর দেয়াল BodyParts3D স্ক্যানের। Peritoneal cavity, lesser sac, space আর section-এর রেখা স্ক্যানের ২ মিমি voxel থেকে মাপা; fold (omentum, mesentery, mesocolon, ligament) মাপা বিন্দু থেকে বানানো স্কিম্যাটিক পর্দা।'))
