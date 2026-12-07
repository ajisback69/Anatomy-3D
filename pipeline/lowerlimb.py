"""Lower limb-এর হাড়: hip bone, femur, patella, tibia, fibula, foot।

ব্যবহার: python pipeline/lowerlimb.py [bone ...]
আউটপুট: bones/<bone>/data/core.js, layers.js

upper limb-এর মতোই (pipeline/limb.py-র Bone, layers, joint): সব মাপ ডান পাশের হাড়ে, বাম শুধু "ডান না বাম" আর joint-এর বাম পাশে।
- muscle-এর attachment: স্ক্যানের muscle হাড়ের ২.৫ মিমির মধ্যে, Datta-র বলা এলাকার ভেতরে (MRI-তে muscle অনেক জায়গায় ছোঁয়)।
- জোড়ার তল (region 8): পাশের হাড়ের সবচেয়ে কাছের অংশ।
- ল্যান্ডমার্ক: মেশ থেকে মাপা (পাশের হাড়ের ছোঁয়া, muscle-এর ছোঁয়া, হাড়ের আকার)।
লেখা: A.K. Datta, Essentials of Human Anatomy, Superior & Inferior Extremities, অধ্যায় ১৫ (পৃ. ১৩০–১৫৬)।
"""
import os, sys, base64
import numpy as np
import trimesh
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
sys.path.insert(0, os.path.dirname(__file__))
import limb
from limb import Bone, layers, save, unit, ARTIC, LAT, MED, ANT, POST, UP, DOWN, joint_point, left_of
from common import load, Frame, decimate, pack

# ---------------------------------------------------------------- মেশ (ডান; বামটা নাম মিলিয়ে left_of দিয়ে)
LB = {'hipbone': ('FMA16586', 'FMA16587'), 'femur': ('FMA24474', 'FMA24475'), 'patella': ('FMA24486', 'FMA24487'),
      'tibia': ('FMA24477', 'FMA24478'), 'fibula': ('FMA24480', 'FMA24481')}
limb.B_.update(LB)
SACRUM, L5 = 'FMA16202', 'FMA13076'
TALUS, CALC, NAVIC, CUBOID = 'FMA24482', 'FMA24497', 'FMA24500', 'FMA24528'
CUNE = [('cun1', 'FMA24521'), ('cun2', 'FMA24523'), ('cun3', 'FMA24525')]
MTS = [('mt1', 'FMA24507'), ('mt2', 'FMA24509'), ('mt3', 'FMA24511'), ('mt4', 'FMA24513'), ('mt5', 'FMA24515')]
TPH = [('pp1', 'FMA43253'), ('pp2', 'FMA32634'), ('pp3', 'FMA32636'), ('pp4', 'FMA32638'), ('pp5', 'FMA32640'),
       ('mp2', 'FMA32642'), ('mp3', 'FMA32644'), ('mp4', 'FMA32646'), ('mp5', 'FMA230986'),
       ('dp1', 'FMA32650'), ('dp2', 'FMA32652'), ('dp3', 'FMA32654'), ('dp4', 'FMA32656'), ('dp5', 'FMA32658')]
LM_ = {  # muscle (ডান)
    'gmax': ['FMA22328'], 'gmed': ['FMA22330'], 'gmin': ['FMA22332'], 'tfl': ['FMA22425'], 'pir': ['FMA22340'],
    'oi': ['FMA22324'], 'oe': ['FMA22326'], 'gsup': ['FMA22334'], 'ginf': ['FMA22336'], 'qf': ['FMA22338'],
    'iliacus': ['FMA22322'], 'psoas': ['FMA22342'], 'pect': ['FMA22450'], 'al': ['FMA22456'], 'ab': ['FMA22452'],
    'am': ['FMA22459', 'FMA43886'], 'gr': ['FMA43883'], 'sart': ['FMA22354'], 'rf': ['FMA38928'],
    'vl': ['FMA38930'], 'vm': ['FMA38932'], 'vi': ['FMA38934'], 'sm': ['FMA22448'], 'st': ['FMA22358'],
    'bfl': ['FMA45888'], 'bfs': ['FMA45891'], 'gasM': ['FMA45957'], 'gasL': ['FMA45960'], 'plant': ['FMA22560'],
    'pop': ['FMA22591'], 'sol': ['FMA22558'], 'ta': ['FMA22544'], 'tp': ['FMA65018'], 'edl': ['FMA22548'],
    'ehl': ['FMA22546'], 'pt3': ['FMA22550'], 'pl': ['FMA22552'], 'pb': ['FMA22554'], 'fdl': ['FMA65016'],
    'fhl': ['FMA65014'], 'edb': ['FMA51142'], 'ehb': ['FMA51144'], 'fdb': ['FMA37461'], 'abh': ['FMA37459'],
    'fhb': ['FMA45971', 'FMA45973'], 'adh': ['FMA46018', 'FMA46020'], 'fdmb': ['FMA37471'], 'dio': ['FMA74140'],
    'pio': ['FMA37745', 'FMA37743', 'FMA37741'], 'lumb': ['FMA37717', 'FMA37719', 'FMA37485', 'FMA37483'],
    'tc': ['FMA258847'], 'adm': ['FMA37463'], 'fa': ['FMA37465'],
    'eo': ['FMA13336'], 'io': ['FMA13892'], 'tra': ['FMA22344'], 'ql': ['FMA22348'], 'ld': ['FMA13358'],
    'es': ['FMA22740'], 'ra': ['FMA13377'], 'pyr': ['FMA22346'], 'lapc': ['FMA45854'], 'cocc': ['FMA46443'],
}
limb.M.update(LM_)
INGLIG, IOM_LEG, LPL = 'FMA21964', 'FMA35192', 'FMA44249'
limb.LOVR['FMA16587'] = 'FMA16586'     # বাম hip bone-এর symphysis-সঙ্গী = ডান hip bone
limb.JSPEC.update({
    'hipbone': [('hip', [LB['femur'][0]], None), ('si', [SACRUM], None), ('symph', [LB['hipbone'][1]], None)],
    'femur': [('hip', [LB['hipbone'][0]], (.75, 1)), ('knee', [LB['tibia'][0], LB['patella'][0]], (0, .25))],
    'patella': [('knee', [LB['femur'][0]], None)],
    'tibia': [('knee', [LB['femur'][0]], (.85, 1)), ('stf', [LB['fibula'][0]], (.8, 1)), ('mtf', [LB['fibula'][0]], 'mid'),
              ('itf', [LB['fibula'][0]], (0, .12)), ('ankle', [TALUS], (0, .1))],
    'fibula': [('stf', [LB['tibia'][0]], (.85, 1)), ('mtf', [LB['tibia'][0]], 'mid'), ('itf', [LB['tibia'][0]], (.04, .2)), ('ankle', [TALUS], (0, .15))],
})


class LBone(Bone):
    """MRI-র নিচু রেজোলিউশনের হাড়: এলাকার সীমানা মসৃণ করতে মেশ রৈখিকভাবে ভাগ করা (আকার একই থাকে)"""
    def __init__(self, name, faces, minf=30000):
        R, L = limb.B_[name]
        m = load(R)
        while len(m.faces) < minf:
            m = m.subdivide()
        self._m = m
        super().__init__(name, faces)

    def __setattr__(self, k, val):
        if k == 'm' and hasattr(self, '_m'):
            val = self._m
        object.__setattr__(self, k, val)


    def regions(self, muscles, joints, thr=2.5, zones=None):
        """limb.Bone.regions + ছোট ফাঁক ভরাট: MRI-র ছোঁয়ায় muscle-এর এলাকার ভেতরে ফুটো থাকে; পাশের বেশিরভাগ যে muscle-এর, ফুটোও তার"""
        reg = super().regions(muscles, joints, thr, zones)
        f = self.fb
        nb = [[] for _ in range(len(self.vb))]
        for a, b, c in f:
            nb[a] += [b, c]; nb[b] += [a, c]; nb[c] += [a, b]
        for _ in range(3):
            new = reg.copy()
            for i in np.where(reg == 0)[0]:
                lab = reg[nb[i]]
                lab = lab[(lab != 0) & (lab != ARTIC)]
                if len(lab) >= max(3, .6 * len(nb[i])):
                    u, c = np.unique(lab, return_counts=True)
                    new[i] = u[np.argmax(c)]
            reg = new
        return reg


def graph(v, f):
    e = np.vstack([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]])
    w = np.linalg.norm(v[e[:, 0]] - v[e[:, 1]], axis=1)
    n = len(v)
    return coo_matrix((np.r_[w, w], (np.r_[e[:, 0], e[:, 1]], np.r_[e[:, 1], e[:, 0]])), shape=(n, n)).tocsr()


def gpath(G, v, a, b):
    """মেশের উপর দিয়ে a থেকে b সবচেয়ে ছোট পথ (vertex index-এর তালিকা)"""
    _, pred = dijkstra(G, indices=a, return_predecessors=True)
    p = [b]
    while p[-1] != a and pred[p[-1]] >= 0:
        p.append(pred[p[-1]])
    return p[::-1]


def smooth(P, k=5):
    P = np.asarray(P, float)
    if len(P) < 3:
        return P
    Q = P.copy()
    for _ in range(k):
        Q[1:-1] = (Q[:-2] + 2 * Q[1:-1] + Q[2:]) / 4
    return Q


def sphere_fit(P):
    A = np.c_[2 * P, np.ones(len(P))]
    s = np.linalg.lstsq(A, (P ** 2).sum(1), rcond=None)[0]
    return s[:3], float(np.sqrt(s[3] + (s[:3] ** 2).sum()))


# ================================================================ HIP BONE
def hipbone():
    B = LBone('hipbone', 16000)
    v, n = B.v, B.n
    G = graph(v, B.m.faces)
    near = lambda f: cKDTree(load(f).vertices if isinstance(f, str) else f).query(v)[0]
    fem = load(LB['femur'][0]).vertices
    dfe, dsa, dhl = near(fem), near(SACRUM), near(LB['hipbone'][1])
    # acetabulum: femur-এর head-এর গোলক
    dfh = cKDTree(v).query(fem)[0]
    C, Rh = sphere_fit(fem[dfh < dfh.min() + 6])
    lun = dfe < dfe.min() + 5                      # lunate surface (femur head ছোঁয়া)
    dc = np.linalg.norm(v - C, axis=1)
    acet = (dc < Rh + 7) & (unit(v - C) @ unit(v[lun].mean(0) - C) > -0.2) | lun
    acax = unit(C - v[lun].mean(0))                # acetabulum-এর মুখ (বাইরে-নিচে-সামনে)
    sym = dhl < dhl.min() + 4                      # symphysial surface
    aur = dsa < dsa.min() + 4                      # auricular surface (sacrum)
    B.meta.update(acetR=round(Rh, 1), acetAxis=unit(B.F.tf_dir(acax)).round(3).tolist())
    D = {k: near(np.vstack([load(f).vertices for f in fs])) for k, fs in LM_.items()
         if k in ('gmax', 'gmed', 'gmin', 'tfl', 'pir', 'oi', 'oe', 'gsup', 'ginf', 'qf', 'iliacus', 'pect', 'al', 'ab', 'am', 'gr',
                  'sart', 'rf', 'sm', 'st', 'bfl', 'eo', 'io', 'tra', 'ql', 'ld', 'es', 'ra', 'pyr', 'lapc', 'cocc')}
    con = lambda k, t=2.5: D[k] < t
    up = v[:, 2] > C[2] + 40
    P = {}
    P['asis'] = int(np.argmax(v @ ANT + 0.35 * v[:, 2] - 1e9 * ~up))
    P['psis'] = int(np.argmax(v @ POST + 0.35 * v[:, 2] - 1e9 * ~up))
    P['summit'] = int(np.argmax(v[:, 2]))
    # iliac crest: সামনে থেকে পেছনে প্রতিটা ৩ মিমি ফালিতে সবচেয়ে উঁচু বিন্দু
    crest = []
    for a in np.arange(v[P['asis'], 1], v[P['psis'], 1], 3):
        m = (v[:, 1] >= a) & (v[:, 1] < a + 3) & up
        if m.sum():
            crest.append(np.where(m)[0][np.argmax(v[m, 2])])
    crest = np.array(crest)
    seg = np.r_[0, np.cumsum(np.linalg.norm(np.diff(v[crest], axis=0), axis=1))]
    i50 = crest[np.argmin(np.abs(seg - 50))]                   # ASIS থেকে ~৫ সেমি পেছনে
    m = np.linalg.norm(v - v[i50], axis=1) < 12
    P['tubercle'] = int(np.where(m)[0][np.argmax(v[m] @ LAT)])
    B.meta['crestLen'] = round(float(seg[-1]), 1)
    crestZ = np.zeros(len(v), bool)                            # crest-এর ফালি (৮ মিমি)
    crestZ[cKDTree(v[crest]).query_ball_point(v, 8, return_length=True) > 0] = True
    ypos = (v[:, 1] - v[P['asis'], 1]) / (v[P['psis'], 1] - v[P['asis'], 1])   # 0 = ASIS, 1 = PSIS
    rf = con('rf')
    P['aiis'] = int(np.where(rf)[0][np.argmax(v[rf] @ ANT)]) if rf.any() else int(np.argmax(v @ ANT - 1e9 * (np.abs(v[:, 2] - C[2] - 30) > 10)))
    cc = con('cocc')
    P['spine'] = int(np.where(cc)[0][np.argmax(v[cc] @ (POST + MED * .4))])
    ham = con('sm') | con('st') | con('bfl')
    hc = v[ham].mean(0)
    P['ischTub'] = int(cKDTree(v).query(hc)[1])

    def notch(z0, z1):
        best = None
        for z in np.arange(z0, z1, 2):
            mm = (v[:, 2] >= z) & (v[:, 2] < z + 2) & (v[:, 1] > C[1])
            if mm.sum() < 3:
                continue
            i = np.where(mm)[0][np.argmax(v[mm] @ POST)]
            if best is None or v[i] @ POST < best[0]:
                best = (v[i] @ POST, i)
        return int(best[1])
    P['gsn'] = notch(v[P['spine'], 2] + 5, v[P['psis'], 2] - 25)
    P['lsn'] = notch(v[P['ischTub'], 2] + 5, v[P['spine'], 2] - 3)
    sc = v[sym].mean(0)
    symtop = v[sym][np.argmax(v[sym][:, 2])]
    m = (v[:, 0] < sc[0] - 12) & (v[:, 0] > sc[0] - 38) & (v[:, 2] > symtop[2] - 15)
    P['pubTub'] = int(np.where(m)[0][np.argmax(v[m] @ ANT + 0.5 * v[m, 2])])
    P['symph'] = int(cKDTree(v).query(sc)[1])
    P['pubCrest'] = int(cKDTree(v).query((v[P['pubTub']] + symtop) / 2 + UP * 3)[1])
    # obturator foramen: চারদিকে হাড় দিয়ে ঘেরা সবচেয়ে বড় ফাঁকা জায়গা (sagittal তলে)
    T2 = cKDTree(v[:, 1:])
    best = (0, None)
    for a in np.linspace(-70, 10, 41):
        for b in np.linspace(-70, 10, 41):
            p = C + np.array([0, a, b])
            hit = sum((T2.query(p[1:] + np.outer(np.linspace(3, 60, 20), [np.cos(t), np.sin(t)]))[0] < 3).any()
                      for t in np.linspace(0, 2 * np.pi, 12, endpoint=False))
            if hit == 12:
                d = T2.query(p[1:])[0]
                if d > best[0]:
                    best = (d, p)
    fr, fc = best
    fc = fc.copy()
    fc[0] = v[np.linalg.norm(v[:, 1:] - fc[1:], axis=1) < fr + 6][:, 0].mean()
    B.meta.update(obtR=round(float(fr), 1))
    i_ofup = int(np.argmin(np.linalg.norm(v - (fc + UP * fr), axis=1) - 0 * v[:, 2]))
    P['obtGroove'] = int(cKDTree(v).query(fc + UP * (fr + 2) + ANT * 4)[1])
    P['ramus'] = int(cKDTree(v).query(fc + DOWN * (fr + 4) + MED * 4)[1])
    # linea terminalis: auricular surface-এর সামনে-নিচের প্রান্ত → iliopubic eminence → pubic tubercle (মেশের উপর সবচেয়ে ছোট পথ)
    ia = np.where(aur)[0][np.argmax(v[aur] @ (ANT + DOWN * .6))]
    br_c = np.where((v @ MED > np.quantile(v @ MED, .2)) & (np.abs(v[:, 2] - C[2] - 22) < 14) & (v[:, 1] < C[1]) & (v[:, 1] > C[1] - 30))[0]
    P['ipEmin'] = int(br_c[np.argmax(v[br_c] @ (UP + MED * .6))]) if len(br_c) else int(cKDTree(v).query(C + UP * 25 + MED * 15)[1])
    arc = gpath(G, v, ia, P['ipEmin'])
    pec = gpath(G, v, P['ipEmin'], P['pubTub'])
    P['arcuate'] = arc[len(arc) // 2]
    P['pecten'] = pec[len(pec) // 2]
    P['aur'] = int(cKDTree(v).query(v[aur].mean(0))[1])
    # iliac tuberosity: auricular-এর পেছনে-উপরে, ভেতরমুখী
    m = (n @ MED > .2) & (v[:, 1] > v[aur][:, 1].max() - 6) & (v[:, 2] > v[aur].mean(0)[2]) & ~aur & (v[:, 2] < v[P['psis'], 2])
    P['ilTub'] = int(cKDTree(v).query(v[m].mean(0))[1]) if m.sum() else P['psis']
    P['preaur'] = int(cKDTree(v).query(v[ia] + ANT * 6 + DOWN * 6)[1])
    il = con('iliacus')
    P['ilFossa'] = int(cKDTree(v).query(v[il].mean(0) if il.any() else v[P['summit']] + MED * 20 + DOWN * 40)[1])
    P['acet'] = int(cKDTree(v).query(C - acax * Rh * 0.9)[1])                # acetabular fossa-র মেঝে
    rimN = (dc > Rh) & (dc < Rh + 9) & (unit(v - C) @ acax < -.1)
    P['acetNotch'] = int(np.where(rimN)[0][np.argmin(v[rimN, 2])]) if rimN.any() else P['acet']
    P['lunate'] = int(np.where(lun)[0][np.argmax(v[lun, 2])])
    # gluteal line: muscle-এর ছোঁয়ার সীমানা (maximus|medius, medius|minimus, minimus|rectus femoris)
    glut = (n @ LAT > 0.15) & (v[:, 2] > C[2] + Rh * .6)

    def border(a, b):
        A, Bm = con(a, 3) & glut, con(b, 3) & glut
        if A.sum() < 5 or Bm.sum() < 5:
            return None
        da, _ = cKDTree(v[A]).query(v[Bm])
        cand = np.where(Bm)[0][da < 6]
        return cand if len(cand) > 3 else None
    for key, a, b in (('postGL', 'gmax', 'gmed'), ('antGL', 'gmed', 'gmin'), ('infGL', 'gmin', 'rf')):
        c_ = border(a, b)
        if c_ is not None:
            P[key] = int(c_[np.argmin(np.linalg.norm(v[c_] - v[c_].mean(0), axis=1))])
    if 'infGL' not in P:
        P['infGL'] = int(cKDTree(v).query(C + UP * (Rh + 10) + LAT * 6)[1])
    if 'antGL' not in P:
        P['antGL'] = int(cKDTree(v).query((v[P['infGL']] + v[P['summit']]) / 2 + LAT * 15)[1])
    if 'postGL' not in P:
        P['postGL'] = int(cKDTree(v).query((v[P['gsn']] + v[P['psis']]) / 2 + LAT * 10)[1])
    # ---- অংশ: ilium, ischium, pubis, acetabulum (তিন হাড়ের সীমানা প্রাপ্তবয়স্কে অদৃশ্য: মাপা ল্যান্ডমার্কের তল দিয়ে)
    E = v[P['ipEmin']]
    n1 = unit(np.cross(E - C, v[P['gsn']] - C))
    if (v[P['summit']] - C) @ n1 < 0:
        n1 = -n1
    M = v[P['ramus']]
    n2 = unit(np.cross(M - C, LAT))
    if (sc - C) @ n2 < 0:
        n2 = -n2
    part = np.full(len(v), 2, np.uint8)                 # ischium
    part[(v - C) @ n2 > 0] = 3                          # pubis
    part[((v - C) @ n1 > 0) | (v[:, 2] > v[P['gsn'], 2] - 5)] = 1   # ilium (greater sciatic notch-এর উপরের সব)
    part[acet] = 4
    B.meta['nIlium'] = unit(B.F.tf_dir(n1)).round(3).tolist()
    # ---- muscle-এর এলাকা (Datta-র বর্ণনার জায়গার ভেতরে)
    dist = lambda i: np.linalg.norm(v - v[i], axis=1)
    lat_ = n @ LAT > 0.1
    med_ = n @ MED > 0.1
    Z = {
        1: glut & (v[:, 1] > v[P['gsn'], 1] - 25),                         # gluteus maximus: পেছনের gluteal line-এর পেছনে
        2: glut,                                                         # gluteus medius
        3: glut & (v[:, 2] < v[P['summit'], 2] - 30),                     # gluteus minimus
        4: (dist(P['asis']) < 32) & lat_,                                 # TFL
        5: dist(P['asis']) < 22,                                         # sartorius
        6: (dist(P['aiis']) < 22) | ((dc > Rh + 2) & (dc < Rh + 20) & (v[:, 2] > C[2] + Rh * .5) & lat_),   # rectus femoris দুই head
        7: crestZ & (ypos < .7) & lat_,                                  # external oblique
        8: crestZ & (ypos < .7),                                          # internal oblique
        9: crestZ & (ypos < .7) & med_,                                  # transversus
        10: crestZ & (ypos > .55) & med_,                                # quadratus lumborum
        11: crestZ & (ypos > .55) & lat_,                                # latissimus dorsi
        12: crestZ & (ypos > .75) & med_,                                # erector spinae
        13: med_ & (v[:, 2] > C[2] + 25) & ~aur,                         # iliacus
        14: dist(P['gsn']) < 28,                                         # piriformis
        15: med_ & (v[:, 2] < E[2] + 5) & ~sym,                          # obturator internus
        16: lat_ & (np.linalg.norm(v - fc, axis=1) < fr + 22),           # obturator externus
        17: dist(P['spine']) < 16,                                       # gemellus superior
        18: (dist(P['lsn']) < 18) | (dist(P['ischTub']) < 22) & (v[:, 2] > v[P['ischTub'], 2]),   # gemellus inferior
        19: (dist(P['ischTub']) < 35) & lat_,                            # quadratus femoris
        20: dist(P['ischTub']) < 32,                                     # semimembranosus
        21: dist(P['ischTub']) < 32,                                     # semitendinosus + biceps (long)
        22: (dist(P['ischTub']) < 35) | ((np.linalg.norm(v - fc, axis=1) < fr + 25) & (v[:, 2] < fc[2])),   # adductor magnus
        23: dist(P['symph']) < 32,                                       # adductor longus
        24: (np.linalg.norm(v - sc, axis=1) < 55) & (v[:, 2] < sc[2] + 5),   # adductor brevis
        25: (np.linalg.norm(v - sc, axis=1) < 60) & (v[:, 2] < sc[2] + 10),  # gracilis
        26: dist(P['pecten']) < 30,                                      # pectineus
        27: dist(P['pubCrest']) < 20,                                    # rectus abdominis + pyramidalis
        28: med_ & (np.linalg.norm(v - sc, axis=1) < 40),                # levator ani (pubo-coccygeus)
        29: dist(P['spine']) < 20,                                       # coccygeus
    }
    MUS = {1: ['gmax'], 2: ['gmed'], 3: ['gmin'], 4: ['tfl'], 5: ['sart'], 6: ['rf'], 7: ['eo'], 8: ['io'], 9: ['tra'], 10: ['ql'],
           11: ['ld'], 12: ['es'], 13: ['iliacus'], 14: ['pir'], 15: ['oi'], 16: ['oe'], 17: ['gsup'], 18: ['ginf'], 19: ['qf'],
           20: ['sm'], 21: ['st', 'bfl'], 22: ['am'], 23: ['al'], 24: ['ab'], 25: ['gr'], 26: ['pect'], 27: ['ra', 'pyr'],
           28: ['lapc'], 29: ['cocc']}
    reg = B.regions(MUS, [([LB['femur'][0]], 5.0), ([SACRUM], 4.0), ([LB['hipbone'][1]], 4.0)], zones=Z)
    # ---- ল্যান্ডমার্ক
    order = ['asis', 'aiis', 'psis', 'pisis', 'summit', 'tubercle', 'gsn', 'spine', 'lsn', 'ischTub', 'pubTub', 'pubCrest', 'symph',
             'pecten', 'ipEmin', 'arcuate', 'obtGroove', 'ramus', 'aur', 'ilTub', 'preaur', 'ilFossa', 'acet', 'acetNotch', 'lunate',
             'postGL', 'antGL', 'infGL']
    # posterior inferior iliac spine: auricular-এর নিচের প্রান্তের লেভেলে পেছনের কিনারা
    za = v[aur][:, 2].min() + 4
    m = np.abs(v[:, 2] - za) < 3
    P['pisis'] = int(np.where(m)[0][np.argmax(v[m] @ POST)])
    for k in order:
        if k in P:
            B.add(k, P[k])
    B.add('obtForamen', p=fc, n=LAT)
    B.meta['symZ'] = round(float(B.F.tf(symtop)[1]), 1)
    # ---- iliac crest, linea terminalis আর gluteal line: সরু রেখা (মাপা পথ)
    tubes = [('crestL', 'organ', 'line', '#6c8ead', .7, smooth(v[crest] + UP * .6, 3)),
             ('lineaT', 'organ', 'line', '#3d7d6e', .8, smooth(np.vstack([v[arc], v[pec[1:]]]) + MED * .5, 6))]
    # ---- স্কিম্যাटিক nerve ও নালী (স্ক্যানে নেই): Datta-র বর্ণনামতো মাপা ল্যান্ডমার্কের পাশ দিয়ে
    X = lambda k: v[P[k]]
    gs, sp, ls, it, og = X('gsn'), X('spine'), X('lsn'), X('ischTub'), X('obtGroove')
    sgN = [gs + MED * 16 + UP * 14, gs + POST * 8 + UP * 7, gs + LAT * 18 + UP * 16, (gs + X('antGL')) / 2 + LAT * 9, X('antGL') + LAT * 7 + ANT * 18]
    sgA = [p + DOWN * 2.5 + POST * 2 for p in sgN]
    sci = [gs + MED * 16 + DOWN * 3, gs + POST * 11 + DOWN * 8, gs + LAT * 22 + DOWN * 18 + POST * 8, it + LAT * 26 + POST * 10 + UP * 12, it + LAT * 30 + POST * 12 + DOWN * 35]
    pud = [gs + MED * 12 + DOWN * 6, gs + POST * 10 + DOWN * 12, sp + POST * 6, ls + POST * 5 + MED * 3, ls + MED * 14 + ANT * 8, it + MED * 17 + UP * 10 + ANT * 26, X('ramus') + MED * 12 + ANT * 10]
    ipa = [p + LAT * 2.5 + DOWN * 1.5 for p in pud]
    obN = [E + MED * 10 + DOWN * 6 + POST * 28, og + MED * 9 + UP * 2, og + LAT * 8 + DOWN * 4, og + LAT * 16 + DOWN * 26 + ANT * 4]
    obA = [p + DOWN * 2.5 for p in obN]
    mid_ = (X('asis') + X('aiis')) / 2
    lfcn = [X('ilFossa') + MED * 12 + UP * 18, mid_ + MED * 6 + ANT * 3, mid_ + ANT * 9, mid_ + ANT * 12 + DOWN * 40 + LAT * 4]
    femN = [X('ilFossa') + MED * 22 + DOWN * 6, E + ANT * 10 + LAT * 12 + UP * 10, E + ANT * 18 + LAT * 10 + DOWN * 10, E + ANT * 24 + LAT * 8 + DOWN * 45]
    sp_ = lambda pts: smooth(np.array(pts), 0)
    tubes += [('supGlutN', 'nerve', 'nerve', '#f2c230', 1.3, sp_(sgN)), ('supGlutA', 'artery', 'artery', '#e0443e', 1.2, sp_(sgA)),
              ('sciatic', 'nerve', 'nerve', '#f2c230', 3.0, sp_(sci)), ('pudN', 'nerve', 'nerve', '#f2c230', 1.2, sp_(pud)),
              ('intPudA', 'artery', 'artery', '#e0443e', 1.2, sp_(ipa)), ('obtN', 'nerve', 'nerve', '#f2c230', 1.4, sp_(obN)),
              ('obtA', 'artery', 'artery', '#e0443e', 1.1, sp_(obA)), ('lfcn', 'nerve', 'nerve', '#f2c230', 1.0, sp_(lfcn)),
              ('femN', 'nerve', 'nerve', '#f2c230', 2.0, sp_(femN))]
    lay = layers(B, [('gmax', ['gmax'], 1500), ('gmed', ['gmed'], 1500), ('gmin', ['gmin'], 1200), ('tfl', ['tfl'], 600),
                     ('sart', ['sart'], 700), ('rf', ['rf'], 900), ('iliacus', ['iliacus'], 1500), ('pir', ['pir'], 900),
                     ('oi', ['oi'], 1500), ('oe', ['oe'], 1000), ('gem', ['gsup', 'ginf'], 600), ('qf', ['qf'], 700),
                     ('ham', ['sm', 'st', 'bfl'], 1500), ('am', ['am'], 1500), ('al', ['al'], 800), ('ab', ['ab'], 800),
                     ('gr', ['gr'], 700), ('pect', ['pect'], 800), ('abd', ['eo', 'io', 'tra'], 1500), ('ql', ['ql'], 800),
                     ('ld', ['ld'], 800), ('es', ['es'], 900), ('ra', ['ra', 'pyr'], 700), ('la', ['lapc', 'cocc'], 900)],
                [('sacrum', SACRUM, 4000), ('femur', LB['femur'][0], 2500, 90), ('hipL', LB['hipbone'][1], 3000), ('l5', L5, 1500)],
                tubes, extra=[('inglig', 'organ', INGLIG, 300, 'organ')], crop=40)
    save('hipbone', B.core(reg, part), lay)


# ================================================================ FEMUR
def femur():
    B = LBone('femur', 16000, 40000)
    v, t, n = B.v, B.t, B.n
    hip = load(LB['hipbone'][0]).vertices
    tib = load(LB['tibia'][0]).vertices
    pat = load(LB['patella'][0]).vertices
    dh = cKDTree(hip).query(v)[0]
    C, R = sphere_fit(v[(dh < dh.min() + 6) & (t > .85)])
    dhv = cKDTree(v).query(hip)[0]
    acc = hip[dhv < dhv.min() + 5].mean(0)                   # acetabulum-এর lunate-এর মাঝখান
    pole = unit(acc - C)
    dc = np.linalg.norm(v - C, axis=1)
    rad = unit(v - C)
    head = (t > .8) & (np.abs(dc - R) < 3.5) & (np.einsum('ij,ij->i', n, rad) > .5) & (rad @ pole > -.38)
    B.meta['headR'] = round(R, 1)
    con = lambda k, z=None, thr=2.5: B.mcontact([k], z, thr)
    ps = con('psoas')
    tlt = float(np.median(t[ps])) if ps.any() else .8
    c0 = v.mean(0)
    s0 = (v - c0) @ B.ax
    Q = c0 + B.ax * (s0.min() + tlt * (s0.max() - s0.min()))   # shaft অক্ষে lesser trochanter-এর লেভেল
    perp = lambda d: unit(d - (d @ B.ax) * B.ax)
    LATp = perp(LAT)
    off = (v - Q) - np.outer((v - Q) @ B.ax, B.ax)
    rs = np.median(np.linalg.norm(off[np.abs(t - .5) < .05], axis=1))   # shaft-এর ব্যাসার্ধ
    up = t > tlt - .02
    gt = up & (off @ LATp > rs * .55) & (t > tlt + .05) & ~head
    lt = up & (cKDTree(v[ps]).query(v)[0] < 7) & (t < tlt + .07) if ps.any() else np.zeros(len(v), bool)
    # neck-এর গোড়া: intertrochanteric line আর crest-এর মাঝখান; neck-এর অক্ষ সেখান থেকে head-এর কেন্দ্রে
    bnd = B.tband(tlt + .03, tlt + .07)
    xs_ = v @ LATp
    lo_, hi_ = np.quantile(xs_[bnd], (.35, .65))
    mb = bnd & (xs_ > lo_) & (xs_ < hi_)
    Q2 = (v[B.ext(ANT, mb)] + v[B.ext(POST, mb)]) / 2
    un = unit(C - Q2)
    B.meta['neckShaft'] = round(float(np.degrees(np.arccos(np.clip(un @ -B.ax, -1, 1)))), 1)
    sn = (v - Q2) @ un
    neck = up & (sn > 4) & ~head & ~gt & ~lt
    low = t < .16
    dt_ = cKDTree(tib).query(v)[0]
    dp_ = cKDTree(pat).query(v)[0]
    tibs = dt_ < dt_.min() + 5
    pats = (dp_ < dp_.min() + 6) & (t < .2)
    xmid = np.median(v[tibs, 0])
    medc = low & (v[:, 0] > xmid)
    latc = low & (v[:, 0] <= xmid)
    part = np.full(len(v), 5, np.uint8)
    part[neck] = 2
    part[gt] = 3
    part[lt] = 4
    part[head] = 1
    part[latc] = 7
    part[medc] = 6
    B.meta['xmid'] = round(float(B.F.tf(np.array([xmid, 0, 0]))[0]), 1)
    # ---- muscle-এর এলাকা
    MUS = {1: ['gmin'], 2: ['gmed'], 3: ['pir'], 4: ['oi', 'gsup', 'ginf'], 5: ['oe'], 6: ['qf'], 7: ['psoas', 'iliacus'], 9: ['gmax'],
           10: ['vl'], 11: ['vm'], 12: ['vi'], 13: ['pect'], 14: ['ab'], 15: ['al'], 16: ['am'], 17: ['bfs'], 18: ['gasM'], 19: ['gasL'],
           20: ['plant'], 21: ['pop']}
    Z = {1: (.86, 1, ANT + LAT * .3, 0), 2: (.86, 1, LAT + UP * .2, 0), 3: (.9, 1, UP + POST * .3, -.2), 4: (.88, 1, MED + UP * .3 + POST * .2, -.1),
         5: (.84, .95, POST + MED * .5, -.1), 6: (.76, .92, POST, 0), 7: (.6, .9, MED + POST * .5, -.2), 9: (.58, .84, POST + LAT * .5, 0),
         10: (.4, .94, LAT + POST * .3, 0), 11: (.18, .88, MED + POST * .3, -.1), 12: (.2, .86, ANT + LAT * .4, .1), 13: (.6, .8, POST + MED * .5, 0),
         14: (.48, .8, POST, 0), 15: (.3, .64, POST, 0), 16: (.06, .82, POST + MED * .5, -.1), 17: (.12, .64, POST + LAT * .5, 0),
         18: (0, .2, POST + MED * .4, -.1), 19: (0, .17, LAT + POST * .5, -.1), 20: (.04, .2, POST + LAT * .3, -.1), 21: (0, .12, LAT, -.1)}
    reg = B.regions(MUS, [([LB['tibia'][0]], 5.0), ([LB['patella'][0]], 6.0)], zones=Z)
    reg[(part[B.near] == 1)] = ARTIC
    reg[pats[B.near]] = ARTIC
    # ---- ল্যান্ডমার্ক
    ext = B.ext
    B.add('head', ext(pole * -1 + UP * .3, head) if head.any() else ext(MED + UP))
    B.add('fovea', ext(unit(pole + DOWN * .25 + POST * .15), head) if head.any() else ext(MED + UP))
    B.add('neck', B.medoid(neck & (np.abs(sn - (sn[neck].min() + sn[neck].max()) / 2) < 5)) if neck.any() else ext(MED, B.tband(.88, .9)))
    B.add('gt', ext(UP + LAT * .3, gt) if gt.any() else ext(LAT, B.tband(.9, 1)))
    oe_ = con('oe', Z[5])
    B.add('trochFossa', B.medoid(oe_) if oe_.sum() > 3 else ext(POST + MED, gt))
    B.add('lt', ext(MED + POST * .7, lt) if lt.any() else ext(MED + POST, B.tband(tlt - .02, tlt + .02)))
    band = B.tband(tlt + .03, tlt + .07)
    xs = v @ LATp
    lo_, hi_ = np.quantile(xs[band], (.35, .65))
    mm = band & (xs > lo_) & (xs < hi_)
    B.add('itLine', ext(ANT, mm))
    B.add('itCrest', ext(POST, mm))
    q_ = con('qf', Z[6])
    B.add('quadTub', B.medoid(q_) if q_.sum() > 3 else ext(POST, mm))
    g_ = con('gmax', Z[9])
    B.add('glutTub', B.medoid(g_) if g_.sum() > 3 else ext(POST + LAT, B.tband(.7, .72)))
    p_ = con('pect', Z[13])
    B.add('pectLine', B.medoid(p_) if p_.sum() > 3 else ext(POST + MED * .4, B.tband(.7, .72)))
    B.add('spiralLine', ext(MED + POST * .4 + ANT * .2, B.tband(tlt - .06, tlt - .03)))
    B.add('lineaAspera', ext(POST, B.tband(.48, .52)))
    B.add('medSupra', ext(POST + MED, B.tband(.2, .23)))
    B.add('latSupra', ext(POST + LAT, B.tband(.2, .23)))
    band = B.tband(.13, .17)
    xs = v[:, 0]
    mm = band & (np.abs(xs - np.median(xs[band])) < 8)
    B.add('poplSurf', ext(POST, mm))
    am_ = con('am', (.05, .25, MED, -.2))
    B.add('addTub', ext(MED + UP * .2, am_ & (t < .2)) if (am_ & (t < .2)).any() else ext(MED, B.tband(.12, .15)))
    B.add('medEpi', ext(MED, B.tband(.03, .1)))
    B.add('latEpi', ext(LAT, B.tband(.03, .1)))
    po_ = con('pop', Z[21])
    B.add('poplGroove', B.medoid(po_) if po_.sum() > 3 else ext(LAT + DOWN, B.tband(.02, .06)))
    gl_ = con('gasL', Z[19])
    B.add('gasLimp', B.medoid(gl_) if gl_.sum() > 3 else ext(LAT + POST, B.tband(.08, .12)))
    gm_ = con('gasM', Z[18])
    B.add('gasMimp', B.medoid(gm_) if gm_.sum() > 3 else ext(MED + POST, B.tband(.1, .14)))
    B.add('medCond', ext(DOWN + POST * .2, medc))
    B.add('latCond', ext(DOWN + POST * .2, latc))
    B.add('patSurf', ext(ANT, pats) if pats.any() else ext(ANT, B.tband(.03, .08)))
    # intercondylar fossa: নিচে-পেছনে, দুই condyle-এর মাঝে সবচেয়ে গভীর
    fz = B.tband(.0, .07) & (np.abs(v[:, 0] - xmid) < 7) & (n @ (POST + DOWN) > .2) & ~tibs
    i_ic = np.where(fz)[0][np.argmax(v[fz] @ (UP + ANT * .6))] if fz.any() else ext(POST, B.tband(.03, .05))
    B.add('icFossa', i_ic)
    wall = B.tband(.0, .07) & (np.abs(v[:, 0] - xmid) < 14) & (np.abs(v[:, 0] - xmid) > 4) & ~tibs & ~pats
    lw = wall & (v[:, 0] < xmid) & (n @ MED > .3)
    mw = wall & (v[:, 0] > xmid) & (n @ LAT > .3)
    B.add('aclAtt', ext(POST + UP, lw) if lw.any() else i_ic)
    B.add('pclAtt', ext(ANT + DOWN, mw) if mw.any() else i_ic)
    # ---- স্কিম্যাটিক নালী: adductor magnus-এর ফাঁক দিয়ে popliteal পৃষ্ঠে popliteal artery ও vein
    sa = B.surf_at
    popA = [sa(.45, MED + POST * .2, 12), sa(.36, MED + POST * .8, 8), sa(.28, POST + MED * .5, 6), sa(.18, POST + MED * .1, 4), sa(.1, POST, 6),
            sa(.03, POST, 14), sa(-.03, POST + LAT * .1, 20)]
    popV = [p + POST * 4 + LAT * 2.5 for p in popA]
    tubes = [('popA', 'artery', 'artery', '#e0443e', 2.6, smooth(np.array(popA), 2)), ('popV', 'vein', 'vein', '#4a78e0', 3.0, smooth(np.array(popV), 2))]
    lay = layers(B, [('gmin', ['gmin'], 900), ('gmed', ['gmed'], 1200), ('pir', ['pir'], 600), ('oig', ['oi', 'gsup', 'ginf'], 900), ('oe', ['oe'], 800),
                     ('qf', ['qf'], 700), ('ilps', ['psoas', 'iliacus'], 1500), ('gmax', ['gmax'], 1500), ('vl', ['vl'], 2000), ('vm', ['vm'], 1800),
                     ('vi', ['vi'], 1800), ('pect', ['pect'], 700), ('ab', ['ab'], 800), ('al', ['al'], 900), ('am', ['am'], 1800),
                     ('bfs', ['bfs'], 1200), ('gas', ['gasM', 'gasL'], 1500), ('plant', ['plant'], 600), ('pop', ['pop'], 700)],
                [('hipbone', LB['hipbone'][0], 3000, 70), ('tibia', LB['tibia'][0], 2000, 80), ('patella', LB['patella'][0], 1200), ('fibula', LB['fibula'][0], 900, 60)],
                tubes, crop=40)
    save('femur', B.core(reg, part), lay)


# ================================================================ PATELLA
def patella():
    B = LBone('patella', 9000, 20000)
    v, n = B.v, B.n
    z = v[:, 2]
    B.t = (z - z.min()) / (z.max() - z.min())        # sesamoid: লম্বা অক্ষ নয়, উচ্চতা দিয়ে (0 = apex, 1 = base)
    t = B.t
    fem = load(LB['femur'][0]).vertices
    df = cKDTree(fem).query(v)[0]
    art = (n @ POST > .35) & (t > .18)                # পেছনের articular পৃষ্ঠ (apex-এর কাছের অংশ বাদ: ligamentum patellae)
    # vertical ridge: প্রতিটা উচ্চতায় articular পৃষ্ঠের সবচেয়ে পেছনের বিন্দুর x-এর গড়
    rx = []
    for a in np.linspace(.3, .9, 12):
        mm = art & (np.abs(t - a) < .04)
        if mm.sum() > 3:
            rx.append(v[mm][np.argmax(v[mm] @ POST), 0])
    xr = float(np.median(rx)) if rx else float(np.median(v[art, 0]))
    latF = art & (v[:, 0] < xr)                      # ডান patella: x ছোট = বাইরে
    medA = art & (v[:, 0] >= xr)
    xo = np.quantile(v[medA, 0], .72) if medA.any() else xr
    odd = medA & (v[:, 0] > xo)
    medF = medA & ~odd
    B.meta.update(latShare=round(float(latF.sum() / max(1, art.sum())), 2))
    part = np.full(len(v), 1, np.uint8)               # 1 anterior surface
    part[art] = 2
    part[latF] = 3
    part[medF] = 4
    part[odd] = 5
    part[(t < .12)] = 6                               # apex
    MUS = {1: ['rf'], 2: ['vm'], 3: ['vl'], 4: ['vi']}
    Z = {1: (.6, 1, UP + ANT * .5, -.3), 2: (.25, 1, MED + UP * .3, -.2), 3: (.45, 1, LAT + UP * .3, -.2), 4: (.75, 1, UP + POST * .3, -.2)}
    reg = B.regions(MUS, [([LB['femur'][0]], 6.0)], zones=Z)
    reg[art[B.near]] = ARTIC
    ext = B.ext
    B.add('apex', ext(DOWN))
    B.add('base', ext(UP + ANT * .2))
    B.add('medBorder', ext(MED, B.tband(.4, .6)))
    B.add('latBorder', ext(LAT, B.tband(.4, .6)))
    B.add('antSurf', ext(ANT, B.tband(.45, .55)))
    ridge = art & (np.abs(v[:, 0] - xr) < 2.5) & (np.abs(t - .55) < .08)
    B.add('ridge', ext(POST, ridge) if ridge.any() else ext(POST))
    B.add('latFacet', B.medoid(latF) if latF.any() else ext(POST + LAT))
    B.add('medFacet', B.medoid(medF) if medF.any() else ext(POST + MED))
    B.add('oddFacet', B.medoid(odd) if odd.any() else ext(MED + POST))
    B.add('ligPat', ext(POST + DOWN, B.tband(0, .15)))
    lay = layers(B, [('rf', ['rf'], 800), ('vm', ['vm'], 900), ('vl', ['vl'], 900), ('vi', ['vi'], 800)],
                 [('femur', LB['femur'][0], 2500, 70), ('tibia', LB['tibia'][0], 1500, 60)], [], crop=30)
    save('patella', B.core(reg, part), lay)


# ================================================================ TIBIA
def tibia():
    B = LBone('tibia', 16000, 40000)
    v, t, n = B.v, B.t, B.n
    fem, fib, tal = load(LB['femur'][0]).vertices, load(LB['fibula'][0]).vertices, load(TALUS).vertices
    dfe, dfi, dta = (cKDTree(P).query(v)[0] for P in (fem, fib, tal))
    top = (dfe < dfe.min() + 5) & (t > .9)           # condyle-এর উপরের articular পৃষ্ঠ
    xm = float(np.median(v[top, 0]))
    # দুই condyle-এর articular পৃষ্ঠ আলাদা: মাঝের সরু ফালি (intercondylar area) বাদে
    xs = v[top, 0]
    gap_lo, gap_hi = np.quantile(xs, (.44, .56))
    medT = top & (v[:, 0] > gap_hi)
    latT = top & (v[:, 0] < gap_lo)
    fibS = (dfi < dfi.min() + 4) & (t > .8)          # superior tibio-fibular facet
    fibN = (dfi < 3.5) & (t < .14)                    # fibular notch
    talS = dta < dta.min() + 4                       # নিচের articular পৃষ্ঠ (talus)
    up = t > .82
    part = np.full(len(v), 5, np.uint8)               # 5 shaft
    part[up & (v[:, 0] > xm)] = 1                     # medial condyle
    part[up & (v[:, 0] <= xm)] = 2                    # lateral condyle
    icA = up & (t > .93) & (v[:, 0] > gap_lo - 2) & (v[:, 0] < gap_hi + 2) & ~medT & ~latT
    part[icA] = 3
    tb = B.tband(.78, .9) & (n @ ANT > .4) & (np.abs(v[:, 0] - xm) < 14)
    i_tt = B.ext(ANT, tb)
    tuber = np.linalg.norm(v - v[i_tt], axis=1) < 13
    part[tuber] = 4
    low = t < .1
    mall = low & (v[:, 0] > np.quantile(v[low, 0], .62)) & (v[:, 2] < v[talS, 2].max() + 2)
    part[low] = 7
    part[mall] = 6
    con = lambda k, z=None, thr=2.5: B.mcontact([k], z, thr)
    MUS = {1: ['sart'], 2: ['gr'], 3: ['st'], 4: ['sm'], 5: ['pop'], 6: ['sol'], 7: ['fdl'], 9: ['tp'], 10: ['ta']}
    Z = {1: (.72, .9, MED + ANT * .4, 0), 2: (.72, .88, MED, 0), 3: (.7, .88, MED + POST * .2, -.1), 4: (.85, .97, POST + MED * .6, -.2),
         5: (.7, .95, POST, -.1), 6: (.55, .85, POST, -.1), 7: (.2, .72, POST + MED * .3, -.1), 9: (.2, .82, POST + LAT * .3, -.2),
         10: (.3, .95, LAT + ANT * .3, -.1)}
    reg = B.regions({k: m for k, m in MUS.items() if k not in (1, 2)}, [([LB['femur'][0]], 5.0), ([TALUS], 4.0)], zones=Z)
    for r, k, thr in ((1, 'sart', 3.6), (2, 'gr', 3.6)):          # sartorius, gracilis স্ক্যানে ৩ মিমির কাছে
        d, _ = cKDTree(np.vstack([load(f).vertices for f in LM_[k]])).query(B.vb)
        u = (d < thr) & (reg == 0) & B.zone(Z[r], full=False)
        reg[u] = r
    reg[(fibS | fibN)[B.near]] = ARTIC
    ext = B.ext
    B.add('medCond', B.medoid(medT) if medT.any() else ext(UP + MED))
    B.add('latCond', B.medoid(latT) if latT.any() else ext(UP + LAT))
    ie = up & (t > .95) & (v[:, 0] > gap_lo) & (v[:, 0] < gap_hi)
    B.add('icEmin', ext(UP, ie) if ie.any() else ext(UP))
    B.add('icAnt', ext(ANT + UP * .5, icA & (v[:, 1] < np.median(v[icA, 1]))) if icA.any() else ext(ANT + UP))
    B.add('icPost', ext(POST + UP * .5, icA & (v[:, 1] >= np.median(v[icA, 1]))) if icA.any() else ext(POST + UP))
    B.add('tuberosity', i_tt)
    gd = B.tband(.86, .95) & (v[:, 0] < xm - 10) & (n @ (ANT + LAT * .5) > .4)
    B.add('itTract', ext(ANT + LAT * .6, gd) if gd.any() else ext(ANT + LAT, B.tband(.88, .92)))
    B.add('fibFacet', B.medoid(fibS) if fibS.any() else ext(LAT + POST, B.tband(.88, .92)))
    sm_ = con('sm', Z[4])
    B.add('smGroove', B.medoid(sm_) if sm_.sum() > 3 else ext(POST + MED, B.tband(.9, .94)))
    B.add('poplNotch', ext(POST + LAT * .4, B.tband(.93, .97) & (v[:, 0] < xm)))
    so_ = con('sol', Z[6])
    B.add('soleal', B.medoid(so_) if so_.sum() > 3 else ext(POST, B.tband(.72, .75)))
    B.add('antBorder', ext(ANT, B.tband(.48, .52)))
    B.add('medBorder', ext(MED + POST, B.tband(.48, .52)))
    B.add('ioBorder', ext(LAT + POST * .2, B.tband(.48, .52)))
    B.add('medSurf', ext(MED + ANT, B.tband(.38, .42)))
    B.add('latSurf', ext(LAT + ANT * .6, B.tband(.6, .64)))
    B.add('postSurf', ext(POST, B.tband(.45, .5)))
    B.add('fibNotch', B.medoid(fibN) if fibN.any() else ext(LAT, B.tband(.03, .08)))
    B.add('medMall', ext(DOWN + MED * .3, mall) if mall.any() else ext(MED + DOWN, low))
    B.add('tpGroove', ext(POST, mall) if mall.any() else ext(POST + MED, low))
    B.add('infArt', B.medoid(talS) if talS.any() else ext(DOWN, low))
    # ---- স্কিম্যাটিক nerve ও নালী
    sa = B.surf_at
    ata = [sa(.84, LAT + POST * .3, 6), sa(.7, LAT + ANT * .2, 4), sa(.4, LAT + ANT * .4, 4), sa(.15, ANT + LAT * .3, 5), sa(.04, ANT, 7), sa(-.03, ANT, 9)]
    pta = [sa(.75, POST + LAT * .2, 18), sa(.45, POST + MED * .3, 12), sa(.2, POST + MED * .5, 8), sa(.07, POST + MED * .9, 6), sa(-.01, MED + DOWN * .5, 10)]
    tibN = [p + POST * 3.5 + LAT * 1.5 for p in pta]
    gsv = [sa(.9, MED + POST * .3, 8), sa(.6, MED + POST * .1, 6), sa(.3, MED, 5), sa(.12, MED + ANT * .5, 5), sa(.03, ANT + MED * .6, 7), sa(-.03, ANT + MED * .4, 10)]
    sapN = [p + POST * 2.5 for p in gsv]
    tubes = [('antTibA', 'artery', 'artery', '#e0443e', 1.5, smooth(np.array(ata), 2)), ('postTibA', 'artery', 'artery', '#e0443e', 1.6, smooth(np.array(pta), 2)),
             ('tibN', 'nerve', 'nerve', '#f2c230', 2.0, smooth(np.array(tibN), 2)), ('gsv', 'vein', 'vein', '#4a78e0', 2.0, smooth(np.array(gsv), 2)),
             ('sapN', 'nerve', 'nerve', '#f2c230', 1.0, smooth(np.array(sapN), 2))]
    lay = layers(B, [('sart', ['sart'], 800), ('gr', ['gr'], 700), ('st', ['st'], 800), ('sm', ['sm'], 900), ('pop', ['pop'], 900), ('sol', ['sol'], 1500),
                     ('fdl', ['fdl'], 1000), ('tp', ['tp'], 1200), ('ta', ['ta'], 1200)],
                [('femur', LB['femur'][0], 2500, 80), ('fibula', LB['fibula'][0], 1800), ('patella', LB['patella'][0], 1000), ('talus', TALUS, 1500),
                 ('iom', IOM_LEG, 1200)],
                tubes, crop=40)
    save('tibia', B.core(reg, part), lay)


# ================================================================ FIBULA
def fibula():
    B = LBone('fibula', 14000, 40000)
    v, t, n = B.v, B.t, B.n
    tib, tal = load(LB['tibia'][0]).vertices, load(TALUS).vertices
    dti, dta = cKDTree(tib).query(v)[0], cKDTree(tal).query(v)[0]
    stf = (dti < dti.min() + 4) & (t > .85)
    itf = (dti < 4) & (t < .22) & (t > .06)
    talF = (dta < dta.min() + 4) & (t < .2)
    head = t > .9
    neck = B.tband(.85, .9)
    mall = t < .17
    part = np.full(len(v), 3, np.uint8)
    part[head] = 1
    part[neck] = 2
    part[mall] = 4
    MUS = {1: ['bfl'], 2: ['edl'], 3: ['ehl'], 4: ['pt3'], 5: ['pl'], 6: ['pb'], 7: ['tp'], 9: ['sol'], 10: ['fhl']}
    Z = {1: (.92, 1, LAT + UP * .3, -.3), 2: (.25, .97, ANT + MED * .5, -.1), 3: (.3, .75, ANT + MED * .5, -.1), 4: (.1, .35, ANT + MED * .5, -.1),
         5: (.3, .98, LAT, -.1), 6: (.1, .7, LAT, -.1), 7: (.2, .9, MED + POST * .3, -.2), 9: (.7, 1, POST, -.2), 10: (.15, .75, POST + MED * .3, -.2)}
    reg = B.regions({k: m for k, m in MUS.items() if k not in (4, 7)}, [([LB['tibia'][0]], 4.0), ([TALUS], 4.0)], zones=Z)
    for r, k in ((4, 'pt3'), (7, 'tp')):
        d, _ = cKDTree(np.vstack([load(f).vertices for f in LM_[k]])).query(B.vb)
        u = (d < 3.8) & (reg == 0) & B.zone(Z[r], full=False)
        reg[u] = r
    reg[(stf | itf | talF)[B.near]] = ARTIC
    ext = B.ext
    B.add('head', ext(LAT + UP * .3, head))
    B.add('styloid', ext(UP + POST * .3, head))
    B.add('headFacet', B.medoid(stf) if stf.any() else ext(MED + UP, head))
    B.add('neck', ext(LAT + POST * .3, neck))
    B.add('antBorder', ext(ANT, B.tband(.5, .54)))
    B.add('ioBorder', ext(MED + ANT * .3, B.tband(.5, .54)))
    B.add('postBorder', ext(POST + LAT * .3, B.tband(.5, .54)))
    B.add('medCrest', ext(POST + MED, B.tband(.45, .5)))
    B.add('subcut', ext(LAT + ANT * .3, B.tband(.17, .24)))
    B.add('latMall', ext(DOWN, mall))
    B.add('mallFossa', ext(POST + MED + DOWN * .3, mall & ~talF & (n @ MED > .2)) if (mall & ~talF & (n @ MED > .2)).any() else ext(POST + MED, mall))
    B.add('talarFacet', B.medoid(talF) if talF.any() else ext(MED, mall))
    B.add('perGroove', ext(POST, B.tband(.06, .14)))
    B.add('itfArea', B.medoid(itf) if itf.any() else ext(MED, B.tband(.14, .2)))
    sa = B.surf_at
    cpn = [sa(.99, POST + LAT * .2, 14) + UP * 22, sa(.95, POST + LAT * .7, 6), sa(.89, LAT + POST * .2, 3.5), sa(.875, LAT + ANT * .6, 3.5), sa(.86, ANT + MED * .2, 4)]
    dpn = [cpn[-1], sa(.75, ANT + MED * .6, 8), sa(.5, ANT + MED * .9, 10)]
    spn = [cpn[-1], sa(.75, LAT + ANT * .2, 7), sa(.45, LAT + ANT * .3, 8)]
    ata = [sa(.9, MED + POST * .3, 8), sa(.86, MED, 7), sa(.8, MED + ANT * .5, 9), sa(.55, MED + ANT * .8, 11)]
    pera = [sa(.82, POST + MED * .4, 10), sa(.5, POST + MED, 5), sa(.2, POST + MED, 5), sa(.12, MED + POST * .3, 7)]
    tubes = [('cpn', 'nerve', 'nerve', '#f2c230', 1.8, smooth(np.array(cpn), 2)), ('dpn', 'nerve', 'nerve', '#f2c230', 1.2, smooth(np.array(dpn), 1)),
             ('spn', 'nerve', 'nerve', '#f2c230', 1.2, smooth(np.array(spn), 1)), ('antTibA', 'artery', 'artery', '#e0443e', 1.5, smooth(np.array(ata), 1)),
             ('perA', 'artery', 'artery', '#e0443e', 1.3, smooth(np.array(pera), 1))]
    lay = layers(B, [('bfl', ['bfl'], 900), ('edl', ['edl'], 1100), ('ehl', ['ehl'], 800), ('pt3', ['pt3'], 600), ('pl', ['pl'], 1100), ('pb', ['pb'], 1000),
                     ('tp', ['tp'], 1000), ('sol', ['sol'], 1300), ('fhl', ['fhl'], 1000)],
                [('tibia', LB['tibia'][0], 2500), ('talus', TALUS, 1500), ('femur', LB['femur'][0], 1500, 60), ('iom', IOM_LEG, 1200)],
                tubes, crop=40)
    save('fibula', B.core(reg, part), lay)


# ================================================================ FOOT (২৬টা হাড় এক মেশে, hand()-এর মতো)
TARS = [('talus', TALUS), ('calc', CALC), ('navic', NAVIC), ('cuboid', CUBOID)] + CUNE
FOOT = TARS + MTS + TPH
FNF = lambda k: 4200 if k in dict(TARS) else 2400 if k.startswith('mt') else 1000


def _fine(m, n):
    """নিচু রেজোলিউশনের MRI হাড়: রৈখিক ভাগ করে n-এর বেশি face, তারপর n-এ নামানো (এলাকার সীমানা মসৃণ)"""
    while len(m.faces) < n * 1.5:
        m = m.subdivide()
    return decimate(m, n)


def _foot_axes(D):
    """পায়ের দিক: dist = গোড়ালি → ২য় metatarsal-এর head; dors = উপরে; med = ১ম metatarsal-এর দিকে"""
    cc = D['calc'].vertices.mean(0)
    m2 = D['mt2'].vertices
    head = m2[np.argmax((m2 - cc) @ unit(m2.mean(0) - cc))]
    dist = unit(head - cc)
    dors = unit(UP - (UP @ dist) * dist)
    med = unit(D['mt1'].vertices.mean(0) - D['mt5'].vertices.mean(0))
    med = unit(med - (med @ dist) * dist - (med @ dors) * dors)
    return dist, dors, med


def _foot_joints(D, tib, fib):
    """পায়ের সব joint: দুই দল হাড়ের মুখোমুখি তলের মাঝখান। k = B.JOINTS-এর key"""
    dist, dors, med = _foot_axes(D)
    cv, tv = D['calc'].vertices, D['talus'].vertices
    tc = tv.mean(0) @ dist
    pr = (cv @ dist)
    post_c, ant_c = cv[pr < tc], cv[(pr > tc + 4)]
    th = tv[(tv @ dist) > tc + 8]                     # talus-এর head
    tb = tv[(tv @ dist) < tc + 4]                     # talus-এর body
    V = lambda *ks: np.vstack([D[k].vertices for k in ks])
    pairs = [('ankle', np.vstack([tib, fib]), tb), ('subtalar', tb, post_c), ('tcn', th, np.vstack([D['navic'].vertices, ant_c])),
             ('cc', cv, D['cuboid'].vertices),
             ('it', D['navic'].vertices, V('cun1', 'cun2', 'cun3')), ('it', V('cun1'), V('cun2')), ('it', V('cun2'), V('cun3')), ('it', V('cun3'), V('cuboid')),
             ('tmt', V('cun1'), V('mt1')), ('tmt', V('cun2'), V('mt2')), ('tmt', V('cun3'), V('mt3')), ('tmt', V('cuboid'), V('mt4')), ('tmt', V('cuboid'), V('mt5')),
             ('imt', V('mt2'), V('mt3')), ('imt', V('mt3'), V('mt4')), ('imt', V('mt4'), V('mt5'))]
    pairs += [('mtp', V(f'mt{n}'), V(f'pp{n}')) for n in (1, 2, 3, 4, 5)]
    pairs += [('fpip', V(f'pp{n}'), V(f'mp{n}')) for n in (3, 2, 4, 5)] + [('fdip', V(f'mp{n}'), V(f'dp{n}')) for n in (3, 2, 4, 5)] + [('fip1', V('pp1'), V('dp1'))]
    out, seen = [], set()
    for k, a, b in pairs:
        pt, _ = joint_point(a, b, 1.5)
        out.append((k, pt, k not in seen)); seen.add(k)
    return out


def foot():
    D = {k: load(f) for k, f in FOOT}
    tibM, fibM = load(LB['tibia'][0]), load(LB['fibula'][0])
    V = np.vstack([m.vertices for m in D.values()])
    C = (V.min(0) + V.max(0)) / 2
    F = Frame(C)
    dist, dors, med = _foot_axes(D)
    lat, plan, prox = -med, -dors, -dist
    ids = {k: i + 1 for i, (k, _) in enumerate(FOOT)}
    vs, fs, part, offs = [], [], [], 0
    for k, _ in FOOT:
        v, f = _fine(D[k], FNF(k))
        vs.append(v); fs.append(np.asarray(f) + offs); part.append(np.full(len(v), ids[k], np.uint8)); offs += len(v)
    vb, fb, part = np.vstack(vs), np.vstack(fs), np.concatenate(part)
    T = cKDTree(vb)
    # muscle-এর এলাকা: স্ক্যানের muscle/tendon হাড়ের ২.৫ মিমির মধ্যে, Datta-র বলা হাড়ের উপরে
    MUS = {1: 'tc', 2: 'plant', 3: 'ta', 4: 'tp', 5: 'pl', 6: 'pb', 7: 'pt3', 9: 'edb', 10: 'ehb', 11: 'ehl', 12: 'edl', 13: 'fhl', 14: 'fdl',
           15: 'fdb', 16: 'abh', 17: 'adh', 18: 'fhb', 19: 'fdmb', 20: 'dio', 21: 'pio', 22: 'adm', 23: 'fa'}
    MM = dict(limb.M)
    THR = {'ta': 3.5, 'pb': 3.5, 'pt3': 3.5, 'plant': 3.5, 'tp': 3.0, 'ehb': 3.0, 'edl': 3.5, 'fhl': 3.0, 'fdl': 3.5, 'tc': 3.0}
    mt = lambda *n: [f'mt{i}' for i in n]
    ON = {1: ['calc'], 2: ['calc'], 3: ['cun1', 'mt1'], 4: ['navic', 'cun1', 'cun2', 'cun3', 'cuboid', 'calc'] + mt(2, 3, 4), 5: ['cun1', 'mt1'], 6: ['mt5'],
          7: ['mt5'], 9: ['calc'], 10: ['calc', 'pp1'], 11: ['dp1'], 12: ['mp2', 'mp3', 'mp4', 'mp5', 'dp2', 'dp3', 'dp4', 'dp5'], 13: ['dp1'],
          14: ['dp2', 'dp3', 'dp4', 'dp5'], 15: ['calc', 'mp2', 'mp3', 'mp4', 'mp5'], 16: ['calc', 'pp1'], 17: mt(2, 3, 4) + ['pp1'],
          18: ['cuboid', 'cun3', 'pp1'], 19: ['mt5', 'pp5'], 20: mt(1, 2, 3, 4, 5) + ['pp2', 'pp3', 'pp4'], 21: mt(3, 4, 5) + ['pp3', 'pp4', 'pp5'],
          22: ['calc', 'pp5'], 23: ['calc']}
    reg = np.zeros(len(vb), np.uint8)
    dmin = np.full(len(vb), 99.)
    musv = {}
    for r, k in MUS.items():
        musv[k] = np.vstack([load(f).vertices for f in MM[k]])
        d, _ = cKDTree(musv[k]).query(vb)
        u = (d < THR.get(k, 2.5)) & (d < dmin) & np.isin(part, [ids[b] for b in ON[r]])
        reg[u] = r; dmin[u] = d[u]
    # EHL-এর tendon স্ক্যানে distal phalanx পর্যন্ত পৌঁছায় না: বইয়ের জায়গায় (distal phalanx-এর base-এর পিঠে) স্কিম্যাটিক
    nbv = trimesh.Trimesh(vb, fb, process=False).vertex_normals
    q = np.where(part == ids['dp1'])[0]
    pq = vb[q] @ dist
    reg[q[(nbv[q] @ dors > .35) & (pq < pq.min() + .45 * np.ptp(pq))]] = 11
    # জোড়ার তল: প্রতিটা পাশের হাড়ের সবচেয়ে কাছের অংশ (MRI-তে জোড়ায় ফাঁক থাকে); ankle-এর জন্য tibia আর fibula
    oth = {k: cKDTree(np.asarray(_fine(D[k], FNF(k))[0])) for k, _ in FOOT}
    oth['tib'] = cKDTree(tibM.vertices); oth['fib'] = cKDTree(fibM.vertices)
    for k, _ in FOOT:
        own = np.where(part == ids[k])[0]
        for o, t in oth.items():
            if o == k:
                continue
            d, _ = t.query(vb[own])
            if d.min() < 5:
                reg[own[d < d.min() + 1.8]] = ARTIC
    # ছোট ফুটো ভরাট (পাশের বেশিরভাগ যে muscle-এর)
    nb = [[] for _ in range(len(vb))]
    for a, b, c in fb:
        nb[a] += [b, c]; nb[b] += [a, c]; nb[c] += [a, b]
    for _ in range(2):
        new = reg.copy()
        for i in np.where(reg == 0)[0]:
            lab = reg[nb[i]]; lab = lab[(lab != 0) & (lab != ARTIC)]
            if len(lab) >= max(3, .6 * len(nb[i])):
                u, c = np.unique(lab, return_counts=True); new[i] = u[np.argmax(c)]
        reg = new
    e = pack(F, 'foot', 'bone', vb, fb, reg)
    e['p'] = base64.b64encode(part.tobytes()).decode()
    core = dict(scale=limb.SCALE, meshes=[e], lm=[], ids=ids, meta=dict(dist=F.tf_dir(dist).round(3).tolist(), dors=F.tf_dir(dors).round(3).tolist()))
    lm = core['lm']

    def addp(id_, p, n):
        lm.append(dict(id=id_, p=F.tf(p).round(2).tolist(), n=unit(F.tf_dir(n)).round(3).tolist()))

    def ext(k, d, mask=None):
        vv, nn = D[k].vertices, D[k].vertex_normals
        idx = np.arange(len(vv)) if mask is None else np.where(mask(vv))[0]
        i = idx[np.argmax(vv[idx] @ unit(d))]
        return vv[i], nn[i]
    cv = D['calc'].vertices
    cpr = lambda a, b: (lambda vv: ((vv @ dist) > np.quantile(cv @ dist, a)) & ((vv @ dist) < np.quantile(cv @ dist, b)))
    tv = D['talus'].vertices
    tpr = lambda a, b: (lambda vv: ((vv @ dist) > np.quantile(tv @ dist, a)) & ((vv @ dist) < np.quantile(tv @ dist, b)))
    for id_, k, d, mask in [
            ('talHead', 'talus', dist + med * .35 - dors * .2, None), ('talTroch', 'talus', dors - dist * .1, None), ('talNeck', 'talus', dors + med * .3, tpr(.55, .75)),
            ('talLatProc', 'talus', lat - dors * .4, tpr(.15, .5)), ('talPost', 'talus', prox - dors * .2, None),
            ('calPost', 'calc', prox + dors * .1, None), ('calTubMed', 'calc', plan + med * .5 + prox * .3, cpr(0, .3)), ('calTubLat', 'calc', plan + lat * .5 + prox * .3, cpr(0, .3)),
            ('calAntTub', 'calc', plan + dist * .2, cpr(.62, .9)), ('sustent', 'calc', med + dors * .15, cpr(.45, .8)), ('peronTroch', 'calc', lat - dors * .2, cpr(.45, .75)),
            ('calDors', 'calc', dors + dist * .2, cpr(.7, .95)), ('calCub', 'calc', dist, None),
            ('navTub', 'navic', med - dors * .35, None), ('cubGroove', 'cuboid', plan + lat * .45 + dist * .2, None), ('cubTub', 'cuboid', plan, None),
            ('cun1', 'cun1', med + dors * .3, None), ('cun2', 'cun2', dors, None), ('cun3', 'cun3', dors, None),
            ('mt1Head', 'mt1', dist + plan * .7, None), ('mt2Base', 'mt2', prox + dors * .5, None), ('mt5Tub', 'mt5', prox + lat * .9, None),
            ('mt3Head', 'mt3', dist, None), ('pp1Base', 'pp1', prox + dors * .3, None), ('mp3', 'mp3', dors, None), ('dpTuft', 'dp3', dist + plan * .6, None),
            ('dp1', 'dp1', dist + dors * .3, None)]:
        p, n_ = ext(k, d, mask)
        addp(id_, p, n_)
    # muscle মেশ (layer muscle), tibia ও fibula-র নিচের অংশ (layer vert)
    lay = dict(meshes=[], tubes=[], spheres=[], anchors={})
    for k in MUS.values():
        for i, fm in enumerate(MM[k]):
            m = load(fm)
            d, _ = T.query(m.vertices)
            kf = (d < 30)[m.faces].all(1)
            if kf.sum() < 30:
                continue
            mm = trimesh.Trimesh(m.vertices, m.faces[kf], process=False); mm.remove_unreferenced_vertices()
            v, f = decimate(mm, 900 if k in ('dio', 'pio', 'fdb', 'abh', 'adh', 'tc') else 600)
            lay['meshes'].append(pack(F, f'{k}{i}', 'muscle', v, f, key=k))
    v, f = decimate(load(LPL), 1500)
    e2 = pack(F, 'lpl', 'organ', v, f, key='lpl'); e2['layer'] = 'organ'; lay['meshes'].append(e2)
    lay['anchors']['lpl'] = F.tf(load(LPL).vertices.mean(0) + plan * 3).round(2).tolist()
    for k, m in (('tibia', tibM), ('fibula', fibM)):
        mm = limb.crop_plane(m, V, 60)
        v, f = decimate(mm, 1500); e2 = pack(F, k, 'vert', v, f, key=k); e2['layer'] = 'vert'; lay['meshes'].append(e2)
    # nerve ও নালী (স্কিম্যাটিক): ankle-এর সামনে dorsalis pedis → ১ম intermetatarsal ফাঁক → deep plantar branch;
    # medial malleolus-এর পেছনে posterior tibial artery → medial ও lateral plantar → plantar arch (deep plantar branch-এর সাথে ঠিক মেলে)
    top = lambda k, o=4: (lambda vv: vv[np.argmax(vv @ dors)] + dors * o)(D[k].vertices)
    bot = lambda k, o=6: (lambda vv: vv[np.argmax(vv @ plan)] + plan * o)(D[k].vertices)
    tibv = tibM.vertices
    mal = tibv[np.argmax(tibv @ (med - dors * .4))]                    # medial malleolus-এর ডগা
    gap1 = (ext('mt1', prox)[0] + ext('mt2', prox)[0]) / 2 + dist * 8   # ১ম intermetatarsal ফাঁকের পেছনের প্রান্ত
    gap1d = gap1 + dors * (np.ptp(D['mt1'].vertices @ dors) * .45)
    gap1p = gap1 - dors * (np.ptp(D['mt1'].vertices @ dors) * .45)
    ank = tv[np.argmax(tv @ (dors + dist * .3))] + dors * 6
    dp = smooth([ank + dors * 30 - dist * 6, ank, top('talus', 4) * 0 + (top('navic') + ank) / 2, top('navic'), top('cun2'), gap1d, (gap1d + gap1p) / 2, gap1p])
    pta0 = mal + prox * 10 - dors * 4
    bif = (ext('calc', med + dors * .15, cpr(.45, .8))[0]) + med * 8 - dors * 10     # sustentaculum-এর নিচে
    mpa = smooth([bif, bot('navic', 7) + med * 6, bot('cun1', 7) + med * 4, bot('mt1', 7) + med * 3, ext('mt1', dist + plan * .7)[0] + plan * 5 + med * 4])
    def bbase(k, o=5, f=.3):   # metatarsal-এর base-এর plantar বিন্দু (পেছনের ৩০%)
        vv = D[k].vertices; pq = vv @ dist; w = vv[pq < pq.min() + f * np.ptp(pq)]
        return w[np.argmax(w @ plan)] + plan * o
    b5 = bbase('mt5', 6, .25) + med * 5
    lpa = smooth([bif, bot('calc', 9) * .55 + bot('cuboid', 7) * .45 + med * 4, bot('cuboid', 7) + med * 2, b5])
    arch = smooth([b5] + [bbase(f'mt{n}', 4) for n in (4, 3)] + [bbase('mt2', 3) * .6 + gap1p * .4, gap1p], 3)
    pta = smooth([pta0 + dors * 40 + prox * 4, pta0, (pta0 + bif) / 2 - dors * 2, bif])
    tubes = [('dpA', 'artery', '#e0443e', 1.5, dp), ('ptA', 'artery', '#e0443e', 1.6, pta), ('mpA', 'artery', '#e0443e', 1.1, mpa),
             ('lpA', 'artery', '#e0443e', 1.3, lpa), ('arch', 'artery', '#e0443e', 1.2, arch)]
    off = lambda P, o: np.asarray(P) + o
    tubes += [('dpN', 'nerve', '#f2c230', 1.1, off(dp[:6], lat * 3.5)), ('tibN', 'nerve', '#f2c230', 1.7, off(pta, prox * 4)),
              ('mpN', 'nerve', '#f2c230', 1.1, off(mpa, lat * 3)), ('lpN', 'nerve', '#f2c230', 1.1, off(lpa, prox * 3.5))]
    for key, layer, col, r, P in tubes:
        lay['tubes'].append(dict(key=key, layer=layer, group=layer, col=col, r=r, pts=F.tf(np.asarray(P)).round(2).tolist()))
        lay['anchors'][key] = F.tf(np.asarray(P)[len(P) // 2]).round(2).tolist()
    print('arch-dp gap', np.linalg.norm(arch[-1] - dp[-1]).round(2), 'lpa-arch', np.linalg.norm(lpa[-1] - arch[0]).round(2))
    # "কোনটা?" ট্রেনার: সাতটা tarsal (ডান)
    items = []
    for k, f in TARS:
        m = load(f); Fk = Frame((m.bounds[0] + m.bounds[1]) / 2); v, ff = _fine(m, 3000)
        it = pack(Fk, k, 'which', v, ff); it['k'] = k; items.append(it)
    limb.write_js(os.path.join(limb.ROOT, 'foot', 'data', 'which.js'), 'window.WHICH', dict(items=items))
    # ডান না বাম: calcaneus; উত্তরের পর talus আর cuboid, আর তিন joint
    core['side'] = {}
    for side, conv in (('R', lambda f: f), ('L', left_of)):
        Ds = {k: load(conv(f)) for k, f in (('calc', CALC), ('talus', TALUS), ('cuboid', CUBOID), ('navic', NAVIC), ('mt1', MTS[0][1]), ('mt2', MTS[1][1]), ('mt5', MTS[4][1]))}
        cm = Ds['calc']; Fr = Frame((cm.bounds[0] + cm.bounds[1]) / 2)
        v, f = _fine(cm, 3000)
        core['side'][side] = pack(Fr, 'side' + side, 'side', v, f)
        core['side']['nb' + side] = [pack(Fr, k, 'side', *decimate(Ds[k], 1600), key=k) for k in ('talus', 'cuboid')]
        di, do, me = _foot_axes(Ds)
        cvs, tvs = cm.vertices, Ds['talus'].vertices
        tc = tvs.mean(0) @ di
        js = []
        for k, a, b in (('subtalar', cvs[(cvs @ di) < tc], tvs[(tvs @ di) < tc + 4]), ('tcn', cvs[(cvs @ di) > tc + 4], tvs[(tvs @ di) > tc + 8]), ('cc', cvs, Ds['cuboid'].vertices)):
            pt, _ = joint_point(a, b, 1.5)
            js.append(dict(k=k, p=Fr.tf(pt).round(1).tolist()))
        core['side']['j' + side] = js
    core['joints'] = [dict(k=k, p=F.tf(pt).round(1).tolist(), lab=l) for k, pt, l in _foot_joints(D, tibv, fibM.vertices)]
    # joint mode-এর 'ডান | বাম': পুরো বাম পা (২৬ হাড়), বাম tibia-fibula-র নিচের অংশ, বাম পাশের সব joint
    DL = {k: load(left_of(f)) for k, f in FOOT}
    VL = np.vstack([m.vertices for m in DL.values()])
    FLf = Frame((VL.min(0) + VL.max(0)) / 2)
    vs, fs, pl_, offs = [], [], [], 0
    for k, _ in FOOT:
        v, f = _fine(DL[k], FNF(k))
        vs.append(v); fs.append(np.asarray(f) + offs); pl_.append(np.full(len(v), ids[k], np.uint8)); offs += len(v)
    eL = pack(FLf, 'footL', 'lr', np.vstack(vs), np.vstack(fs))
    eL['p'] = base64.b64encode(np.concatenate(pl_).tobytes()).decode()
    tL, fL = load(left_of(LB['tibia'][0])), load(left_of(LB['fibula'][0]))
    nbL = [pack(FLf, k, 'lr', *decimate(limb.crop_plane(m, VL, 60), 1500), key=k) for k, m in (('tibia', tL), ('fibula', fL))]
    jL = [dict(k=k, p=FLf.tf(pt).round(1).tolist(), lab=l) for k, pt, l in _foot_joints(DL, tL.vertices, fL.vertices)]
    core['lr'] = dict(L=dict(bone=eL, nb=nbL, j=jL))
    save('foot', core, lay)


if __name__ == '__main__':
    names = sys.argv[1:] or ['hipbone']
    for nm in names:
        globals()[nm]()
