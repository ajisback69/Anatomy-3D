"""Rectum ও anal canal। BodyParts3D rectum FMA14544 (নিচে anal canal সহ এক নল), external anal sphincter FMA21930, puborectalis FMA45856/7।
লেখা: Datta I, The Alimentary System: Rectum, Anal canal, বইয়ের পৃ. 193–202 (PDF = বই + 14)।

জ্যামিতি: উপরের মাথা = sigmoid colon-এর ছোঁয়া, নিচের মাথা = anus (সবচেয়ে নিচের বিন্দু); s = geodesic ratio।
ano-rectal junction = কেন্দ্ররেখার যে বিন্দু puborectalis sling-এর পেছনের অংশের সবচেয়ে কাছে।
anal canal-এর তিন area Datta-র অনুপাতে (upper 15 : intermediate 15 : lower 8 মিমি) মাপা দৈর্ঘ্যে ভাগ।
p: 1 upper third, 2 middle third, 3 lower third (ampulla), 4 anal canal upper area, 5 intermediate area (pecten), 6 lower area (anal verge)
r: 1 সামনে (মুক্ত), 2 পেছনে (মুক্ত), 3 bladder, 4 prostate, 5 seminal vesicle, 6 vas deferens, 7 urethra, 8 (articular, ব্যবহার নয়),
   9 sacrum, 10 piriformis, 11 coccygeus, 12 levator ani (pubococcygeus/iliococcygeus), 13 puborectalis, 14 external sphincter,
   15 sigmoid colon/small gut, 16 internal iliac vessels, 17 ureter
t: 1 superior rectal, 2 middle rectal, 3 inferior rectal
ch.peri: 1 সামনে ও দুই পাশে peritoneum, 2 শুধু সামনে, 3 non-peritoneal
ch.dev: 1 hindgut (pre-allantoic), 2 endodermal cloaca, 3 ectodermal proctodeum
ch.vein: 1 portal (superior rectal), 2 systemic (middle rectal), 3 systemic (inferior rectal)
ch.lymph: 1 left common iliac / inferior mesenteric, 2 internal iliac, 3 superficial inguinal (horizontal set)
ch.nerve: 1 autonomic (ব্যথা কম), 2 somatic (inferior rectal nerve)
"""
import os, sys, json
import numpy as np
import trimesh
from scipy.spatial import cKDTree
sys.path.insert(0, os.path.dirname(__file__))
from common import load, Frame, pack, write_js
from lungs import b64
from vessels import unit, centreline, oriented, smooth_path, Tubes, aorta_tube
from organ import Levels, vote, ball_major, march, tube_axis, wall, frame_at, ring_pts, add_ctx, sheet, ring_tube

OUT = os.path.join(os.path.dirname(__file__), '..', 'bones', 'rectum', 'data')
NB = dict(colon='FMA14543nsn', bladder='FMA15900', prostate='FMA9600', svR='FMA19387', svL='FMA19388', vdR='FMA19235', vdL='FMA19236',
          urethra='FMA19667', sacrum='FMA16202', hipR='FMA16586', hipL='FMA16587', pirR='FMA22340', pirL='FMA22341', cocR='FMA46443',
          cocL='FMA46444', pcR='FMA45854', pcL='FMA45855', icR='FMA45858', icL='FMA45859', prR='FMA45856', prL='FMA45857', eas='FMA21930',
          iiaR='FMA18809', iiaL='FMA18810', iivR='FMA18887', iivL='FMA18888', eiaR='FMA18806', eiaL='FMA18807', ciaR='FMA14765', ciaL='FMA14766',
          civR='FMA21387', civL='FMA21388', ureR='FMA15571', ureL='FMA15572', aorta='FMA3784', ima='FMA14750', ileum='FMA7208', L5='FMA13076',
          ivc='FMA10951')


def main():
    raw = load('FMA14544')
    re_ = raw.subdivide() if len(raw.vertices) < 8000 else raw.copy()
    trimesh.smoothing.filter_taubin(re_, iterations=4)
    v, f = re_.vertices, re_.faces
    vn = re_.vertex_normals; nbrs = re_.vertex_neighbors
    nb = {k: load(x) for k, x in NB.items()}
    nbt = {k: cKDTree(m.vertices) for k, m in nb.items()}
    LV = Levels(['L4', 'L5'])
    C0 = (v.min(0) + v.max(0)) / 2
    F = Frame(C0)
    LM, meas = [], {}
    lay = dict(meshes=[], tubes=[], spheres=[], anchors={})
    TB = Tubes(lay, F, LM); lm = TB.lm
    XM = float(nb['sacrum'].vertices[:, 0].mean())

    # sacral লেভেল: sacrum-এর সামনের (pelvic) পৃষ্ঠ উপর থেকে নিচে ৫ ভাগ
    sv = nb['sacrum'].vertices; sfront = sv[np.abs(sv[:, 0] - XM) < 12]
    z_top, z_bot = sfront[:, 2].max(), sfront[:, 2].min()
    def sacral(z):
        if z > z_top:
            return 'S1-এর উপরে'
        if z < z_bot:
            return f'sacrum-এর নিচে (coccyx-এর লেভেলে, sacrum-এর শেষের {abs(z - z_bot) / 10:.1f} সেমি নিচে)'
        k = int((z_top - z) / (z_top - z_bot) * 5) + 1
        return f'S{min(k, 5)}'

    # ---------------- মাথা, কেন্দ্ররেখা
    dC = nbt['colon'].query(v)[0]
    top = np.where(dC < 4)[0]
    if len(top) < 5:
        top = np.argsort(dC)[:40]
    anus_i = int(np.argmin(v[:, 2]))
    NBIN = 120
    s, bins, cl, arc, tg, rb = tube_axis(re_, anus_i, top, NBIN)      # bin 0 = anus, শেষ bin = recto-sigmoid junction
    H = arc[-1]
    # ano-rectal junction: puborectalis-এর পেছনের sling
    pr = np.vstack([nb['prR'].vertices, nb['prL'].vertices])
    sling = pr[pr[:, 1] > pr[:, 1].max() - 6]; zs = float(np.median(sling[:, 2]))      # rectum-এর পেছনের U-sling
    b_ar = int(np.argmin(np.abs(cl[:NBIN // 2, 2] - zs)))
    Lac = arc[b_ar]
    a_low, a_int = Lac * 8 / 38, Lac * 23 / 38                          # anal verge ৮ মিমি, pectinate পর্যন্ত ২৩ মিমি
    bA = lambda x: int(np.argmin(np.abs(arc - x)))
    b_hil, b_pec = bA(a_low), bA(a_int)
    Lr = H - Lac
    b_t1, b_t2 = bA(Lac + Lr / 3), bA(Lac + 2 * Lr / 3)
    p = np.where(bins < b_hil, 6, np.where(bins < b_pec, 5, np.where(bins < b_ar, 4, np.where(bins < b_t1, 3, np.where(bins < b_t2, 2, 1))))).astype(np.uint8)
    p = vote(p, nbrs, 2)
    meas['len'] = dict(total=round(H / 10, 1), rect=round(Lr / 10, 1), anal=round(Lac / 10, 1))
    meas['top'] = sacral(cl[-1][2]); meas['ar'] = sacral(cl[b_ar][2])
    meas['arFromCoccyx'] = round(float(np.linalg.norm((cl[b_ar] - sv[np.argmin(sv[:, 2])])[[1, 2]])) / 10, 1)
    meas['width'] = dict(up=round(float(2 * np.median(rb[b_t2:])) / 10, 1), amp=round(float(2 * rb[b_ar:b_t1].max()) / 10, 1))

    # ---------------- বাঁক: sagittal (y-z) আর lateral (x)
    rr = slice(b_ar, NBIN)
    xs = cl[rr, 0] - XM
    for _ in range(6):
        xs[1:-1] = (xs[:-2] + 2 * xs[1:-1] + xs[2:]) / 4
    ext = [i for i in range(4, len(xs) - 4) if (xs[i] - xs[i - 4]) * (xs[i + 4] - xs[i]) <= 0]
    ext2 = []
    for i in sorted(ext, key=lambda i: -abs(xs[i])):
        if all(abs(i - j) > 12 for j in ext2):
            ext2.append(i)
    ext = sorted(ext2[:3], reverse=True)                                   # উপর থেকে নিচে
    lat = [(b_ar + i, 'R' if xs[i] < 0 else 'L') for i in ext]
    meas['lat'] = [dict(side=sd, level=sacral(cl[b][2]), dx=round(float(cl[b][0] - XM) / 10, 1)) for b, sd in lat]
    # sacral flexure: rectum-এর সবচেয়ে পেছনের বিন্দু; perineal flexure: ano-rectal junction
    b_sac = b_ar + int(np.argmax(cl[rr, 1]))
    lm('flexSac', wall(v, vn, bins, cl, b_sac, [0, 1, 0]), [0, 1, 0], ['curves'])
    lm('flexPer', wall(v, vn, bins, cl, b_ar, [0, -1, 0]), [0, -1, 0], ['curves', 'parts'])
    for j, (b, sd) in enumerate(lat[:3]):
        d = [-1, 0, 0] if sd == 'R' else [1, 0, 0]
        lm(f'lat{j + 1}', wall(v, vn, bins, cl, b, d), d, ['curves'])
    # ano-rectal ও perineal angle (সামনে থেকে না, পাশ থেকে): rectum-এর অক্ষ আর anal canal-এর অক্ষের কোণ
    ua = unit(cl[b_ar + 10] - cl[b_ar]); ub = unit(cl[max(0, b_ar - 10)] - cl[b_ar])
    meas['arAngle'] = round(float(np.degrees(np.arccos(np.clip(ua @ ub, -1, 1)))))

    # ---------------- সম্পর্ক
    ray = [(nb['bladder'], 3), (nb['prostate'], 4), (nb['svR'], 5), (nb['svL'], 5), (nb['vdR'], 6), (nb['vdL'], 6), (nb['urethra'], 7),
           (nb['sacrum'], 9), (nb['pirR'], 10), (nb['pirL'], 10), (nb['cocR'], 11), (nb['cocL'], 11), (nb['pcR'], 12), (nb['pcL'], 12),
           (nb['icR'], 12), (nb['icL'], 12), (nb['prR'], 13), (nb['prL'], 13), (nb['eas'], 14), (nb['colon'], 15), (nb['ileum'], 15),
           (nb['iiaR'], 16), (nb['iiaL'], 16), (nb['iivR'], 16), (nb['iivL'], 16), (nb['ureR'], 17), (nb['ureL'], 17)]
    hit, hitd = march(v, vn, ray, maxd=30)
    front = vn[:, 1] < 0
    r = np.where(front, 1, 2).astype(np.uint8)
    lim = np.where(np.isin(hit, [13, 14, 12]), 6, 22)
    ok = (hit > 0) & (hitd < lim); r[ok] = hit[ok]
    r = vote(ball_major(v, r, 6.0), nbrs, 3)
    meas['regN'] = {int(a): int(b) for a, b in zip(*np.unique(r, return_counts=True))}

    # ---------------- channel
    rel = v - cl[bins]; post = rel[:, 1] / (np.linalg.norm(rel, axis=1) + 1e-6)
    peri = np.full(len(v), 3, np.uint8)
    peri[(p == 1) & (post < .35)] = 1
    peri[(p == 2) & (post < -.35)] = 2
    peri = vote(peri, nbrs, 3)
    # Houston-এর ৩য় valve = ampulla-র উপরের সীমা (lower third-এর উপরে)
    b_v3 = b_t1
    dev = np.where(bins >= b_v3, 1, np.where(bins >= b_pec, 2, 3)).astype(np.uint8)
    vein = np.where(bins >= b_pec, np.where(p == 3, 2, 1), 3).astype(np.uint8)
    vein[(p == 4)] = 1
    lymph = np.where(bins >= b_t1, 1, np.where(bins >= b_pec, 2, 3)).astype(np.uint8)
    nerve = np.where(bins >= b_pec, 1, 2).astype(np.uint8)
    t = np.where(bins >= b_pec, 1, 3).astype(np.uint8)
    t[(p == 3) & (np.abs(rel[:, 0]) / (np.linalg.norm(rel, axis=1) + 1e-6) > .6)] = 2   # ampulla-র দুই পাশ: middle rectal (lateral ligament)
    t = vote(t, nbrs, 3)
    meas['pecFromAnus'] = round(a_int / 10, 1); meas['hilFromAnus'] = round(a_low / 10, 1)
    meas['v3FromAnus'] = round(float(arc[b_v3]) / 10, 1)

    # ---------------- ভেতর: Houston's valves, anal columns, anal valves, pectinate line, Hilton's line
    def shelf(key, b, side_deg, span=150, depth=.45):
        a_, c_ = frame_at(tg[b], (0, -1.0, 0))
        V1, V2 = [], []
        for th in np.radians(np.linspace(side_deg - span / 2, side_deg + span / 2, 18)):
            d = np.cos(th) * a_ + np.sin(th) * c_
            w = wall(v, vn, bins, cl, b, d, 1.0)
            V1.append(w); V2.append(w + (cl[b] - w) * depth * np.sin(np.radians(np.interp(th, [np.radians(side_deg - span / 2), np.radians(side_deg + span / 2)], [0, 180]))) + 1e-3)
        sheet(lay, F, key, 'valve', 'inside', V1, V2, n=4)
        TB.raw(key, smooth_path(np.array(V2), 3), '#f4acb7', 1.4, 'inside', 'valve', caps=True)
        TB.raw(key, smooth_path((np.array(V1) + np.array(V2)) / 2, 3), '#f4acb7', 1.0, 'inside', 'valve', caps=False)
        lm(key, V2[9], -unit(V2[9] - cl[b]), ['inside'])
    # দিক: frame-এর a = সামনে, c = tangent × সামনে; tangent উপরে হলে c = patient-এর ডানে (−x)
    def deg_for(b, want):
        a_, c_ = frame_at(tg[b], (0, -1.0, 0))
        return float(np.degrees(np.arctan2(np.dot(want, c_), np.dot(want, a_))))
    hv = {'hv3': (b_v3, unit([-1, -1, 0])), 'hv2': (bA(arc[b_v3] + 25), np.array([1.0, 0, 0])), 'hv4': (bA(max(arc[b_ar] + 5, arc[b_v3] - 25)), np.array([1.0, 0, 0])),
          'hv1': (bA(H - 12), np.array([-1.0, 0, 0]))}
    for k, (b, want) in hv.items():
        shelf(k, b, deg_for(b, want))
    meas['hv'] = {k: round(float(arc[b]) / 10, 1) for k, (b, _) in hv.items()}
    # anal column (৮টা) pectinate থেকে ano-rectal junction পর্যন্ত, নিচে anal valve
    pec_ring = ring_pts(v, vn, bins, cl, tg, b_pec, 1.2, 40)
    ring_tube(TB, 'pectinate', pec_ring, '#ff006e', .55, 'inside', 'line', mk=None)
    lm('pectinate', pec_ring[0], -unit(pec_ring[0] - cl[b_pec]), ['inside', 'water'])
    hil_ring = ring_pts(v, vn, bins, cl, tg, b_hil, 1.0, 40)
    ring_tube(TB, 'hilton', hil_ring, '#3a86ff', .5, 'inside', 'line')
    lm('hilton', hil_ring[10], -unit(hil_ring[10] - cl[b_hil]), ['inside', 'water'])
    a_, c_ = frame_at(tg[b_pec])
    for j in range(8):
        th = 2 * np.pi * j / 8
        d = np.cos(th) * a_ + np.sin(th) * c_
        col = [wall(v, vn, bins, cl, b, d, 1.4) for b in range(b_pec, b_ar + 1, 2)]
        TB.raw(f'col{j}', smooth_path(np.array(col), 3), '#c9184a', 1.1, 'inside', 'col', caps=True)
        th2 = 2 * np.pi * (j + 1) / 8
        cusp = [wall(v, vn, bins, cl, b_pec + (1 if abs(u - .5) < .3 else 0), np.cos(th + u * (th2 - th)) * a_ + np.sin(th + u * (th2 - th)) * c_, 1.3 + 1.2 * np.sin(np.pi * u)) for u in np.linspace(0, 1, 7)]
        TB.raw(f'av{j}', smooth_path(np.array(cusp), 2), '#ffafcc', .45, 'inside', 'line', caps=False)
    lm('col0', wall(v, vn, bins, cl, (b_pec + b_ar) // 2, a_, 1.4), -a_, ['inside'])
    lm('av0', wall(v, vn, bins, cl, b_pec, unit(a_ + c_ * .4), 1.6), -a_, ['inside'])

    # ---------------- sphincter: internal (স্কিম্যাটিক মোটা আংটি, anal canal-এর উপরের তিন-চতুর্থাংশ), external (স্ক্যান), puborectalis (স্ক্যান)
    for j, b in enumerate(range(b_hil, b_ar + 1, 2)):
        rg = ring_pts(v, vn, bins, cl, tg, b, -1.6, 28)
        ring_tube(TB, f'ias{j}', rg, '#e5989b', 1.5, 'sph', 'ias')
    lm('ias0', wall(v, vn, bins, cl, (b_hil + b_ar) // 2, [-1, 0, 0], -3.5), [-1, 0, 0], ['sph'])
    meas['ias'] = round(float(arc[b_ar] - arc[b_hil]) / 10, 1)
    for k in ('eas', 'prR', 'prL'):
        q = nb[k].vertices; i = np.argmin(q[:, 0] if k != 'prL' else -q[:, 0]) if k != 'eas' else np.argmin(q[:, 1])
        lm(k, q[i], [0, -1, 0] if k == 'eas' else ([-1, 0, 0] if k == 'prR' else [1, 0, 0]), ['sph'])
    lm('arRing', wall(v, vn, bins, cl, b_ar, [0, 1, 0], -6), [0, 1, 0], ['sph'])
    eas = nb['eas']; ez = eas.vertices[:, 2]
    meas['eas'] = round(float(np.ptp(ez)) / 10, 1)

    # ---------------- arteries: aorta → IMA → superior rectal; aorta → common iliac → internal iliac → middle rectal, internal pudendal → inferior rectal;
    #                  aorta → median sacral
    AC = dict(AO='#c62828', IMA='#6a040f', SR='#b5179e', MR='#e85d04', IR='#3a0ca3', IP='#7209b7', II='#d00000', MS='#9d0208', ST='#ff8fab')
    ao = nb['aorta'].vertices
    ima = nb['ima']; i0 = ima.vertices[np.argmin(cKDTree(ao).query(ima.vertices)[0])]
    bif = ao[np.argmin(ao[:, 2])]
    acl_, ar_ = aorta_tube(ao, (i0[2] + bif[2]) / 2 + 10, half=(i0[2] - bif[2]) / 2 + 20)
    TB.raw('aorta', acl_, AC['AO'], ar_, 'art', 'art', .5, 'blood')
    aon = lambda q: acl_[np.argmin(np.abs(acl_[:, 2] - q[2]))]
    lowp = acl_[np.argmin(acl_[:, 2])]
    IMA0 = oriented(centreline(ima, i0), i0)
    top_c = cl[-1]
    sr_div = cl[bA(H - 25)] + np.array([0, 1, 0]) * (rb[bA(H - 25)] + 8)        # recto-sigmoid-এর পেছনে S3-এ ভাগ
    IMT = TB.path('aIMA', np.vstack([aon(i0), IMA0, IMA0[-1] + (top_c + [0, 25, 10] - IMA0[-1]) * .5, top_c + np.array([0, 22, 8])]), AC['IMA'], 2.0, mk=.3)
    SR = TB.path('aSR', np.vstack([IMT[-1], top_c + [0, 16, -10], sr_div]), AC['SR'], 1.6, mk=.5)
    lm('srDiv', sr_div, [0, 1, 0], ['blood'])
    # ডান শাখা → anterior + posterior; বাঁ শাখা; প্রতিটা দেয়াল ফুঁড়ে নিচে নেমে pectinate-এ শেষ (straight vessel)
    pec_targets = []
    for nm, d, label in (('aSRl', [1, .4, 0], 'L'), ('aSRra', [-1, -.6, 0], 'RA'), ('aSRrp', [-1, .6, 0], 'RP')):
        d = unit(d)
        path = [sr_div]
        for b in range(bA(H - 30), b_pec - 1, -6):
            path.append(wall(v, vn, bins, cl, b, d, -2.0 if b > b_t1 else 1.6))
        path.append(wall(v, vn, bins, cl, b_pec, d, 1.6))
        P = TB.path(nm, np.array(path), AC['SR'], 1.0, mk=.35, step=7)
        pec_targets.append((P[-1], d))
    # internal iliac (স্ক্যান) → anterior division
    cia = {s_: nb['cia' + s_] for s_ in 'RL'}; iia = {s_: nb['iia' + s_] for s_ in 'RL'}
    for s_, sg in (('R', -1), ('L', 1)):
        c0 = cia[s_].vertices[np.argmax(cia[s_].vertices[:, 2])]
        CIA = TB.path(f'aCIA{s_}', np.vstack([lowp, oriented(centreline(cia[s_], c0), c0)]), AC['II'], 3.0, mk=.5)
        ii0 = iia[s_].vertices[np.argmax(iia[s_].vertices[:, 2])]
        IIA0 = oriented(centreline(iia[s_], ii0), ii0)
        IIA = TB.path(f'aIIA{s_}', np.vstack([CIA[-1], IIA0]), AC['II'], 2.4, mk=.5)
        # middle rectal: lateral ligament দিয়ে ampulla-র পাশে
        bm = (b_ar + b_t1) // 2
        mr_end = wall(v, vn, bins, cl, bm, [sg, 0, 0], -1.0)
        TB.path(f'aMR{s_}', np.vstack([IIA[-1], (IIA[-1] + mr_end) / 2 + [0, 6, 6], mr_end]), AC['MR'], 1.1, mk=.5)
        # internal pudendal: নিচে-পেছনে ischial spine-এর পাশ দিয়ে pudendal canal; inferior rectal ischio-rectal fossa পেরিয়ে anal canal-এ
        hp = nb['hip' + s_].vertices
        spine = hp[np.argmin(np.linalg.norm(hp - (cl[b_ar] + [sg * 40, 25, 10]), axis=1))]
        gsf = IIA[-1] + np.array([sg * 10, 14, -18])                       # greater sciatic foramen-এর দিকে (piriformis-এর নিচে)
        canal0 = spine + np.array([-sg * 3, -12, -6])                      # lesser sciatic foramen দিয়ে ফিরে pudendal canal-এর শুরু
        canal = cl[b_hil] + np.array([sg * 34, -2, 4])                     # ischio-rectal fossa-র lateral দেয়ালে
        IP = TB.path(f'aIP{s_}', np.vstack([IIA[-1], gsf, spine + [sg * 6, 6, 0], canal0, (canal0 + canal) / 2 + [sg * 3, 0, 0], canal]), AC['IP'], 1.3, mk=.45, step=7)
        # inferior rectal: pectinate-এ superior rectal-এর straight vessel-এর সাথে মেশে
        tk = {'R': 'aSRra', 'L': 'aSRl'}[s_]; tgt = TB.pts[tk][-1]
        mid = wall(v, vn, bins, cl, b_hil + 2, [sg, 0, 0], -6)
        TB.path(f'aIR{s_}', np.vstack([IP[-1], mid, tgt]), AC['IR'], 1.0, mk=.4)
    # median sacral: aorta-র ভাগের পেছন থেকে sacrum-এর সামনের মধ্যরেখা বরাবর
    sm = sfront[np.argsort(sfront[:, 2])[::-1]]
    msp = [lowp]
    for z in np.linspace(z_top - 5, z_bot + 5, 6):
        band = sfront[np.abs(sfront[:, 2] - z) < 4]
        if len(band):
            q = band[np.argmin(band[:, 1])]; msp.append(q + [0, -3, 0])
    TB.path('aMS', np.array(msp), AC['MS'], .9, mk=.6)
    # straight vessel মাপ চেক
    chk = TB.check([('IMA←aorta', 'aIMA', 'start', 'aorta'), ('SR←IMA', 'aSR', 'start', 'aIMA'), ('SRl←SR', 'aSRl', 'start', 'aSR'),
                    ('SRra←SR', 'aSRra', 'start', 'aSR'), ('SRrp←SR', 'aSRrp', 'start', 'aSR'), ('CIAR←aorta', 'aCIAR', 'start', 'aorta'),
                    ('CIAL←aorta', 'aCIAL', 'start', 'aorta'), ('IIAR←CIAR', 'aIIAR', 'start', 'aCIAR'), ('IIAL←CIAL', 'aIIAL', 'start', 'aCIAL'),
                    ('MRR←IIAR', 'aMRR', 'start', 'aIIAR'), ('MRL←IIAL', 'aMRL', 'start', 'aIIAL'), ('IPR←IIAR', 'aIPR', 'start', 'aIIAR'),
                    ('IPL←IIAL', 'aIPL', 'start', 'aIIAL'), ('IRR←IPR', 'aIRR', 'start', 'aIPR'), ('IRL←IPL', 'aIRL', 'start', 'aIPL'),
                    ('IRR→SR (pectinate)', 'aIRR', 'end', 'aSRra'), ('IRL→SR (pectinate)', 'aIRL', 'end', 'aSRl'), ('MS←aorta', 'aMS', 'start', 'aorta')])
    print('artery check (mm):', chk); meas['artMax'] = max(chk.values())
    lm('anaPec', pec_targets[0][0], -pec_targets[0][1], ['blood'])

    # ---------------- vein: internal venous plexus (pectinate-এর উপরে), external (anus-এর চারপাশে), piles-এর তিন জায়গা
    VC = '#4361ee'
    for j, b in enumerate(range(b_pec, b_ar + 1, 3)):
        rg = ring_pts(v, vn, bins, cl, tg, b, -.8, 30)
        ring_tube(TB, f'ivp{j}', rg + np.random.default_rng(j).normal(0, .5, rg.shape), VC, .6, 'vein', 'vein')
    for j, b in enumerate((0, 2)):
        rg = ring_pts(v, vn, bins, cl, tg, b, -1.5, 30)
        ring_tube(TB, f'evp{j}', rg, '#4895ef', .6, 'vein', 'vein')
    lm('ivp0', wall(v, vn, bins, cl, (b_pec + b_ar) // 2, [1, 0, 0], -1.5), [1, 0, 0], ['vein'])
    lm('evp0', wall(v, vn, bins, cl, 1, [0, -1, 0], -2), [0, -1, 0], ['vein'])
    # piles: নিচ থেকে (lithotomy) দেখলে 3 = left lateral, 7 = right posterior, 11 = right anterior
    for k, d in (('pile3', [1, 0, 0]), ('pile7', [-.6, .8, 0]), ('pile11', [-.6, -.8, 0])):
        q = wall(v, vn, bins, cl, (b_pec + b_ar) // 2, d, 1.5)
        lay['spheres'].append(dict(key=k, p=F.tf(q).round(2).tolist(), r=3.2, col='#7209b7', layer='inside', group='pile'))
        lm(k, q, -unit(np.array(d, float)), ['vein', 'inside'])
    # superior rectal vein: plexus থেকে উঠে পেছনের দেয়াল ফুঁড়ে (anus থেকে ~৭.৫ সেমি) IMV-এর দিকে
    pv = wall(v, vn, bins, cl, bA(75), [0, 1, 0], -2)
    TB.path('vSR', np.vstack([wall(v, vn, bins, cl, b_ar, [0, 1, 0], 1.5), wall(v, vn, bins, cl, bA(50), [0, 1, 0], 1.5), pv, top_c + [4, 26, 20]]), VC, 1.4, 'vein', 'vein', mk=.6, show='vein')
    lm('vSRp', pv, [0, 1, 0], ['vein'])

    # ---------------- lymph node: pararectal, internal iliac, left common iliac, superficial inguinal
    rng = np.random.default_rng(3)
    for k, pts in (('lnPara', [top_c + [sg * 14, 10, -8] for sg in (-1, 1)]),
                   ('lnII', [TB.pts['aIIAR'][-1] + [0, -4, 0], TB.pts['aIIAL'][-1] + [0, -4, 0]]),
                   ('lnCI', [TB.pts['aCIAL'][len(TB.pts['aCIAL']) // 2] + [6, -4, 0]]),
                   ('lnIng', [])):
        for q in pts:
            lay['spheres'].append(dict(key=k, p=F.tf(q + rng.normal(0, 1.5, 3)).round(2).tolist(), r=3.0, col='#70e000', layer='lymph', group='lymph'))
        if pts:
            lm(k, pts[0], [0, -1, 0], ['lymph'])
    # superficial inguinal (horizontal set): inguinal ligament-এর নিচে, hip bone-এর সামনে
    for s_, sg in (('R', -1), ('L', 1)):
        hp = nb['hip' + s_].vertices
        pt = hp[np.argmin(hp[:, 1] + np.abs(hp[:, 2] - (cl[0][2] + 40)) * .5)]
        for j in range(3):
            q = pt + np.array([sg * (j * 12 - 6), -8, -6 - j * 3])
            lay['spheres'].append(dict(key='lnIng', p=F.tf(q).round(2).tolist(), r=3.0, col='#70e000', layer='lymph', group='lymph'))
        if s_ == 'R':
            lm('lnIng', q, [0, -1, 0], ['lymph'])

    # ---------------- peritoneum: recto-vesical pouch-এর তলা (স্কিম্যাটিক মাপ থেকে)
    bl = nb['bladder'].vertices
    rvp = wall(v, vn, bins, cl, b_t1, [0, -1, 0], -4)
    lm('rvPouch', rvp, [0, -1, 0], ['peri'])
    meas['rvp'] = round(float(arc[b_t1]) / 10, 1)
    # Waldeyer's fascia, lateral ligament (স্কিম্যাটিক)
    W1 = [wall(v, vn, bins, cl, b, [0, 1, 0], -3) for b in np.linspace(b_hil, b_ar, 6).astype(int)]
    sheet(lay, F, 'waldeyer', 'fascia', 'fascia', np.array(W1), np.array(W1) + [0, 18, -4], n=3)
    lm('waldeyer', W1[2] + [0, 9, -2], [0, 1, 0], ['peri'])
    for s_, sg in (('R', -1), ('L', 1)):
        A = np.array([wall(v, vn, bins, cl, b, [sg, 0, 0], -2) for b in np.linspace(b_ar + 3, b_t1, 6).astype(int)])
        sheet(lay, F, 'latLig', 'fascia', 'fascia', A, A + [sg * 28, 12, 4], n=3)
    lm('latLig', A[3] + [14, 6, 2], [1, 0, 0], ['peri'])

    # ---------------- marker: অংশ, সম্পর্ক
    for pid in np.unique(p):
        sel = np.where((p == pid) & (vn[:, 0] < -.3))[0]
        if len(sel) < 10:
            sel = np.where(p == pid)[0]
        c = v[sel].mean(0); i = sel[np.argmin(np.linalg.norm(v[sel] - c, axis=1))]
        lm(f'p~{int(pid)}', v[i], vn[i], ['parts'])
    lm('rsJ', wall(v, vn, bins, cl, NBIN - 2, [-1, -1, 0]), [-1, -1, 0], ['parts', 'curves'])
    lm('anus', v[anus_i], [0, 0, -1], ['parts', 'sph'])
    for rid in np.unique(r):
        sel = np.where(r == rid)[0]
        if len(sel) < 20 or rid in (1, 2):
            continue
        c = v[sel].mean(0); i = sel[np.argmin(np.linalg.norm(v[sel] - c, axis=1))]
        lm(f'r~{int(rid)}', v[i], vn[i], ['rel', 'relP'])

    # ---------------- মেশ লেখা
    e = pack(F, 'rectum', 'bone', v, f, regions=r, key='rectum')
    e['p'] = b64(p, np.uint8); e['t'] = b64(t, np.uint8)
    e['ch'] = {k: b64(x, np.uint8) for k, x in dict(peri=peri, dev=dev, vein=vein, lymph=lymph, nerve=nerve).items()}
    assert len(v) < 65535, len(v)
    GRP = dict(colon=('colon', 'gi', 'colon'), ileum=('ileum', 'gi', 'ileum'), bladder=('bladder', 'uro', 'bladder'), prostate=('prostate', 'uro', 'prostate'),
               svR=('sv', 'uro', 'sv'), svL=('sv', 'uro', 'sv'), vdR=('vd', 'uro', 'vd'), vdL=('vd', 'uro', 'vd'), urethra=('urethra', 'uro', 'urethra'),
               sacrum=('bone2', 'pelvis', 'sacrum'), hipR=('bone2', 'hip', 'hip'), hipL=('bone2', 'hip', 'hip'), L5=('bone2', 'pelvis', 'L5'),
               pirR=('muscle', 'pmus', 'piriformis'), pirL=('muscle', 'pmus', 'piriformis'), cocR=('muscle', 'pmus', 'coccygeus'), cocL=('muscle', 'pmus', 'coccygeus'),
               pcR=('muscle', 'lev', 'pubococcygeus'), pcL=('muscle', 'lev', 'pubococcygeus'), icR=('muscle', 'lev', 'iliococcygeus'), icL=('muscle', 'lev', 'iliococcygeus'),
               prR=('muscle', 'sph', 'prR'), prL=('muscle', 'sph', 'prL'), eas=('muscle', 'sph', 'eas'),
               iivR=('vein', 'vess', 'iiv'), iivL=('vein', 'vess', 'iiv'), eiaR=('artery', 'vess', 'eia'), eiaL=('artery', 'vess', 'eia'),
               civR=('vein', 'vess', 'civ'), civL=('vein', 'vess', 'civ'), ureR=('ureter', 'uro', 'ureter'), ureL=('ureter', 'uro', 'ureter'), ivc=('vein', 'vess', 'ivc'))
    NF = dict(sacrum=4000, hipR=3500, hipL=3500, colon=4000, ileum=4000, prR=3000, prL=3000, pcR=2500, pcL=2500, icR=2500, icL=2500)
    for k, (g_, lyr, key) in GRP.items():
        crop = (lambda q: q[:, 2] < C0[2] + 110) if k in ('colon', 'ileum', 'ivc') else None
        add_ctx(lay, F, k, nb[k], g_, lyr, NF.get(k, 1500), key=key, crop=crop)
    meas['cut'] = dict(x=round(float(F.tf(cl[b_ar])[0]), 1))
    meas['c'] = dict(ar=F.tf(cl[b_ar]).round(1).tolist(), pec=F.tf(cl[b_pec]).round(1).tolist())
    write_js(os.path.join(OUT, 'core.js'), 'window.DATA', dict(scale=0.02, meshes=[e], lm=LM, meas=meas))
    write_js(os.path.join(OUT, 'layers.js'), 'window.LAYERS', lay)
    print('মাপ:', json.dumps(meas, ensure_ascii=False))
    print('bins ar/pec/hil/t1/t2', b_ar, b_pec, b_hil, b_t1, b_t2, 'p:', dict(zip(*[x.tolist() for x in np.unique(p, return_counts=True)])))


if __name__ == '__main__':
    main()
