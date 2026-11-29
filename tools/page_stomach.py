"""Stomach পেজ। ব্যবহার: python tools/page_stomach.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import limbpage
from limbpage import page, sec, viva, credit
limbpage.MODE_NAMES.update({'parts': 'Parts', 'curv': 'Orifices ও curvatures', 'surf': 'Surfaces', 'rel': 'Relations (সামনে)', 'bed': 'Stomach bed',
                            'blood': 'Artery', 'lymph': 'Lymph', 'nerve': 'Nerve supply', 'cut': 'Cut section', 'quiz': 'Quiz'})
limbpage.VIEW_NAMES.update({'ant': 'সামনে', 'post': 'পেছনে', 'sup': 'উপরে', 'inf': 'নিচে', 'rlat': 'ডান পাশ', 'llat': 'বাঁ পাশ', 'pinf': 'পেছন-নিচ', 'aobl': 'সামনে-বাঁয়ে'})
limbpage.LAYER_ROWS.update({'curv': ('#ffd43b', 'Curvature রেখা'), 'art': ('#e0443e', 'Aorta থেকে সব gastric artery'), 'great': ('#c0392b', 'Aorta, IVC'), 'vag': ('#ffe08a', 'Vagus (স্কিম্যাটিক)'),
                            'vess': ('#c0392b', 'Coeliac, splenic, hepatic (স্ক্যানের মেশ)'), 'liver': ('#8d5a3c', 'Liver, gall bladder'), 'bed': ('#e6c27a', 'Pancreas, left kidney, suprarenal'),
                            'abd': ('#9cc5a1', 'Spleen, colon, duodenum, jejunum'), 'eso': ('#d79a8e', 'Oesophagus'), 'dia': ('#8e2a23', 'Diaphragm'),
                            'wall': ('#8e2a23', 'Abdominal wall'), 'rib': ('#e9e1cf', 'Left ribs, cartilage'), 'thor': ('#f0b8b2', 'Heart, left lung'), 'vert': ('#d9d0bd', 'Vertebrae')})
s = sec('s-sum', '''  <h2>এক নজরে</h2>
  <table class="cmp"><thead><tr><th></th><th>তথ্য</th></tr></thead><tbody>
   <tr><td>Situation</td><td>Epigastric, left hypochondriac, umbilical region</td></tr>
   <tr><td>Cardiac orifice</td><td>T11, মধ্যরেখার ২.৫ সেমি বাঁয়ে, left 7th costal cartilage-এর পেছনে, ১০ সেমি গভীরে, incisor থেকে ৪০ সেমি</td></tr>
   <tr><td>Pyloric orifice</td><td>L1-এর নিচের কিনারা, ১.২৫ সেমি ডানে</td></tr>
   <tr><td>Fundus</td><td>Left 5th intercostal space পর্যন্ত</td></tr>
   <tr><td>Capacity</td><td>নবজাতক ৩০–৫০ ml, বড় ১০০০–১৫০০ ml</td></tr>
   <tr><td>Pyloric part</td><td>~১০ সেমি: antrum ৭.৫, canal ২.৫</td></tr>
  </tbody></table><p class="ref">Datta I, পৃ. 160–163</p>''', '''  <h2>গঠন</h2>
  <ul>
   <li><b>চার coat:</b> serous (curvature আর bare area বাদে), muscular, submucous, mucous। (পৃ. 163)</li>
   <li><b>Muscle:</b> বাইরে longitudinal, মাঝে circular (pylorus-এ sphincter), ভেতরে oblique (fundus ও body; ডান মুক্ত কিনারা gastric canal-এর ঠোঁট বানায়, reflux আটকায়)। (পৃ. 163)</li>
   <li><b>Mucosa:</b> rugae (লম্বালম্বি, ফুললে মিলিয়ে যায়); gastric canal (magenstrasse) lesser curvature বরাবর; simple columnar epithelium, gastric pit; গ্ল্যান্ড: cardiac, fundic/body, pyloric। Mucosa-র মোট area ~৮০০ বর্গ সেমি। (পৃ. 164–165)</li>
   <li><b>Gastro-oesophageal reflux আটকায়:</b> subdiaphragmatic oesophagus-এর flutter valve, cardiac notch-এর mucous fold, phreno-oesophageal membrane, mucosal rosette, diaphragm-এর pinch-cock। (পৃ. 160)</li>
  </ul>''')
s += sec('s-lig', '''  <h2>Ligament ও omentum</h2>
  <ul>
   <li><b>Lesser omentum:</b> lesser curvature ও duodenum-এর প্রথম ২.৫ সেমি থেকে liver (porta hepatis, fissure for ligamentum venosum); ডান মুক্ত কিনারায় portal vein, bile duct, hepatic artery: epiploic foramen-এর সামনের সীমানা। (পৃ. 170)</li>
   <li><b>Greater omentum:</b> চার স্তর; greater curvature থেকে transverse colon; ভেতরে gastro-epiploic arcade। (পৃ. 170–171)</li>
   <li><b>Gastro-splenic ligament:</b> fundus থেকে spleen-এর hilum; short gastric ও left gastro-epiploic vessel। (পৃ. 171)</li>
   <li><b>Gastro-phrenic ligament</b> ও <b>left gastro-pancreatic fold</b>। (পৃ. 170)</li>
  </ul>''', '''  <h2>Clinical type</h2>
  <ul>
   <li><b>Sthenic:</b> J-এর লম্বা বাহু সামান্য তির্যক।</li>
   <li><b>Hypersthenic:</b> খুব তির্যক (steer-horn): duodenal ulcer-এর প্রবণতা।</li>
   <li><b>Hyposthenic/asthenic:</b> প্রায় খাড়া: gastric ulcer-এর প্রবণতা। (পৃ. 161)</li>
  </ul>''')
s += sec('s-viva', '''  <h2>Applied</h2>
  <ul>
   <li>Lesser curvature-এ লম্বা সরু mucosal vessel, submucous plexus নেই: ischaemia, peptic ulcer। (পৃ. 166–167)</li>
   <li>Submucous arterio-venous shunt hyperchlorhydria-য় খোলে: epithelium ischaemic হয়ে peptic digestion। (পৃ. 167)</li>
   <li>Portal obstruction-এ oesophagus-এর নিচে left gastric আর hemiazygos-এর anastomosis ফুলে varices; ফাটলে haematemesis। (পৃ. 167)</li>
   <li>Gastrostomy: gastric triangle দিয়ে। Traube's space liver/spleen বড় হলে বা pleural effusion-এ dull হয়। (পৃ. 162)</li>
  </ul>''', '''  <h2>Viva</h2>
''' + viva([
    ('Stomach bed কী কী দিয়ে?', 'Left crus, left suprarenal, left kidney, splenic artery, pancreas, transverse mesocolon; ফুললে spleen।'),
    ('Stomach-এর artery কয়টা?', 'Left gastric, right gastric, short gastric (৩–৪), left ও right gastro-epiploic, কখনো posterior gastric; সব coeliac trunk থেকে।'),
    ('Carcinoma stomach oesophagus-এ ছড়ায়, duodenum-এ নয় কেন?', 'Cardia-য় lymphatic ধারাবাহিক; pylorus-এ submucous septum আর circular muscle ধারাবাহিক না।'),
    ('Nerve of Latarjet কী?', 'Vagal trunk-এর প্রধান gastric শাখা, lesser curvature বরাবর angular notch পর্যন্ত, শেষে crow\'s foot।'),
    ('Gastric ulcer-এর ব্যথা epigastrium-এ কেন?', 'Sympathetic pain fibre T6–T9; ওই segment-এর somatic area epigastrium।'),
]))
page(os.path.join(os.path.dirname(__file__), '..', 'bones', 'stomach', 'index.html'), 'Stomach 3D অ্যাটলাস',
     'Stomach <span style="font-weight:500;opacity:.8">· 3D অ্যাটলাস</span>',
     'অংশ, orifice ও curvature, দুই surface, stomach bed, artery, lymph zone আর vagus; স্ক্যান থেকে মাপা।',
     ['parts', 'curv', 'surf', 'rel', 'bed', 'blood', 'lymph', 'nerve', 'cut', 'quiz'], ['ant', 'post', 'sup', 'inf', 'rlat', 'llat', 'pinf', 'aobl'],
     ['curv', 'art', 'great', 'vag', 'vess', 'liver', 'bed', 'abd', 'eso', 'dia', 'wall', 'rib', 'thor', 'vert'],
     [('s-sum', 'এক নজরে'), ('s-lig', 'Ligament ও type'), ('s-viva', 'Applied ও viva'), ('s-credit', 'সূত্র')], s, start='parts',
     credit=credit('A.K. Datta, <i>Essentials of Human Anatomy</i>, Part I, The Alimentary System: Stomach, পৃ. 160–172। নিজের ভাষায় লেখা।',
                   'Stomach আর চারপাশের organ স্ক্যানের। Curvature, surface, সম্পর্ক স্ক্যান থেকে মাপা। Gastric artery-র বেশিরভাগ আর vagus স্ক্যানে নেই: স্কিম্যাটিক।'))
