"""Duodenum পেজ। ব্যবহার: python tools/page_duodenum.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import limbpage
from limbpage import page, sec, viva, credit
limbpage.MODE_NAMES.update({'parts': 'Parts', 'rel': 'Relations (সামনে)', 'relP': 'Relations (পেছনে)', 'blood': 'Artery', 'peri': 'Peritoneum',
                            'dev': 'Development', 'inside': 'Interior (papilla)', 'treitz': 'Suspensory muscle ও recess', 'quiz': 'Quiz'})
limbpage.VIEW_NAMES.update({'ant': 'সামনে', 'post': 'পেছনে', 'sup': 'উপরে', 'inf': 'নিচে', 'rlat': 'ডান পাশ', 'llat': 'বাঁ পাশ', 'aobl': 'সামনে-ডানে'})
limbpage.LAYER_ROWS.update({'art': ('#e0443e', 'Aorta থেকে সব artery'), 'lymph': ('#9be15d', 'Lymph node'), 'treitz': ('#8e2a23', 'Suspensory muscle'),
                            'inside': ('#ffd166', 'Papilla, circular fold'), 'liver': ('#8d5a3c', 'Liver, gall bladder'), 'panc': ('#e6c27a', 'Pancreas'),
                            'kid': ('#b0413e', 'Kidney, renal vessels, ureter'), 'great': ('#4a78e0', 'Aorta, IVC'), 'vess': ('#c1121f', 'SMA, SMV, coeliac (মেশ)'),
                            'gi': ('#f0b7a4', 'Stomach, jejunum, colon'), 'muscle': ('#8e2a23', 'Psoas'), 'dia': ('#8e2a23', 'Diaphragm'), 'vert': ('#d9d0bd', 'Vertebrae')})
s = sec('s-sum', '''  <h2>এক নজরে</h2>
  <table class="cmp"><thead><tr><th>অংশ</th><th>দৈর্ঘ্য</th><th>লেভেল</th></tr></thead><tbody>
   <tr><td>First (superior)</td><td>৫ সেমি</td><td>Pylorus (L1) → superior flexure</td></tr>
   <tr><td>Second (descending)</td><td>৮–১০ সেমি</td><td>L1 → L3-এর নিচের কিনারা</td></tr>
   <tr><td>Third (horizontal)</td><td>১০ সেমি</td><td>L3, aorta-র সামনে পর্যন্ত</td></tr>
   <tr><td>Fourth (ascending)</td><td>২.৫ সেমি</td><td>DJ flexure: L2-এর বাঁয়ে, ২.৫ সেমি বাঁয়ে</td></tr>
  </tbody></table><p class="ref">Datta I, পৃ. 173–176</p>''', '''  <h2>গঠন</h2>
  <ul>
   <li><b>চার coat:</b> serous (অসম্পূর্ণ), muscular (বাইরে longitudinal, ভেতরে circular, মাঝে Auerbach's plexus), submucous (Meissner's plexus, Brunner's gland: bicarbonate আর trypsinogen সক্রিয়কারী enzyme), mucous (villi, crypts of Lieberkühn)। (পৃ. 176)</li>
   <li><b>বাকি small gut থেকে পার্থক্য:</b> fixed, mesentery নেই; দুই সারি vasa recta; Brunner's gland। (পৃ. 177)</li>
  </ul>''')
s += sec('s-viva', '''  <h2>Applied</h2>
  <ul>
   <li>First part end artery দিয়ে supply: peptic ulcer; পেছনের gastro-duodenal artery ক্ষয়ে মারাত্মক রক্তক্ষরণ। (পৃ. 177)</li>
   <li>Second part সবচেয়ে সুরক্ষিত (vertebral column-এর বাঁকের পেছনে paravertebral gutter-এ): তাই bile আর pancreatic duct এখানে খোলে। Papilla-য় পাথর আটকে obstructive jaundice। Annular pancreas বা head-এর cancer-এ duodenal obstruction। (পৃ. 177)</li>
   <li>Third part সামনের আঘাতে vertebral column-এর সাথে চাপা পড়ে। (পৃ. 177)</li>
   <li>Fourth part-এর চারপাশের recess-এ internal hernia। (পৃ. 177)</li>
  </ul>''', '''  <h2>Viva</h2>
''' + viva([
    ('Duodenum-এর চার অংশ আর দৈর্ঘ্য?', 'First ৫, second ৮–১০, third ১০, fourth ২.৫ সেমি; মোট ~২৫ সেমি (১২ আঙুল)।'),
    ('Major duodenal papilla কোথায়?', 'Second part-এর posteromedial দেয়ালে, pylorus থেকে ৮–১০ সেমি; ampulla of Vater খোলে।'),
    ('Duodenum-এর artery?', 'First part: supra-duodenal (Wilkie), retro-duodenal, infra-duodenal; বাকিটা superior (GDA থেকে) আর inferior (SMA থেকে) pancreatico-duodenal-এর ventral ও dorsal arch।'),
    ('Ligament of Treitz কী?', 'Suspensory muscle of duodenum: right crus থেকে DJ flexure; উপরে striated, মাঝে elastic, নিচে smooth muscle।'),
    ('Duodenal cap কী?', 'Barium meal-এ first part-এর শুরুর ত্রিকোণ ছায়া; ulcer-এ বিকৃত।'),
]))
page(os.path.join(os.path.dirname(__file__), '..', 'bones', 'duodenum', 'index.html'), 'Duodenum 3D অ্যাটলাস',
     'Duodenum <span style="font-weight:500;opacity:.8">· 3D অ্যাটলাস</span>',
     'চার অংশ ও flexure, papilla, সামনে-পেছনের সম্পর্ক, peritoneum, development, aorta থেকে সব artery আর suspensory muscle; স্ক্যান থেকে মাপা।',
     ['parts', 'rel', 'relP', 'blood', 'peri', 'dev', 'inside', 'treitz', 'quiz'], ['ant', 'post', 'sup', 'inf', 'rlat', 'llat', 'aobl'],
     ['art', 'lymph', 'treitz', 'inside', 'liver', 'panc', 'kid', 'great', 'vess', 'gi', 'muscle', 'dia', 'vert'],
     [('s-sum', 'এক নজরে'), ('s-viva', 'Applied ও viva'), ('s-credit', 'সূত্র')], s, start='parts',
     credit=credit('A.K. Datta, <i>Essentials of Human Anatomy</i>, Part I, The Alimentary System: Duodenum, পৃ. 173–177। নিজের ভাষায় লেখা।',
                   'Duodenum আর চারপাশের organ স্ক্যানের; অংশ, সম্পর্ক, দৈর্ঘ্য মাপা। Pancreatico-duodenal artery, papilla, circular fold, suspensory muscle আর recess স্ক্যানে নেই: স্কিম্যাটিক।'))
