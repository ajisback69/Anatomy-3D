"""বাংলা হরফে লেখা medical term → English (Latin) + বাংলা বিভক্তি হাইফেন দিয়ে। শব্দের শুরুতেই মেলে (পরিবর্তন-এর 'রিব' বাদ)।"""
import re, sys
T = {'সুপ্রাস্ক্যাপুলার': 'suprascapular', 'সাবস্ক্যাপুলারিস': 'subscapularis', 'ভার্টিব্রাল': 'vertebral', 'ল্যান্ডমার্ক': 'landmark',
     'লিগামেন্ট': 'ligament', 'কার্টিলেজ': 'cartilage', 'ক্ল্যাভিকল': 'clavicle', 'স্ক্যাপুলা': 'scapula', 'হিউমেরাস': 'humerus',
     'রেডিয়াস': 'radius', 'স্টার্নাম': 'sternum', 'কশেরুকা': 'vertebra', 'আর্টারি': 'artery', 'জয়েন্ট': 'joint', 'টেন্ডন': 'tendon',
     'আলনা': 'ulna', 'মাসল': 'muscle', 'নার্ভ': 'nerve', 'ভেইন': 'vein', 'পেশি': 'muscle', 'পেশী': 'muscle', 'রিব': 'rib'}
T.update({'বর্ডার':'border','অ্যাটাচমেন্ট':'attachment','শ্যাফট':'shaft','সারফেস':'surface','অসিফিকেশন':'ossification','পোস্টেরিয়র':'posterior','অ্যাঙ্গেল':'angle',
 'টিউবারকল':'tubercle','কস্টাল':'costal','প্যাপিলারি':'papillary','ইন্টারকস্টাল':'intercostal','ট্রাঙ্ক':'trunk','অ্যান্টেরিয়র':'anterior','ডিস্ক':'disc',
 'সাবক্ল্যাভিয়ান':'subclavian','ফ্যাসেট':'facet','ফসা':'fossa','আর্টিকুলেশন':'articulation','স্টার্নাল':'sternal','লিম্ফ':'lymph','রেডিয়াল':'radial','মেজর':'major',
 'গ্রুভ':'groove','ইনফেরিয়র':'inferior','অ্যাওর্টা':'aorta','সেগমেন্ট':'segment','লিভেটর':'levator','ডায়াফ্রাম':'diaphragm','ট্রান্সভার্স':'transverse',
 'ক্রেস্ট':'crest','কার্ডিয়াক':'cardiac','স্টাইলয়েড':'styloid','স্ক্যালেনাস':'scalenus','ল্যাটিসিমাস':'latissimus','রিজ':'ridge','ব্র্যাকিওসেফালিক':'brachiocephalic',
 'টিউবারোসিটি':'tuberosity','এক্সটার্নাল':'external','ইলিওকস্টালিস':'iliocostalis','ইন্টারঅসিয়াস':'interosseous','অ্যাওর্টিক':'aortic','ল্যাটারাল':'lateral',
 'মাইট্রাল':'mitral','ভেসেল':'vessel','পেক্টোরালিস':'pectoralis','ডিসেন্ডিং':'descending','ট্রাইসেপস':'triceps','ইন্টারনাল':'internal','সারকামফ্লেক্স':'circumflex',
 'সাবক্ল্যাভিয়াস':'subclavius','সাবকস্টাল':'subcostal','লিভার':'liver','ম্যানুব্রিয়াম':'manubrium','ভেনা':'vena','প্রক্সিমাল':'proximal','ট্র্যাপিজিয়াস':'trapezius',
 'ট্র্যাপিজয়েড':'trapezoid','ট্রান্সভার্সাস':'transversus','ট্রাইকাসপিড':'tricuspid','ক্যারোটিড':'carotid','কোয়াড্রেটাস':'quadratus','কাভা':'cava','ওলেক্রানন':'olecranon',
 'এপিকন্ডাইল':'epicondyle','আর্টিকুলার':'articular','অ্যাসেন্ডিং':'ascending','অ্যাবডোমিনিস':'abdominis','অ্যাক্রোমিয়াল':'acromial','স্পাইনাল':'spinal',
 'স্টার্নোহায়য়েড':'sternohyoid','স্ক্যাফয়েড':'scaphoid','সুপ্রাকন্ডাইলার':'supracondylar','সিমপ্যাথেটিক':'sympathetic','ল্যামিনা':'lamina','মেমব্রেন':'membrane',
 'ব্র্যাকিয়ালিস':'brachialis','ব্র্যাকিওরেডিয়ালিস':'brachioradialis','ফ্লেক্সর':'flexor','ফ্যালাংক্স':'phalanx','ফোরামেন':'foramen','ফাইবার':'fibre','পিসিফর্ম':'pisiform',
 'ডেমিফ্যাসেট':'demifacet','ডিস্টাল':'distal','ট্র্যাকিয়া':'trachea','ট্রোকলিয়ার':'trochlear','ট্রোকলিয়া':'trochlea','ট্রাইকোয়েট্রাল':'triquetral','টিপিক্যাল':'typical',
 'টার্মিনালিস':'terminalis','গ্ল্যান্ড':'gland','গ্লেনয়েড':'glenoid','ক্ল্যাভিকুলার':'clavicular','ক্যান্সার':'cancer','হার্ট':'heart','রিলেশন':'relation','কার্পাল':'carpal',
 'টানেল':'tunnel','প্রসেস':'process','হেড':'head','নেক':'neck','নচ':'notch','করোনারি':'coronary','সেপ্টাম':'septum','ক্লিনিক্যাল':'clinical','অ্যানাটমি':'anatomy',
 'অ্যানাটমিক্যাল':'anatomical','প্রকোষ্ঠ':'chamber'})
T.update({'থোরাসিক':'thoracic','অবলিক':'oblique','স্পাইনাস':'spinous','ডেভেলপমেন্ট':'development','ক্যাভিটি':'cavity','ক্যাপিচুলাম':'capitulum',
 'কোরাকোব্র্যাকিয়ালিস':'coracobrachialis','কস্টোক্ল্যাভিকুলার':'costoclavicular','এক্সটেনসর':'extensor','ইন্টারঅসিয়াই':'interossei','ইনফ্রাস্পাইনেটাস':'infraspinatus',
 'অ্যাপেক্স':'apex','অ্যাজাইগস':'azygos','অ্যাঙ্কোনিয়াস':'anconeus','হ্যামেট':'hamate','স্পাইনোগ্লেনয়েড':'spinoglenoid','স্টার্নোথাইরয়েড':'sternothyroid',
 'স্টার্নোক্লিডোমাস্টয়েড':'sternocleidomastoid','স্টার্নোক্লাইডোমাস্টয়েড':'sternocleidomastoid','স্ক্যালেন':'scalene','স্ক্যাপুলি':'scapulae','সেমিস্পাইনালিস':'semispinalis',
 'সুপ্রাস্পাইনাস':'supraspinous','ইনফ্রাস্পাইনাস':'infraspinous','সুপ্রাস্টার্নাল':'suprasternal','সুপ্রাভেন্ট্রিকুলার':'supraventricular','সুপ্রাগ্লেনয়েড':'supraglenoid',
 'সার্জিক্যাল':'surgical','সাবস্ক্যাপুলার':'subscapular','সাইনাস':'sinus','লিস্টার':'Lister','রেক্টাস':'rectus','মাস্কুলোফ্রেনিক':'musculophrenic','মাল্টিফিডাস':'multifidus',
 'ভেস্টিবিউল':'vestibule','ব্র্যাকিয়াল':'brachial','ব্র্যাকিয়াই':'brachii','ফ্র্যাকচার':'fracture','ফাইব্রাস':'fibrous','প্লেক্সাস':'plexus','প্রোফান্ডা':'profunda',
 'প্যারাস্টার্নাল':'parasternal','নিউট্রিয়েন্ট':'nutrient','ট্র্যাপিজিয়াম':'trapezium','ট্র্যাক্ট':'tract','টেন্ডিনি':'tendineae','জিফিস্টার্নাল':'xiphisternal',
 'জাগুলার':'jugular','ক্রিস্টা':'crista','ক্রাক্স':'crux','ক্যাপিটেট':'capitate','কোল্যাটারাল':'collateral','কস্টোভার্টিব্রাল':'costovertebral','কস্টারাম':'costarum',
 'কর্ডি':'chordae','কর্ড':'cord','ওভালিস':'ovalis','এপিগ্যাস্ট্রিক':'epigastric','ইন্ডিসিস':'indicis','ইন্টিমাস':'intimus','ইন্টারস্পাইনালেস':'interspinales',
 'ইন্টারভেন্ট্রিকুলার':'interventricular','ইন্টারনোডাল':'internodal','ইন্টারঅ্যাট্রিয়াল':'interatrial','ইনফ্রাগ্লেনয়েড':'infraglenoid','ইনফান্ডিবুলাম':'infundibulum',
 'অ্যাপ্লায়েড':'applied','অ্যাডাক্টর':'adductor','অ্যাক্সেসরি':'accessory','অ্যাক্সিলারি':'axillary','অ্যাক্রোমিয়ন':'acromion','পলিসিস':'pollicis','অপোনেন্স':'opponens',
 'কস্টি':'costae'})
T.update({'সেরাটাস':'serratus','সুপিরিয়র':'superior','টেরেস':'teres','কমন':'common','থোরাসিস':'thoracis','ডরসাই':'dorsi','মেটাকার্পাল':'metacarpal',
 'লংগিসিমাস':'longissimus','মাইনর':'minor','প্রোনেটর':'pronator','বডি':'body','নোড':'node','কিডনি':'kidney','ডেলটয়েড':'deltoid','রমবয়েড':'rhomboid',
 'বাইসেপস':'biceps','ডরসাল':'dorsal','পালমোনারি':'pulmonary','রাইট':'right','সুপ্রাস্পাইনেটাস':'supraspinatus','অরিজিন':'origin','লং':'long','লুনেট':'lunate',
 'সুপিনেটর':'supinator','আর্চ':'arch','থাইমাস':'thymus','ইসোফেগাস':'oesophagus','অলিন্দ':'atrium','নিলয়':'ventricle','অরিকল':'auricle','পেডিকল':'pedicle',
 'মিডিয়াস':'medius','লোয়ার':'lower','ইনলেট':'inlet','লাম্বোরাম':'lumborum','রেনাল':'renal','হিউমেরাল':'humeral','স্পাইন':'spine','কোরাকয়েড':'coracoid',
 'ওমোহায়য়েড':'omohyoid','সার্ভাইকাল':'cervical','ডিজিটাই':'digiti','মিনিমাই':'minimi','পামার':'palmar','ডিজিটাল':'digital','এক্সপ্যানশন':'expansion',
 'রেটিনাকুলাম':'retinaculum','মিডিয়ান':'median','করোনয়েড':'coronoid','লিনিয়া':'linea','আলবা':'alba','জিফয়েড':'xiphoid','বেস':'base','মডারেটর':'moderator',
 'মার্জিনাল':'marginal','গ্রেট':'great','মিডল':'middle','স্মল':'small','পেসমেকার':'pacemaker','বান্ডল':'bundle','অব':'of','হিজ':'His','অন্ননালি':'oesophagus',
 'শ্বাসনালি':'trachea','রোটেটরস':'rotatores','সোয়াস':'psoas','লংগাস':'longus','কলি':'colli','ব্যান্ড':'band','স্পাইনালিস':'spinalis','ইন্টারকস্টালিস':'intercostalis'})
ALLOWED = {'র','এর','এ','কে','টা','টি','টার','টির','গুলো','গুলোর','গুলোতে','গুলোকে','ও','এও','তে','ই','এই','রও','এরও','টাই','দের','রা','এরা','গুলোই','টাও','টিও','য়','কেও','কেই','তেও','এরই','রই'}
VS = {'া': 'আ', 'ি': 'ই', 'ী': 'ঈ', 'ু': 'উ', 'ূ': 'ঊ', 'ে': 'এ', 'ৈ': 'ঐ', 'ো': 'ও', 'ৌ': 'ঔ'}
B = 'ঀ-৿'
pat = None
def _mk():
    global pat
    pat = re.compile(r'(?<![%s])(%s)([%s]*)' % (B, '|'.join(sorted(T, key=len, reverse=True)), B))
_mk()
def sub(m):
    w, suf = T[m.group(1)], m.group(2)
    if not suf:
        return w
    if suf[0] in VS:
        suf = VS[suf[0]] + suf[1:]
    if suf in ('য়', 'য়'):
        suf = 'তে'
    if suf not in ALLOWED:
        return m.group(0)
    return w + '-' + suf
for f in sys.argv[1:]:
    s = open(f).read(); n = pat.sub(sub, s)
    if n != s:
        open(f, 'w').write(n); print('fixed', f, len(pat.findall(s)))
