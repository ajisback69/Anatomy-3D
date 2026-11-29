"""Large gut: caecum, vermiform appendix, colon (ascending, transverse, descending, sigmoid)।
BodyParts3D: colon FMA14543 (caecum থেকে sigmoid পর্যন্ত এক নল), appendix FMA14542।

ব্যবহার: python pipeline/colon.py → bones/colon/data/core.js, layers.js
লেখা: Datta I, The Alimentary System: Large gut, Caecum, Vermiform appendix, Colon, বইয়ের পৃ. 183–192 (PDF পৃ. = বই + 14)।

জ্যামিতি: caecum প্রান্ত = নলের ডান-নিচের মাথা, sigmoid প্রান্ত = rectum-এর ছোঁয়া; s = geodesic ratio; ileo-caecal junction = ileum-এর ছোঁয়া;
  right colic flexure = উপরে ওঠার পর প্রথম যেখানে বাঁয়ে ঘোরে, left colic flexure = তারপর প্রথম যেখানে নিচে নামে,
  sigmoid = descending-এর পর প্রথম যেখানে মধ্যরেখার দিকে ঘোরে।
p: 1 caecum, 2 ascending, 3 right colic flexure, 4 transverse, 5 left colic flexure, 6 descending, 7 sigmoid; appendix: 11 base, 12 body, 13 tip
r: 1 সামনে (মুক্ত), 2 পেছনে (মুক্ত), 3 liver, 4 gall bladder, 5 stomach, 6 spleen, 7 pancreas, 9 duodenum, 10 right kidney, 11 left kidney,
   12 psoas, 13 iliacus / iliac fossa, 14 quadratus lumborum, 15 small gut, 16 anterior abdominal wall, 17 diaphragm, 18 bladder, 19 ureter
t: 1 ileocolic, 2 right colic, 3 middle colic, 4 left colic, 5 sigmoid arteries, 6 appendicular
ch.peri: 1 peritoneum, 2 non-peritoneal, 3 mesocolon-এর লাগার রেখা; ch.dev: 1 midgut, 2 hindgut
"""
import os, sys, json
import numpy as np
import trimesh
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
sys.path.insert(0, os.path.dirname(__file__))
from common import load, Frame, decimate, pack, write_js
from lungs import b64
from vessels import unit, centreline, oriented, smooth_path, Tubes, aorta_tube

OUT = os.path.join(os.path.dirname(__file__), '..', 'bones', 'colon', 'data')
VERT = [('T12', 'FMA10081'), ('L1', 'FMA13072'), ('L2', 'FMA13073'), ('L3', 'FMA13074'), ('L4', 'FMA13075'), ('L5', 'FMA13076')]
DISC = [('T12/L1', 'FMA13509'), ('L1/L2', 'FMA16033'), ('L2/L3', 'FMA16034'), ('L3/L4', 'FMA16035'), ('L4/L5', 'FMA16036'), ('L5/S1', 'FMA16037')]
NB = dict(ileum='FMA7208', jej='FMA7207', rectum='FMA14544', liver='FMA7197', gb='FMA7202', stomach='FMA7148', spleen='FMA7196', panc='FMA7198nsn',
          duo='FMA7206', kidR='FMA7204', kidL='FMA7205', psoasR='FMA22342', psoasL='FMA22343', iliR='FMA22322', iliL='FMA22323', qlR='FMA22348',
          qlL='FMA22349', recR='FMA13377', recL='FMA13378', dia='FMA13295', bladder='FMA15900', ureR='FMA15571', ureL='FMA15572', aorta='FMA3784',
          ivc='FMA10951', sma='FMA14749', ima='FMA14750', smv='FMA14332', hipR='FMA16586', hipL='FMA16587', sacrum='FMA16202', ciaR='FMA14765',
          ciaL='FMA14766')


def main():
    raw = load('FMA14543nsn')
    co = raw.copy()
    trimesh.smoothing.filter_taubin(co, iterations=5)
    v, f = co.vertices, co.faces
    assert len(v) < 65535
    vn = co.vertex_normals; nbrs = co.vertex_neighbors
    app = load('FMA14542')
    nb = {k: load(x) for k, x in NB.items()}
    nbt = {k: cKDTree(m.vertices) for k, m in nb.items()}
    vert = {k: load(x) for k, x in VERT}; disc = {k: load(x) for k, x in DISC}
    C0 = (v.min(0) + v.max(0)) / 2
    F = Frame(C0)
    LM, meas = [], {}
    lay = dict(meshes=[], tubes=[], spheres=[], anchors={})
    TB = Tubes(lay, F, LM); lm = TB.lm

    def body(m):
        return m.vertices[m.vertices[:, 1] < np.percentile(m.vertices[:, 1], 35)]
    BZ = {k: (body(m)[:, 2].min(), body(m)[:, 2].max()) for k, m in vert.items()}
    DZ = {k: (body(m)[:, 2].min(), body(m)[:, 2].max()) for k, m in disc.items()}

    def level(z):
        for k, (lo, hi) in DZ.items():
            if lo + 1 <= z <= hi - 1:
                return f'{k} disc'
        best = None
        for k, (lo, hi) in BZ.items():
            dd = 0 if lo <= z <= hi else min(abs(z - lo), abs(z - hi))
            if best is None or dd < best[1]:
                best = (k, dd, lo, hi)
        k, dd, lo, hi = best
        if dd > 0:
            return f'{k} (কাছে)' if dd < 25 else ('S1-এর নিচে (pelvis)' if z < lo else f'{k}-এর উপরে')
        fr = (z - lo) / (hi - lo)
        return f'{k} ({"upper" if fr > .66 else "lower" if fr < .33 else "middle"} part)'
    XM = float(np.mean([body(m)[:, 0].mean() for m in vert.values()]))

    def vote(lab, it=4):
        for _ in range(it):
            l2 = lab.copy()
            for i, nb_ in enumerate(nbrs):
                vals, cnt = np.unique(lab[nb_], return_counts=True)
                if cnt.max() > len(nb_) / 2:
                    l2[i] = vals[np.argmax(cnt)]
            lab = l2
        return lab

    # ---------------- দুই মাথা আর geodesic
    E = co.edges_unique; W = np.linalg.norm(v[E[:, 0]] - v[E[:, 1]], axis=1)
    G = coo_matrix((np.r_[W, W], (np.r_[E[:, 0], E[:, 1]], np.r_[E[:, 1], E[:, 0]])), shape=(len(v), len(v))).tocsr()
    right = v[:, 0] < XM - 30
    cae_i = np.where(right)[0][np.argmin(v[right, 2])]
    dR = nbt['rectum'].query(v)[0]
    ringS = np.where(dR < 4)[0]
    if len(ringS) < 5:
        ringS = np.argsort(dR)[:40]
    gA = dijkstra(G, indices=[cae_i], min_only=True)
    ringC = np.where(gA < 12)[0]
    gA = dijkstra(G, indices=ringC, min_only=True); gS = dijkstra(G, indices=ringS, min_only=True)
    s = gA / (gA + gS + 1e-9)
    NBIN = 160
    bins = np.clip((s * NBIN).astype(int), 0, NBIN - 1)
    cl = np.array([v[bins == b].mean(0) if (bins == b).any() else np.nan * np.ones(3) for b in range(NBIN)])
    for b in range(NBIN):
        if np.isnan(cl[b]).any():
            cl[b] = cl[b - 1]
    rb = np.array([np.median(np.linalg.norm(v[bins == b] - cl[b], axis=1)) if (bins == b).sum() > 3 else 20 for b in range(NBIN)])
    for _ in range(4):
        cl[1:-1] = (cl[:-2] + 2 * cl[1:-1] + cl[2:]) / 4
    arc = np.r_[0, np.cumsum(np.linalg.norm(np.diff(cl, axis=0), axis=1))]
    tg = np.gradient(cl, axis=0); tg /= np.linalg.norm(tg, axis=1)[:, None]
    sb = lambda b: (b + .5) / NBIN
    bidx = lambda x: int(np.clip(np.argmin(np.abs(arc - x)), 0, NBIN - 1))
    # ileo-caecal junction
    dI = nbt['ileum'].query(v)[0]
    icv = np.where(dI < 4)[0]
    icv = icv[s[icv] < .2] if (s[icv] < .2).any() else np.argsort(dI)[:30]
    icj = v[icv].mean(0); b_ic = int(np.median(bins[icv]))
    b_rf = next((b for b in range(b_ic + 5, NBIN) if tg[b, 0] > .55 and cl[b, 2] > cl[b_ic, 2] + 40), int(NBIN * .25))
    b_lf = next((b for b in range(b_rf + 10, NBIN) if tg[b, 2] < -.55), int(NBIN * .6))
    b_sg = next((b for b in range(b_lf + 10, NBIN) if tg[b, 0] < -.45 and cl[b, 2] < cl[b_lf, 2] - 80), int(NBIN * .8))
    fw = 30.0                                                         # flexure-এর দুই পাশে ৩ সেমি
    in_rf = np.abs(arc[bins] - arc[b_rf]) < fw / 2; in_lf = np.abs(arc[bins] - arc[b_lf]) < fw / 2
    p = np.where(bins < b_ic, 1, np.where(bins < b_rf, 2, np.where(bins < b_lf, 4, np.where(bins < b_sg, 6, 7)))).astype(np.uint8)
    p[in_rf] = 3; p[in_lf] = 5
    p = vote(p, 3)
    L = lambda b0, b1: round(float(arc[b1] - arc[b0]) / 10, 1)
    meas['len'] = dict(cae=L(0, b_ic), asc=L(b_ic, b_rf), tra=L(b_rf, b_lf), desc=L(b_lf, b_sg), sig=L(b_sg, NBIN - 1), total=round(float(arc[-1]) / 10, 1))
    cae = v[bins < b_ic]
    meas['caeSize'] = dict(L=round(float(np.ptp(cae[:, 2])) / 10, 1), B=round(float(np.ptp(cae[:, 0])) / 10, 1))
    rfp, lfp = cl[b_rf], cl[b_lf]
    meas['rf'] = dict(level=level(rfp[2]), dx=round((rfp[0] - XM) / 10, 1)); meas['lf'] = dict(level=level(lfp[2]), dx=round((lfp[0] - XM) / 10, 1))
    meas['lfHigher'] = round((lfp[2] - rfp[2]) / 10, 1)
    meas['ic'] = level(icj[2])

    # ---------------- local frame প্রতিটা bin-এ: anterior, medial, superior (tangent-এর লম্ব)
    def perp(vec, t_):
        x = vec - (vec @ t_) * t_
        return unit(x) if np.linalg.norm(x) > 1e-6 else unit(np.cross(t_, [0, 0, 1]))
    ANT = np.array([0, -1.0, 0]); UP = np.array([0, 0, 1.0])
    vertical = lambda b: (b < b_rf - 4) or (b_lf + 4 < b)
    Dlib, Dmes, Domt = [], [], []
    for b in range(NBIN):
        t_ = tg[b]; a = perp(ANT, t_); med = perp(np.array([np.sign(XM - cl[b, 0]) or 1.0, 0, 0]), t_); post = -a; up_ = perp(UP, t_)
        if vertical(b):
            lib, mes, omt = a, unit(post + med), unit(post - med)
        else:                                                         # transverse: libera নিচে, mesocolica পেছনে, omentalis সামনে-উপরে
            lib, mes, omt = -up_, post, unit(a + up_)
        Dlib.append(lib); Dmes.append(mes); Domt.append(omt)
    def smooth_dirs(D, it=6):
        D = np.array(D)
        for _ in range(it):
            D[1:-1] = (D[:-2] + 2 * D[1:-1] + D[2:]) / 4
            D /= np.linalg.norm(D, axis=1)[:, None]
        return D
    Dlib, Dmes, Domt = smooth_dirs(Dlib), smooth_dirs(Dmes), smooth_dirs(Domt)

    # ---------------- appendix: base, body, tip; অবস্থান (ঘড়ির কাঁটা)
    av = app.vertices
    tco = cKDTree(v); da = tco.query(av)[0]
    base = av[np.argsort(da)[:15]].mean(0)
    tipi = int(np.argmax(np.linalg.norm(av - base, axis=1))); tip = av[tipi]
    acl = oriented(centreline(app, base, 2.5), base)
    meas['appLen'] = round(float(np.linalg.norm(np.diff(acl, axis=0), axis=1).sum()) / 10, 1)
    meas['appBaseBelowIC'] = round(float(icj[2] - base[2]) / 10, 1)
    d_ = tip - base; ang = np.degrees(np.arctan2(d_[0] - 0, d_[2]))   # সামনে থেকে: 12 = উপরে, 3 = বাঁয়ে (medial), 6 = নিচে, 9 = ডানে (lateral)
    clock = int(round((ang % 360) / 30)) % 12 or 12
    meas['appC'] = F.tf(base).round(1).tolist(); meas['appClock'] = clock; meas['appAng'] = round(float(ang % 360)); meas['appPost'] = bool(d_[1] > 10)
    tA = cKDTree(acl); _, ia = tA.query(av)
    afr = np.r_[0, np.cumsum(np.linalg.norm(np.diff(acl, axis=0), axis=1))]; afr = afr / afr[-1]
    pa = np.where(afr[ia] < .15, 11, np.where(afr[ia] < .8, 12, 13)).astype(np.uint8)
    # McBurney's point: umbilicus (L3/L4 disc লেভেলে মধ্যরেখা, rectus-এর সামনে; স্কিম্যাটিক) → right ASIS-এর রেখার ডান ১/৩
    hr = nb['hipR'].vertices; asis = hr[np.argmax(-hr[:, 1] * 1.0 + hr[:, 2] * .6 - (hr[:, 0] > XM - 40) * 1000)]
    rr = np.vstack([nb['recR'].vertices, nb['recL'].vertices]); zu = np.mean(DZ['L3/L4'])
    band = rr[np.abs(rr[:, 2] - zu) < 8]; umb = np.array([XM, band[:, 1].min() if len(band) else asis[1] - 30, zu])
    mcb = umb + (asis - umb) * 2 / 3
    meas['mcbDist'] = round(float(np.linalg.norm((mcb - base)[[0, 2]])) / 10, 1)
    lm('mcburney', mcb, [0, -1, 0], ['appendix'])
    lay['spheres'].append(dict(key='mcburney', p=F.tf(mcb).round(2).tolist(), r=3.5, col='#ff4d6d', layer='surface', group='mark'))
    lay['tubes'].append(dict(key='spinoUmb', layer='surface', group='mark', col='#ffb3c1', r=.8, pts=F.tf(np.array([umb, asis])).round(2).tolist()))
    lm('umbilicus', umb, [0, -1, 0], ['appendix']); lm('asis', asis, [0, -1, 0], ['appendix'])

    # ---------------- caecum-এর ভেতরে: ileo-caecal orifice (valve) আর appendicular orifice (স্কিম্যাটিক)
    ici = icv[np.argmin(np.linalg.norm(v[icv] - icj, axis=1))]
    ico = v[ici] - vn[ici] * 3
    bi = tco.query(base)[1]; apo = v[bi] - vn[bi] * 3
    for k, q, rad, col in (('icValve', ico, 6.0, '#ffd166'), ('appOrifice', apo, 3.0, '#ffe8a3')):
        lay['spheres'].append(dict(key=k, p=F.tf(q).round(2).tolist(), r=rad, col=col, layer='inside', group='pap'))
        lm(k, q, -vn[ici] if k == 'icValve' else -vn[bi], ['inside'])

    # ---------------- সম্পর্ক: normal বরাবর ২ মিমি করে
    RAY = [('liver', 3), ('gb', 4), ('stomach', 5), ('spleen', 6), ('panc', 7), ('duo', 9), ('kidR', 10), ('kidL', 11), ('psoasR', 12), ('psoasL', 12),
           ('iliR', 13), ('iliL', 13), ('qlR', 14), ('qlL', 14), ('ileum', 15), ('jej', 15), ('recR', 16), ('recL', 16), ('dia', 17), ('bladder', 18),
           ('ureR', 19), ('ureL', 19)]
    PTS, PL = [], []
    for k, rid in RAY:
        mv = nb[k].vertices
        if len(mv) > 20000:
            mv = mv[::3]
        PTS.append(mv); PL.append(np.full(len(mv), rid))
    PTS = np.vstack(PTS); PL = np.concatenate(PL); TT = cKDTree(PTS)
    hit = np.zeros(len(v), int); hitd = np.full(len(v), np.inf)
    for d_ in np.arange(1.5, 30, 2.0):
        todo = np.where(hit == 0)[0]
        if not len(todo):
            break
        dq, iq = TT.query(v[todo] + vn[todo] * d_)
        ok = dq < 3.5
        hit[todo[ok]] = PL[iq[ok]]; hitd[todo[ok]] = d_
    front = vn[:, 1] < 0
    r = np.where(front, 1, 2).astype(np.uint8)
    lim = np.where(hit == 15, 7, 24)
    ok = (hit > 0) & (hitd < lim)
    r[ok] = hit[ok]
    balls = tco.query_ball_point(v, 8.0)
    r2 = r.copy()
    for i, bl in enumerate(balls):
        vals, cnt = np.unique(r[bl], return_counts=True); r2[i] = vals[np.argmax(cnt)]
    r = vote(r2, 3)
    meas['regN'] = {int(a): int(b) for a, b in zip(*np.unique(r, return_counts=True))}

    # ---------------- peritoneum, development, artery territory
    rel = v - cl[bins]
    mesdot = np.einsum('ij,ij->i', rel, Dmes[bins]) / (np.linalg.norm(rel, axis=1) + 1e-6)
    peri = np.ones(len(v), np.uint8)
    fixed = np.isin(p, [2, 3, 5, 6])                                  # ascending, descending (flexure সহ): পেছন non-peritoneal
    peri[fixed & (mesdot > .2)] = 2
    peri[np.isin(p, [4, 7]) & (mesdot > .85)] = 3                     # transverse ও sigmoid: mesocolon লাগার রেখা
    peri = vote(peri, 3)
    b_23 = int(b_rf + (b_lf - b_rf) * 2 / 3)
    dev = np.where(bins <= b_23, 1, 2).astype(np.uint8)
    t = np.zeros(len(v), np.uint8)
    b_asc13 = int(b_ic + (b_rf - b_ic) / 3)
    t[bins < b_asc13] = 1; t[(bins >= b_asc13) & (bins < b_rf + 4)] = 2; t[(bins >= b_rf + 4) & (bins <= b_23)] = 3
    t[(bins > b_23) & (bins < b_sg)] = 4; t[bins >= b_sg] = 5
    t = vote(t, 3)

    # ---------------- taeniae coli: appendix-এর base থেকে sigmoid-এর শেষ পর্যন্ত তিনটা ফিতা
    TCOL = '#f1e3c2'
    tails = {}
    for nm, Dd in (('tLib', Dlib), ('tMes', Dmes), ('tOmt', Domt)):
        P = []
        for b in range(2, NBIN - 1):
            idx = np.where(bins == b)[0]
            if len(idx) < 4:
                continue
            q = idx[np.argmax((v[idx] - cl[b]) @ Dd[b])]
            P.append(v[q] + vn[q] * .9)
        P = np.array(P)
        # caecum-এ সব taenia appendix-এর base-এ মেলে
        P = np.vstack([base + unit(cl[1] - base) * 2, P[int(len(P) * .02):]])
        TB.raw(nm, smooth_path(P, 10), TCOL, 2.0, 'taenia', 'taenia', .3, ['taenia'])
        tails[nm] = P
    # appendices epiploicae: vertical অংশে libera আর mesocolica-র মাঝে; transverse ও sigmoid-এ বেশি
    rng = np.random.default_rng(4)
    nep = 0
    for b in range(b_ic + 3, NBIN - 2):
        dens = .55 if p[bins == b].size and np.isin(np.bincount(p[bins == b]).argmax(), [4, 7]) else .3
        if rng.random() > dens:
            continue
        idx = np.where(bins == b)[0]
        dd = unit(Dlib[b] + Dmes[b]) if vertical(b) else unit(Dlib[b] + rng.normal(0, .4, 3))
        q = idx[np.argmax((v[idx] - cl[b]) @ dd)]
        c = v[q] + vn[q] * 3.5
        lay['spheres'].append(dict(key='epiploic', p=F.tf(c).round(2).tolist(), r=round(float(rng.uniform(2.5, 4.2)), 1), col='#f6d365', layer='taenia', group='fat'))
        nep += 1
    lm('epiploic', c, vn[q], ['taenia'])
    meas['nEpi'] = nep

    # ---------------- arteries (aorta থেকে)
    AC = dict(AO='#c62828', SMA='#9d0208', IMA='#6a040f', IC='#2a9d8f', RC='#e76f51', MC='#f4a261', LC='#4361ee', SG='#7209b7', SR='#b5179e',
              MAR='#e63946', VL='#ff8fa3', APP='#06d6a0', CA='#52b788')
    ao = nb['aorta'].vertices
    sma = nb['sma']; s0 = sma.vertices[np.argmin(cKDTree(ao).query(sma.vertices)[0])]
    ima = nb['ima']; i0 = ima.vertices[np.argmin(cKDTree(ao).query(ima.vertices)[0])]
    acl_, ar_ = aorta_tube(ao, (s0[2] + i0[2]) / 2, half=(s0[2] - i0[2]) / 2 + 30)
    TB.raw('aorta', acl_, AC['AO'], ar_, 'art', 'art', .5, 'blood')
    aon = lambda q: acl_[np.argmin(np.abs(acl_[:, 2] - q[2]))]
    SMA0 = oriented(centreline(sma, s0), s0); IMA0 = oriented(centreline(ima, i0), i0)
    # marginal artery: mesocolic border বরাবর, ileocolic থেকে sigmoid-এর শেষ পর্যন্ত
    MAR = np.array([cl[b] + Dmes[b] * (rb[b] + 12) for b in range(b_ic, NBIN - 1)])
    MAR = TB.path('aMarg', MAR, AC['MAR'], 1.3, mk=.45, step=12)
    mi = lambda b: MAR[int(np.clip((b - b_ic) / (NBIN - 1 - b_ic) * (len(MAR) - 1), 0, len(MAR) - 1))]
    # SMA: scan থেকে, তারপর root of mesentery-তে নিচে-ডানে ileo-caecal junction-এর দিকে
    sma_end = SMA0[-1]
    trunk = np.vstack([aon(s0), SMA0, sma_end + (icj - sma_end) * .25 + [0, -10, 0], sma_end + (icj - sma_end) * .6 + [0, -8, 0], icj + (sma_end - icj) * .22])
    T = TB.path('aSMA', trunk, AC['SMA'], 2.8, mk=.2, step=10)
    Tat = lambda fr_: T[int(np.clip(fr_ * (len(T) - 1), 0, len(T) - 1))]
    # middle colic: SMA-র শুরুর দিক থেকে transverse mesocolon-এ উপরে-সামনে, right ও left শাখা
    o = Tat(.2); bmc = int(b_rf + (b_lf - b_rf) * .4)
    mc_div = o + (mi(bmc) - o) * .6
    TB.path('aMC', np.vstack([o, (o + mc_div) / 2 + [0, -10, 4], mc_div]), AC['MC'], 1.8, mk=.5)
    TB.path('aMCr', np.vstack([mc_div, (mc_div + mi(b_rf + 8)) / 2, mi(b_rf + 8)]), AC['MC'], 1.3, mk=.5)
    TB.path('aMCl', np.vstack([mc_div, (mc_div + mi(int(b_rf + (b_lf - b_rf) * .62))) / 2, mi(int(b_rf + (b_lf - b_rf) * .62))]), AC['MC'], 1.3, mk=.5)
    # right colic: SMA-র মাঝ থেকে ডানে ascending colon-এর দিকে, উপরে-নিচে দুই শাখা
    o = Tat(.5); bmid = int((b_ic + b_rf) / 2); rc_div = o + (mi(bmid) - o) * .65
    TB.path('aRC', np.vstack([o, (o + rc_div) / 2 + [0, -4, 0], rc_div]), AC['RC'], 1.7, mk=.5)
    TB.path('aRCu', np.vstack([rc_div, mi(int(bmid + (b_rf - bmid) * .6))]), AC['RC'], 1.2)
    TB.path('aRCd', np.vstack([rc_div, mi(int(bmid - (bmid - b_ic) * .4))]), AC['RC'], 1.2)
    # ileocolic: SMA-র শেষ থেকে ileo-caecal junction; colic, ileal, anterior/posterior caecal, appendicular শাখা
    ic_div = T[-1] + (icj - T[-1]) * .5
    TB.path('aIC', np.vstack([T[-1], ic_div]), AC['IC'], 1.8, mk=.5)
    TB.path('aICc', np.vstack([ic_div, mi(b_ic + 4)]), AC['IC'], 1.2, mk=.5)
    ilv = nb['ileum'].vertices; il_pt = ilv[np.argsort(np.linalg.norm(ilv - icj, axis=1))[200]]
    TB.path('aICi', np.vstack([ic_div, (ic_div + il_pt) / 2 + [0, -4, -4], il_pt + [0, -3, 0]]), AC['IC'], 1.0, mk=.5)
    cf = cl[max(0, b_ic // 2)]
    TB.path('aCA', np.vstack([ic_div, icj + [8, -14, -4], cf + Dlib[max(0, b_ic // 2)] * (rb[max(0, b_ic // 2)] + 2)]), AC['CA'], 1.0, mk=.6)
    # posterior caecal: caecum-এর পেছন দিয়ে নেমে appendix-এর base-এ (Datta: base-ও supply করে); এখানে appendicular-এর recurrent শাখা মেশে
    base_post = base + np.array([0, 5, 0])
    TB.path('aCP', np.vstack([ic_div, icj + [8, 14, -4], cf - Dlib[max(0, b_ic // 2)] * (rb[max(0, b_ic // 2)] + 2), base_post]), AC['CA'], 1.0, mk=.45)
    # appendicular: terminal ileum-এর পেছন দিয়ে, meso-appendix-এর মুক্ত কিনারায় tip পর্যন্ত; recurrent শাখা base-এ
    behind = icj + np.array([10, 18, -10])
    app_line = acl + unit(behind - base) * 0 + np.array([0, 0, -6])
    APP = TB.path('aApp', np.vstack([ic_div, behind, app_line[len(app_line) // 6:]]), AC['APP'], 1.1, mk=.5, step=6)
    o = APP[int(len(APP) * .35)]
    TB.path('aAppR', np.vstack([o, (o + base_post) / 2 + [0, 4, 0], base_post]), AC['APP'], .7, mk=.6)
    lm('anaApp', base_post, [0, 1, 0], ['blood', 'appendix'])
    # meso-appendix: terminal ileum থেকে appendix পর্যন্ত ত্রিকোণ পর্দা (স্কিম্যাটিক)
    MV, MF = [], []
    ileum_line = np.array([icj + (il_pt - icj) * u_ for u_ in np.linspace(0, 1, len(acl))])
    for u_ in np.linspace(0, 1, 6):
        MV.append(ileum_line * (1 - u_) + (acl + np.array([0, 0, -2])) * u_)
    MV = np.vstack(MV); n_ = len(acl)
    for ui in range(5):
        for k in range(n_ - 1):
            a_ = ui * n_ + k; MF += [[a_, a_ + 1, a_ + n_], [a_ + 1, a_ + n_ + 1, a_ + n_]]
    me = pack(F, 'mesoApp', 'mesentery', MV, np.array(MF), key='mesoApp'); me['layer'] = 'appx'; lay['meshes'].append(me)
    lm('mesoApp', MV[len(MV) // 2], [0, -1, 0], ['appendix'])
    # IMA: scan থেকে; left colic (ascending ও descending শাখা), sigmoid ৩টা, superior rectal
    ima_end = IMA0[-1]
    rv = nb['rectum'].vertices; rtop = rv[np.argmax(rv[:, 2])]
    IMT = TB.path('aIMA', np.vstack([aon(i0), IMA0, ima_end + (rtop - ima_end) * .35 + [0, 6, 0]]), AC['IMA'], 2.2, mk=.4)
    o = IMT[int(len(IMT) * .35)]; bd = int((b_lf + b_sg) / 2); lc_div = o + (mi(bd) - o) * .55
    TB.path('aLC', np.vstack([o, (o + lc_div) / 2 + [0, -4, 2], lc_div]), AC['LC'], 1.6, mk=.5)
    TB.path('aLCa', np.vstack([lc_div, (lc_div + mi(b_lf - 6)) / 2 + [0, 0, 10], mi(b_lf - 6)]), AC['LC'], 1.2, mk=.5)
    TB.path('aLCd', np.vstack([lc_div, mi(int(bd + (b_sg - bd) * .5))]), AC['LC'], 1.2, mk=.5)
    sg_end = IMT[-1]
    for j, fr_ in enumerate((.2, .5, .8)):
        bj = int(b_sg + (NBIN - 2 - b_sg) * fr_)
        o = IMT[int(len(IMT) * (.6 + .12 * j))]
        TB.path(f'aSG{j}', np.vstack([o, (o + mi(bj)) / 2 + [0, -3, 0], mi(bj)]), AC['SG'], 1.1, mk=.5 if j == 1 else None)
    SR = TB.path('aSR', np.vstack([sg_end, (sg_end + rtop) / 2 + [0, 4, 0], rtop + [0, -4, -6]]), AC['SR'], 1.6, mk=.6)
    # superior rectal-এর recurrent শাখা: sigmoid-এর নিচের অংশে উঠে সবচেয়ে নিচের sigmoid artery-র সাথে মেশে (critical point of Sudeck)
    o = SR[int(len(SR) * .3)]; sgl = TB.pts['aSG2'][-1]
    TB.path('aSRr', np.vstack([o, (o + sgl) / 2 + [0, -3, 2], sgl]), AC['SR'], .9, mk=.5, step=6)
    lm('sudeck', sgl, [0, -1, 0], ['blood'])
    # vasa longa ও brevia: marginal থেকে colon-এ, পর্যায়ক্রমে লম্বা (দূরের দুই-তৃতীয়াংশ) আর ছোট (কাছের এক-তৃতীয়াংশ)
    vi = 0
    for b in range(b_ic + 2, NBIN - 2, 3):
        idx = np.where(bins == b)[0]
        if len(idx) < 6:
            continue
        start = mi(b); longv = vi % 2 == 0
        u0 = Dmes[b]; w0 = unit(np.cross(tg[b], u0))
        # mesocolic border-এ ঢুকে দেয়ালের গা ঘেঁষে বাঁকা পথে: vasa longa ~১১০°, vasa brevia ~৫০° (দুই দিকে)
        for sd in (1, -1):
            th = np.radians(np.linspace(8, 110 if longv else 50, 7)) * sd
            dirs = np.cos(th)[:, None] * u0 + np.sin(th)[:, None] * w0
            pts = []
            for d_ in dirs:
                cand = idx[np.argmax((v[idx] - cl[b]) @ d_)]
                pts.append(v[cand] + vn[cand] * 1.2)
            P = np.vstack([start, (start + pts[0]) / 2, pts])
            TB.path(f'vl{vi}{"a" if sd > 0 else "b"}', P, AC['VL'], .45, step=4)
        vi += 1
    meas['nVasa'] = vi
    chk = TB.check([('SMA←aorta', 'aSMA', 'start', 'aorta'), ('IMA←aorta', 'aIMA', 'start', 'aorta'), ('MC←SMA', 'aMC', 'start', 'aSMA'),
                    ('RC←SMA', 'aRC', 'start', 'aSMA'), ('IC←SMA', 'aIC', 'start', 'aSMA'), ('MCr→marg', 'aMCr', 'end', 'aMarg'), ('MCl→marg', 'aMCl', 'end', 'aMarg'),
                    ('RCu→marg', 'aRCu', 'end', 'aMarg'), ('RCd→marg', 'aRCd', 'end', 'aMarg'), ('ICc→marg', 'aICc', 'end', 'aMarg'),
                    ('LC←IMA', 'aLC', 'start', 'aIMA'), ('LCa→marg', 'aLCa', 'end', 'aMarg'), ('LCd→marg', 'aLCd', 'end', 'aMarg'),
                    ('SG1←IMA', 'aSG1', 'start', 'aIMA'), ('SG1→marg', 'aSG1', 'end', 'aMarg'), ('SR←IMA', 'aSR', 'start', 'aIMA'), ('SRr←SR', 'aSRr', 'start', 'aSR'), ('SRr→SG3', 'aSRr', 'end', 'aSG2'),
                    ('SG0→marg', 'aSG0', 'end', 'aMarg'), ('SG2→marg', 'aSG2', 'end', 'aMarg'), ('AppR→CP', 'aAppR', 'end', 'aCP'),
                    ('App←IC', 'aApp', 'start', 'aIC'), ('AppR←App', 'aAppR', 'start', 'aApp'), ('CA←IC', 'aCA', 'start', 'aIC'), ('CP←IC', 'aCP', 'start', 'aIC')])
    print('artery check (mm):', chk); meas['artMax'] = max(chk.values())
    # lymph node: epicolic (দেয়ালে), paracolic (marginal বরাবর), intermediate (শাখায়), main (SMA/IMA-র গোড়ায়)
    for k in range(0, len(MAR), 9):
        lay['spheres'].append(dict(key='lnPara', p=F.tf(MAR[k] + rng.normal(0, 3, 3)).round(2).tolist(), r=1.8, col='#9be15d', layer='lymph', group='lymph'))
    for key in ('aMC', 'aRC', 'aIC', 'aLC', 'aSG1'):
        P = TB.pts[key]
        for fr_ in (.4, .7):
            lay['spheres'].append(dict(key='lnInt', p=F.tf(P[int(len(P) * fr_)] + rng.normal(0, 3, 3)).round(2).tolist(), r=2.0, col='#70e000', layer='lymph', group='lymph'))
    for q in (aon(s0) + [0, -12, -10], aon(i0) + [0, -12, -6]):
        lay['spheres'].append(dict(key='lnMain', p=F.tf(q).round(2).tolist(), r=3.0, col='#38b000', layer='lymph', group='lymph'))
    lm('lnPara', MAR[len(MAR) // 3], [0, -1, 0], ['blood'])

    # ---------------- marker: অংশ, flexure, caecum, relation
    for pid in np.unique(p):
        sel = np.where((p == pid) & front)[0]
        if len(sel) < 10:
            sel = np.where(p == pid)[0]
        c = v[sel].mean(0); i = sel[np.argmin(np.linalg.norm(v[sel] - c, axis=1))]
        lm(f'p~{int(pid)}', v[i], vn[i], ['parts'])
    for id_, q in (('rfFlex', rfp), ('lfFlex', lfp), ('icJ', icj)):
        i = tco.query(q + np.array([0, -40, 0]))[1]
        lm(id_, v[i], vn[i], ['parts', 'appendix'] if id_ == 'icJ' else ['parts'])
    for rid in np.unique(r):
        sel = np.where(r == rid)[0]
        if len(sel) < 25 or rid in (1, 2):
            continue
        c = v[sel].mean(0); i = sel[np.argmin(np.linalg.norm(v[sel] - c, axis=1))]
        lm(f'r~{int(rid)}', v[i], vn[i], ['rel', 'relP'])
    lm('appBase', base, [0, -1, 0], ['appendix', 'parts']); lm('appTip', tip, [0, -1, 0], ['appendix'])
    # phrenico-colic ligament (স্কিম্যাটিক): left flexure থেকে diaphragm
    dv_ = nb['dia'].vertices; dq = dv_[np.argmin(np.linalg.norm(dv_ - (lfp + [25, 0, 40]), axis=1))]
    TB.raw('phrenicocolic', smooth_path(np.vstack([lfp + Dlib[b_lf] * 0 + [10, 0, 15], (lfp + dq) / 2 + [8, 0, 0], dq]), 8), '#cdb4db', 2.0, 'fold', 'fold', .5, ['parts'])

    # ---------------- bone mesh লেখা
    e = pack(F, 'colon', 'bone', v, f, regions=r, key='colon')
    e['p'] = b64(p, np.uint8); e['t'] = b64(t, np.uint8); e['ch'] = dict(peri=b64(peri, np.uint8), dev=b64(dev, np.uint8))
    ea = pack(F, 'appendix', 'bone', app.vertices, app.faces, regions=np.ones(len(av), np.uint8), key='appendix')
    ea['p'] = b64(pa, np.uint8); ea['t'] = b64(np.full(len(av), 6), np.uint8)
    ea['ch'] = dict(peri=b64(np.ones(len(av)), np.uint8), dev=b64(np.ones(len(av)), np.uint8))

    def addl(k, m, group, layer, nfaces, key=None, crop=None):
        if crop is not None:
            keep = crop(m.vertices)[m.faces].all(1)
            m = trimesh.Trimesh(m.vertices, m.faces[keep], process=False); m.remove_unreferenced_vertices()
            if not len(m.faces):
                return
        vv, ff = decimate(m, nfaces)
        ee = pack(F, k, group, vv, ff, key=key or k); ee['layer'] = layer
        lay['meshes'].append(ee)
    GRP = dict(ileum=('ileum', 'small'), jej=('ileum', 'small'), rectum=('rectum', 'pelvic'), liver=('liver', 'upper'), gb=('gb', 'upper'), stomach=('stomach', 'upper'),
               spleen=('spleen', 'upper'), panc=('panc', 'upper'), duo=('duo', 'upper'), kidR=('kidney', 'post'), kidL=('kidney', 'post'), psoasR=('muscle', 'post'),
               psoasL=('muscle', 'post'), iliR=('muscle', 'post'), iliL=('muscle', 'post'), qlR=('muscle', 'post'), qlL=('muscle', 'post'), recR=('muscle', 'wall'),
               recL=('muscle', 'wall'), dia=('muscle', 'dia'), bladder=('bladder', 'pelvic'), ureR=('ureter', 'post'), ureL=('ureter', 'post'),
               aorta=('artery', 'great'), ivc=('vein', 'great'), sma=('artery', 'great'), ima=('artery', 'great'), smv=('vein', 'great'), hipR=('bone2', 'pelvic'),
               hipL=('bone2', 'pelvic'), sacrum=('bone2', 'pelvic'), ciaR=('artery', 'great'), ciaL=('artery', 'great'))
    KEYN = dict(kidR='kidney', kidL='kidney', psoasR='psoas', psoasL='psoas', iliR='iliacus', iliL='iliacus', qlR='ql', qlL='ql', recR='rectus', recL='rectus',
                ureR='ureter', ureL='ureter', hipR='hip', hipL='hip', ciaR='cia', ciaL='cia', jej='ileum')
    NF = dict(liver=5000, jej=6000, ileum=6000, dia=5000, hipR=3000, hipL=3000, sacrum=2500, recR=2500, recL=2500, psoasR=2500, psoasL=2500, stomach=3000)
    for k, m in nb.items():
        g_, lyr = GRP[k]
        addl(k, m, g_, lyr, NF.get(k, 2000), key=KEYN.get(k, k))
    for k, m in vert.items():
        addl(k, m, 'vert', 'vert', 1200)
    ccut = cl[max(1, b_ic // 2)]
    meas['cut'] = dict(cz=round(float(F.tf(ccut)[2]), 1))
    write_js(os.path.join(OUT, 'core.js'), 'window.DATA', dict(scale=0.02, meshes=[e, ea], lm=LM, meas=meas))
    write_js(os.path.join(OUT, 'layers.js'), 'window.LAYERS', lay)
    print('মাপ:', json.dumps(meas, ensure_ascii=False))
    print('bins', b_ic, b_rf, b_lf, b_sg, 'part:', dict(zip(*[x.tolist() for x in np.unique(p, return_counts=True)])))


if __name__ == '__main__':
    main()
