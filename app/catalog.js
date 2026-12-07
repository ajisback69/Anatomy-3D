/* অ্যাপের তালিকা: system আর প্রতিটা organ পেজ। id = dist/<id>/ ফোল্ডার (tools/make_app.py সেগুলো অ্যাপের পাশে বসায়)।
   g = system-এর ভেতরের ভাগ (ট্যাবে দেখায়), dot = organ-এর রং, sub = এক লাইনে কী আছে। */
window.CATALOG = {
  systems: [
    { id: 'thorax', t: 'Thorax', vol: 'Datta খণ্ড ১', icon: 'thorax', bg: '#3a1d1a', fg: '#fff1ec', sub: '#e8b3a6', stroke: '#ff7a59', groups: [['bone', 'Bone'], ['viscera', 'Viscera']] },
    { id: 'abdomen', t: 'Abdomen ও pelvis', vol: 'Datta খণ্ড ১', icon: 'abdomen', bg: '#15302a', fg: '#eafff8', sub: '#94d6c3', stroke: '#5fd3b5', groups: [['gi', 'GI tract'], ['uri', 'Urinary'], ['gen', 'Genital'], ['peri', 'Peritoneum']] },
    { id: 'upper', t: 'Upper limb', vol: 'Datta খণ্ড ২', icon: 'limb', bg: '#2c2615', fg: '#fff7de', sub: '#d6c38f', stroke: '#e9c46a', groups: [] },
    { id: 'lower', t: 'Lower limb', vol: 'Datta খণ্ড ২', icon: 'limb', bg: '#1c2433', fg: '#eef4ff', sub: '#a9bddc', stroke: '#7aa6d6', groups: [] },
    { id: 'embryo', t: 'Embryology', vol: 'Langman 14th', icon: 'embryo', bg: '#221d38', fg: '#f3f0ff', sub: '#b7acf0', stroke: '#a594ff', groups: [] }
  ],
  organs: [
    { id: 'sternum', t: 'Sternum', s: 'thorax', g: 'bone', sub: 'Manubrium, body, xiphoid, sternal angle', dot: '#ece4d4' },
    { id: 'ribs', t: 'Ribs', s: 'thorax', g: 'bone', sub: '1st, 2nd, typical, 10th, 11th, 12th', dot: '#e8dfc9' },
    { id: 'thoracic-vertebrae', t: 'Thoracic vertebrae', s: 'thorax', g: 'bone', sub: 'Typical আর বিশেষ কশেরুকা, "কোনটা?" ট্রেনার', dot: '#d8cbb0' },
    { id: 'heart', t: 'Heart', s: 'thorax', g: 'viscera', sub: 'Chamber, valve, coronary, conducting', dot: '#e63946' },
    { id: 'lungs', t: 'Lungs ও pleura', s: 'thorax', g: 'viscera', sub: 'Lobe, impression, segment, surface marking', dot: '#f4a3a8' },
    { id: 'trachea', t: 'Trachea ও bronchi', s: 'thorax', g: 'viscera', sub: 'Carina, principal bronchus, segment', dot: '#9cc5a1' },
    { id: 'oesophagus', t: 'Oesophagus', s: 'thorax', g: 'viscera', sub: 'তিন অংশ, constriction, relation', dot: '#e5989b' },
    { id: 'diaphragm', t: 'Diaphragm', s: 'thorax', g: 'viscera', sub: 'Origin, opening, phrenic nerve-এর পথ', dot: '#8e2a23' },
    { id: 'peritoneum', t: 'Peritoneum', s: 'abdomen', g: 'peri', sub: 'Lesser sac, fold, section-এ রেখা', dot: '#9d4edd' },
    { id: 'stomach', t: 'Stomach', s: 'abdomen', g: 'gi', sub: 'Curvature, bed, artery, lymph', dot: '#e5989b' },
    { id: 'duodenum', t: 'Duodenum', s: 'abdomen', g: 'gi', sub: 'চার অংশ, papilla, arch', dot: '#f4a261' },
    { id: 'smallgut', t: 'Jejunum ও ileum', s: 'abdomen', g: 'gi', sub: 'Arcade, vasa recta, Meckel', dot: '#f0b7a4' },
    { id: 'colon', t: 'Caecum, appendix ও colon', s: 'abdomen', g: 'gi', sub: 'Taenia, flexure, marginal artery', dot: '#9cc5a1' },
    { id: 'rectum', t: 'Rectum ও anal canal', s: 'abdomen', g: 'gi', sub: 'Houston-এর valve, pectinate line', dot: '#d4877a' },
    { id: 'liver', t: 'Liver', s: 'abdomen', g: 'gi', sub: 'Couinaud segment, porta, bare area', dot: '#a0522d' },
    { id: 'gallbladder', t: 'Gall bladder', s: 'abdomen', g: 'gi', sub: 'Biliary apparatus, Calot-এর ত্রিভুজ', dot: '#6a994e' },
    { id: 'pancreas', t: 'Pancreas', s: 'abdomen', g: 'gi', sub: 'Head থেকে tail, duct', dot: '#e9c46a' },
    { id: 'spleen', t: 'Spleen', s: 'abdomen', g: 'gi', sub: 'Surface, border, segment', dot: '#7b2cbf' },
    { id: 'kidney', t: 'Kidney', s: 'abdomen', g: 'uri', sub: 'Relation, segment, calyx', dot: '#b56576' },
    { id: 'ureter', t: 'Ureter', s: 'abdomen', g: 'uri', sub: 'চার অংশ, তিন constriction', dot: '#ffe5b4' },
    { id: 'bladder', t: 'Urinary bladder', s: 'abdomen', g: 'uri', sub: 'Trigone, ligament, space of Retzius', dot: '#e8b4a0' },
    { id: 'genital-m', t: 'Male genital organs', s: 'abdomen', g: 'gen', sub: 'Testis, prostate-এর zone, scrotum-এর স্তর', dot: '#577590' },
    { id: 'genital-f', t: 'Female genital organs', s: 'abdomen', g: 'gen', sub: 'Uterus, tube, ovary, ligament (স্কিম্যাটিক)', dot: '#ff8fab' },
    { id: 'clavicle', t: 'Clavicle', s: 'upper', sub: 'অংশ, muscle attachment, joint', dot: '#ece4d4' },
    { id: 'scapula', t: 'Scapula', s: 'upper', sub: 'Process, fossa, muscle', dot: '#e8dfc9' },
    { id: 'humerus', t: 'Humerus', s: 'upper', sub: 'দুই প্রান্ত, groove, nerve-এর সম্পর্ক', dot: '#d8cbb0' },
    { id: 'radius', t: 'Radius', s: 'upper', sub: 'Head, tuberosity, styloid', dot: '#ece4d4' },
    { id: 'ulna', t: 'Ulna', s: 'upper', sub: 'Olecranon, coronoid, notch', dot: '#e8dfc9' },
    { id: 'hand', t: 'Hand bones', s: 'upper', sub: '২৭টা হাড়, carpal চেনার ট্রেনার', dot: '#d8cbb0' },
    { id: 'hipbone', t: 'Hip bone', s: 'lower', sub: 'Ilium, ischium, pubis, acetabulum', dot: '#ece4d4' },
    { id: 'femur', t: 'Femur', s: 'lower', sub: 'Head, neck, trochanter, condyle', dot: '#e8dfc9' },
    { id: 'patella', t: 'Patella', s: 'lower', sub: 'Facet, quadriceps-এর attachment', dot: '#d8cbb0' },
    { id: 'tibia', t: 'Tibia', s: 'lower', sub: 'Condyle, intercondylar area, malleolus', dot: '#ece4d4' },
    { id: 'fibula', t: 'Fibula', s: 'lower', sub: 'Head, neck, lateral malleolus', dot: '#e8dfc9' },
    { id: 'foot', t: 'Foot bones', s: 'lower', sub: '২৬টা হাড়, tarsal চেনার ট্রেনার', dot: '#d8cbb0' },
    { id: 'embryo-w1', t: 'সপ্তাহ ১', s: 'embryo', sub: 'Ovulation থেকে implantation, ১৫ ধাপ', dot: '#5c7cfa' }
  ]
};
