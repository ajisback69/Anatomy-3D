"""Rectum ও anal canal পেজ। ব্যবহার: python tools/page_rectum.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import limbpage
from limbpage import page, sec, viva, credit
limbpage.MODE_NAMES.update({'parts': 'Parts', 'curves': 'Curves', 'rel': 'Relations (সামনে)', 'relP': 'Relations (পেছনে)', 'peri': 'Peritoneum ও support',
                            'blood': 'Artery', 'vein': 'Vein ও piles', 'lymph': 'Lymph', 'nerve': 'Nerve', 'dev': 'Development', 'inside': 'Interior',
                            'sph': 'Sphincters', 'quiz': 'Quiz'})
limbpage.VIEW_NAMES.update({'ant': 'সামনে', 'post': 'পেছনে', 'rlat': 'ডান পাশ', 'llat': 'বাঁ পাশ', 'inf': 'নিচ থেকে', 'sup': 'উপরে', 'aobl': 'সামনে-ডানে'})
limbpage.LAYER_ROWS.update({'art': ('#e0443e', 'Aorta থেকে সব artery'), 'vein': ('#4361ee', 'Venous plexus, superior rectal vein'), 'lymph': ('#70e000', 'Lymph node'),
                            'inside': ('#ff006e', 'Valve, column, pectinate, Hilton\'s line'), 'sph': ('#f77f00', 'Sphincter, puborectalis'), 'lev': ('#bc4749', 'Levator ani'),
                            'pmus': ('#8e2a23', 'Piriformis, coccygeus'), 'fascia': ('#cdb4db', "Waldeyer's fascia, lateral ligament"), 'uro': ('#ffd6a5', 'Bladder, prostate, seminal vesicle, urethra, ureter'),
                            'gi': ('#e2a98f', 'Sigmoid colon, ileum'), 'pelvis': ('#e8dfc9', 'Sacrum, L5'), 'hip': ('#e8dfc9', 'Hip bone'), 'vess': ('#7209b7', 'Iliac vessels (মেশ)')})
s = sec('s-sum', '''  <h2>এক নজরে</h2>
  <table class="cmp"><thead><tr><th></th><th>Pectinate-এর উপরে</th><th>Pectinate-এর নিচে</th></tr></thead><tbody>
   <tr><td>Development</td><td>Endodermal cloaca</td><td>Ectodermal proctodeum</td></tr>
   <tr><td>Artery</td><td>Superior rectal</td><td>Inferior rectal</td></tr>
   <tr><td>Vein</td><td>Superior rectal → portal</td><td>Inferior rectal → systemic</td></tr>
   <tr><td>Lymph</td><td>Internal iliac</td><td>Superficial inguinal</td></tr>
   <tr><td>Nerve</td><td>Autonomic (ব্যথা টের পায় না)</td><td>Somatic (inferior rectal nerve)</td></tr>
   <tr><td>Piles</td><td>Internal</td><td>External</td></tr>
  </tbody></table><p class="ref">Datta I, পৃ. 200</p>''', '''  <h2>মাপ</h2>
  <ul>
   <li><b>Rectum:</b> ১২ সেমি; উপরে ৪ সেমি চওড়া, নিচে ampulla। (পৃ. 193)</li>
   <li><b>Anal canal:</b> ৩.৮ সেমি: upper ১৫ মিমি, intermediate ১৫ মিমি, lower ৮ মিমি। (পৃ. 199)</li>
   <li><b>Pouch:</b> recto-vesical তলা anus থেকে ৭.৫ সেমি; recto-uterine ৫.৫ সেমি। (পৃ. 194)</li>
   <li><b>Houston's valve:</b> ১ম ১২–১৪ সেমি উপরে; ২য় ও ৪র্থ ৩য়-এর ২.৫ সেমি উপরে-নিচে। (পৃ. 196)</li>
  </ul>''')
s += sec('s-viva', '''  <h2>Applied</h2>
  <ul>
   <li>Internal piles: portal obstruction-এ ৩, ৭, ১১ টায়; injection pectinate-এর উপরে দেওয়া হয় কারণ সেখানে ব্যথা নেই। (পৃ. 197, 200)</li>
   <li>Anal fissure, sentinel pile; anal fistula সাধারণত intersphincteric anal gland থেকে। (পৃ. 200–201)</li>
   <li>Ano-rectal ring কাটলে incontinence। (পৃ. 202)</li>
   <li>Rectal examination: male-এ prostate, seminal vesicle, bladder; female-এ uterus, vagina। (পৃ. 202)</li>
  </ul>''', '''  <h2>Viva</h2>
''' + viva([
    ('Rectum কোথায় শুরু ও শেষ?', 'S3-এর সামনে sigmoid থেকে; coccyx-এর tip-এর ২–৩ সেমি সামনে-নিচে ano-rectal junction-এ anal canal।'),
    ("সবচেয়ে বড় Houston's valve?", 'তৃতীয়টা: সামনে-ডান দেয়াল, ampulla-র ঠিক উপরে।'),
    ('Rectum-এর পাঁচটা artery?', 'Superior rectal (IMA), দুই middle rectal (internal iliac), দুই inferior rectal (internal pudendal)।'),
    ('Pectinate line কেন গুরুত্বপূর্ণ?', 'Development, artery, vein, lymph আর nerve উপর-নিচে আলাদা: watershed।'),
    ('External sphincter-এর তিন অংশ?', 'Subcutaneous, superficial, deep।'),
]))
page(os.path.join(os.path.dirname(__file__), '..', 'bones', 'rectum', 'index.html'), 'Rectum ও anal canal 3D অ্যাটলাস',
     'Rectum ও anal canal <span style="font-weight:500;opacity:.8">· 3D অ্যাটলাস</span>',
     'অংশ ও বাঁক, Houston\'s valve, pectinate line, sphincter, সম্পর্ক, peritoneum, aorta থেকে সব artery, vein ও piles, lymph, nerve, development; স্ক্যান থেকে মাপা।',
     ['parts', 'curves', 'rel', 'relP', 'peri', 'blood', 'vein', 'lymph', 'nerve', 'dev', 'inside', 'sph', 'quiz'], ['ant', 'post', 'rlat', 'llat', 'inf', 'sup', 'aobl'],
     ['art', 'vein', 'lymph', 'inside', 'sph', 'lev', 'pmus', 'fascia', 'uro', 'gi', 'pelvis', 'hip', 'vess'],
     [('s-sum', 'এক নজরে'), ('s-viva', 'Applied ও viva'), ('s-credit', 'সূত্র')], s, start='parts',
     credit=credit('A.K. Datta, <i>Essentials of Human Anatomy</i>, Part I, The Alimentary System: Rectum, Anal canal, পৃ. 193–202। নিজের ভাষায় লেখা।',
                   'Rectum (anal canal সহ), external sphincter, puborectalis, levator ani আর চারপাশের organ স্ক্যানের। Houston\'s valve, anal column/valve, pectinate ও Hilton\'s line, internal sphincter, venous plexus, rectal artery-র পথ, fascia আর lymph node স্ক্যানে নেই: স্কিম্যাটিক।'))
