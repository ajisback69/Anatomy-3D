"""Pancreas পেজ। ব্যবহার: python tools/page_pancreas.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import limbpage
from limbpage import page, sec, viva, credit
limbpage.MODE_NAMES.update({'parts': 'Parts', 'surf': 'Surfaces', 'rel': 'Relations (সামনে)', 'relP': 'Relations (পেছনে)', 'blood': 'Blood supply',
                            'duct': 'Ducts', 'lymph': 'Lymph', 'inside': 'ভেতর (কাটা)', 'quiz': 'Quiz'})
limbpage.VIEW_NAMES.update({'ant': 'সামনে', 'post': 'পেছনে', 'sup': 'উপরে', 'inf': 'নিচে', 'rlat': 'ডান পাশ', 'llat': 'বাঁ পাশ', 'aobl': 'সামনে-উপরে'})
limbpage.LAYER_ROWS.update({'art': ('#e0443e', 'Aorta থেকে artery'), 'vein': ('#5a189a', 'Splenic vein, SMV, portal vein'), 'duct': ('#e9c46a', 'Duct, papilla, bile duct'),
                            'lymph': ('#70e000', 'Lymph node'), 'duo': ('#c9a227', 'Duodenum'), 'gi': ('#e8a87c', 'Stomach'), 'colon': ('#9cc5a1', 'Colon, jejunum'),
                            'great': ('#4a78e0', 'IVC'), 'retro': ('#b0413e', 'Kidney, suprarenal, psoas'), 'renal': ('#3a86ff', 'Renal vessels'), 'spleen': ('#7b2d26', 'Spleen'),
                            'dia': ('#8e2a23', 'Diaphragm'), 'liver': ('#9c4a3a', 'Liver, gall bladder'), 'vmesh': ('#e0443e', 'Left gastric (মেশ)')})
s = sec('s-sum', '''  <h2>এক নজরে</h2>
  <table class="cmp"><thead><tr><th>অংশ</th><th>অবস্থান</th><th>পেছনে</th></tr></thead><tbody>
   <tr><td>Head</td><td>Duodenum-এর C-তে, L1–L2</td><td>IVC, renal vein, bile duct</td></tr>
   <tr><td>Uncinate</td><td>SMV/SMA-র পেছনে</td><td>Aorta</td></tr>
   <tr><td>Neck</td><td>Portal vein গঠনের সামনে</td><td>SMV, portal vein</td></tr>
   <tr><td>Body</td><td>Aorta থেকে left kidney</td><td>Aorta, left kidney, suprarenal, splenic vein</td></tr>
   <tr><td>Tail</td><td>Lieno-renal ligament, T12</td><td>Spleen, splenic vessel</td></tr>
  </tbody></table><p class="ref">Datta I, পৃ. 221–224</p>''', '''  <h2>সীমানা</h2>
  <ul>
   <li><b>Head–neck:</b> সামনে GDA-র খাঁজ, পেছনে portal খাঁজের ডান কিনারা।</li>
   <li><b>Neck–body:</b> সামনে আলাদা করা যায় না, পেছনে portal খাঁজের বাঁ কিনারা।</li>
   <li><b>Body–tail:</b> পেছনে peritoneal আর non-peritoneal অংশের সংযোগ। (পৃ. 221)</li>
  </ul>''')
s += sec('s-viva', '''  <h2>Applied</h2>
  <ul>
   <li>Annular pancreas duodenum ঘিরে obstruction। (পৃ. 227)</li>
   <li>Head-এর carcinoma: bile duct চেপে jaundice, portal vein চেপে ascites, pylorus চেপে obstruction। (পৃ. 227)</li>
   <li>Pancreatic cyst সামনে ঠেলে stomach আর colon সরায়; শ্বাসে নড়ে না। (পৃ. 227)</li>
  </ul>''', '''  <h2>Viva</h2>
''' + viva([
    ('Pancreas-এর অংশ?', 'Head (uncinate process সহ), neck, body, tail।'),
    ('Neck-এর পেছনে কী?', 'SMV আর splenic vein মিলে portal vein।'),
    ('Main duct কোথায় খোলে?', 'Bile duct-এর সাথে ampulla of Vater হয়ে major papilla-য়; accessory duct minor papilla-য়।'),
    ('Pancreas-এর artery?', 'Superior ও inferior pancreatico-duodenal (head); splenic artery-র pancreatic branch, arteria pancreatica magna (body, tail)।'),
    ('Islet-এর cell?', 'B ৬৮% (insulin), α ২০% (glucagon), δ ১০%, PP ২%।'),
]))
page(os.path.join(os.path.dirname(__file__), '..', 'bones', 'pancreas', 'index.html'), 'Pancreas 3D অ্যাটলাস',
     'Pancreas <span style="font-weight:500;opacity:.8">· 3D অ্যাটলাস</span>',
     'Head, uncinate, neck, body, tail; surface ও peritoneum, সামনে-পেছনের সম্পর্ক, duct ও papilla, aorta থেকে artery, vein, lymph; স্ক্যান থেকে মাপা।',
     ['parts', 'surf', 'rel', 'relP', 'blood', 'duct', 'lymph', 'inside', 'quiz'], ['ant', 'post', 'sup', 'inf', 'rlat', 'llat', 'aobl'],
     ['art', 'vein', 'duct', 'lymph', 'duo', 'gi', 'colon', 'great', 'retro', 'renal', 'spleen', 'dia', 'liver', 'vmesh'],
     [('s-sum', 'এক নজরে'), ('s-viva', 'Applied ও viva'), ('s-credit', 'সূত্র')], s, start='parts',
     credit=credit('A.K. Datta, <i>Essentials of Human Anatomy</i>, Part I, The Alimentary System: Pancreas, পৃ. 220–227। নিজের ভাষায় লেখা।',
                   'Pancreas, main pancreatic duct, splenic ও common hepatic artery, coeliac trunk, SMA, SMV, splenic vein আর চারপাশের organ স্ক্যানের। অংশের সীমা, accessory duct, bile duct, pancreatico-duodenal arch, pancreatic branch আর lymph node স্কিম্যাটিক।'))
