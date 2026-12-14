"""সব joint-এর নাম, ধরন আর বর্ণনা: এক জায়গায় লেখা, প্রতিটা হাড়ের content.js-এ B.JOINTS হিসেবে বসানো হয়।
ব্যবহার: python tools/joints_text.py
লেখা A.K. Datta, Essentials of Human Anatomy (Superior & Inferior Extremities, অধ্যায় ১৩ "Joints of the upper limb";
Thorax & Abdomen খণ্ডের thorax অংশ) থেকে, নিজের ভাষায়। পৃষ্ঠা = বইয়ের পৃষ্ঠা।
t = নাম, ty = joint-এর ধরন (Datta-র শ্রেণিবিভাগ), d = বর্ণনা, l = তালিকা।"""
import json, os, re

ROOT = os.path.join(os.path.dirname(__file__), '..', 'bones')
BN = str.maketrans('0123456789', '০১২৩৪৫৬৭৮৯')


def DT(p, vol='ul'):
    return f"Datta{' (Thorax)' if vol == 'th' else ''}, পৃ. {str(p).translate(BN)}"


J = {
    # ---------------- shoulder girdle ও upper limb (Datta অধ্যায় ১৩)
    'sc': dict(t='Sterno-clavicular joint', ty='Synovial · saddle type',
               d=f'clavicle-এর sternal end, manubrium-এর clavicular notch আর 1st costal cartilage মিলে। মাঝে fibrocartilage-এর articular disc joint-কে দুই ভাগ করে: উপরে-বাইরে menisco-clavicular, নিচে-ভেতরে menisco-sternal compartment। {DT(107)}',
               l=['Movements: clavicle-এর gliding আর rotation (scapula-র elevation, depression, protraction, retraction-এর সাথে)', 'রেফারেন্স: Datta, Superior & Inferior Extremities খণ্ড']),
    'ac': dict(t='Acromio-clavicular joint', ty='Synovial · plane type',
               d=f'clavicle-এর lateral end আর acromion-এর medial margin-এর ছোট oval facet; দুই তলই fibrocartilage-এ ঢাকা। কখনো অসম্পূর্ণ articular disc থাকে। Dislocation-এ acromion clavicle-এর নিচে চলে যায়। {DT(109)}'),
    'ccl': dict(t='Coraco-clavicular ligament', ty='Fibrous · syndesmosis',
                d=f'joint cavity নেই: conoid আর trapezoid অংশ coracoid process থেকে clavicle-এর lateral third-এ যায়। Scapula-কে clavicle থেকে ঝুলিয়ে রাখে, তাই কাজে fibrous joint। ligament স্ক্যানে নেই; বিন্দুটা দুই হাড়ের সবচেয়ে কাছের জায়গায় মাপা। {DT(109)}'),
    'shoulder': dict(t='Shoulder joint', ty='Synovial · ball-and-socket (multi-axial)',
                     d=f'humerus-এর head আর scapula-র glenoid cavity (glenoidal labrum দিয়ে একটু গভীর)। Head বড়, cavity ছোট ও অগভীর, capsule ঢিলা: নড়াচড়া সবচেয়ে বেশি, কিন্তু dislocation-ও সহজ। {DT(111)}',
                     l=['Movements: flexion-extension, abduction-adduction, medial-lateral rotation, circumduction']),
    'elbow': dict(t='Elbow joint', ty='Synovial · hinge',
                  d=f'humero-ulnar (trochlea ↔ trochlear notch) আর humero-radial (capitulum ↔ radius-এর head) অংশ; superior radio-ulnar joint-এর সাথে একটাই synovial cavity (cubital articulation)। কাজের দিক থেকে hinge: শুধু flexion আর extension। {DT("116–117")}'),
    'pru': dict(t='Superior radio-ulnar joint', ty='Synovial · pivot',
                d=f'radius-এর head-এর articular circumference একটা রিং-এর ভেতরে ঘোরে: রিং-এর ১/৫ ulna-র radial notch, ৪/৫ annular ligament। Pronation আর supination। {DT(119)}'),
    'mru': dict(t='Middle radio-ulnar joint', ty='Fibrous · syndesmosis',
                d=f'interosseous membrane (আর oblique cord) দুই হাড়ের shaft জুড়ে রাখে। Membrane স্ক্যানে নেই; বিন্দুটা shaft-এর মাঝে দুই হাড়ের সবচেয়ে কাছের জায়গায়। {DT("119–120")}'),
    'dru': dict(t='Inferior radio-ulnar joint', ty='Synovial · pivot (uni-axial)',
                d=f'ulna-র head আর radius-এর ulnar notch। নিচে articular disc দুই হাড় জোড়ে এবং এই joint-কে wrist joint থেকে আলাদা রাখে। {DT(120)}'),
    'wrist': dict(t='Wrist (radio-carpal) joint', ty='Synovial · ellipsoid (bi-axial)',
                  d=f'উপরে radius-এর distal surface আর articular disc মিলে ডিম্বাকার socket; নিচে scaphoid, lunate আর triquetral। Ulna সরাসরি অংশ নেয় না। {DT(121)}',
                  l=['Movements: flexion, extension, abduction, adduction, circumduction; axial rotation হয় না']),
    'midcarpal': dict(t='Midcarpal joint', ty='Synovial · plane (S-shaped surface)',
                      d=f'proximal আর distal সারির carpal-এর মাঝে। ভেতরের অংশে capitate-এর head আর hamate বসে scaphoid-lunate-triquetral-এর খাঁজে; বাইরের অংশে scaphoid ↔ trapezium আর trapezoid। Wrist-এর নড়াচড়ার বড় অংশ এখানে হয়। {DT(123)}'),
    'intercarpal': dict(t='Intercarpal joints', ty='Synovial · plane',
                        d=f'একই সারির পাশাপাশি carpal-গুলোর মাঝে; palmar, dorsal আর interosseous ligament দিয়ে বাঁধা। Midcarpal-এর সাথে একটাই cavity, যা CMC 2–5 আর intermetacarpal joint পর্যন্ত যায়। {DT(123)}'),
    'pisotriq': dict(t='Pisiform-triquetral joint', ty='Synovial · plane',
                     d=f'pisiform আর triquetral-এর মাঝের আলাদা ছোট joint; বাকি intercarpal cavity-র সাথে যুক্ত নয়। {DT(123)}'),
    'cmc1': dict(t='Carpometacarpal joint of thumb', ty='Synovial · saddle (sellar)',
                 d=f'trapezium-এর distal surface আর 1st metacarpal-এর base; দুটোই convexo-concave। আলাদা joint cavity। {DT(124)}',
                 l=['Movements: flexion, extension, abduction, adduction, circumduction, rotation আর opposition']),
    'cmc': dict(t='Carpometacarpal joints (2nd–5th)', ty='Synovial · plane',
                d=f'distal সারির carpal আর 2nd–5th metacarpal-এর base; midcarpal-এর সাথে একই common cavity। {DT(123)}'),
    'imc': dict(t='Intermetacarpal joints', ty='Synovial · plane',
                d=f'2nd–5th metacarpal-এর base-গুলোর পাশাপাশি তলে; একই common cavity। {DT(123)}'),
    'mcp': dict(t='Metacarpo-phalangeal joints', ty='Synovial · ellipsoid',
                d=f'metacarpal-এর convex head আর proximal phalanx-এর base। Collateral ligament flexion-এ টানটান, extension-এ ঢিলা। {DT(125)}',
                l=['Movements: flexion, extension, abduction, adduction']),
    'mcp1': dict(t='Metacarpo-phalangeal joint of thumb', ty='Synovial · ellipsoid',
                 d=f'1st metacarpal-এর head আর thumb-এর proximal phalanx-এর base। {DT(125)}'),
    'pip': dict(t='Proximal interphalangeal joints', ty='Synovial · hinge (uni-axial)',
                d=f'proximal আর middle phalanx; capsular, palmar আর collateral ligament; শুধু flexion আর extension। {DT(125)}'),
    'dip': dict(t='Distal interphalangeal joints', ty='Synovial · hinge (uni-axial)',
                d=f'middle আর distal phalanx; শুধু flexion আর extension। {DT(125)}'),
    'ip1': dict(t='Interphalangeal joint of thumb', ty='Synovial · hinge (uni-axial)',
                d=f'thumb-এ একটাই interphalangeal joint (proximal ↔ distal phalanx)। {DT(125)}'),
}

PAGES = {
    'clavicle': ['sc', 'ac', 'ccl'],
    'scapula': ['shoulder', 'ac'],
    'humerus': ['shoulder', 'elbow'],
    'radius': ['elbow', 'pru', 'mru', 'dru', 'wrist'],
    'ulna': ['elbow', 'pru', 'mru', 'dru'],
    'hand': ['wrist', 'midcarpal', 'intercarpal', 'pisotriq', 'cmc1', 'cmc', 'imc', 'mcp1', 'mcp', 'pip', 'dip', 'ip1'],
    'ribs': ['cv', 'ct', 'cch'],
    'thoracic-vertebrae': ['ivd', 'zyg', 'cv', 'ct'],
    'sternum': ['sc', 'sc1', 'csn', 'ms', 'xs'],
    'hipbone': ['hip', 'si', 'symph'],
    'femur': ['hip', 'knee'],
    'patella': ['knee'],
    'tibia': ['knee', 'stf', 'mtf', 'itf', 'ankle'],
    'fibula': ['stf', 'mtf', 'itf', 'ankle'],
    'foot': ['ankle', 'subtalar', 'tcn', 'cc', 'it', 'tmt', 'imt', 'mtp', 'fpip', 'fdip', 'fip1'],
}
LOWER = {  # lower limb (Datta, Superior & Inferior Extremities খণ্ড, অধ্যায় ১৫)
    'hip': dict(t='Hip joint', ty='Synovial · multi-axial ball-and-socket',
                d=f'femur-এর head (গোলকের ২/৩) acetabulum-এর socket-এ; কিনারায় acetabular labrum। Shoulder joint-এর চেয়ে বেশি stable, বিনিময়ে circumduction-এর নড়াচড়া কিছু কম। {DT(138)}; joint-এর পুরো বিবরণ {DT("২২৫–২৩২")}'),
    'si': dict(t='Sacro-iliac joint', ty='Synovial · plane',
               d=f'ilium-এর auricular surface আর sacrum-এর lateral mass। শরীরের ভার trunk থেকে lower limb-এ এখান দিয়ে যায়, তাই নড়াচড়া কমিয়ে stability বাড়ানো: শক্ত ligament (interosseous sacro-iliac সবচেয়ে শক্তগুলোর একটি)। {DT(134)}'),
    'symph': dict(t='Pubic symphysis', ty='Secondary cartilaginous',
                  d=f'দুই pubis-এর symphysial surface (hyaline cartilage) মাঝে fibro-cartilaginous interpubic disc। femur-এর head-এর ভেতরমুখী ধাক্কা শোষণ করে (shock-absorber)। {DT(137)}'),
    'knee': dict(t='Knee joint', ty='Synovial · condylar, modified hinge (compound)',
                 d=f'femur আর tibia-র condyle আর patella-র পেছনের পৃষ্ঠ; তিন primitive অংশ: femoro-patellar আর medial ও lateral condylar (meniscus দিয়ে অসম্পূর্ণভাবে ভাগ)। Modified hinge, কারণ (১) আড়াআড়ি অক্ষ সোজা করার সময় সামনে, ভাঁজে পেছনে সরে; (২) flexion-extension-এর সাথে conjunct rotation হয়। fibula অংশ নেয় না। {DT(232)}'),
    'stf': dict(t='Superior tibio-fibular joint', ty='Synovial · plane',
                d=f'tibia-র lateral condyle-এর পেছনে-বাইরের facet আর fibula-র head-এর facet। পায়ের dorsiflexion-এ fibula একটু উপরে পিছলে যায়। {DT(243)}'),
    'mtf': dict(t='Middle tibio-fibular joint', ty='Fibrous (interosseous membrane)',
                d=f'crural interosseous membrane দুই হাড়ের interosseous border জোড়ে; বেশিরভাগ fibre নিচে-বাইরে যায়। উপরের মুক্ত কিনারার উপর দিয়ে anterior tibial vessels সামনে যায়। membrane স্ক্যানে আছে, বিন্দুটা দুই হাড়ের মাঝখানে। {DT(243)}'),
    'itf': dict(t='Inferior tibio-fibular joint', ty='Fibrous · syndesmosis',
                d=f'tibia-র fibular notch আর fibula-র নিচের রুক্ষ ত্রিকোণ পৃষ্ঠ interosseous tibio-fibular ligament দিয়ে জোড়া; ankle-এর mortice শক্ত রাখে। {DT(243)}'),
    'ankle': dict(t='Ankle (talo-crural) joint', ty='Synovial · uni-axial, modified hinge',
                  d=f'উপরে tibia-র নিচের articular পৃষ্ঠ, medial malleolus আর fibula-র lateral malleolus মিলে tibio-fibular mortise; নিচে talus-এর body। অক্ষ আড়াআড়ি কিন্তু বাইরের দিকে একটু নিচে হেলানো, তাই modified hinge। Lateral malleolus-এর ডগা medial-এর চেয়ে নিচে। {DT("243–244")}'),
    'subtalar': dict(t='Subtalar (posterior talo-calcanean) joint', ty='Synovial · modified multi-axial',
                     d=f'talus-এর body-র নিচের তির্যক অবতল facet আর calcaneus-এর উপরের পৃষ্ঠের মাঝের ১/৩-এর উত্তল facet। Ligament: capsular, medial ও lateral talo-calcanean, interosseous talo-calcanean (sinus tarsi ভরে, eversion-এ টানটান) আর cervical (inversion-এ টানটান)। Inversion-eversion-এর বড় অংশ এখানে। {DT("২৪৮–২৪৯")}'),
    'tcn': dict(t='Talo-calcaneo-navicular joint', ty='Synovial · restricted ball-and-socket',
                d=f'Ball: talus-এর head; socket: navicular-এর অবতল পেছনের পৃষ্ঠ, spring (plantar calcaneo-navicular) ligament-এর উপরের পৃষ্ঠ আর sustentaculum tali-র দুই facet। Calcaneo-cuboid-এর সাথে মিলে mid-tarsal (transverse tarsal) joint; দুটোর গহ্বর আলাদা, bifurcated ligament দিয়ে যুক্ত। Spring ligament talus-এর head নিচে নামতে দেয় না; tibialis posterior নিচ থেকে ধরে রাখে। {DT("২৪৭–২৪৮")}'),
    'cc': dict(t='Calcaneo-cuboid joint', ty='Synovial · saddle (sellar)',
               d=f'calcaneus-এর সামনের আর cuboid-এর পেছনের পৃষ্ঠ, দুটোই অবতল-উত্তল। Ligament: capsule (dorsal calcaneo-cuboid), bifurcated-এর calcaneo-cuboid অংশ, short আর long plantar ligament। Mid-tarsal joint-এর বাইরের অংশ। {DT("২৪৮")}'),
    'it': dict(t='Intertarsal joints (cuneo-navicular, intercuneiform, cuneo-cuboid)', ty='Synovial · plane',
               d=f'পাশাপাশি cuneiform আর lateral cuneiform-cuboid-এর মাঝে plane synovial joint। Cuneo-navicular, cuneo-cuboid, intercuneiform আর ২য়-৩য় metatarsal-এর base একটা সাধারণ গহ্বরে। {DT("২৪৭")}'),
    'tmt': dict(t='Tarso-metatarsal joints', ty='Synovial · plane',
                d=f'পাঁচটা জোড়া কিন্তু তিন গহ্বর: ১ম (medial cuneiform–১ম metatarsal) আলাদা, ২য় আর ৩য় একসাথে, ৪র্থ আর ৫ম (cuboid) একসাথে। Dorsal, plantar আর interosseous cuneo-metatarsal ligament। সামান্য gliding। {DT("২৪৭")}'),
    'imt': dict(t='Intermetatarsal joints', ty='Synovial · plane',
                d=f'২য়, ৩য়, ৪র্থ metatarsal-এর base-এর মুখোমুখি পৃষ্ঠ; tarso-metatarsal-এর সাধারণ গহ্বরের অংশ। {DT("২৪৭")}'),
    'mtp': dict(t='Metatarso-phalangeal joints', ty='Synovial · ellipsoid',
                d=f'metatarsal-এর উত্তল head (plantar দিকে বেশি) আর proximal phalanx-এর অবতল base। Capsular, collateral, plantar আর deep transverse metatarsal ligament। Dorsiflexion (৫০°–৬০°) plantar flexion-এর (৩০°–৪০°) চেয়ে বেশি, হাঁটতে সুবিধা; abduction-adduction ২য় আঙুলের অক্ষ থেকে। ১ম জোড়ার নিচে দুই sesamoid। {DT("২৪৭")}'),
    'fpip': dict(t='Proximal interphalangeal joints (toes)', ty='Synovial · hinge',
                 d=f'Capsule আর collateral ligament; শুধু dorsiflexion আর plantar flexion। Proximal জোড়ায় নড়াচড়া বেশি। {DT("২৪৭")}'),
    'fdip': dict(t='Distal interphalangeal joints (toes)', ty='Synovial · hinge',
                 d=f'Proximal-এর মতো hinge, নড়াচড়া কম। {DT("২৪৭")}'),
    'fip1': dict(t='Interphalangeal joint of great toe', ty='Synovial · hinge',
                 d=f'বুড়ো আঙুলে একটাই interphalangeal joint। {DT("২৪৭, ১৫৫")}'),
}
EXTRA = {  # thorax (Datta-র Thorax & Abdomen খণ্ড)
    'cv': dict(t='Joint of head of rib (costo-vertebral)', ty='Synovial · plane',
               d=f'typical rib-এর head-এর দুই facet: নিচেরটা নিজের নম্বরের vertebra-র body-র সাথে, উপরেরটা ঠিক উপরের vertebra-র সাথে; মাঝের crest intra-articular ligament দিয়ে intervertebral disc-এর সাথে বাঁধা। চারপাশে capsule, সামনে radiate ligament। 1st, 10th, 11th, 12th rib-এর head শুধু নিজের vertebra-র সাথে জোড়ে। {DT(16)}'),
    'ct': dict(t='Costo-transverse joint', ty='Synovial · plane',
               d=f'tubercle-এর articular অংশ নিজের নম্বরের vertebra-র transverse process-এর costal facet-এর সাথে। উপরের ছয়টায় তল বাঁকা, তাই rotation (pump-handle); ৮ম–১০ম-এ তল সমান, তাই gliding (bucket-handle)। 11th আর 12th rib-এ এই joint নেই। {DT("13, 17")}'),
    'cch': dict(t='Costo-chondral junction', ty='Primary cartilaginous',
                d=f'rib-এর sternal end-এর অবতল খাঁজে নিজের costal cartilage বসে; hyaline cartilage দিয়ে সরাসরি জোড়া, নড়াচড়া হয় না। {DT(16)}'),
    'sc1': dict(t='First chondro-sternal joint', ty='Primary cartilaginous',
                d=f'1st costal cartilage আর manubrium-এর lateral border-এর খাঁজ; সাধারণত ২৫ বছরের পরে হাড়ে বদলে যায়। {DT(14)}'),
    'csn': dict(t='Chondro-sternal joints (2nd–7th)', ty='Synovial',
                d=f'2nd costal cartilage sternal angle-এ manubrium আর body-র দুই demifacet-এ বসে; 3rd–6th body-র পাশে; 7th body আর xiphoid-এর demifacet-এ। 1st ছাড়া সব chondro-sternal joint synovial। {DT(14)}'),
    'ms': dict(t='Manubrio-sternal joint', ty='Secondary cartilaginous',
               d=f'manubrium-এর নিচের border আর body-র উপরের প্রান্ত; সামনে sternal angle (of Louis), T4-এর নিচের border-এর লেভেলে। শ্বাসে hinge-এর মতো নড়ে (pump-handle); ৬০ বছরের পরে হাড়ে বদলে যেতে পারে। {DT("11, 14")}'),
    'xs': dict(t='Xiphi-sternal joint', ty='Primary cartilaginous',
               d=f'body-র নিচের প্রান্ত আর xiphoid process; ৪০ বছরের পরে সাধারণত হাড়ে বদলে যায়। {DT(11)}'),
    'ivd': dict(t='Intervertebral disc joint', ty='Secondary cartilaginous',
                d=f'পাশাপাশি দুই vertebra-র body intervertebral disc দিয়ে জোড়া; body-র উপর-নিচের তল hyaline cartilage-এর পাতে ঢাকা। Body দিয়ে শরীরের ভার নিচে যায়। {DT(121)}'),
    'zyg': dict(t='Zygapophyseal (facet) joints', ty='Synovial · plane',
                d=f'উপরের vertebra-র inferior articular process আর নিচেরটার superior articular process। Thoracic-এ superior facet পেছনে (একটু বাইরে-উপরে), inferior facet সামনে মুখ করা। {DT("12, 121")}'),
}


def inject(page, keys):
    p = os.path.join(ROOT, page, 'content.js')
    s = open(p, encoding='utf-8').read()
    js = '/*JOINTS*/B.JOINTS=' + json.dumps({k: (J | EXTRA | LOWER)[k] for k in keys}, ensure_ascii=False, separators=(',', ':')) + ';/*/JOINTS*/\n'
    s = re.sub(r'/\*JOINTS\*/.*?/\*/JOINTS\*/\n', '', s, flags=re.S)
    if 'window.BONE=B;' in s:
        i = s.index('window.BONE=B;')
        s = s[:i] + js + s[i:]
    else:   # sternum: window.BONE={...}; — শেষের } এর আগে যোগ
        i = s.rstrip().rindex('}')
        s = s[:i] + js.replace('B.JOINTS=', 'window.BONE.JOINTS=') + s[i:]
    open(p, 'w', encoding='utf-8').write(s)
    print(page, len(keys))


if __name__ == '__main__':
    for page, keys in PAGES.items():
        inject(page, keys)
