"""Caecum, appendix ও colon পেজ। ব্যবহার: python tools/page_colon.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import limbpage
from limbpage import page, sec, viva, credit
limbpage.MODE_NAMES.update({'parts': 'Parts', 'taenia': 'Taeniae coli', 'appendix': 'Caecum ও appendix', 'rel': 'Relations (সামনে)', 'relP': 'Relations (পেছনে)',
                            'blood': 'Artery', 'peri': 'Peritoneum', 'dev': 'Development', 'inside': 'Interior (caecum)', 'quiz': 'Quiz'})
limbpage.VIEW_NAMES.update({'ant': 'সামনে', 'post': 'পেছনে', 'sup': 'উপরে', 'inf': 'নিচে', 'rlat': 'ডান পাশ', 'llat': 'বাঁ পাশ', 'rif': 'Right iliac fossa'})
limbpage.LAYER_ROWS.update({'art': ('#e0443e', 'Aorta থেকে সব artery'), 'lymph': ('#9be15d', 'Lymph node'), 'taenia': ('#f1e3c2', 'Taeniae, appendices epiploicae'),
                            'appx': ('#ffe5b4', 'Meso-appendix'), 'surface': ('#ff4d6d', "McBurney's point"), 'inside': ('#ffd166', 'Ileo-caecal ও appendicular orifice'),
                            'fold': ('#cdb4db', 'Phrenico-colic ligament'), 'small': ('#f0b7a4', 'Small gut'), 'upper': ('#8d5a3c', 'Liver, stomach, spleen, pancreas, duodenum'),
                            'post': ('#b0413e', 'Kidney, ureter, posterior wall muscle'), 'pelvic': ('#d4877a', 'Rectum, bladder, pelvis'), 'great': ('#4a78e0', 'Aorta, IVC, SMA, IMA (মেশ)'),
                            'wall': ('#8e2a23', 'Rectus abdominis'), 'dia': ('#8e2a23', 'Diaphragm'), 'vert': ('#d9d0bd', 'Vertebrae')})
s = sec('s-sum', '''  <h2>এক নজরে</h2>
  <table class="cmp"><thead><tr><th>অংশ</th><th>দৈর্ঘ্য</th><th>Peritoneum</th><th>Artery</th></tr></thead><tbody>
   <tr><td>Caecum</td><td>৬ × ৭.৫ সেমি</td><td>চারদিকে</td><td>Anterior/posterior caecal (ileocolic)</td></tr>
   <tr><td>Appendix</td><td>গড়ে ৯ সেমি</td><td>Meso-appendix</td><td>Appendicular (end artery)</td></tr>
   <tr><td>Ascending</td><td>১৫ সেমি</td><td>Retroperitoneal</td><td>Ileocolic, right colic</td></tr>
   <tr><td>Transverse</td><td>৫০ সেমি</td><td>Transverse mesocolon</td><td>Middle colic, left colic (ascending)</td></tr>
   <tr><td>Descending</td><td>২৫ সেমি</td><td>Retroperitoneal</td><td>Left colic, sigmoid</td></tr>
   <tr><td>Sigmoid</td><td>৪০ সেমি</td><td>Sigmoid mesocolon</td><td>Sigmoid, superior rectal</td></tr>
  </tbody></table><p class="ref">Datta I, পৃ. 184–192</p>''', '''  <h2>Small gut বনাম large gut</h2>
  <ul>
   <li><b>আকার:</b> small gut ~৬.৫ মিটার, সরু, বেশি movable; large gut ~১.৫ মিটার, চওড়া, বেশি fixed।</li>
   <li><b>Villi:</b> small gut-এ আছে; জন্মের পর large gut-এ নেই।</li>
   <li><b>Crypt:</b> large gut-এ লম্বা, goblet cell বেশি, Paneth cell নেই।</li>
   <li><b>Lymphoid:</b> ileum-এ Peyer's patch; large gut-এ solitary follicle।</li>
   <li><b>বিশেষ:</b> small gut-এ circular fold; large gut-এ taeniae, sacculation, appendices epiploicae।</li>
   <li><b>Artery:</b> small gut-এ arcade থেকে vasa recta; large gut-এ marginal artery থেকে vasa longa ও brevia। (পৃ. 184)</li>
  </ul>''')
s += sec('s-viva', '''  <h2>Applied</h2>
  <ul>
   <li>Intestinal obstruction-এ caecum ফোলা থাকলে বাধা large gut-এ, খালি থাকলে small gut-এ। (পৃ. 187)</li>
   <li>Intussusception: terminal ileum ileo-caecal junction-এ caecum-এ ঢুকে যায়। (পৃ. 187)</li>
   <li>Appendicitis: ব্যথা umbilicus থেকে right iliac fossa-য়; retro-caecal হলে psoas test। McBurney's point-এ tenderness। (পৃ. 187, 189)</li>
   <li>Sigmoid volvulus; Hirschsprung's disease (myenteric ও submucous plexus-এর nerve cell না থাকা)। (পৃ. 193)</li>
   <li>Critical point of Sudeck: superior rectal আর শেষ sigmoid artery না মিশলে। (পৃ. 192)</li>
  </ul>''', '''  <h2>Viva</h2>
''' + viva([
    ('Large gut-এর তিন বৈশিষ্ট্য?', 'Taeniae coli, sacculation (haustration), appendices epiploicae।'),
    ('Appendix খোঁজার পথ?', 'Caecum-এর তিনটা taenia appendix-এর base-এ মেলে।'),
    ('Appendix-এর সবচেয়ে সাধারণ অবস্থান?', 'Retro-caecal (১২ টা, ৬০%+), তারপর pelvic (৪ টা, ৩০%+)।'),
    ('Marginal artery of Drummond কী?', 'Ileocolic থেকে sigmoid পর্যন্ত colic artery-গুলোর পরপর মিলনে colon-এর ধারে টানা artery; vasa longa ও brevia দেয়।'),
    ('কোন দুই flexure-এর কোনটা উঁচু?', 'Left (splenic) flexure: বেশি উঁচু, গভীর, তীক্ষ্ণ; phrenico-colic ligament ধরে রাখে।'),
    ('Midgut আর hindgut-এর সীমা?', 'Transverse colon-এর ডান দুই-তৃতীয়াংশ আর বাঁ এক-তৃতীয়াংশের সংযোগ।'),
]))
page(os.path.join(os.path.dirname(__file__), '..', 'bones', 'colon', 'index.html'), 'Caecum, appendix ও colon 3D অ্যাটলাস',
     'Caecum, appendix ও colon <span style="font-weight:500;opacity:.8">· 3D অ্যাটলাস</span>',
     'Caecum থেকে sigmoid: অংশ ও flexure, taeniae coli, appendix ও McBurney\'s point, সম্পর্ক, peritoneum, development, aorta থেকে সব artery ও marginal artery; স্ক্যান থেকে মাপা।',
     ['parts', 'taenia', 'appendix', 'rel', 'relP', 'blood', 'peri', 'dev', 'inside', 'quiz'], ['ant', 'post', 'sup', 'inf', 'rlat', 'llat', 'rif'],
     ['art', 'lymph', 'taenia', 'appx', 'surface', 'inside', 'fold', 'small', 'upper', 'post', 'pelvic', 'great', 'wall', 'dia', 'vert'],
     [('s-sum', 'এক নজরে'), ('s-viva', 'Applied ও viva'), ('s-credit', 'সূত্র')], s, start='parts',
     credit=credit('A.K. Datta, <i>Essentials of Human Anatomy</i>, Part I, The Alimentary System: Large gut, Caecum, Vermiform appendix, Colon, পৃ. 183–193। নিজের ভাষায় লেখা।',
                   'Colon, appendix আর চারপাশের organ স্ক্যানের; অংশ, সম্পর্ক, দৈর্ঘ্য মাপা। Colic artery-র পথ, marginal artery, vasa longa/brevia, taeniae, appendices epiploicae, meso-appendix, orifice, phrenico-colic ligament আর lymph node স্ক্যানে নেই: স্কিম্যাটিক।'))
