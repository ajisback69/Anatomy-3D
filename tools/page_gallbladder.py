"""Gall bladder পেজ। ব্যবহার: python tools/page_gallbladder.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import limbpage
from limbpage import page, sec, viva, credit
limbpage.MODE_NAMES.update({'parts': 'Parts', 'rel': 'Relations', 'peri': 'Peritoneum', 'ducts': 'Biliary ducts', 'calot': "Calot's triangle",
                            'blood': 'Blood supply', 'sph': 'Ampulla ও sphincter', 'quiz': 'Quiz'})
limbpage.VIEW_NAMES.update({'ant': 'সামনে', 'post': 'পেছনে', 'inf': 'নিচ থেকে', 'rlat': 'ডান পাশ', 'llat': 'বাঁ পাশ', 'aobl': 'সামনে-নিচে-ডানে', 'pm': 'পেছনে-বাঁয়ে'})
limbpage.LAYER_ROWS.update({'duct': ('#2a9d8f', 'Bile duct, pancreatic duct'), 'art': ('#e0443e', 'Aorta থেকে artery'), 'vein': ('#5a189a', 'Portal vein'),
                            'calot': ('#ffd59e', "Calot's triangle, cystic node"), 'sph': ('#ef476f', 'Sphincter'), 'inside': ('#b7e4c7', 'Spiral valve'),
                            'surface': ('#ff4d6d', 'Surface marking'), 'liver': ('#9c4a3a', 'Liver'), 'gi': ('#c9a227', 'Duodenum, stomach'), 'colon': ('#9cc5a1', 'Colon'),
                            'panc': ('#e6c27a', 'Pancreas'), 'great': ('#4a78e0', 'IVC'), 'retro': ('#b0413e', 'Right kidney'), 'wall': ('#8e2a23', 'Rectus abdominis')})
s = sec('s-sum', '''  <h2>এক নজরে</h2>
  <table class="cmp"><thead><tr><th></th><th>দৈর্ঘ্য</th><th>ব্যাস</th></tr></thead><tbody>
   <tr><td>Gall bladder</td><td>৭–১০ সেমি</td><td>৩ সেমি (৩০–৫০ মিলি)</td></tr>
   <tr><td>Common hepatic duct</td><td>৩ সেমি</td><td>৪ মিমি</td></tr>
   <tr><td>Cystic duct</td><td>৩–৪ সেমি</td><td>২ মিমি</td></tr>
   <tr><td>Bile duct</td><td>৭.৫ সেমি</td><td>৬ মিমি</td></tr>
   <tr><td>Intra-duodenal part / ampulla</td><td>২ সেমি / ৫ মিমি</td><td></td></tr>
  </tbody></table><p class="ref">Datta I, পৃ. 215–218</p>''', '''  <h2>মনে রাখার কথা</h2>
  <ul>
   <li><b>Gall bladder-এর pedicle (neck-এর কাছে সামনে থেকে পেছনে):</b> cystic duct, artery, vein। (পৃ. 218)</li>
   <li><b>Anomaly:</b> agenesis, double, septate, intra-hepatic, floating gall bladder, Phrygian cap। (পৃ. 217)</li>
   <li><b>Position:</b> চওড়া শরীরে উঁচুতে-পাশে (L1), লম্বা-পাতলা শরীরে নিচে, মধ্যরেখার কাছে। (পৃ. 219)</li>
  </ul>''')
s += sec('s-viva', '''  <h2>Applied</h2>
  <ul>
   <li>Cholecystitis: "fair, fat, fertile, female, forty"; পাথর পার হলে biliary colic; ampulla-য় আটকালে obstructive jaundice, white bile। (পৃ. 219)</li>
   <li>Referred pain ডান কাঁধে (right phrenic nerve)। (পৃ. 217)</li>
   <li>Jaundice: plasma bilirubin ২ mg/dl-এর বেশি। (পৃ. 219)</li>
  </ul>''', '''  <h2>Viva</h2>
''' + viva([
    ('Gall bladder-এর artery?', 'Cystic artery, সাধারণত right hepatic থেকে; superficial ও deep branch।'),
    ("Calot's triangle-এর সীমা?", 'Cystic duct, common hepatic duct আর liver-এর segment V-এর নিচের পৃষ্ঠ।'),
    ('Bile duct-এর চার অংশ?', 'Supra-, retro-, infra- আর intra-duodenal।'),
    ('Sphincter of Oddi-র তিন অংশ?', 'Sphincter choledochus (Boyden), sphincter pancreaticus, sphincter of Oddi proper।'),
    ('Fundus-এর surface marking?', 'Right ৯ম costal cartilage-এর tip: rectus-এর lateral border আর costal margin-এর ছেদ।'),
]))
page(os.path.join(os.path.dirname(__file__), '..', 'bones', 'gallbladder', 'index.html'), 'Gall bladder ও biliary apparatus 3D অ্যাটলাস',
     'Gall bladder ও biliary apparatus <span style="font-weight:500;opacity:.8">· 3D অ্যাটলাস</span>',
     "Fundus, body, neck, সম্পর্ক, peritoneum, hepatic থেকে bile duct ও ampulla, Calot's triangle, aorta থেকে artery, sphincter; স্ক্যান থেকে মাপা।",
     ['parts', 'rel', 'peri', 'ducts', 'calot', 'blood', 'sph', 'quiz'], ['ant', 'post', 'inf', 'rlat', 'llat', 'aobl', 'pm'],
     ['duct', 'art', 'vein', 'calot', 'sph', 'inside', 'surface', 'liver', 'gi', 'colon', 'panc', 'great', 'retro', 'wall'],
     [('s-sum', 'এক নজরে'), ('s-viva', 'Applied ও viva'), ('s-credit', 'সূত্র')], s, start='parts',
     credit=credit('A.K. Datta, <i>Essentials of Human Anatomy</i>, Part I, The Alimentary System: Biliary apparatus, Gall bladder, পৃ. 214–219। নিজের ভাষায় লেখা।',
                   "Gall bladder, main pancreatic duct আর চারপাশের organ স্ক্যানের। Hepatic, cystic ও bile duct, ampulla, sphincter, spiral valve, Calot's triangle, artery-র পথ আর lymph node স্কিম্যাটিক।"))
