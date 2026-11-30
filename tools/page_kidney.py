"""Kidney পেজ। ব্যবহার: python tools/page_kidney.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import limbpage
from limbpage import page, sec, viva, credit
limbpage.MODE_NAMES.update({'parts': 'Parts', 'rel': 'Relations (সামনে)', 'relP': 'Relations (পেছনে)', 'peri': 'Peritoneum', 'seg': 'Segments',
                            'blood': 'Blood supply', 'inside': 'ভেতর (কাটা)', 'cover': 'Coverings', 'quiz': 'Quiz'})
limbpage.VIEW_NAMES.update({'ant': 'সামনে', 'post': 'পেছনে', 'sup': 'উপরে', 'inf': 'নিচে', 'rlat': 'ডান পাশ', 'llat': 'বাঁ পাশ'})
limbpage.LAYER_ROWS.update({'art': ('#e0443e', 'Aorta থেকে artery'), 'vein': ('#4361ee', 'Renal vein'), 'inside': ('#e9c46a', 'Pelvis, calyx, pyramid'),
                            'fat': ('#ffe8a3', 'Perinephric fat'), 'fascia': ('#cdb4db', 'Renal fascia'), 'ure': ('#f2e8cf', 'Ureter, IVC'),
                            'retro': ('#f2c14e', 'Suprarenal gland'), 'ant': ('#9c4a3a', 'Liver, duodenum, colon, jejunum, spleen, stomach, pancreas'),
                            'post': ('#8e2a23', 'Diaphragm, psoas, quadratus lumborum, transversus, erector spinae'), 'ribs': ('#e8dfc9', '11–12 rib, hip bone')})
s = sec('s-sum', '''  <h2>এক নজরে</h2>
  <table class="cmp"><thead><tr><th>Area</th><th>ডান</th><th>বাঁ</th></tr></thead><tbody>
   <tr><td>Suprarenal</td><td>✓ (non-peritoneal)</td><td>✓ (non-peritoneal)</td></tr>
   <tr><td>Liver / spleen</td><td>Hepatic (peritoneum)</td><td>Splenic (peritoneum)</td></tr>
   <tr><td>Duodenum / stomach</td><td>Duodenal (non-peritoneal)</td><td>Gastric (lesser sac)</td></tr>
   <tr><td>Pancreas</td><td>—</td><td>Pancreatic (non-peritoneal)</td></tr>
   <tr><td>Colic</td><td>Right colic flexure</td><td>Left colic flexure, descending colon</td></tr>
   <tr><td>Jejunal</td><td>ছোট</td><td>বড়</td></tr>
  </tbody></table><p class="ref">Datta I, পৃ. 250</p>''', '''  <h2>ভেতর</h2>
  <ul>
   <li><b>Cortex ও medulla:</b> ৮–১৮টা pyramid, মাঝে renal column।</li>
   <li><b>Renal sinus:</b> minor calyx → major calyx → pelvis; সাথে vessel, nerve, fat।</li>
   <li><b>Artery:</b> segmental → lobar → interlobar → arcuate (anastomosis নেই) → interlobular। (পৃ. 251, 258)</li>
  </ul>''')
s += sec('s-viva', '''  <h2>Applied</h2>
  <ul>
   <li>সাধারণত kidney আঙুলে লাগে না; পাতলা মানুষে গভীর শ্বাসে দুই হাতে (bi-manual) নিচের অংশ লাগে। (পৃ. 248)</li>
   <li>Renal colic: renal angle থেকে groin। (পৃ. 250)</li>
   <li>Kidney নামলেও suprarenal নামে না (আলাদা fascial ঘর)। (পৃ. 249)</li>
  </ul>''', '''  <h2>Viva</h2>
''' + viva([
    ('Hilum-এ সামনে থেকে পেছনে?', 'Renal vein, renal artery, pelvis of ureter।'),
    ('Kidney-র segment?', 'Apical, upper anterior, middle anterior, inferior (anterior trunk), posterior (posterior trunk)।'),
    ('Renal angle কী?', '১২শ rib-এর নিচের কিনারা আর erector spinae-এর lateral border-এর কোণ।'),
    ('বাঁ kidney-র peritoneal area?', 'Gastric (lesser sac), splenic ও jejunal (greater sac)।'),
    ('Kidney-র coverings?', 'Fibrous capsule, perinephric fat, renal fascia, paranephric fat।'),
]))
page(os.path.join(os.path.dirname(__file__), '..', 'bones', 'kidney', 'index.html'), 'Kidney 3D অ্যাটলাস',
     'Kidney <span style="font-weight:500;opacity:.8">· 3D অ্যাটলাস</span>',
     'দুই kidney: surface, end, border, hilum, সামনে-পেছনের সম্পর্ক, peritoneum, segment, aorta থেকে renal artery, ভেতর (calyx, pyramid), coverings; স্ক্যান থেকে মাপা।',
     ['parts', 'rel', 'relP', 'peri', 'seg', 'blood', 'inside', 'cover', 'quiz'], ['ant', 'post', 'sup', 'inf', 'rlat', 'llat'],
     ['art', 'vein', 'inside', 'fat', 'fascia', 'ure', 'retro', 'ant', 'post', 'ribs'],
     [('s-sum', 'এক নজরে'), ('s-viva', 'Applied ও viva'), ('s-credit', 'সূত্র')], s, start='parts',
     credit=credit('A.K. Datta, <i>Essentials of Human Anatomy</i>, Part I, The Urinary System: Kidneys, পৃ. 247–260। নিজের ভাষায় লেখা।',
                   'দুই kidney, renal artery ও vein, ureter, rib, muscle আর চারপাশের organ স্ক্যানের; area, end-এর লেভেল, মাপ, renal angle মাপা। Segment, trunk, segmental artery, pelvis, calyx, pyramid আর coverings স্কিম্যাটিক।'))
