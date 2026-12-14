"""Lower limb-এর হাড়ের পেজ (index.html) তৈরি। ব্যবহার: python tools/pages_lower.py [bone ...]
লেখা: A.K. Datta, Essentials of Human Anatomy, Superior & Inferior Extremities, অধ্যায় ১৫ (পৃ. ১৩০–১৫৬), নিজের ভাষায়, পৃষ্ঠা নম্বরসহ।"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from limbpage import page, sec, viva, credit

ROOT = os.path.join(os.path.dirname(__file__), '..', 'bones')
REF = 'A.K. Datta, <i>Essentials of Human Anatomy</i> (Superior &amp; Inferior Extremities), Bones of the Lower Limb with Special Comments'
MESHNOTE = 'অংশ, landmark আর জোড়ার তল মেশ থেকে মাপা। muscle-এর attachment: স্ক্যানের muscle যেখানে হাড় ছোঁয়, বইয়ে বলা এলাকার ভেতরে। nerve আর ছোট রক্তনালী স্ক্যানে নেই, সেগুলো স্কিম্যাটিক।'
ATT_TABLE = '<table class="cmp"><thead><tr><th>muscle</th><th>কোথায়</th></tr></thead><tbody id="tbl-att"></tbody></table>'


def hipbone():
    s = sec('s-gen', '''  <h2>hip bone: সাধারণ কথা</h2>
  <ul>
   <li>Innominate bone; মাঝখানটা সরু (বাইরে acetabulum), উপরে-নিচে চওড়া। Acetabulum-এর নিচে-সামনে obturator foramen।</li>
   <li><b>তিন অংশ:</b> dorsal অংশ <b>ilium</b>, ventral দুই অংশ <b>ischium</b> আর <b>pubis</b>। তিনটা acetabulum-এ মেলে; শুরুতে Y আকারের triradiate cartilage আলাদা রাখে।</li>
   <li>Acetabulum-এ femur-এর head: hip joint; shoulder-এর চেয়ে বেশি stable, বিনিময়ে circumduction কিছুটা কম।</li>
   <li>দুই hip bone মিলে pelvic girdle।</li>
  </ul>
  <p class="ref">Datta, পৃ. ১৩০</p>''', '''  <h2>শরীরে যেভাবে রাখবেন (ডান না বাম)</h2>
  <ul>
   <li>ASIS আর symphysis pubis-এর উপরের প্রান্ত একই coronal তলে।</li>
   <li>Symphysial পৃষ্ঠ নিচে-সামনে-ভেতরে মুখ করা।</li>
   <li>Acetabulum নিচে-সামনে-বাইরে মুখ করা।</li>
   <li>Ischial tuberosity সবচেয়ে নিচে।</li>
   <li>Iliac tubercle আর tuberosity-র নিচের বিন্দুর খাড়া রেখা acetabulum-এর কেন্দ্র দিয়ে যায়।</li>
   <li>বসলে ASIS একটু পেছনে হেলে; তখন ওই খাড়া রেখা ASIS দিয়ে যায়।</li>
  </ul>
  <p class="ref">Datta, পৃ. ১৩৮</p>
  <p class="note">"ডান না বাম" মোডে আসল ডান আর বাম হাড় এলোমেলো ঘুরিয়ে দেখায়; উত্তরের পর ওই পাশের sacrum আর femur-সহ।</p>''')
    s += sec('s-feat', '''  <h2>ilium</h2>
  <ul>
   <li><b>Iliac crest:</b> ASIS থেকে PSIS, উপরে উত্তল। সামনের ২/৩ ventral অংশ (বাইরে উত্তল; outer lip, intermediate area, inner lip), পেছনের ১/৩ dorsal অংশ। <b>Tubercle</b> outer lip-এ ASIS থেকে ~৫ সেমি পেছনে।</li>
   <li>Ventral অংশে বাইরে থেকে ভেতরে: fascia lata (ilio-tibial tract), TFL, external oblique (সামনের ২/৩, পেছনে latissimus dorsi-র সাথে lumbar triangle-এর ফাঁক), internal oblique, transversus (সামনের ২/৩) ও quadratus lumborum (পেছনের ১/৩), fascia transversalis, fascia iliaca।</li>
   <li>Dorsal অংশ: বাইরে gluteus maximus, ভেতরে erector spinae, মাঝের ridge-এ thoraco-lumbar fascia।</li>
   <li><b>Supra-cristal plane:</b> দুই চূড়া (মাঝের একটু পেছনে) যোগ করলে L4-এর spine-এর নিচের border।</li>
   <li>Crest পার হয় (সামনে থেকে পেছনে): subcostal আর ilio-hypogastric nerve-এর lateral cutaneous শাখা, উপরের তিন lumbar nerve-এর dorsal rami-র lateral শাখা।</li>
   <li><b>Anterior border:</b> ASIS, তার নিচে খাঁজ (lateral femoral cutaneous nerve), AIIS (rectus femoris-এর straight head, ilio-femoral ligament)।</li>
   <li><b>Posterior border:</b> PSIS থেকে PIIS (sacro-tuberous ligament), তারপর greater sciatic notch।</li>
   <li><b>Medial border:</b> পেছনের ১/৩ খসখসে (ligament), মাঝের ১/৩ auricular surface-এর কিনারা, সামনের ১/৩ <b>arcuate line</b>।</li>
   <li><b>Iliac fossa:</b> উপরের ২/৩-এ iliacus; fascia iliaca-র নিচে iliacus আর psoas-এর মাঝে femoral nerve।</li>
   <li><b>Sacro-pelvic পৃষ্ঠ:</b> auricular surface (sacro-iliac joint), পেছনে iliac tuberosity, সামনে pre-auricular sulcus।</li>
   <li><b>Gluteal পৃষ্ঠ:</b> তিন gluteal line (posterior, anterior, inferior) চার এলাকা: maximus, medius, minimus, rectus femoris-এর reflected head।</li>
  </ul>
  <p class="ref">Datta, পৃ. ১৩০–১৩৫</p>''', '''  <h2>ischium ও pubis</h2>
  <ul>
   <li><b>Ischium-এর body:</b> anterior border (obturator membrane), lateral border (ischio-femoral ligament, obturator externus-এর tendon), posterior border-এ <b>ischial spine</b> (উপরে greater, নিচে lesser sciatic notch)।</li>
   <li><b>Ischial tuberosity:</b> transverse ridge-এর উপরে semimembranosus (উপরে-বাইরে) আর semitendinosus + biceps (নিচে-ভেতরে); নিচে বাইরে adductor magnus, ভেতরে বসার ভার।</li>
   <li><b>Pelvic পৃষ্ঠ:</b> obturator internus; muscle আর fascia ischio-rectal fossa-র বাইরের দেয়াল, fascia ভাগ হয়ে pudendal canal (Alcock)।</li>
   <li><b>Ischio-pubic ramus:</b> ৭–৮ বছরে জোড়া লাগে। বাইরে gracilis, adductor brevis, adductor magnus, obturator externus; ভেতরে perineum-এর গঠন।</li>
   <li><b>Pubis-এর body:</b> সামনে adductor longus (গোল tendon), gracilis, adductor brevis, obturator externus; পেছনে levator ani আর obturator internus; ভেতরে symphysial পৃষ্ঠ।</li>
   <li><b>Pubic crest</b> আর <b>pubic tubercle</b>: inguinal ligament-এর ভেতরের প্রান্ত, conjoint tendon ইত্যাদি।</li>
   <li><b>Superior ramus:</b> obturator crest (সামনে), pecten pubis (পেছনে), নিচে obturator groove।</li>
   <li><b>Obturator foramen:</b> পুরুষে ডিম্বাকার ও বড়, মহিলায় ত্রিকোণ ও ছোট।</li>
   <li><b>Acetabulum:</b> lunate surface (কিনারায় labrum), নিচে acetabular notch (transverse acetabular ligament), মেঝে acetabular fossa (চর্বি)।</li>
  </ul>
  <p class="ref">Datta, পৃ. ১৩৫–১৩৮</p>''')
    s += sec('s-att', '''  <h2>muscle-এর attachment</h2>
  ''' + ATT_TABLE + '''
  <p class="note">"muscle" মোডে রঙিন জায়গায় ট্যাপ করুন। স্ক্যানে sacro-tuberous, sacro-spinous ligament আর obturator membrane নেই।</p>''', '''  <h2>বিশেষ কথা</h2>
  <ol>
   <li>Ilium-এর muscle (gluteal আর TFL) limb plexus-এর dorsal division থেকে nerve পায়: maximus inferior gluteal, বাকিরা superior gluteal।</li>
   <li>Pubis আর ischium-এর muscle ventral division থেকে: adductor-রা obturator, hamstring sciatic-এর tibial অংশ।</li>
   <li><b>Line of buttress:</b> দাঁড়ালে ভার sacro-iliac joint থেকে arcuate line ধরে acetabulum-এ; বসলে auricular surface থেকে খাড়া নিচে ischial tuberosity-তে। এই দুই রেখায় হাড় মোটা।</li>
   <li>Greater sciatic foramen দিয়ে piriformis; উপরে superior gluteal vessels ও nerve, নিচে আটটা গঠন।</li>
  </ol>
  <p class="ref">Datta, পৃ. ১৩২, ১৩৮</p>''')
    s += sec('s-oss', '''  <h2>ossification</h2>
  <ul>
   <li><b>তিন primary centre:</b> ilium গর্ভের ২য় মাসে, ischium-এর body ৪র্থ মাসে, pubis-এর body ৪র্থ–৫ম মাসে। জন্মের সময় বাকিটা cartilage।</li>
   <li>৭–৮ বছরে ischio-pubic ramus হাড় হয়।</li>
   <li><b>Secondary:</b> বয়ঃসন্ধিতে iliac crest (২টা), triradiate cartilage (২টা), ischial tuberosity, AIIS আর symphysial পৃষ্ঠে।</li>
   <li>পুরো হাড় জোড়া লাগে ১৫ থেকে ২৫ বছরের মধ্যে।</li>
  </ul>
  <p class="ref">Datta, পৃ. ১৩৮</p>''', '''  <h2>clinical</h2>
  <ul>
   <li><b>Pubic tubercle:</b> inguinal hernia এর উপরে-ভেতরে, femoral hernia নিচে-বাইরে।</li>
   <li><b>Meralgia paraesthetica:</b> lateral femoral cutaneous nerve ASIS-এর পাশে inguinal ligament-এর fibrous সুড়ঙ্গে চাপ খেলে thigh-এর বাইরে ব্যথা।</li>
   <li>Pre-auricular sulcus সন্তান প্রসব করা মহিলায় বেশি স্পষ্ট।</li>
   <li>দুই PSIS-এর রেখা S2: subarachnoid space-এর নিচের শেষ।</li>
  </ul>
  <p class="ref">Datta, পৃ. ১৩১, ১৩৪, ১৩৭, ১৫৮</p>''')
    s += sec('s-viva', '<h2>ভাইভায় যা জিজ্ঞেস করে</h2>\n' + viva([
        ('Hip bone-এর অংশ কী কী, acetabulum-এ কে কতটুকু?', 'Ilium (উপরের ~২/৫), ischium (নিচের ~২/৫), pubis (সামনের ~১/৫)। (পৃ. ১৩১)'),
        ('Greater sciatic foramen দিয়ে piriformis-এর নিচে কী কী বেরোয়?', 'বাইরে থেকে ভেতরে: sciatic nerve, nerve to quadratus femoris, posterior femoral cutaneous nerve, inferior gluteal nerve, inferior gluteal vessels, nerve to obturator internus, internal pudendal vessels, pudendal nerve; ভেতরের তিনটা spine ঘুরে lesser foramen-এ। (পৃ. ১৩২)'),
        ('Ischial tuberosity-তে কী কী লাগে?', 'উপরের অংশে semimembranosus (উপরে-বাইরে), semitendinosus + biceps long head (নিচে-ভেতরে); নিচের বাইরে adductor magnus; quadratus femoris lateral border-এ; ভেতরের কিনারায় sacro-tuberous ligament। (পৃ. ১৩৫)'),
        ('Linea terminalis কী দিয়ে তৈরি?', 'Arcuate line, pecten pubis আর pubic crest; pelvic inlet-এর পাশের সীমা। (পৃ. ১৩২)'),
        ('Supra-cristal plane কোথায়?', 'দুই iliac crest-এর চূড়ার রেখা; L4-এর spine-এর নিচের border। (পৃ. ১৩১)'),
        ('Anatomical position-এ কীভাবে রাখবেন?', 'ASIS আর symphysis-এর উপরের প্রান্ত একই coronal তলে, acetabulum নিচে-সামনে-বাইরে, ischial tuberosity সবচেয়ে নিচে। (পৃ. ১৩৮)'),
        ('Obturator canal দিয়ে কী যায়?', 'উপর থেকে নিচে obturator nerve, artery আর vein। (পৃ. ১৩৭)'),
        ('Pubic symphysis কোন ধরনের joint?', 'Secondary cartilaginous; femur-এর head-এর ভেতরমুখী ধাক্কা শোষণ করে। (পৃ. ১৩৭)'),
    ]))
    page(os.path.join(ROOT, 'hipbone', 'index.html'), 'Hip bone 3D অ্যাটলাস', 'hip bone <span style="font-weight:500;opacity:.8">· Os coxae</span>',
         'আসল মানুষের স্ক্যান থেকে নেওয়া ডান hip bone, সাথে আসল sacrum, femur আর muscle। ঘুরিয়ে দেখুন, মার্কে ট্যাপ করুন। লেখা A.K. Datta অনুযায়ী।',
         ['parts', 'lm', 'att', 'rel', 'joint', 'side', 'quiz'], ['lat', 'med', 'ant', 'post', 'sup', 'inf'], ['muscle', 'nerve', 'artery', 'vert', 'organ'],
         [('s-gen', 'সাধারণ'), ('s-feat', 'ফিচার'), ('s-att', 'attachment'), ('s-oss', 'ossification'), ('s-viva', 'ভাইভা'), ('s-credit', 'সূত্র')], s,
         credit=credit(REF + ', পৃ. ১৩০–১৩৮।', MESHNOTE))


def femur():
    s = sec('s-gen', '''  <h2>femur: সাধারণ কথা</h2>
  <ul>
   <li>শরীরের সবচেয়ে লম্বা হাড়; গড় পুরুষে প্রায় ৪৫ সেমি, উচ্চতার প্রায় ১/৪।</li>
   <li>Shaft muscle-এ ঢাকা আর তির্যক: দুই femur উপরে pelvis দিয়ে দূরে, হাঁটুতে কাছে।</li>
   <li>উপরের প্রান্ত (head, neck, দুই trochanter, intertrochanteric line ও crest), shaft আর নিচের প্রান্ত (দুই condyle)।</li>
   <li><b>Neck-shaft angle:</b> প্রাপ্তবয়স্কে প্রায় ১২৫°, শিশুতে প্রায় ১৬০°।</li>
   <li>Greater trochanter-এর ডগা, head-এর কেন্দ্র আর pubic tubercle একই অনুভূমিক তলে।</li>
  </ul>
  <p class="ref">Datta, পৃ. ১৩৮–১৩৯</p>''', '''  <h2>শরীরে যেভাবে রাখবেন (ডান না বাম)</h2>
  <ul>
   <li>Head উপরে, ভেতরে আর একটু সামনে।</li>
   <li>Shaft-এর উত্তল দিক সামনে।</li>
   <li>দুই condyle-এর নিচের পৃষ্ঠ সমতলে রাখলে shaft নিচে-ভেতরে হেলে থাকে।</li>
  </ul>
  <p class="ref">Datta, পৃ. ১৪৪</p>
  <p class="note">"ডান না বাম" মোডে আসল ডান আর বাম হাড় এলোমেলো ঘুরিয়ে দেখায়; উত্তরের পর ওই পাশের hip bone, tibia আর patella-সহ।</p>''')
    s += sec('s-feat', '''  <h2>উপরের প্রান্ত</h2>
  <ul>
   <li><b>Head:</b> গোলকের ২/৩; fovea-য় ligamentum teres।</li>
   <li><b>Neck:</b> প্রায় ৫ সেমি; সামনে retinacular fibre-এর ridge, পেছনে obturator externus-এর খাঁজ (bursa)।</li>
   <li><b>Greater trochanter:</b> anterior পৃষ্ঠে gluteus minimus; lateral পৃষ্ঠের তির্যক ridge-এ gluteus medius; medial পৃষ্ঠে trochanteric fossa (obturator externus) আর তার উপরে-সামনে obturator internus + gemelli; upper border-এ piriformis।</li>
   <li><b>Lesser trochanter:</b> ডগার সামনে psoas major, গোড়ায় iliacus।</li>
   <li><b>Intertrochanteric line:</b> capsular ও ilio-femoral ligament, vastus lateralis আর medialis-এর সবচেয়ে উঁচু origin।</li>
   <li><b>Intertrochanteric crest:</b> মাঝখানে quadrate tubercle (quadratus femoris)।</li>
   <li><b>Hip joint-এর capsule:</b> সামনে intertrochanteric line, পেছনে crest-এর প্রায় ১ সেমি ভেতরে; পেছনে কলারের মতো আঁটসাঁট, ফাঁক দিয়ে synovial membrane বেরিয়ে obturator externus-এর bursa।</li>
  </ul>
  <p class="ref">Datta, পৃ. ১৩৯–১৪১</p>
  <h2>shaft</h2>
  <ul>
   <li>তিন পৃষ্ঠ (anterior, medial, lateral) আর তিন border; posterior border মাঝের ১/৩-এ <b>linea aspera</b>। উপরে দুই lip ছড়িয়ে posterior পৃষ্ঠ (medial lip spiral line-এ, lateral lip gluteal tuberosity-তে), নিচে popliteal পৃষ্ঠ।</li>
   <li><b>Vastus intermedius:</b> anterior ও lateral পৃষ্ঠের উপরের ৩/৪; নিচে articularis genu।</li>
   <li><b>Vastus medialis</b> আর <b>lateralis</b>: রেখার মতো origin; medial পৃষ্ঠ শুধু ঢাকা।</li>
   <li><b>Linea aspera</b> (ভেতর থেকে বাইরে): vastus medialis, medial septum, adductor brevis (উপরে) / longus (নিচে), adductor magnus, posterior septum, biceps-এর short head, lateral septum, vastus lateralis।</li>
   <li><b>Popliteal পৃষ্ঠ:</b> popliteal vessels; নিচে-ভেতরে gastrocnemius-এর medial head, নিচে-বাইরে plantaris।</li>
  </ul>
  <p class="ref">Datta, পৃ. ১৪১–১৪২</p>''', '''  <h2>নিচের প্রান্ত</h2>
  <ul>
   <li>দুই condyle, পেছনে intercondylar fossa দিয়ে আলাদা; বাইরের উত্তল পৃষ্ঠের সবচেয়ে উঁচু বিন্দু epicondyle।</li>
   <li><b>V আকারের articular পৃষ্ঠ:</b> মাথায় patellar surface (জিনের মতো, বাইরের অংশ বড় ও উঁচু); বাকিটা tibial surface (meniscus দিয়ে tibia-র সাথে)।</li>
   <li><b>Lateral epicondyle:</b> fibular collateral ligament; নিচে popliteus-এর খাঁজ (capsule-এর ভেতরে); উপরে gastrocnemius-এর lateral head।</li>
   <li><b>Medial epicondyle:</b> tibial collateral ligament; উপরে <b>adductor tubercle</b>।</li>
   <li><b>Intercondylar fossa:</b> lateral দেয়ালে পেছনে-উপরে ACL, medial দেয়ালে সামনে-নিচে PCL।</li>
   <li>Lateral condyle বেশি ভারী কিন্তু কম বেরোনো: বেশি ভার বহন করে।</li>
   <li><b>Knee-র capsule:</b> condyle-এর articular কিনারার ~১ সেমি উপরে; বাইরে popliteus-এর খাঁজের উপরে কিন্তু gastrocnemius-এর গর্তের নিচে; সামনে patellar surface-এর উপরে ফাঁক (suprapatellar bursa)।</li>
  </ul>
  <p class="ref">Datta, পৃ. ১৪৩–১৪৪</p>''')
    s += sec('s-att', '''  <h2>muscle-এর attachment</h2>
  ''' + ATT_TABLE + '''
  <p class="note">"muscle" মোডে রঙিন জায়গায় ট্যাপ করুন। articularis genu স্ক্যানে নেই।</p>''', '''  <h2>বিশেষ কথা</h2>
  <ol>
   <li><b>Trabeculae:</b> head-এর articular পৃষ্ঠ থেকে compression lamellae মাঝের ঘন অংশে মেলে; lesser trochanter থেকে neck-এর উপরের কিনারায় বাঁকানো tension lamellae। <b>Calcar femorale</b>: linea aspera থেকে neck-এর ভেতরে খাড়া পাত। গড় পুরুষের neck হাঁটার সময় প্রায় ৩০০ কেজি সয়; বার্ধক্যে osteoporosis-এ সামান্য আঘাতেই ভাঙে।</li>
   <li>Linea aspera-য় তিন intermuscular septum: thigh তিন compartment (extensor-femoral nerve, adductor-obturator nerve, flexor-sciatic nerve)। Lateral septum সবচেয়ে মোটা (ilio-tibial tract-এর সাথে মেশে)।</li>
   <li>hip bone থেকে সরাসরি leg-এর হাড়ে যায় ছয় muscle: rectus femoris, sartorius, gracilis, semitendinosus, semimembranosus, biceps long head (আর ilio-tibial tract)।</li>
  </ol>
  <p class="ref">Datta, পৃ. ১৪৪–১৪৫</p>''')
    s += sec('s-oss', '''  <h2>ossification</h2>
  <ul>
   <li><b>Primary:</b> shaft-এর মাঝে, গর্ভের ৭ম সপ্তাহে। Neck shaft-এরই বাড়তি অংশ।</li>
   <li><b>উপরের প্রান্ত (৩টা):</b> head ৬ মাস থেকে ১ বছর, greater trochanter ৪ বছর, lesser trochanter ১৪ বছর। জোড়া: lesser ১৬, greater ১৭, head প্রায় ১৮ বছরে।</li>
   <li><b>নিচের প্রান্ত:</b> জন্মের ঠিক আগে, গর্ভের ৯ম মাসে: ভ্রূণ পরিণত কিনা বোঝার medico-legal প্রমাণ। ~২০ বছরে জোড়া; তাই <b>নিচের প্রান্ত growing end</b>।</li>
   <li>Head আর নিচের প্রান্ত pressure epiphysis; দুই trochanter traction epiphysis।</li>
  </ul>
  <p class="ref">Datta, পৃ. ১৪৪</p>''', '''  <h2>clinical</h2>
  <ul>
   <li>বার্ধক্যে trabeculae কমে যাওয়ায় neck of femur সামান্য আঘাতে ভাঙে।</li>
   <li>Popliteal artery হাড়ের সবচেয়ে কাছে: নিচের প্রান্ত ভাঙলে আঘাত পেতে পারে; হাঁটু ভাঁজে রক্তপ্রবাহ ধীর হয়, তাই চারপাশে anastomosis।</li>
   <li>Adductor tubercle: নিচের epiphyseal line-এর জায়গা চেনার ল্যান্ডমার্ক।</li>
  </ul>
  <p class="ref">Datta, পৃ. ১৪২–১৪৪</p>''')
    s += sec('s-viva', '<h2>ভাইভায় যা জিজ্ঞেস করে</h2>\n' + viva([
        ('Neck-shaft angle কত, কেন দরকার?', 'প্রাপ্তবয়স্কে প্রায় ১২৫°, শিশুতে ~১৬০°; লম্বা neck আর এই কোণ limb-কে pelvis থেকে দূরে দুলতে দেয়, hip-এর নড়াচড়া বাড়ায়। (পৃ. ১৩৯)'),
        ('Greater trochanter-এ কোথায় কী লাগে?', 'Anterior: gluteus minimus; lateral ridge: gluteus medius; trochanteric fossa: obturator externus; তার উপরে-সামনে obturator internus + gemelli; upper border-এ piriformis। (পৃ. ১৩৯–১৪০)'),
        ('Linea aspera-য় ভেতর থেকে বাইরে কী কী?', 'Vastus medialis, medial septum, adductor brevis/longus, adductor magnus, posterior septum, biceps short head, lateral septum, vastus lateralis। (পৃ. ১৪২)'),
        ('Adductor tubercle কেন বিশেষ?', 'Adductor magnus-এর hamstring অংশের tendon, নিচের epiphyseal line এর মধ্য দিয়ে যায়, surface anatomy-র ল্যান্ডমার্ক। (পৃ. ১৪৩)'),
        ('Femur-এর growing end কোনটা?', 'নিচের প্রান্ত; ৯ম মাসে centre আসে, ~২০ বছরে জোড়া। (পৃ. ১৪৪)'),
        ('Calcar femorale কী?', 'Linea aspera-র compact দেয়াল থেকে neck-এর ভেতরে খাড়া হাড়ের পাত; neck শক্ত রাখে। (পৃ. ১৪৪)'),
        ('ACL আর PCL femur-এর কোথায় লাগে?', 'ACL: intercondylar fossa-র lateral দেয়ালের পেছনে-উপরে; PCL: medial দেয়ালের সামনে-নিচে। (পৃ. ১৪৩)'),
    ]))
    page(os.path.join(ROOT, 'femur', 'index.html'), 'Femur 3D অ্যাটলাস', 'femur <span style="font-weight:500;opacity:.8">· Thigh bone</span>',
         'আসল মানুষের স্ক্যান থেকে নেওয়া ডান femur, সাথে আসল hip bone, tibia, patella আর muscle। ঘুরিয়ে দেখুন, মার্কে ট্যাপ করুন। লেখা A.K. Datta অনুযায়ী।',
         ['parts', 'lm', 'att', 'rel', 'joint', 'side', 'quiz'], ['ant', 'post', 'lat', 'med', 'sup', 'inf'], ['muscle', 'artery', 'vein', 'vert'],
         [('s-gen', 'সাধারণ'), ('s-feat', 'ফিচার'), ('s-att', 'attachment'), ('s-oss', 'ossification'), ('s-viva', 'ভাইভা'), ('s-credit', 'সূত্র')], s,
         credit=credit(REF + ', পৃ. ১৩৮–১৪৫।', MESHNOTE))


def patella():
    s = sec('s-gen', '''  <h2>patella: সাধারণ কথা</h2>
  <ul>
   <li>শরীরের সবচেয়ে বড় sesamoid হাড়; quadriceps femoris-এর tendon-এ ossify হয়; হাঁটুর সামনে ("knee-cap")।</li>
   <li>মোটামুটি ত্রিকোণ: apex (নিচে), base (উপরের border), medial ও lateral border, anterior ও posterior পৃষ্ঠ।</li>
   <li>Apex-এ ligamentum patellae, যা tibial tuberosity-তে যায়।</li>
  </ul>
  <p class="ref">Datta, পৃ. ১৪৫</p>''', '''  <h2>শরীরে যেভাবে রাখবেন (ডান না বাম)</h2>
  <ul>
   <li>Apex নিচে, articular পৃষ্ঠ পেছনে।</li>
   <li>Articular পৃষ্ঠের বড় lateral অংশ যে দিকে, হাড়টা সেই পাশের।</li>
   <li>Articular পৃষ্ঠ সমতলে রেখে apex নিজের থেকে দূরে রাখলে হাড়টা নিজের পাশে হেলে পড়ে।</li>
  </ul>
  <p class="ref">Datta, পৃ. ১৪৬</p>''')
    s += sec('s-feat', '''  <h2>border ও পৃষ্ঠ</h2>
  <ul>
   <li><b>Base:</b> সামনে থেকে পেছনে rectus femoris, vastus medialis ও lateralis (একই তলে), vastus intermedius। Medialis ভেতরের ১/৩, lateralis বাইরের ২/৩।</li>
   <li><b>Medial border:</b> উপরের ২/৩-এ vastus medialis, নিচের ১/৩-এ medial patellar retinaculum।</li>
   <li><b>Lateral border:</b> উপরের ১/৩-এ vastus lateralis, বাকিটা lateral retinaculum।</li>
   <li><b>Anterior পৃষ্ঠ:</b> চামড়ার নিচে, pre-patellar bursa; লম্বা ridge = tendon-এর ossified fibre।</li>
  </ul>
  <p class="ref">Datta, পৃ. ১৪৫–১৪৬</p>''', '''  <h2>articular পৃষ্ঠ</h2>
  <ul>
   <li>খাড়া ridge দিয়ে বড় lateral আর ছোট medial অংশ; medial অংশের ভেতরে আরেকটা ridge দিয়ে সরু <b>odd facet</b> (পুরো ভাঁজে femur-এর medial condyle-এর সাথে)।</li>
   <li>দুই অনুভূমিক রেখায় তিন জোড়া এলাকা: সাধারণ extension-এ নিচের, আধা ভাঁজে মাঝের, ভাঁজে উপরের জোড়া femur ছোঁয়।</li>
   <li>পুরো সোজা ঢিলা হাঁটুতে patella ভাসে, femur ছোঁয় না।</li>
  </ul>
  <p class="ref">Datta, পৃ. ১৪৬</p>''')
    s += sec('s-att', '''  <h2>muscle-এর attachment</h2>
  ''' + ATT_TABLE + '''
  <p class="note">ligamentum patellae আর retinacula স্ক্যানে নেই।</p>''', '''  <h2>বিশেষ কথা</h2>
  <ol>
   <li>হাঁটু সোজা করার সময় patella উপরে আর একটু বাইরে সরে; vastus medialis-এর লম্বা medial attachment ভেতরে টেনে বাইরে সরে যাওয়া ঠেকায়।</li>
   <li>একই কারণে femur-এ vastus medialis-এর origin lateralis-এর চেয়ে বেশি নিচে নামে।</li>
  </ol>
  <p class="ref">Datta, পৃ. ১৪৬</p>''')
    s += sec('s-oss', '''  <h2>ossification</h2>
  <ul>
   <li>৩ থেকে ৬ বছরের মধ্যে শুরু; প্রথমে কয়েকটা centre, দ্রুত মিশে যায়।</li>
  </ul>
  <p class="ref">Datta, পৃ. ১৪৬</p>''')
    s += sec('s-viva', '<h2>ভাইভায় যা জিজ্ঞেস করে</h2>\n' + viva([
        ('Patella কোন ধরনের হাড়?', 'শরীরের সবচেয়ে বড় sesamoid; quadriceps-এর tendon-এ। (পৃ. ১৪৫)'),
        ('কীভাবে পাশ চিনবেন?', 'Apex নিচে, articular পৃষ্ঠ পেছনে; বড় lateral অংশ যে দিকে সেই পাশ। (পৃ. ১৪৬)'),
        ('Vastus medialis কেন বেশি নিচে লাগে?', 'সোজা করার সময় patella-র বাইরে সরে যাওয়া ঠেকাতে ভেতরে টানে। (পৃ. ১৪৬)'),
        ('Odd facet কখন femur ছোঁয়?', 'পুরো ভাঁজে, medial condyle-এর নিচের পৃষ্ঠে intercondylar fossa বরাবর। (পৃ. ১৪৬)'),
    ]))
    page(os.path.join(ROOT, 'patella', 'index.html'), 'Patella 3D অ্যাটলাস', 'patella <span style="font-weight:500;opacity:.8">· Knee-cap</span>',
         'আসল মানুষের স্ক্যান থেকে নেওয়া ডান patella, সাথে আসল femur, tibia আর quadriceps। ঘুরিয়ে দেখুন, মার্কে ট্যাপ করুন। লেখা A.K. Datta অনুযায়ী।',
         ['parts', 'lm', 'att', 'joint', 'side', 'quiz'], ['ant', 'post', 'lat', 'med', 'sup', 'inf'], ['muscle', 'vert'],
         [('s-gen', 'সাধারণ'), ('s-feat', 'ফিচার'), ('s-att', 'attachment'), ('s-oss', 'ossification'), ('s-viva', 'ভাইভা'), ('s-credit', 'সূত্র')], s,
         credit=credit(REF + ', পৃ. ১৪৫–১৪৬।', MESHNOTE))


def tibia():
    s = sec('s-gen', '''  <h2>tibia: সাধারণ কথা</h2>
  <ul>
   <li>পায়ের দুই long bone-এর ভেতরেরটা; বেশি ভারী, pre-axial (fibula post-axial)।</li>
   <li>শুধু tibia-ই knee joint-এ অংশ নেয়; নিচে fibula-র সাথে mortise বানিয়ে talus ধরে (ankle)। তাই ভারের বেশিরভাগ বহন করে।</li>
   <li>উপরের প্রান্ত (দুই condyle, intercondylar area, tuberosity), shaft আর নিচের প্রান্ত (medial malleolus)।</li>
  </ul>
  <p class="ref">Datta, পৃ. ১৪৬</p>''', '''  <h2>শরীরে যেভাবে রাখবেন (ডান না বাম)</h2>
  <ul>
   <li>বড় উপরের প্রান্ত উপরে; tuberosity আর shin border সামনে।</li>
   <li>Medial malleolus ভেতরে, নিচে।</li>
   <li>ধারালো interosseous border বাইরে, fibula-র দিকে।</li>
  </ul>
  <p class="note">"ডান না বাম" মোডে আসল ডান আর বাম হাড়; উত্তরের পর ওই পাশের femur, fibula, patella আর talus-সহ।</p>''')
    s += sec('s-feat', '''  <h2>উপরের প্রান্ত</h2>
  <ul>
   <li>দুই condyle-এর উপরের পৃষ্ঠ articular, অগভীর অবতল: medial বড় ও ডিম্বাকার, lateral ছোট ও গোল। কিনারার সমতল অংশে meniscus বসে।</li>
   <li><b>Intercondylar area</b> (সামনে থেকে পেছনে): medial meniscus anterior horn, ACL, lateral meniscus anterior horn, lateral posterior horn, medial posterior horn, PCL।</li>
   <li><b>Lateral condyle:</b> সামনে ilio-tibial tract, পেছনে popliteus-এর খাঁজ (capsule নেই), নিচে-বাইরে fibula-র facet।</li>
   <li><b>Medial condyle:</b> পেছনে semimembranosus-এর প্রধান insertion-এর খাঁজ।</li>
   <li><b>Tibial tuberosity:</b> ligamentum patellae।</li>
   <li><b>Capsule:</b> দুই condyle-এর articular কিনারা বরাবর; ব্যতিক্রম: lateral condyle-এর পেছনে popliteus-এর জন্য ফাঁক, আর সামনে tuberosity পর্যন্ত নামে।</li>
  </ul>
  <p class="ref">Datta, পৃ. ১৪৬–১৪৭</p>''', '''  <h2>shaft ও নিচের প্রান্ত</h2>
  <ul>
   <li><b>Anterior border:</b> পুরো চামড়ার নিচে, আঁকাবাঁকা (shin)।</li>
   <li><b>Medial border:</b> tibial collateral ligament, popliteus-এর fascia, soleus (মাঝের ১/৩), flexor retinaculum।</li>
   <li><b>Interosseous border:</b> interosseous membrane; নিচে fibular notch।</li>
   <li><b>Medial পৃষ্ঠ:</b> চামড়ার নিচে; উপরে sartorius, gracilis, semitendinosus; নিচের ১/৩ পার হয় great saphenous vein আর saphenous nerve।</li>
   <li><b>Lateral পৃষ্ঠ:</b> উপরের ২/৩ tibialis anterior।</li>
   <li><b>Posterior পৃষ্ঠ:</b> soleal line; উপরে popliteus, নিচে FDL (ভেতরে) আর tibialis posterior (বাইরে)।</li>
   <li><b>Medial malleolus:</b> পেছনে tibialis posterior-এর খাঁজ; নিচে deltoid ligament।</li>
   <li>নিচের প্রান্তের সামনে (ভেতর থেকে বাইরে): TA, EHL, anterior tibial artery, deep peroneal nerve, EDL, peroneus tertius। Malleolus-এর পেছনে: TP, FDL, posterior tibial artery, tibial nerve, FHL।</li>
  </ul>
  <p class="ref">Datta, পৃ. ১৪৭–১৪৯</p>''')
    s += sec('s-att', '''  <h2>muscle-এর attachment</h2>
  ''' + ATT_TABLE + '''
  <p class="note">"muscle" মোডে রঙিন জায়গায় ট্যাপ করুন। ligamentum patellae, collateral ligament আর menisci স্ক্যানে নেই।</p>''', '''  <h2>বিশেষ কথা</h2>
  <ol>
   <li>Sartorius, gracilis আর semitendinosus-এর origin, nerve আর কাজ আলাদা (femoral, obturator, sciatic); কিন্তু tibia থেকে তিনটা একসাথে pelvis-কে তিন "guy rope"-এর মতো স্থির রাখে।</li>
   <li>Leg তিন compartment: extensor (deep peroneal nerve), peroneal (superficial peroneal), flexor (tibial nerve)।</li>
  </ol>
  <p class="ref">Datta, পৃ. ১৪৯, ১৫১</p>''')
    s += sec('s-oss', '''  <h2>ossification</h2>
  <ul>
   <li>তিন centre: shaft-এ একটা primary, দুই প্রান্তে একটা করে secondary।</li>
   <li><b>Shaft:</b> গর্ভের ৭ম সপ্তাহে, মাঝে।</li>
   <li><b>উপরের প্রান্ত:</b> জন্মের সময় বা ঠিক পরে; জিভের মতো নেমে tuberosity-র উপরের অংশও নেয়। জোড়া ১৭–১৮ বছরে।</li>
   <li><b>নিচের প্রান্ত:</b> ১–২ বছরে; জোড়া ১৫–১৬ বছরে।</li>
  </ul>
  <p class="ref">Datta, পৃ. ১৪৯</p>''')
    s += sec('s-viva', '<h2>ভাইভায় যা জিজ্ঞেস করে</h2>\n' + viva([
        ('Intercondylar area-য় সামনে থেকে পেছনে কী কী?', 'Medial meniscus anterior horn, ACL, lateral meniscus anterior horn, lateral posterior horn, medial posterior horn, PCL। (পৃ. ১৪৭)'),
        ('Pes anserinus-এর তিন muscle কী কী, nerve?', 'Sartorius (femoral), gracilis (obturator), semitendinosus (sciatic-এর tibial অংশ)। (পৃ. ১৪৯)'),
        ('Medial malleolus-এর পেছনে ভেতর থেকে বাইরে?', 'Tibialis posterior, FDL, posterior tibial artery, tibial nerve, FHL। (পৃ. ১৪৯)'),
        ('Soleal line কোথায় শেষ হয়?', 'Medial border-এর উপরের ১/৩ আর নিচের ২/৩-এর জোড়ায়। (পৃ. ১৪৮–১৪৯)'),
        ('কোন প্রান্ত আগে জোড়া লাগে?', 'নিচের প্রান্ত ১৫–১৬ বছরে, উপরের ১৭–১৮ বছরে। (পৃ. ১৪৯)'),
    ]))
    page(os.path.join(ROOT, 'tibia', 'index.html'), 'Tibia 3D অ্যাটলাস', 'tibia <span style="font-weight:500;opacity:.8">· Shin bone</span>',
         'আসল মানুষের স্ক্যান থেকে নেওয়া ডান tibia, সাথে আসল femur, fibula, talus আর muscle। ঘুরিয়ে দেখুন, মার্কে ট্যাপ করুন। লেখা A.K. Datta অনুযায়ী।',
         ['parts', 'lm', 'att', 'rel', 'joint', 'side', 'quiz'], ['ant', 'post', 'lat', 'med', 'sup', 'inf'], ['muscle', 'nerve', 'artery', 'vein', 'vert'],
         [('s-gen', 'সাধারণ'), ('s-feat', 'ফিচার'), ('s-att', 'attachment'), ('s-oss', 'ossification'), ('s-viva', 'ভাইভা'), ('s-credit', 'সূত্র')], s,
         credit=credit(REF + ', পৃ. ১৪৬–১৪৯।', MESHNOTE))


def fibula():
    s = sec('s-gen', '''  <h2>fibula: সাধারণ কথা</h2>
  <ul>
   <li>Tibia-র বাইরের সরু হাড়: head (উপরে), neck, shaft আর lateral malleolus।</li>
   <li><b>কাজ:</b> (১) extensor, flexor আর peroneal muscle-এর বেশিরভাগের জায়গা; (২) ankle joint বাইরে থেকে সম্পূর্ণ করে; (৩) lateral malleolus peroneal tendon-এর কপিকল, না থাকলে eversion হত না; (৪) superior tibio-fibular joint: dorsiflexion-এ fibula উপরে পিছলায়।</li>
  </ul>
  <p class="ref">Datta, পৃ. ১৪৯, ১৫১</p>''', '''  <h2>শরীরে যেভাবে রাখবেন (ডান না বাম)</h2>
  <ul>
   <li>Non-articular malleolar fossa-ওয়ালা প্রান্ত নিচে।</li>
   <li>Malleolar fossa medial পৃষ্ঠের পেছনে, ত্রিকোণ facet-এর পেছনে-নিচে: এটা দেখেই পাশ চেনা যায়।</li>
   <li>যে পাশের fibula, সেই হাতে খাড়া ধরলে নিচের ত্রিকোণ facet ভেতরে মুখ করে।</li>
  </ul>
  <p class="ref">Datta, পৃ. ১৫০–১৫১</p>''')
    s += sec('s-feat', '''  <h2>head, neck ও shaft</h2>
  <ul>
   <li><b>Head:</b> tibia-র সাথে facet, পেছনে-বাইরে styloid process (fibular collateral ও arcuate ligament), সামনে biceps femoris।</li>
   <li><b>Neck:</b> বাইরে common peroneal nerve সরাসরি হাড় ছোঁয়; ভেতরে anterior tibial vessels।</li>
   <li><b>Borders:</b> anterior (anterior septum), interosseous (membrane), posterior (posterior septum)।</li>
   <li><b>Medial (extensor) পৃষ্ঠ:</b> EDL (উপরের ৩/৪), EHL (মাঝের ২/৪), peroneus tertius (নিচের ১/৪)।</li>
   <li><b>Lateral (peroneal) পৃষ্ঠ:</b> peroneus longus (উপরের ২/৩), brevis (নিচের ২/৩)।</li>
   <li><b>Posterior (flexor) পৃষ্ঠ:</b> medial crest দিয়ে ভাগ: সামনে tibialis posterior, পেছনে soleus (উপরের ১/৪) আর FHL (নিচের ৩/৪)।</li>
  </ul>
  <p class="ref">Datta, পৃ. ১৪৯–১৫০</p>''', '''  <h2>lateral malleolus</h2>
  <ul>
   <li><b>Lateral পৃষ্ঠ:</b> চামড়ার নিচে, উপরের ত্রিকোণ পৃষ্ঠের সাথে মেশে।</li>
   <li><b>Medial পৃষ্ঠ:</b> সামনে talus-এর জন্য ত্রিকোণ facet, পেছনে-নিচে malleolar fossa (inferior transverse tibio-fibular, posterior talo-fibular ligament)।</li>
   <li><b>Posterior পৃষ্ঠ:</b> peroneus brevis (গভীরে) ও longus-এর খাঁজ।</li>
   <li><b>Anterior border:</b> anterior talo-fibular ligament।</li>
   <li><b>ডগা:</b> medial malleolus-এর চেয়ে প্রায় ১ সেমি নিচে; calcaneo-fibular ligament-এর খাঁজ।</li>
  </ul>
  <p class="ref">Datta, পৃ. ১৫০</p>''')
    s += sec('s-att', '''  <h2>muscle-এর attachment</h2>
  ''' + ATT_TABLE + '''
  <p class="note">"muscle" মোডে রঙিন জায়গায় ট্যাপ করুন। ligament আর retinacula স্ক্যানে নেই।</p>''', '''  <h2>বিশেষ কথা</h2>
  <ol>
   <li>Leg-এর তিন compartment: extensor (membrane-এর সামনে; deep peroneal nerve), peroneal (fibula-র বাইরে; superficial peroneal), flexor (পেছনে; tibial nerve)।</li>
   <li>Peroneal muscle-রা extensor-দের থেকে কাজে আলাদা, যদিও দুটোই sacral plexus-এর dorsal division থেকে nerve পায়।</li>
  </ol>
  <p class="ref">Datta, পৃ. ১৫১</p>''')
    s += sec('s-oss', '''  <h2>ossification</h2>
  <ul>
   <li>তিন centre: shaft-এ primary (গর্ভের ৮ম সপ্তাহে), দুই প্রান্তে secondary।</li>
   <li>নিচের প্রান্তের centre আগে (১–২ বছর), উপরেরটা পরে (৩–৪ বছর)।</li>
   <li>জোড়া: নিচে ১৫–১৭ বছর, উপরে ১৭–১৯ বছর।</li>
   <li><b>Law of union ভাঙে:</b> যে centre আগে আসে সেটা আগে জোড়া লাগার কথা। এখানে উপরেরটা traction (biceps), নিচেরটা pressure epiphysis; pressure-এর centre আগে আসে। আবার growing end উপরে (nutrient foramen-এর দিক অনুযায়ী), তাই উপরেরটা শেষে জোড়া লাগে।</li>
  </ul>
  <p class="ref">Datta, পৃ. ১৫১</p>''')
    s += sec('s-viva', '<h2>ভাইভায় যা জিজ্ঞেস করে</h2>\n' + viva([
        ('Fibula-র কাজ কী কী?', 'Muscle-এর জায়গা, ankle বাইরে থেকে সম্পূর্ণ করা, peroneal tendon-এর কপিকল (eversion), superior tibio-fibular joint-এ dorsiflexion-এ পিছলানো। (পৃ. ১৫১)'),
        ('Fibula-য় law of union কেন ভাঙে?', 'নিচের pressure epiphysis-এর centre আগে আসে, কিন্তু growing end উপরে, তাই উপরেরটা শেষে জোড়া লাগে। (পৃ. ১৫১)'),
        ('Neck-এর পাশে কোন nerve?', 'Common peroneal nerve, বাইরের পাশে সরাসরি হাড় ছোঁয়। (পৃ. ১৪৯–১৫০)'),
        ('কীভাবে পাশ চিনবেন?', 'Malleolar fossa-ওয়ালা প্রান্ত নিচে; fossa medial পৃষ্ঠের পেছনে-নিচে। (পৃ. ১৫০)'),
    ]))
    page(os.path.join(ROOT, 'fibula', 'index.html'), 'Fibula 3D অ্যাটলাস', 'fibula <span style="font-weight:500;opacity:.8">· Calf bone</span>',
         'আসল মানুষের স্ক্যান থেকে নেওয়া ডান fibula, সাথে আসল tibia, talus আর muscle। ঘুরিয়ে দেখুন, মার্কে ট্যাপ করুন। লেখা A.K. Datta অনুযায়ী।',
         ['parts', 'lm', 'att', 'rel', 'joint', 'side', 'quiz'], ['lat', 'med', 'ant', 'post', 'sup', 'inf'], ['muscle', 'nerve', 'artery', 'vert'],
         [('s-gen', 'সাধারণ'), ('s-feat', 'ফিচার'), ('s-att', 'attachment'), ('s-oss', 'ossification'), ('s-viva', 'ভাইভা'), ('s-credit', 'সূত্র')], s,
         credit=credit(REF + ', পৃ. ১৪৯–১৫১।', MESHNOTE))


def foot():
    s = sec('s-gen', '''  <h2>পায়ের কঙ্কাল</h2>
  <ul>
   <li>পা leg-এর সাথে সমকোণে, তাই সোল মাটি ভালো ধরে।</li>
   <li><b>Tarsal:</b> ৭টা ছোট হাড়, তিন সারিতে: পেছনে talus আর calcaneus, মাঝে navicular, সামনে তিন cuneiform (medial, intermediate, lateral) আর cuboid।</li>
   <li><b>Metatarsal:</b> ৫টা ছোট long bone, ভেতর থেকে বাইরে নম্বর; head, shaft, base।</li>
   <li><b>Phalanx:</b> ১৪টা; বুড়ো আঙুলে ২টা, বাকিগুলোতে ৩টা।</li>
  </ul>
  <p class="ref">Datta, পৃ. ১৫১, ১৫৪–১৫৫</p>''', '''  <h2>Talus: যোগসূত্র</h2>
  <ul>
   <li>calcaneus-এর সামনের ২/৩-এর উপরে; head, neck, body।</li>
   <li>কোনো muscle লাগে না, সব ligament।</li>
   <li>চার হাড়ের সাথে (tibia, fibula, calcaneus, navicular) তিন joint: <b>supra-talar</b> (ankle), <b>sub-talar</b> (posterior talo-calcanean), <b>pre-talar</b> (talo-calcaneo-navicular)।</li>
   <li>Neck body থেকে সামনে-ভেতরে প্রায় ১৫০° (নবজাতকে ১৩০°–১৪০°)।</li>
   <li>Head-এর নিচে spring ligament: head-এর socket = navicular + sustentaculum tali + spring ligament।</li>
  </ul>
  <p class="ref">Datta, পৃ. ১৫১–১৫২</p>''')
    s += sec('s-tars', '''  <h2>বাকি tarsal</h2>
  <ul>
   <li><b>Calcaneus:</b> সবচেয়ে বড়; পেছনে tendo calcaneus আর plantaris (মাঝের ১/৩); নিচে তিন tubercle (medial-টা মাটি ছোঁয়); ভেতরে sustentaculum tali (উপরে talus-এর head, নিচে FHL-এর খাঁজ); বাইরে peroneal trochlea (উপরে PB, নিচে PL); সামনে saddle facet।</li>
   <li><b>Navicular:</b> ভেতরের কিনারায়; পেছনে talus-এর head, সামনে তিন cuneiform; ভেতরে tuberosity: tibialis posterior।</li>
   <li><b>Cuneiform:</b> কীলক; medial-এর কিনারা পিঠে, বাকি দুটোর নিচে। Intermediate-টা ছোট, তাই ২য় metatarsal-এর base খাঁজে আটকে স্থির: পায়ের অক্ষ ২য় আঙুল দিয়ে।</li>
   <li><b>Cuboid:</b> বাইরের কিনারায়; পেছনে saddle facet (calcaneus), সামনে ৪র্থ-৫ম metatarsal; নিচে তির্যক ridge (long plantar ligament) আর PL-এর খাঁজ।</li>
  </ul>
  <p class="note">"কোনটা?" মোডে আসল tarsal হাড় এলোমেলো ঘুরিয়ে দেখায়; চিনে বলুন।</p>
  <p class="ref">Datta, পৃ. ১৫২–১৫৪</p>''', '''  <h2>Ossification (tarsal)</h2>
  <p>বেশিরভাগ জন্মের পরে ২–৩ বছরের মধ্যে; তিনটা গর্ভেই:</p>
  <table class="cmp"><thead><tr><th>হাড়</th><th>শুরু</th></tr></thead><tbody>
   <tr><td>Talus</td><td>গর্ভের ৬ষ্ঠ মাস</td></tr><tr><td>Calcaneus</td><td>গর্ভের ৭ম মাস</td></tr><tr><td>Cuboid</td><td>গর্ভের ৯ম মাস</td></tr>
   <tr><td>বাকিগুলো</td><td>জন্মের পর ২–৩ বছর</td></tr><tr><td>Calcaneus-এর পেছনের পৃষ্ঠ</td><td>secondary centre (আঁশের মতো) ~১০ বছর</td></tr>
  </tbody></table>
  <p class="ref">Datta, পৃ. ১৫৪</p>''')
    s += sec('s-cmp', '''  <h2>Carpal আর tarsal-এর তুলনা</h2>
  <table class="cmp"><thead><tr><th>Tarsal</th><th>Carpal</th></tr></thead><tbody>
   <tr><td>Talus</td><td>Scaphoid</td></tr><tr><td>Calcaneus</td><td>Triquetral</td></tr><tr><td>Talus-এর lateral tubercle</td><td>Lunate (os intermedium)</td></tr>
   <tr><td>নেই</td><td>Pisiform (FCU-র sesamoid)</td></tr><tr><td>Medial cuneiform</td><td>Trapezium</td></tr><tr><td>Intermediate cuneiform</td><td>Trapezoid</td></tr>
   <tr><td>Lateral cuneiform</td><td>Capitate</td></tr><tr><td>Cuboid</td><td>Hamate (৪র্থ+৫ম মিলে)</td></tr><tr><td>Navicular (os centrale)</td><td>Scaphoid-এর পিঠের tubercle</td></tr>
  </tbody></table>
  <p class="ref">Datta, পৃ. ১৫৪</p>''', '''  <h2>Metatarsal বনাম metacarpal</h2>
  <table class="cmp"><thead><tr><th></th><th>Metatarsal</th><th>Metacarpal</th></tr></thead><tbody>
   <tr><td>Head</td><td>base-এর চেয়ে ছোট, সামনে মুখ করা</td><td>base-এর চেয়ে বড়, নিচে মুখ করা</td></tr>
   <tr><td>Shaft</td><td>base থেকে head-এ সরু; অবতল দিক নিচে; পিঠে চ্যাপ্টা জায়গা নেই</td><td>head-এর দিকে মোটা; অবতল দিক সামনে; পিঠে ত্রিকোণ চ্যাপ্টা জায়গা</td></tr>
   <tr><td>নম্বর</td><td>ভেতর থেকে বাইরে</td><td>বাইরে থেকে ভেতরে</td></tr>
  </tbody></table>
  <p class="ref">Datta, পৃ. ১৫৫</p>''')
    s += sec('s-mt', '''  <h2>Metatarsal</h2>
  <ul>
   <li><b>১ম:</b> সবচেয়ে ছোট আর মোটা; head-এর নিচে দুই খাঁজ (FHB-এর tendon, sesamoid); base-এ TA (নিচে-ভেতরে) আর PL (নিচে-বাইরে)।</li>
   <li><b>২য়:</b> সবচেয়ে লম্বা; base cuneiform-এর খাঁজে, সবচেয়ে স্থির।</li>
   <li><b>৫ম:</b> base-এর বাইরে tuberosity (PB), পিঠে PT3, নিচে FDMB-এর origin আর ADM-এর খাঁজ।</li>
   <li><b>Interossei:</b> চার dorsal (bipennate) পাশাপাশি দুই shaft থেকে; তিন plantar (unipennate) ৩য়–৫ম-এর plantar পৃষ্ঠের ভেতর থেকে।</li>
   <li><b>Ossification:</b> দুই centre; secondary head-এর দিকে, শুধু ১ম-এ base-এ; ২–৩ বছরে আসে, ১৭–১৮ বছরে মেশে।</li>
  </ul>
  <p class="ref">Datta, পৃ. ১৫৪–১৫৫</p>''', '''  <h2>Phalanx</h2>
  <ul>
   <li>১৪টা; middle আর distal প্রায় অবশিষ্ট, কড়ে আঙুলে কখনো জোড়া লাগা।</li>
   <li>Secondary centre সব base-এ (১ম metatarsal-এর মতো), ১৭–১৮ বছরে মেশে।</li>
   <li>Proximal phalanx-এর base-এ muscle: বুড়ো আঙুলে ৪, ২য়–৪র্থ আঙুলে ২ করে, কড়ে আঙুলে ৩।</li>
   <li>Middle phalanx: পিঠে EDL-এর মাঝের slip, নিচে দুই পাশে FDB।</li>
   <li>Distal phalanx: নিচে FDL (বুড়ো আঙুলে FHL), পিঠে EDL-এর শেষ slip (বুড়ো আঙুলে EHL)।</li>
  </ul>
  <p class="ref">Datta, পৃ. ১৫৫–১৫৬</p>''')
    s += sec('s-att', '''  <h2>muscle-এর attachment</h2>
  ''' + ATT_TABLE + '''
  <p class="note">"muscle" মোডে রঙিন জায়গায় ট্যাপ করুন। Tendo calcaneus স্ক্যান থেকে; EHL-এর insertion স্কিম্যাটিক।</p>''', '''  <h2>বিশেষ কথা</h2>
  <ol>
   <li>Dorsal interossei ২য় আঙুলের দুই পাশে আর ৩য়-৪র্থ-এর বাইরে: মাঝের তিন আঙুলের abductor। Plantar interossei ৩য়–৫ম-এর ভেতরে: ২য় আঙুলের দিকে adductor।</li>
   <li>Spring ligament talus-এর head ধরে রাখে, নিচ থেকে tibialis posterior; স্থায়ীভাবে টেনে গেলে flat foot।</li>
   <li>Inversion-eversion subtalar আর mid-tarsal জোড়ায়; inversion plantar flexion-এর সাথে, eversion dorsiflexion-এর সাথে।</li>
  </ol>
  <p class="ref">Datta, পৃ. ১৫৬, ২৪৮–২৪৯</p>''')
    s += sec('s-viva', '<h2>ভাইভায় যা জিজ্ঞেস করে</h2>\n' + viva([
        ('Talus-এ কোনো muscle লাগে না কেন বিশেষ?', 'সব attachment ligament-এর; চার হাড়ের সাথে তিন joint। (পৃ. ১৫২)'),
        ('Talus-এর head-এর socket কী দিয়ে?', 'Navicular-এর পেছনের পৃষ্ঠ, sustentaculum tali-র দুই facet আর spring ligament। (পৃ. ১৫২, ২৪৭)'),
        ('পায়ের অক্ষ কোন আঙুল দিয়ে, কেন?', '২য় আঙুল: intermediate cuneiform ছোট, তাই ২য় metatarsal-এর base খাঁজে আটকে স্থির। (পৃ. ১৫৪)'),
        ('কোন tarsal গর্ভেই ossify হয়?', 'Talus (৬ষ্ঠ মাস), calcaneus (৭ম), cuboid (৯ম)। (পৃ. ১৫৪)'),
        ('Mid-tarsal joint কী কী নিয়ে?', 'Talo-calcaneo-navicular আর calcaneo-cuboid; গহ্বর আলাদা, bifurcated ligament দিয়ে যুক্ত। (পৃ. ২৪৭)'),
        ('Calcaneus-এর পাশ কীভাবে চিনবেন?', 'বড় খসখসে প্রান্ত পেছনে, saddle facet সামনে, sustentaculum tali ভেতরে।'),
    ]))
    page(os.path.join(ROOT, 'foot', 'index.html'), 'Foot bones 3D অ্যাটলাস', 'পায়ের হাড় <span style="font-weight:500;opacity:.8">· Bones of the Foot</span>',
         'আসল মানুষের স্ক্যান থেকে নেওয়া ডান পায়ের ২৬টা হাড়, সাথে আসল muscle, tendo calcaneus আর long plantar ligament। Tarsal চেনার প্র্যাকটিস "কোনটা?" মোডে। লেখা A.K. Datta অনুযায়ী।',
         ['parts', 'lm', 'att', 'rel', 'joint', 'which', 'side', 'quiz'], ['fdors', 'plan', 'med', 'lat', 'ant', 'post'], ['muscle', 'nerve', 'artery', 'organ', 'vert'],
         [('s-gen', 'সাধারণ'), ('s-tars', 'Tarsal'), ('s-cmp', 'তুলনা'), ('s-mt', 'Metatarsal ও phalanx'), ('s-att', 'attachment'), ('s-viva', 'ভাইভা'), ('s-credit', 'সূত্র')], s,
         start='parts',
         credit=credit(REF + ', পৃ. ১৫১–১৫৬, ২৪৬–২৪৯।', MESHNOTE + ' Tendo calcaneus আর long plantar ligament স্ক্যান থেকে।'))


REFJ = 'A.K. Datta, <i>Essentials of Human Anatomy</i> (Superior &amp; Inferior Extremities), Joints of the Lower Limb'


def hipjoint():
    s = sec('s-gen', """  <h2>Hip joint: সাধারণ কথা</h2>
  <ul>
   <li><b>ধরন:</b> multi-axial ball-and-socket synovial joint।</li>
   <li><b>Ball:</b> femur-এর head: গোলকের প্রায় ২/৩, উপরের তল একটু চ্যাপ্টা; fovea বাদে পুরোটা hyaline cartilage-এ ঢাকা (মাঝে পুরু, কিনারায় পাতলা; neck-এর সামনেও একটু)।</li>
   <li><b>Neck:</b> উপরে, ভেতরে আর একটু সামনে; neck-shaft কোণ প্রাপ্তবয়স্কে প্রায় ১২৫°, শিশুতে প্রায় ১৬০°; সামনে হেলানো ১২°–১৫° (নবজাতকে ৩৫°)। এই কোণ নড়াচড়ার পরিসর ঠিক করে।</li>
   <li><b>Socket:</b> acetabulum; ilium, ischium আর pubis Y-আকার triradiate cartilage-এ মেলে (১২ বছরের পরে ossify শুরু, ২০ বছরে শেষ)।</li>
  </ul>
  <p class="ref">Datta, পৃ. ২২৫–২২৬</p>""", """  <h2>Acetabulum</h2>
  <ul>
   <li>নিচে notch বাদে চারদিকে কিনারা (margin); কিনারায় labrum, notch-এ transverse ligament আর ligament of head-এর গোড়া।</li>
   <li>Notch আর transverse ligament-এর মাঝের ফাঁক দিয়ে obturator আর medial circumflex femoral-এর acetabular শাখা।</li>
   <li><b>Lunate surface:</b> ঘোড়ার নালের মতো articular অংশ, সামনে-পেছনে-উপরে; সবচেয়ে পুরু postero-superior অংশ দাঁড়ালে তাকের মতো ভার নেয় (গর্ভের ২য় মাসে তৈরি; না হলে congenital dislocation, মেয়েদের বেশি)।</li>
   <li><b>Acetabular fossa:</b> non-articular মেঝে, Haversian fat-এ ভরা; fat synovial membrane-এ ঢাকা: intra-capsular কিন্তু extra-synovial; দেহের তাপে প্রায় তরল, ফাঁক বাড়লে vacuum ভরে।</li>
  </ul>
  <p class="ref">Datta, পৃ. ২২৬</p>""")
    s += sec('s-lig', """  <h2>Ligament</h2>
  <ol>
   <li><b>Capsular ligament</b> ও synovial membrane</li>
   <li><b>Acetabular labrum</b> ও transverse acetabular ligament</li>
   <li><b>Ligament of head of femur</b> (ligamentum teres)</li>
   <li><b>Ilio-femoral, pubo-femoral, ischio-femoral</b></li>
  </ol>
  <table class="cmp"><thead><tr><th>Ligament</th><th>উপরে</th><th>নিচে / বিশেষ কথা</th></tr></thead><tbody>
   <tr><td>Ilio-femoral (Bigelow, উল্টো Y)</td><td>AIIS (stem)</td><td>Lateral band: intertrochanteric line-এর উপরের tubercle; medial band (খাড়া): line-এর নিচের অংশ; মাঝে পাতলা intermediate stratum। Hyper-extension ঠেকায়।</td></tr>
   <tr><td>Pubo-femoral</td><td>Ilio-pubic eminence, obturator crest</td><td>Capsule-এর নিচ-ভেতরে; medial band-এর নিচে মেশে।</td></tr>
   <tr><td>Ischio-femoral</td><td>Acetabular margin-এর কাছে ischium</td><td>প্যাঁচিয়ে উপরে-বাইরে neck-এর পেছনে; কিছু fibre zona orbicularis-এ।</td></tr>
   <tr><td>Ligament of head</td><td>Notch-এর দুই প্রান্ত, transverse ligament</td><td>Fovea; stability দেয় না, head-এ নালী নেয়। আধা-ভাঁজ adduction-এ টানটান।</td></tr>
  </tbody></table>
  <p class="ref">Datta, পৃ. ২২৬–২২৮</p>""", """  <h2>Capsule আর synovial membrane</h2>
  <ul>
   <li><b>উপরে:</b> acetabular margin-এর কাছে, labrum-এর ৫–৬ মিমি ওপরে।</li>
   <li><b>নিচে, সামনে:</b> intertrochanteric line, neck পুরো ঢাকা। <b>পেছনে:</b> trochanteric crest-এর প্রায় ১ সেমি ভেতরে কলারের মতো; neck-এর ভেতরের অংশটুকুই ঢাকা।</li>
   <li><b>Retinacular fibre:</b> intertrochanteric line থেকে neck ধরে উপরে, synovial membrane-এর নিচে; neck আর head-এর নালী বয়ে নেয়। Intra-capsular fracture-এ নালী ছিঁড়ে non-union।</li>
   <li><b>Zona orbicularis:</b> গভীর গোল fibre, neck-এ বালিঘড়ির কোমর।</li>
   <li><b>দুর্বল অংশ:</b> infero-medial; hyper-abduction-এ এখানে ছিঁড়ে dislocation।</li>
   <li><b>Synovial membrane:</b> capsule-এর ভেতর, labrum-এর দুই পৃষ্ঠ, intra-capsular neck; cartilage-এর কিনারায় থামে; পেছনে obturator externus-এর bursa, কখনো সামনে psoas bursa।</li>
  </ul>
  <p class="note">"section" মোডে neck-এর অক্ষ বরাবর কেটে স্তরগুলো দেখুন।</p>
  <p class="ref">Datta, পৃ. ২২৬–২২৭</p>""")
    s += sec('s-move', """  <h2>নড়াচড়া</h2>
  <table class="cmp"><thead><tr><th>নড়াচড়া</th><th>অক্ষ</th><th>Muscle</th><th>কিসে থামে</th></tr></thead><tbody>
   <tr><td>Flexion</td><td>Neck-এর অক্ষ (প্রায় আড়াআড়ি), head-এর কেন্দ্র</td><td>Ilio-psoas (প্রধান); pectineus-এর বাইরের অংশ, rectus femoris, sartorius; শুরুতে adductor longus</td><td>হাঁটু সোজায় hamstrings, প্রায় ৯০°; হাঁটু ভাঁজে প্রায় ১২০°</td></tr>
   <tr><td>Extension</td><td>একই</td><td>Gluteus maximus (বাধার বিরুদ্ধে), hamstrings (দাঁড়ানো, হাঁটা)</td><td>Ilio-femoral ligament; সোজার পরে ১০°–২০°; close-packed</td></tr>
   <tr><td>Abduction</td><td>সামনে-পেছনে, head-এর কেন্দ্র</td><td>Gluteus medius ও minimus-এর সামনের অংশ, TFL, sartorius</td><td>Coxa vara-য় trochanter ilium-এ ঠেকে আগে</td></tr>
   <tr><td>Adduction</td><td>একই</td><td>Adductor longus, brevis, magnus (ischium-বিহীন), pectineus-এর ভেতরের অংশ, gracilis</td><td>উল্টো thigh, lateral band, ligamentum teres</td></tr>
   <tr><td>Medial rotation</td><td>খাড়া: head-এর কেন্দ্র → lateral condyle</td><td>Gluteus medius ও minimus-এর সামনের fibre, TFL; পা মাটিতে psoas</td><td></td></tr>
   <tr><td>Lateral rotation</td><td>একই</td><td>Gluteus maximus, piriformis, obturator internus ও externus, gemelli, quadratus femoris</td><td></td></tr>
  </tbody></table>
  <p class="note">"নড়াচড়া" মোডে femur নিজে ঘোরে; যে muscle কাজ করে তাদের হাড়ের attachment রঙিন হয়। Slider দিয়ে নিজে ঘোরান।</p>
  <p class="ref">Datta, পৃ. ২২৮–২২৯</p>""", """  <h2>সম্পর্ক, রক্ত আর nerve</h2>
  <ul>
   <li><b>সামনে:</b> pectineus (বাইরের অংশ), psoas major, iliacus, rectus femoris-এর straight head; femoral nerve (psoas-iliacus খাঁজে), femoral artery (psoas tendon-এর সামনে), femoral vein (pectineus-এর সামনে)।</li>
   <li><b>পেছনে:</b> piriformis, obturator externus ও internus, gemelli, quadratus femoris, gluteus maximus; piriformis-এর উপরে superior gluteal vessels ও nerve, নিচে sciatic, posterior femoral cutaneous, nerve to quadratus femoris, inferior gluteal।</li>
   <li><b>উপরে:</b> rectus femoris-এর reflected head, gluteus minimus। <b>নিচে:</b> pectineus, obturator externus।</li>
   <li><b>Artery:</b> medial ও lateral circumflex femoral, obturator, superior ও inferior gluteal। Head-এ: medial epiphyseal (ligamentum teres দিয়ে), lateral epiphyseal (retinacular, প্রধান), metaphyseal (নিচ-ভেতরের retinacular)।</li>
   <li><b>Nerve:</b> femoral (nerve to rectus femoris), obturator (anterior division), accessory obturator (থাকলে), nerve to quadratus femoris, কখনো sciatic, superior gluteal। Segment L2–L5।</li>
  </ul>
  <p class="ref">Datta, পৃ. ২২৯–২৩১</p>""")
    s += sec('s-app', """  <h2>Applied anatomy</h2>
  <ul>
   <li><b>Ossification:</b> head-এর secondary centre প্রথম বছরে; neck diaphysis-এর অংশ, primary centre গর্ভের ৭ম সপ্তাহে। Epiphyseal cartilage প্রথমে আনুভূমিক, পরে নিচে-ভেতরে হেলে; diaphysis-এর spur তাকের মতো epiphysis ধরে; spur দেরিতে হলে neck বেঁকে coxa vara।</li>
   <li><b>Perthes' disease:</b> শৈশবে head-এর avascular necrosis।</li>
   <li><b>Coxa vara:</b> neck-shaft কোণ কম (Perthes, rickets, spur দেরিতে); gluteus medius দুর্বল কাজ করে, অসমর্থিত পাশে pelvis ঝুলে পড়ে, abduction কম।</li>
   <li><b>Congenital dislocation:</b> মেয়েদের বেশি: pelvis-এর পাশের দেয়াল বেশি খাড়া, socket অগভীর, উপরের buttress দুর্বল; head ilium-এর gluteal পৃষ্ঠে সরে, coxa valga, adduction কম।</li>
   <li><b>Tuberculosis:</b> প্রাথমিক কেন্দ্র প্রায়ই Babcock's triangle-এ (neck-এর নিচে, epiphyseal cartilage-এর কাছে)।</li>
  </ul>
  <p class="ref">Datta, পৃ. ২৩১</p>""", """  <h2>Neck-এর fracture আর রেখা</h2>
  <ul>
   <li><b>Subcapital fracture:</b> বয়স্কদের সামান্য আঘাতে; পুরো intra-capsular। Impacted হলে জোড়া লাগে। আলাদা হলে পা ছোট আর বাইরে ঘোরা (gluteus maximus ও lateral rotator)। Reduction: traction, তারপর বেশি abduction, তারপর জোরে medial rotation। তবু বয়স্কদের avascular necrosis-এ non-union।</li>
   <li><b>Neck-এর বাইরের অংশের fracture:</b> বড়দের, trochanter-এ জোর আঘাতে; সহজে জোড়ে।</li>
   <li><b>Nelaton's line:</b> ASIS → ischial tuberosity; greater trochanter-এর চূড়া দিয়ে যায়।</li>
   <li><b>Bryant's line:</b> trochanter-এর চূড়া থেকে দুই ASIS-এর আনুভূমিক রেখা পর্যন্ত খাড়া দূরত্ব, প্রায় ৫ সেমি।</li>
   <li><b>Shenton's line:</b> x-ray-এ obturator foramen-এর উপরের কিনারা থেকে neck-এর নিচের কিনারা পর্যন্ত একটানা বাঁক।</li>
  </ul>
  <p class="note">"ক্লিনিক্যাল রেখা" মোডে তিনটা রেখাই এই স্ক্যানের হাড়ে টানা।</p>
  <p class="ref">Datta, পৃ. ২৩১–২৩২</p>""")
    s += sec('s-viva', '<h2>ভাইভায় যা জিজ্ঞেস করে</h2>\n' + viva([
        ('Hip joint কোন ধরনের?', 'Multi-axial ball-and-socket synovial joint। (পৃ. ২২৫)'),
        ('Hip joint-এর সবচেয়ে শক্ত ligament কোনটা, কাজ কী?', 'Ilio-femoral (Bigelow, উল্টো Y); দাঁড়ালে pelvis পেছনে হেলে যাওয়া আর hyper-extension ঠেকায়। (পৃ. ২২৮)'),
        ('Capsule-এর দুর্বল অংশ কোথায়?', 'Infero-medial; hyper-abduction-এ ছিঁড়ে dislocation। (পৃ. ২২৬)'),
        ('Ligamentum teres-এর কাজ কী?', 'Stability দেয় না; head-এ নালী (medial epiphyseal artery) নেয়। (পৃ. ২২৮)'),
        ('Femur-এর head-এর রক্ত কোথা থেকে?', 'Obturator-এর acetabular শাখা (ligamentum teres দিয়ে), medial circumflex femoral-এর retinacular শাখা (lateral epiphyseal, প্রধান), আর নিচ-ভেতরের retinacular (metaphyseal)। (পৃ. ২৩০)'),
        ('Subcapital fracture-এ non-union কেন?', 'Retinacular নালী ছিঁড়ে head-এর avascular necrosis। (পৃ. ২২৬, ২৩১)'),
        ('Close-packed position কোনটা?', 'Extension: সব ligament টানটান, head socket-এ পুরো মিলে বসে। (পৃ. ২২৯)'),
        ("Nelaton's line কী?", 'ASIS থেকে ischial tuberosity; স্বাভাবিকে greater trochanter-এর চূড়া দিয়ে যায়। (পৃ. ২৩১)'),
        ('Hip-এর নড়াচড়া কোন segment নিয়ন্ত্রণ করে?', 'L2–L5; L2, L3 flexion, adduction, medial rotation; L4, L5 extension, abduction, lateral rotation। (পৃ. ২৩১)'),
    ]))
    page(os.path.join(ROOT, 'hipjoint', 'index.html'), 'Hip joint 3D অ্যাটলাস', 'Hip joint <span style="font-weight:500;opacity:.8">· ball-and-socket</span>',
         'আসল মানুষের স্ক্যান থেকে নেওয়া ডান hip bone আর femur, সাথে capsule, ligament, labrum, রক্তনালী আর nerve। Femur নিজে নড়িয়ে দেখুন কোন muscle কাজ করে। লেখা A.K. Datta অনুযায়ী।',
         ['parts', 'lig', 'inside', 'cut', 'move', 'rel', 'blood', 'nerve', 'applied', 'quiz'], ['ant', 'post', 'lat', 'med', 'sup', 'inf', 'acet'],
         ['cap', 'caplig', 'lab', 'lig', 'fat', 'syn', 'cart', 'muscle', 'nerve', 'artery', 'vein', 'vert'],
         [('s-gen', 'সাধারণ'), ('s-lig', 'Ligament'), ('s-move', 'নড়াচড়া'), ('s-app', 'Applied'), ('s-viva', 'ভাইভা'), ('s-credit', 'সূত্র')], s,
         start='lig', mode_names={'parts': 'হাড়'},
         credit=credit(REFJ + ', পৃ. ২২৫–২৩২।', 'হাড়, muscle, aorta আর iliac নালী স্ক্যান থেকে। Cartilage, labrum, capsule, ligament, synovial membrane, fat আর thigh-এর নালী ও nerve স্কিম্যাটিক: মাপা হাড়ের বিন্দু থেকে বইয়ের বর্ণনামতো বসানো।'))


if __name__ == '__main__':
    for nm in sys.argv[1:] or ['hipbone']:
        globals()[nm]()
