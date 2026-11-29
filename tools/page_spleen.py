"""Spleen পেজ। ব্যবহার: python tools/page_spleen.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import limbpage
from limbpage import page, sec, viva, credit
limbpage.MODE_NAMES.update({'parts': 'Parts', 'feat': 'Visceral surface', 'ribs': 'Rib ও surface', 'blood': 'Blood supply', 'lig': 'Ligament', 'quiz': 'Quiz'})
limbpage.VIEW_NAMES.update({'ant': 'সামনে', 'post': 'পেছনে', 'llat': 'বাঁ পাশ', 'med': 'ভেতর থেকে', 'sup': 'উপরে', 'inf': 'নিচে', 'vis': 'Visceral দিক'})
limbpage.LAYER_ROWS.update({'art': ('#e0443e', 'Aorta থেকে artery'), 'vein': ('#5a189a', 'Splenic vein'), 'border': ('#ffb703', 'Border'), 'lig': ('#cdb4db', 'Ligament'),
                            'lymph': ('#70e000', 'Lymph node'), 'ribs': ('#e8dfc9', 'Left 8–12 rib, T10'), 'lung': ('#f4acb7', 'Left lung'), 'gi': ('#e8a87c', 'Stomach, colon'),
                            'retro': ('#b0413e', 'Kidney, suprarenal, pancreas'), 'dia': ('#8e2a23', 'Diaphragm'), 'liver': ('#9c4a3a', 'Liver')})
s = sec('s-sum', '''  <h2>এক নজরে (Harris-এর বিজোড় সংখ্যা)</h2>
  <table class="cmp"><thead><tr><th>সংখ্যা</th><th>অর্থ</th></tr></thead><tbody>
   <tr><td>1</td><td>পুরুত্ব ১ ইঞ্চি</td></tr><tr><td>3</td><td>প্রস্থ ৩ ইঞ্চি</td></tr><tr><td>5</td><td>দৈর্ঘ্য ৫ ইঞ্চি</td></tr>
   <tr><td>7</td><td>ওজন ৭ আউন্স</td></tr><tr><td>9–11</td><td>left ৯–১১ rib</td></tr><tr><td>10 (একমাত্র জোড়)</td><td>অক্ষ ১০ম rib বরাবর</td></tr>
  </tbody></table><p class="ref">Datta I, পৃ. 228</p>''', '''  <h2>গঠন</h2>
  <ul>
   <li><b>White pulp:</b> central arteriole ঘিরে lymphocyte (T কেন্দ্রে PALS, B মাঝে, antigen-presenting cell কিনারায়)।</li>
   <li><b>Red pulp:</b> ~৭৫%; venous sinusoid (stave cell) আর Billroth's cord (macrophage পুরোনো RBC সরায়)।</li>
   <li>শরীরের ~১/৩ platelet আর অনেক neutrophil জমা থাকে। (পৃ. 228, 230–231)</li>
  </ul>''')
s += sec('s-viva', '''  <h2>Applied</h2>
  <ul>
   <li>Splenomegaly: anterior basal angle costal margin-এর নিচে লাগে; spleen umbilicus-এর দিকে বাড়ে, notch আঙুলে লাগে। (পৃ. 229)</li>
   <li>Segmental artery end artery: বন্ধ হলে infarction। (পৃ. 231)</li>
   <li>আংশিক কেটে বাদ দিলে আবার তৈরি হয়। (পৃ. 228)</li>
  </ul>''', '''  <h2>Viva</h2>
''' + viva([
    ('Spleen-এর visceral surface-এর impression?', 'Gastric, renal, colic, (কখনো) pancreatic; gastric-এর নিচে hilum।'),
    ('Clinical angle কোনটা?', 'Anterior basal angle: ৯ম intercostal space, mid-axillary line।'),
    ('Spleen-এর pedicle?', 'Gastro-splenic আর lieno-renal ligament।'),
    ('Sustentaculum lienis?', 'Phrenico-colic ligament: নিচ থেকে spleen ধরে রাখে।'),
    ('Splenic artery আঁকাবাঁকা কেন?', 'রক্তপ্রবাহ নিয়ন্ত্রণ, spleen-এর নড়াচড়া, stomach ফোলা সত্ত্বেও প্রবাহ চালু।'),
]))
page(os.path.join(os.path.dirname(__file__), '..', 'bones', 'spleen', 'index.html'), 'Spleen 3D অ্যাটলাস',
     'Spleen <span style="font-weight:500;opacity:.8">· 3D অ্যাটলাস</span>',
     'End, surface, border, angle; impression ও hilum, rib-এর সম্পর্ক, aorta থেকে splenic artery ও segment, ligament; স্ক্যান থেকে মাপা।',
     ['parts', 'feat', 'ribs', 'blood', 'lig', 'quiz'], ['ant', 'post', 'llat', 'med', 'sup', 'inf', 'vis'],
     ['art', 'vein', 'border', 'lig', 'lymph', 'ribs', 'lung', 'gi', 'retro', 'dia', 'liver'],
     [('s-sum', 'এক নজরে'), ('s-viva', 'Applied ও viva'), ('s-credit', 'সূত্র')], s, start='parts',
     credit=credit('A.K. Datta, <i>Essentials of Human Anatomy</i>, Part I, The Alimentary System: Spleen, পৃ. 227–233। নিজের ভাষায় লেখা।',
                   'Spleen, splenic artery ও vein, coeliac trunk, rib আর চারপাশের organ স্ক্যানের; impression, border, rib-এর সম্পর্ক মাপা। Segmental ভাগ, short gastric, left gastro-epiploic, ligament আর lymph node স্কিম্যাটিক।'))
