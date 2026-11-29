"""Oesophagus পেজ। ব্যবহার: python tools/page_oesophagus.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import limbpage
from limbpage import page, sec, viva, credit
limbpage.MODE_NAMES.update({'parts': 'Parts', 'rel': 'Relations', 'cons': 'Constrictions', 'curve': 'Curvatures', 'cut': 'Cut section', 'quiz': 'Quiz'})
limbpage.VIEW_NAMES.update({'ant': 'সামনে', 'post': 'পেছনে', 'rlat': 'ডান পাশ', 'llat': 'বাঁ পাশ'})
limbpage.LAYER_ROWS.update({'organ': ('#cfd6dc', 'Trachea, bronchi, heart'), 'great': ('#e0443e', 'Aorta ও vessels'), 'lung': ('#f0b8b2', 'Lungs'),
                            'muscle': ('#8e2a23', 'Diaphragm'), 'abd': ('#e8a87c', 'Stomach, liver'), 'pulm': ('#6c63d9', 'Pulmonary vessels'), 'vert': ('#d9d0bd', 'Vertebrae'), 'curve': ('#ffd43b', 'কেন্দ্ররেখা')})
s = sec('s-sum', '''  <h2>এক নজরে</h2>
  <table class="cmp"><thead><tr><th></th><th>তথ্য</th></tr></thead><tbody>
   <tr><td>বিস্তার</td><td>C6 (cricoid-এর নিচে) থেকে T11 (cardiac orifice, মধ্যরেখার ২.৫ সেমি বাঁয়ে)</td></tr>
   <tr><td>দৈর্ঘ্য</td><td>২৫ সেমি: cervical ৪, thoracic ২০, abdominal ১.২৫</td></tr>
   <tr><td>Incisor থেকে</td><td>শুরু ১৫ সেমি, cardiac end ~৪০ সেমি</td></tr>
   <tr><td>Constriction</td><td>C6 (১৫), T4 arch (২২.৫), T5 left bronchus (২৭.৫), T10 diaphragm (৩৭.৫–৪০) সেমি</td></tr>
   <tr><td>Diaphragm ফোঁড়ে</td><td>T10</td></tr>
  </tbody></table><p class="ref">Datta I, পৃ. 93</p>''', '''  <h2>গঠন, রক্ত, nerve</h2>
  <ul>
   <li><b>চার coat:</b> fibrous, muscular (উপরের ১/৩ voluntary, মাঝের ১/৩ মিশ্র, নিচের ১/৩ involuntary), submucous (glands), mucous (non-keratinised stratified squamous)। (পৃ. 94)</li>
   <li><b>Artery:</b> inferior thyroid, descending aorta, bronchial, left gastric, left inferior phrenic। (পৃ. 94)</li>
   <li><b>Vein:</b> cervical → inferior thyroid; thoracic → azygos, hemiazygos; abdominal → left gastric (portal) ও hemiazygos (caval): portal hypertension-এ oesophageal varix। (পৃ. 94)</li>
   <li><b>Lymph:</b> deep cervical, posterior mediastinal, coeliac। (পৃ. 94)</li>
   <li><b>Nerve:</b> vagus ও recurrent laryngeal (parasympathetic), sympathetic; নিচে oesophageal plexus → anterior (left vagus) ও posterior (right vagus) vagal trunk। Myenteric ganglion না থাকলে achalasia cardia। (পৃ. 94)</li>
   <li><b>Development:</b> foregut; tracheo-oesophageal septum-এর ত্রুটিতে tracheo-oesophageal fistula ও atresia। (পৃ. 94–95)</li>
  </ul>''')
s += sec('s-viva', '''  <h2>Applied</h2>
  <ul>
   <li>Left atrium বড় হলে (mitral stenosis) oesophagus চাপে।</li>
   <li>Constriction-গুলোতে foreign body আটকায়, corrosive stricture আর carcinoma বেশি।</li>
   <li>Portal hypertension-এ নিচের অংশে varix; ফেটে রক্তবমি।</li>
   <li>Achalasia cardia: myenteric plexus-এর nerve cell না থাকায় নিচের অংশ খোলে না।</li>
  </ul>''', '''  <h2>Viva</h2>
''' + viva([
    ('Oesophagus কোথা থেকে কোথা পর্যন্ত?', 'C6 (cricoid-এর নিচের কিনারা) থেকে T11-এ cardiac orifice।'),
    ('Constriction কয়টা, কোথায়?', 'চারটা: C6, arch of aorta (T4), left bronchus (T5), diaphragm (T10); incisor থেকে ১৫, ২২.৫, ২৭.৫, ৩৭.৫–৪০ সেমি।'),
    ('Oesophagus-এর বাঁক?', 'দুইবার বাঁয়ে সরে (root of neck আর T7-এর নিচে), T5-এ মধ্যরেখায়।'),
    ('Portosystemic anastomosis কোথায়?', 'নিচের অংশে left gastric (portal) আর hemiazygos/azygos (caval) vein-এর মাঝে।'),
]))
page(os.path.join(os.path.dirname(__file__), '..', 'bones', 'oesophagus', 'index.html'), 'Oesophagus 3D অ্যাটলাস',
     'Oesophagus <span style="font-weight:500;opacity:.8">· 3D অ্যাটলাস</span>',
     'তিন অংশ, চারপাশের প্রতিটা structure-এর সাথে ছোঁয়া, চারটা constriction আর দুই বাঁক; সব স্ক্যান থেকে মাপা।',
     ['parts', 'rel', 'cons', 'curve', 'cut', 'quiz'], ['ant', 'post', 'rlat', 'llat'], ['organ', 'great', 'lung', 'pulm', 'muscle', 'abd', 'vert', 'curve'],
     [('s-sum', 'এক নজরে'), ('s-viva', 'Applied ও viva'), ('s-credit', 'সূত্র')], s, start='parts',
     credit=credit('A.K. Datta, <i>Essentials of Human Anatomy</i>, Part I, Chapter 8: Oesophagus, পৃ. 93–95 (abdominal part পৃ. 160)। নিজের ভাষায় লেখা।',
                   'Oesophagus আর চারপাশের সব structure স্ক্যানের; কেন্দ্ররেখা আর ছোঁয়ার রঙ স্ক্যান থেকে মাপা।'))
