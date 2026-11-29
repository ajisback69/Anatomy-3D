"""Jejunum ও ileum পেজ। ব্যবহার: python tools/page_smallgut.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import limbpage
from limbpage import page, sec, viva, credit
limbpage.MODE_NAMES.update({'parts': 'Parts', 'arc': 'Quarter ও arcade', 'blood': 'Artery', 'mes': 'Mesentery', 'border': 'Border',
                            'peyer': "Peyer's patch", 'meckel': "Meckel's", 'quiz': 'Quiz'})
limbpage.VIEW_NAMES.update({'ant': 'সামনে', 'post': 'পেছনে', 'sup': 'উপরে', 'inf': 'নিচে', 'rlat': 'ডান পাশ', 'llat': 'বাঁ পাশ', 'aobl': 'সামনে-উপরে'})
limbpage.LAYER_ROWS.update({'art': ('#e0443e', 'SMA ও শাখা'), 'lymph': ('#9be15d', 'Mesenteric node'), 'mes': ('#f6e3a1', 'Mesentery ও root'),
                            'meckel': ('#f4978e', "Meckel's diverticulum"), 'gi': ('#9cc5a1', 'Duodenum, colon, appendix'), 'great': ('#c62828', 'Aorta, IVC, SMA/SMV'),
                            'post': ('#8e2a23', 'Psoas, kidney, ureter'), 'pelvis': ('#e9e1cf', 'Pelvis, bladder'), 'upper': ('#8d5a3c', 'Liver, stomach, pancreas'),
                            'wall': ('#8e2a23', 'Rectus abdominis'), 'vert': ('#d9d0bd', 'Vertebrae')})
s = sec('s-sum', '''  <h2>Jejunum বনাম ileum</h2>
  <table class="cmp"><thead><tr><th></th><th>Jejunum</th><th>Ileum</th></tr></thead><tbody>
   <tr><td>অংশ</td><td>প্রথম ২/৫</td><td>শেষ ৩/৫</td></tr>
   <tr><td>ব্যাস, দেয়াল</td><td>৪ সেমি, মোটা, বেশি vascular</td><td>৩.৫ সেমি, পাতলা, কম vascular</td></tr>
   <tr><td>অবস্থান</td><td>Umbilical region</td><td>Hypogastric ও pelvic</td></tr>
   <tr><td>Arcade</td><td>১–২</td><td>৩ বা বেশি</td></tr>
   <tr><td>Vasa recta</td><td>লম্বা (~৪ সেমি)</td><td>ছোট (~১.২৫ সেমি)</td></tr>
   <tr><td>Mesentery-র fat</td><td>Root-এর কাছে; আয়তাকার window</td><td>পুরো চওড়ায়; window নেই বা বর্গাকার</td></tr>
   <tr><td>Circular fold</td><td>বড়, ঘন</td><td>ছোট, দূরে; শেষ ৬ ইঞ্চিতে নেই</td></tr>
   <tr><td>Villi</td><td>পাতার মতো, বেশি</td><td>আঙুলের মতো, কম</td></tr>
   <tr><td>Peyer's patch</td><td>কম, গোল</td><td>বেশি (২০–৩০), লম্বাটে</td></tr>
  </tbody></table><p class="ref">Datta I, পৃ. 177–178</p>''', '''  <h2>গঠন</h2>
  <ul>
   <li><b>চার coat:</b> serous (mesentery-র লাগার জায়গা বাদে), muscular (longitudinal open spiral, circular close spiral; peristalsis), submucous (Meissner's plexus), mucous। (পৃ. 178–179)</li>
   <li><b>Mucosa:</b> circular fold, villi (central lacteal), crypts of Lieberkühn (Paneth cell), argentaffin cell, solitary follicle ও Peyer's patch; absorptive area প্রায় ২০০ বর্গ মিটার। (পৃ. 179–181)</li>
   <li><b>Nerve:</b> intrinsic (enteric plexus) আর extrinsic: sympathetic (T9–T11, superior mesenteric plexus) ও vagus। (পৃ. 181)</li>
  </ul>''')
s += sec('s-viva', '''  <h2>Applied</h2>
  <ul>
   <li>Meckel's diverticulum: ২% মানুষে, ২ ফুট আগে, ২ ইঞ্চি; inflammation বা রক্তক্ষরণ, appendicitis-এর মতো দেখায়। (পৃ. 181)</li>
   <li>Mesentery-র সবচেয়ে চওড়া অংশে ঝোলানো gut pelvis-এ থাকে; pelvic peritonitis-এ paralytic ileus। (পৃ. 183)</li>
   <li>Peyer's patch-এ typhoid ulcer, ছিদ্র হতে পারে। (পৃ. 178)</li>
  </ul>''', '''  <h2>Viva</h2>
''' + viva([
    ('Jejunum আর ileum চেনার উপায়?', 'ব্যাস, দেয়াল, arcade সংখ্যা, vasa recta-র দৈর্ঘ্য, mesentery-র fat ও window, Peyer\'s patch।'),
    ('Root of mesentery কী কী পার হয়?', 'Duodenum-এর third part, aorta, IVC, right gonadal vessel, right ureter, right psoas, right genito-femoral nerve, right sacro-iliac joint।'),
    ('Root-এর দৈর্ঘ্য ও দিক?', '১৫ সেমি; L2-এর বাঁ পাশে DJ flexure থেকে right sacro-iliac joint।'),
    ("Meckel's diverticulum-এর rule of 2?", '২% মানুষে, ileo-caecal junction থেকে ২ ফুট আগে, ২ ইঞ্চি লম্বা; antimesenteric border-এ; vitello-intestinal duct-এর অবশেষ।'),
]))
page(os.path.join(os.path.dirname(__file__), '..', 'bones', 'smallgut', 'index.html'), 'Jejunum ও Ileum 3D অ্যাটলাস',
     'Jejunum ও Ileum <span style="font-weight:500;opacity:.8">· 3D অ্যাটলাস</span>',
     'Jejunum বনাম ileum, quarter অনুযায়ী arcade, SMA থেকে vasa recta, mesentery ও root, Peyer\'s patch, Meckel\'s; স্ক্যান থেকে মাপা।',
     ['parts', 'arc', 'blood', 'mes', 'border', 'peyer', 'meckel', 'quiz'], ['ant', 'post', 'sup', 'inf', 'rlat', 'llat', 'aobl'],
     ['art', 'lymph', 'mes', 'meckel', 'gi', 'great', 'post', 'pelvis', 'upper', 'wall', 'vert'],
     [('s-sum', 'Jejunum বনাম ileum'), ('s-viva', 'Applied ও viva'), ('s-credit', 'সূত্র')], s, start='parts',
     credit=credit('A.K. Datta, <i>Essentials of Human Anatomy</i>, Part I, The Alimentary System: Jejunum and Ileum, Mesentery, পৃ. 177–183। নিজের ভাষায় লেখা।',
                   'Jejunum, ileum আর চারপাশের organ স্ক্যানের (small gut ৫৫টা টুকরায়)। দৈর্ঘ্য, ব্যাস, root মাপা। SMA-র শাখা, arcade, vasa recta, mesentery, Peyer\'s patch, Meckel\'s: স্কিম্যাটিক।'))
