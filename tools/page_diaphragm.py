"""Diaphragm পেজ। ব্যবহার: python tools/page_diaphragm.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import limbpage
from limbpage import page, sec, viva, credit
limbpage.MODE_NAMES.update({'parts': 'Parts', 'post': 'Lumbar origin', 'open': 'Openings', 'surfT': 'Thoracic surface', 'surfA': 'Abdominal surface',
                            'nerve': 'Nerve supply', 'cut': 'Cut section', 'quiz': 'Quiz'})
limbpage.VIEW_NAMES.update({'ant': 'সামনে', 'post': 'পেছনে', 'sup': 'উপরে', 'inf': 'নিচে', 'rlat': 'ডান পাশ', 'llat': 'বাঁ পাশ', 'ainf': 'সামনে-নিচ', 'nfront': 'পুরো nerve পথ'})
limbpage.LAYER_ROWS.update({'thor': ('#f0b8b2', 'Lungs, heart'), 'abd': ('#8d5a3c', 'Liver, stomach, spleen'), 'kid': ('#b0413e', 'Kidney, suprarenal'),
                            'great': ('#e0443e', 'IVC, aorta, oesophagus'), 'muscle': ('#8e2a23', 'Psoas, quadratus lumborum'), 'wall': ('#8e2a23', 'Transversus abdominis'),
                            'rib': ('#e9e1cf', 'Ribs'), 'stern': ('#9fd6cf', 'Sternum ও costal cartilage'), 'vert': ('#d9d0bd', 'Vertebrae'), 'lig': ('#f1e7c8', 'Arcuate ligaments (স্কিম্যাটিক)'), 'ntr': ('#ffe08a', 'Phrenic ও intercostal nerve (স্কিম্যাটিক)'), 'heart': ('#c97a6d', 'Heart'), 'neck': ('#4a78e0', 'Neck ও mediastinum-এর vessels, scalenus')})
s = sec('s-sum', '''  <h2>এক নজরে</h2>
  <table class="cmp"><thead><tr><th></th><th>তথ্য</th></tr></thead><tbody>
   <tr><td>Origin</td><td>Sternal (xiphoid), costal (নিচের ছয় rib ও cartilage), vertebral: right crus L1–L3, left crus L1–L2, medial ও lateral arcuate ligament</td></tr>
   <tr><td>Insertion</td><td>Central tendon (trefoil: median, right, left leaflet)</td></tr>
   <tr><td>Vena caval opening</td><td>T8/T9 disc, ২.৫ সেমি ডানে, central tendon-এ</td></tr>
   <tr><td>Oesophageal opening</td><td>T10, ১.২৫ সেমি বাঁয়ে, muscular (right crus)</td></tr>
   <tr><td>Aortic opening</td><td>T12-এর নিচের কিনারা, সামান্য বাঁয়ে, diaphragm-এর পেছনে</td></tr>
   <tr><td>Nerve</td><td>Motor: phrenic (C3–C5); sensory: central phrenic, peripheral নিচের ৬–৭ intercostal</td></tr>
   <tr><td>Movement</td><td>শান্ত শ্বাসে ~১.৫ সেমি, গভীরে ৬–১০ সেমি; area ~২৭০ বর্গ সেমি → ৫০০ ml tidal air-এর ~৪০০ ml</td></tr>
  </tbody></table><p class="ref">Datta I, পৃ. 146–149</p>''', '''  <h2>Blood supply, action</h2>
  <ul>
   <li><b>Artery:</b> musculo-phrenic ও pericardiaco-phrenic (internal thoracic-এর শাখা), নিচের ৫–৬টা posterior intercostal, superior phrenic (descending thoracic aorta-র শেষ শাখা), inferior phrenic (abdominal aorta-র প্রথম শাখা)। Vein artery-র সাথে। (পৃ. 148)</li>
   <li><b>Thorax-এ:</b> প্রধান inspiratory muscle। সংকোচনে lower rib স্থির থাকে, vault নামে, vertical diameter বাড়ে; abdominal wall যতক্ষণ ফোলে। তারপর central tendon স্থির হয়ে lower rib ওঠায়: antero-posterior ও transverse diameter বাড়ে। (পৃ. 148–149)</li>
   <li><b>Abdomen-এ:</b> intra-abdominal pressure বাড়ায়: vomiting, micturition, defaecation-এর আগে। (পৃ. 148)</li>
   <li><b>Opening-এ:</b> inspiration-এ vena caval opening বড় হয়, oesophageal সরু হয়, aortic বদলায় না। (পৃ. 148)</li>
   <li><b>Posture:</b> চিত হয়ে শুলে (পায়ের দিক উঁচু) সবচেয়ে ভালো কাজ করে, আলগা পেটে বসে সবচেয়ে কম। কাত হয়ে শুলে নিচের অর্ধেক বেশি ওপরে ওঠে আর নিচের lung বেশি নড়ে: অসুস্থ lung-এর পাশে কাত হয়ে না শোয়াই ভালো। (পৃ. 149)</li>
  </ul>''')
s += sec('s-dev', '''  <h2>Development</h2>
  <ul>
   <li><b>Septum transversum:</b> antero-median অংশ, central tendon, vena caval ও oesophageal opening। Head fold-এ C2 থেকে নেমে ২য় মাসের শেষে T12-এর নিচের কিনারায় পৌঁছায়; C3–C5 myotome ঢোকে, তাদের nerve মিলে phrenic nerve। (পৃ. 149)</li>
   <li><b>Dorsal mesentery of oesophagus:</b> oesophageal আর aortic opening-এর মাঝের পেছনের অংশ (crura)। (পৃ. 149)</li>
   <li><b>Body wall:</b> peripheral অংশ। (পৃ. 149)</li>
   <li><b>Pleuro-peritoneal membrane:</b> পেছনের দুই পাশের ফাঁক (pleuro-peritoneal opening) বন্ধ করে; পরে septum transversum থেকে muscle এসে ঢাকে। (পৃ. 149)</li>
  </ul>''', '''  <h2>Diaphragmatic hernia</h2>
  <ul>
   <li><b>Foramen of Morgagni:</b> sternal origin না হলে সামনে; abdominal viscera thorax-এ। (পৃ. 149)</li>
   <li><b>Bochdalek (costo-vertebral trigone):</b> lateral arcuate ligament থেকে origin না হলে পেছনে-পাশে ত্রিকোণ ফাঁক; congenital hernia, সাধারণত বাঁ পাশে। (পৃ. 149)</li>
   <li><b>Hiatus hernia:</b> oesophageal opening দিয়ে stomach-এর অংশ thorax-এ (clinical)।</li>
  </ul>''')
s += sec('s-viva', '''  <h2>Minor opening</h2>
  <ul>
   <li>Space of Larrey (sternal আর 7th cartilage-এর মাঝে): superior epigastric vessels, lymphatics। (পৃ. 148)</li>
   <li>Costal digitation আর transversus abdominis-এর মাঝে: নিচের পাঁচ intercostal vessels ও nerve; 7th–8th cartilage-এর origin-এর মাঝে: musculo-phrenic vessels। (পৃ. 148)</li>
   <li>Lateral arcuate-এর পেছনে: subcostal vessels ও nerve; medial arcuate-এর পেছনে: sympathetic trunk। (পৃ. 148)</li>
   <li>Crus ফুঁড়ে: greater ও lesser splanchnic nerve; right crus কখনো azygos, left crus inferior hemiazygos। Left phrenic left cupola ফোঁড়ে। (পৃ. 148)</li>
  </ul>''', '''  <h2>Viva</h2>
''' + viva([
    ('Diaphragm-এর তিনটা major opening আর লেভেল?', 'Vena caval T8 (central tendon), oesophageal T10 (muscular, right crus), aortic T12 (diaphragm-এর পেছনে, osseo-aponeurotic)।'),
    ('Right crus কেন বড়?', 'Liver-এর মতো ভারী organ ঠেলে নামাতে বেশি কাজ লাগে; L1–L3 থেকে ওঠে, oesophageal opening তৈরি করে।'),
    ('Inspiration-এ তিন opening-এর কী হয়?', 'Vena caval বড় হয়, oesophageal সরু হয়, aortic বদলায় না।'),
    ('Right crus কোন nerve পায়?', 'দুই phrenic-ই; left crus শুধু left phrenic।'),
    ('Diaphragm-এর pain কাঁধে লাগে কেন?', 'Central অংশের sensory phrenic (C3–C5); কাঁধের ত্বকও C4 (supraclavicular nerve): referred pain।'),
]))
page(os.path.join(os.path.dirname(__file__), '..', 'bones', 'diaphragm', 'index.html'), 'Diaphragm 3D অ্যাটলাস',
     'Diaphragm <span style="font-weight:500;opacity:.8">· 3D অ্যাটলাস</span>',
     'Origin অনুযায়ী অংশ, central tendon, তিন opening আর তাদের লেভেল, দুই পৃষ্ঠের সম্পর্ক, nerve supply; স্ক্যান থেকে মাপা।',
     ['parts', 'post', 'open', 'surfT', 'surfA', 'nerve', 'cut', 'quiz'], ['ant', 'post', 'sup', 'inf', 'rlat', 'llat', 'ainf', 'nfront'],
     ['ntr', 'heart', 'neck', 'thor', 'abd', 'kid', 'great', 'muscle', 'wall', 'rib', 'stern', 'vert', 'lig'],
     [('s-sum', 'এক নজরে'), ('s-dev', 'Development ও hernia'), ('s-viva', 'Minor opening ও viva'), ('s-credit', 'সূত্র')], s, start='parts',
     credit=credit('A.K. Datta, <i>Essentials of Human Anatomy</i>, Part I, Abdomen and its Walls: Diaphragm, পৃ. 146–149। নিজের ভাষায় লেখা।',
                   'Diaphragm আর চারপাশের সব structure স্ক্যানের। Central tendon-এর সীমানা আর তিনটা arcuate ligament স্ক্যানে নেই: মাপা বিন্দু ধরে স্কিম্যাটিক।'))
