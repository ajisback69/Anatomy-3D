"""Liver পেজ। ব্যবহার: python tools/page_liver.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import limbpage
from limbpage import page, sec, viva, credit
limbpage.MODE_NAMES.update({'lobes': 'Lobes', 'surf': 'Surfaces', 'feat': 'Visceral surface', 'featP': 'Posterior surface', 'seg': 'Couinaud segments',
                            'func': 'Physiological lobes', 'peri': 'Peritoneum ও ligament', 'blood': 'Blood supply', 'duct': 'Bile duct', 'lymph': 'Lymph',
                            'inside': 'ভেতর (কাটা)', 'quiz': 'Quiz'})
limbpage.VIEW_NAMES.update({'ant': 'সামনে', 'post': 'পেছনে', 'sup': 'উপরে', 'vis': 'নিচ থেকে (visceral)', 'rlat': 'ডান পাশ', 'llat': 'বাঁ পাশ', 'aobl': 'সামনে-নিচে-ডানে'})
limbpage.LAYER_ROWS.update({'art': ('#e0443e', 'Aorta থেকে artery'), 'vein': ('#4361ee', 'Portal vein, hepatic vein'), 'duct': ('#2a9d8f', 'Bile duct'), 'lig': ('#cdb4db', 'Ligament'),
                            'peri': ('#ffd59e', 'Falciform, lesser omentum'), 'lymph': ('#70e000', 'Lymph node'), 'gb': ('#5f9e4a', 'Gall bladder'), 'ivc': ('#4a78e0', 'IVC'),
                            'gi': ('#e8a87c', 'Stomach, duodenum, colon, oesophagus, spleen'), 'retro': ('#b0413e', 'Kidney, suprarenal, pancreas'), 'dia': ('#8e2a23', 'Diaphragm'),
                            'heart': ('#c1121f', 'Heart'), 'vmesh': ('#e0443e', 'Splenic, left gastric (মেশ)')})
s = sec('s-sum', '''  <h2>এক নজরে</h2>
  <table class="cmp"><thead><tr><th>Segment</th><th>অবস্থান</th><th>Hepatic vein</th></tr></thead><tbody>
   <tr><td>I</td><td>Caudate lobe</td><td>নিচের ছোট vein → IVC</td></tr>
   <tr><td>II, III</td><td>Left lateral (portal-এর উপরে, নিচে)</td><td>Left</td></tr>
   <tr><td>IV</td><td>Left medial (quadrate সহ)</td><td>Middle, left</td></tr>
   <tr><td>V, VIII</td><td>Right anterior (নিচে, উপরে)</td><td>Right, middle</td></tr>
   <tr><td>VI, VII</td><td>Right posterior (নিচে, উপরে)</td><td>Right</td></tr>
  </tbody></table><p class="ref">Datta I, পৃ. 207</p>''', '''  <h2>মনে রাখার কথা</h2>
  <ul>
   <li><b>Porta-য় সামনে থেকে পেছনে:</b> duct, artery, vein। (পৃ. 205)</li>
   <li><b>Alimentary tract যা ছোঁয়:</b> oesophagus, stomach-এর fundus ও body, pyloric end ও duodenum-এর first part, superior flexure, right colic flexure, (খালি stomach-এ) transverse colon। (পৃ. 206)</li>
   <li><b>Lesser sac-এর peritoneum:</b> শুধু caudate lobe। (পৃ. 206)</li>
   <li><b>Hepato-renal pouch:</b> সামনে liver, উপরে coronary-র নিচের স্তর, পেছনে right kidney ও colic flexure; বাঁয়ে epiploic foramen দিয়ে lesser sac। Gall bladder operation-এর পর এখানে drain। (পৃ. 208)</li>
  </ul>''')
s += sec('s-viva', '''  <h2>Applied</h2>
  <ul>
   <li>Liver ফাটলে রক্তপাত থামে না, কারণ hepatic vein চুপসে যায় না। (পৃ. 202)</li>
   <li>২/৩ অংশ কেটে বাদ দিলেও বাঁচা যায়; liver আবার বাড়ে। Cirrhosis-এ portal hypertension। (পৃ. 202, 208)</li>
   <li>Needle biopsy ৯ম–১০ম intercostal space-এ mid-axillary line, জোরে শ্বাস ছেড়ে। (পৃ. 203)</li>
  </ul>''', '''  <h2>Viva</h2>
''' + viva([
    ('Bare area-র সীমা?', 'Base IVC groove, apex right triangular ligament, উপরে-নিচে coronary ligament-এর দুই স্তর।'),
    ('Liver-কে জায়গায় রাখে কী?', 'Hepatic vein-এর IVC-তে খোলা, intra-abdominal pressure; ligament সবচেয়ে কম।'),
    ('Physiological lobe-এর সীমা?', 'Gall bladder fossa থেকে IVC groove (cholecysto-vena caval line)।'),
    ('Ligamentum teres আর venosum কী?', 'Obliterated left umbilical vein আর ductus venosus।'),
    ('Epiploic foramen-এর সীমা?', 'সামনে lesser omentum-এর free margin, পেছনে IVC, ছাদ caudate process, মেঝে duodenum ও hepatic artery।'),
]))
page(os.path.join(os.path.dirname(__file__), '..', 'bones', 'liver', 'index.html'), 'Liver 3D অ্যাটলাস',
     'Liver <span style="font-weight:500;opacity:.8">· 3D অ্যাটলাস</span>',
     'Lobe, surface, impression, Couinaud segment, physiological lobe, peritoneum ও ligament, aorta থেকে artery, portal ও hepatic vein, bile duct, lymph; স্ক্যান থেকে মাপা।',
     ['lobes', 'surf', 'feat', 'featP', 'seg', 'func', 'peri', 'blood', 'duct', 'lymph', 'inside', 'quiz'], ['ant', 'post', 'sup', 'vis', 'rlat', 'llat', 'aobl'],
     ['art', 'vein', 'duct', 'lig', 'peri', 'lymph', 'gb', 'ivc', 'gi', 'retro', 'dia', 'heart', 'vmesh'],
     [('s-sum', 'এক নজরে'), ('s-viva', 'Applied ও viva'), ('s-credit', 'সূত্র')], s, start='lobes',
     credit=credit('A.K. Datta, <i>Essentials of Human Anatomy</i>, Part I, The Alimentary System: Liver, পৃ. 202–214। নিজের ভাষায় লেখা।',
                   'Liver আর চারপাশের organ, IVC, coeliac trunk, common hepatic artery, SMV, splenic vein স্ক্যানের; impression ও মাপ স্ক্যান থেকে। Segment, lobe-এর সীমা, porta hepatis-এর জায়গা, liver-এর ভেতরের vessel, bile duct, ligament আর lymph node স্কিম্যাটিক।'))
