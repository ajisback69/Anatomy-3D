"""Duodenum: BodyParts3D FMA7206; চার অংশ, flexure, papilla, সম্পর্ক, peritoneum, artery (উৎস থেকে), lymph, suspensory muscle।

ব্যবহার: python pipeline/duodenum.py → bones/duodenum/data/core.js, layers.js
লেখা: Datta I, The Alimentary System: Duodenum, বইয়ের পৃ. 173–177 (PDF পৃ. = বই + 14)।

জ্যামিতি: pylorus = stomach-এর ছোঁয়া, DJ flexure = jejunum-এর ছোঁয়া; s = geodesic ratio; কেন্দ্ররেখার দিক থেকে
  superior flexure (নিচে নামা শুরু), inferior flexure (বাঁয়ে যাওয়া শুরু), 3rd/4th সীমা = aorta-র সামনে।
p: 6 duodenal cap (প্রথম ২.৫ সেমি), 1 first part (বাকি), 2 second, 3 third, 4 fourth
r: 1 সামনে (মুক্ত), 2 পেছনে (মুক্ত), 3 liver, 4 gall bladder, 5 pancreas, 6 right kidney, 7 IVC, 9 right psoas, 10 left psoas, 11 colon,
   12 jejunum, 13 superior mesenteric vessels, 14 right renal vessels, 15 ureter, 16 left kidney, 17 stomach, 18 right suprarenal,
   19 aorta, 20 left renal vessels, 21 vertebra
t: 1 supra-duodenal, 2 retro-duodenal, 3 infra-duodenal, 4 superior pancreatico-duodenal, 5 inferior pancreatico-duodenal
ch.peri: 1 peritoneum দিয়ে ঢাকা, 2 non-peritoneal; ch.dev: 1 foregut, 2 midgut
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

OUT = os.path.join(os.path.dirname(__file__), '..', 'bones', 'duodenum', 'data')
VERT = [('T11', 'FMA10059'), ('T12', 'FMA10081'), ('L1', 'FMA13072'), ('L2', 'FMA13073'), ('L3', 'FMA13074'), ('L4', 'FMA13075')]
DISC = [('T12/L1', 'FMA13509'), ('L1/L2', 'FMA16033'), ('L2/L3', 'FMA16034'), ('L3/L4', 'FMA16035'), ('L4/L5', 'FMA16036')]
NB = dict(stomach='FMA7148', jej='FMA7207', liver='FMA7197', gb='FMA7202', panc='FMA7198nsn', kidR='FMA7204', kidL='FMA7205', adrR='FMA15629',
          ivc='FMA10951', aorta='FMA3784', psoasR='FMA22342', psoasL='FMA22343', colon='FMA14543nsn', sma='FMA14749', smv='FMA14332',
          rra='FMA14752', rrv='FMA14335', lra='FMA14753', lrv='FMA14336', ureR='FMA15571', ureL='FMA15572', coel='FMA50737', cha='FMA14771',
          splA='FMA14773', splV='FMA14331', ima='FMA14750', dia='FMA13295', eso='FMA7131')


def main():
    raw = load('FMA7206')
    du = raw.subdivide()
    trimesh.smoothing.filter_taubin(du, iterations=8)
    v, f = du.vertices, du.faces
    assert len(v) < 65535
    vn = du.vertex_normals; nbrs = du.vertex_neighbors
    nb = {k: load(x) for k, x in NB.items()}
    nbt = {k: cKDTree(m.vertices) for k, m in nb.items()}
    vert = {k: load(x) for k, x in VERT}; disc = {k: load(x) for k, x in DISC}
    C0 = (v.min(0) + v.max(0)) / 2
    F = Frame(C0)
    LM, meas = [], {}
    lay = dict(meshes=[], tubes=[], spheres=[], anchors={})
    TB = Tubes(lay, F, LM)
    lm = TB.lm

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
            return f'{k} (কাছে)'
        fr = (z - lo) / (hi - lo)
        return f'{k} ({"upper" if fr > .66 else "lower" if fr < .33 else "middle"} part)'

    def midx(z):
        for k, m in vert.items():
            if BZ[k][0] - 4 <= z <= BZ[k][1] + 4:
                return float(body(m)[:, 0].mean())
        return float(np.mean([body(m)[:, 0].mean() for m in vert.values()]))

    def vote(lab, it=4):
        for _ in range(it):
            l2 = lab.copy()
            for i, nb_ in enumerate(nbrs):
                vals, cnt = np.unique(lab[nb_], return_counts=True)
                if cnt.max() > len(nb_) / 2:
                    l2[i] = vals[np.argmax(cnt)]
            lab = l2
        return lab

    # ---------------- পথ: pylorus → DJ flexure
    dS = nbt['stomach'].query(v)[0]; dJ = nbt['jej'].query(v)[0]
    ringP = np.where(dS < 3)[0]
    E = du.edges_unique; W = np.linalg.norm(v[E[:, 0]] - v[E[:, 1]], axis=1)
    G = coo_matrix((np.r_[W, W], (np.r_[E[:, 0], E[:, 1]], np.r_[E[:, 1], E[:, 0]])), shape=(len(v), len(v))).tocsr()
    gP = dijkstra(G, indices=ringP, min_only=True)
    # DJ flexure: নলের অন্য মাথা = pylorus থেকে geodesic-এ সবচেয়ে দূরের অংশ (jejunum MRI-তে অনেক জায়গায় ছোঁয়, তাই ছোঁয়া দিয়ে নয়)
    ringJ = np.where(gP > gP.max() - 10)[0]
    gJ = dijkstra(G, indices=ringJ, min_only=True)
    s = gP / (gP + gJ + 1e-9)
    NBIN = 70
    bins = np.clip((s * NBIN).astype(int), 0, NBIN - 1)
    cl = np.array([v[bins == b].mean(0) for b in range(NBIN)])
    # কেন্দ্ররেখা মসৃণ
    for _ in range(3):
        cl[1:-1] = (cl[:-2] + 2 * cl[1:-1] + cl[2:]) / 4
    arc = np.r_[0, np.cumsum(np.linalg.norm(np.diff(cl, axis=0), axis=1))]
    tg = np.gradient(cl, axis=0); tg /= np.linalg.norm(tg, axis=1)[:, None]
    # superior flexure: প্রথম যেখানে পথ নিচে নামতে শুরু করে; inferior flexure: তারপর যেখানে বাঁয়ে যায়
    b_sup = next((b for b in range(4, NBIN) if tg[b, 2] < -.6), NBIN // 4)
    b_inf = next((b for b in range(b_sup + 3, NBIN) if tg[b, 0] > .6), NBIN // 2)
    ao = nb['aorta'].vertices
    def ao_x(z):
        sl = ao[np.abs(ao[:, 2] - z) < 3]
        return sl[:, 0].mean() if len(sl) else midx(z)
    b_34 = next((b for b in range(b_inf + 2, NBIN) if cl[b, 0] > ao_x(cl[b, 2])), int(NBIN * .85))
    sb = lambda b: (b + .5) / NBIN
    s_sup, s_inf, s_34 = sb(b_sup), sb(b_inf), sb(b_34)
    p = np.where(s < s_sup, 1, np.where(s < s_inf, 2, np.where(s < s_34, 3, 4))).astype(np.uint8)
    p[(gP < 25)] = 6
    p = vote(p, 3)
    L = lambda b0, b1: round(float(arc[b1] - arc[b0]) / 10, 1)
    meas['len'] = dict(p1=L(0, b_sup), p2=L(b_sup, b_inf), p3=L(b_inf, b_34), p4=L(b_34, NBIN - 1), total=round(float(arc[-1]) / 10, 1))
    meas['supFlex'] = level(cl[b_sup][2]); meas['infFlex'] = level(cl[b_inf][2]); meas['cross'] = level(cl[b_34][2])
    dj = v[ringJ].mean(0)
    meas['dj'] = dict(level=level(dj[2]), dx=round((dj[0] - midx(dj[2])) / 10, 1))
    pyl = v[ringP].mean(0)

    # ---------------- papilla: 2nd part-এর posteromedial দেয়ালে, pylorus থেকে ৮–১০ সেমি (কেন্দ্ররেখা)
    pc = nb['panc'].vertices.mean(0)
    want = 90.0
    b_pap = int(np.clip(np.argmin(np.abs(arc - want)), b_sup + 2, b_inf - 1))
    s_pap = sb(b_pap)
    cand = np.where((p == 2) & (np.abs(s - s_pap) < 1.2 / NBIN))[0]
    if not len(cand):
        cand = np.where(p == 2)[0]
    dirpm = unit(unit(pc - cl[b_pap]) + np.array([0, .6, 0]))
    ip = cand[np.argmax(vn[cand] @ dirpm)]
    pap = v[ip] - vn[ip] * 1.5                                      # দেয়ালের ভেতরের দিকে
    meas['papDist'] = round(float(arc[b_pap]) / 10, 1)
    b_min = int(np.argmin(np.abs(arc - (arc[b_pap] - 20))))
    cand2 = np.where((np.abs(s - sb(b_min)) < 1.2 / NBIN))[0]
    dirmv = unit(dirpm + np.array([0, -1.2, 0]))
    im = cand2[np.argmax(vn[cand2] @ dirmv)] if len(cand2) else ip
    mpap = v[im] - vn[im] * 1.5
    lm('papMaj', pap, -vn[ip], ['inside', 'parts'])
    lm('papMin', mpap, -vn[im], ['inside', 'parts'])
    lay['spheres'].append(dict(key='papMaj', p=F.tf(pap).round(2).tolist(), r=2.6, col='#ffd166', layer='inside', group='pap'))
    lay['spheres'].append(dict(key='papMin', p=F.tf(mpap).round(2).tolist(), r=1.6, col='#ffe8a3', layer='inside', group='pap'))
    # circular fold (plica circularis): ভেতরে স্কিম্যাটিক আংটি, ১ম অংশের প্রথম ২.৫ সেমিতে নেই
    TV = cKDTree(v)
    for b in range(2, NBIN - 1, 2):
        if arc[b] < 25:
            continue
        idx = np.where(bins == b)[0]
        if len(idx) < 12:
            continue
        c = cl[b]; t_ = tg[b]
        rel = v[idx] - c; rel -= np.outer(rel @ t_, t_)
        e1 = unit(rel[0]); e2 = np.cross(t_, e1)
        ang = np.arctan2(rel @ e2, rel @ e1)
        ring = []
        for a in np.linspace(-np.pi, np.pi, 26)[:-1]:
            k = idx[np.argmin(np.abs(np.angle(np.exp(1j * (ang - a)))))]
            ring.append(v[k] - vn[k] * 1.3)
        ring = np.array(ring + [ring[0]])
        lay['tubes'].append(dict(key='plica', layer='inside', group='plica', col='#f3c4b8', r=.7, pts=F.tf(ring).round(2).tolist()))

    # ---------------- সম্পর্ক: outward normal বরাবর ২ মিমি করে
    RAY = [('liver', 3), ('gb', 4), ('panc', 5), ('kidR', 6), ('ivc', 7), ('psoasR', 9), ('psoasL', 10), ('colon', 11), ('jej', 12),
           ('sma', 13), ('smv', 13), ('rra', 14), ('rrv', 14), ('ureR', 15), ('ureL', 15), ('kidL', 16), ('stomach', 17), ('adrR', 18),
           ('aorta', 19), ('lra', 20), ('lrv', 20)]
    PTS, PL = [], []
    for k, rid in RAY:
        mv = nb[k].vertices
        if len(mv) > 20000:
            mv = mv[::3]
        PTS.append(mv); PL.append(np.full(len(mv), rid))
    for m in vert.values():
        PTS.append(m.vertices[::2]); PL.append(np.full(len(m.vertices[::2]), 21))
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
    lim = np.where(hit == 12, 7, np.where(hit == 11, 14, 24))       # jejunum/colon MRI-তে প্রায় সবখানে ছোঁয়: কাছেরটুকুই
    ok = (hit > 0) & (hitd < lim)
    r[ok] = hit[ok]
    balls = TV.query_ball_point(v, 7.0)
    r2 = r.copy()
    for i, bl in enumerate(balls):
        vals, cnt = np.unique(r[bl], return_counts=True); r2[i] = vals[np.argmax(cnt)]
    r = vote(r2, 3)
    meas['regN'] = {int(a): int(b) for a, b in zip(*np.unique(r, return_counts=True))}

    # ---------------- peritoneum ও development
    peri = np.where(front, 1, 2).astype(np.uint8)
    cap_half = (p == 6) | ((p == 1) & (gP < 30))
    peri[cap_half] = 1                                               # প্রথম অংশের শুরু: দুই দিকেই peritoneum
    peri[(p == 2) & (r == 11)] = 2                                   # 2nd part-এর সামনে transverse colon যেখানে আড়াআড়ি
    peri[(p == 3) & (r == 13)] = 2                                   # 3rd part-এর সামনে root of mesentery
    peri = vote(peri, 3)
    dev = np.where(s <= s_pap, 1, 2).astype(np.uint8)

    # ---------------- artery territory
    t = np.zeros(len(v), np.uint8)
    p1 = np.isin(p, [1, 6])
    rel_up = (v - cl[np.clip(bins, 0, NBIN - 1)])
    upz = rel_up[:, 2] > 0
    t[p1 & upz & front] = 1; t[p1 & ~front] = 2; t[p1 & ~upz & front] = 3
    t[p1 & upz & ~front & (gP < 30)] = 1
    t[~p1 & (s < s_pap)] = 4; t[~p1 & (s >= s_pap)] = 5
    t = vote(t, 3)

    # ---------------- arteries (উৎস থেকে)
    AC = dict(AO='#c62828', CT='#b5121b', CHA='#fb8500', GDA='#f4a261', SUP='#e76f51', RET='#bc6c25', RGE='#2a9d8f', INF='#52b788',
              SPD='#e63946', IPD='#7b2cbf', SMA='#9d0208', VR='#ff8fa3')
    coel = nb['coel']; c0 = coel.vertices[np.argmin(cKDTree(ao).query(coel.vertices)[0])]
    sma = nb['sma']; s0 = sma.vertices[np.argmin(cKDTree(ao).query(sma.vertices)[0])]
    acl, ar = aorta_tube(ao, (c0[2] + s0[2]) / 2, half=45)
    TB.raw('aorta', acl, AC['AO'], ar, 'art', 'art', .5, 'blood')
    aon = lambda q: acl[np.argmin(np.abs(acl[:, 2] - q[2]))]
    CT = oriented(centreline(coel, c0), c0); tri = CT[-1]
    TB.path('aCT', np.vstack([aon(c0), CT]), AC['CT'], 3.0, mk=.5)
    CHA = oriented(centreline(nb['cha'], tri), tri); cha_end = CHA[-1]
    TB.path('aCHA', np.vstack([tri, CHA]), AC['CHA'], 2.5, mk=.5)
    SMA = oriented(centreline(sma, s0), s0)
    # pancreas-duodenum খাঁজ (groove): duodenum-এর যে দেয়াল pancreas-এর head ছোঁয়, s বরাবর গড়
    dP_ = nbt['panc'].query(v)[0]
    gro = []
    for b in range(max(0, b_sup - 4), b_34 + 1):
        idx = np.where((bins == b) & (dP_ < 7))[0]
        if len(idx) >= 3:
            gro.append((b, v[idx].mean(0)))
    gb_ = np.array([g[0] for g in gro]); gp_ = np.array([g[1] for g in gro])
    # GDA: common hepatic-এর শেষ থেকে duodenum-এর প্রথম অংশের পেছন দিয়ে নিচের কিনারা পর্যন্ত
    b1m = max(1, b_sup // 2)
    idx1 = np.where((bins >= b1m - 1) & (bins <= b1m + 1))[0]
    back1 = v[idx1[np.argmax(v[idx1, 1])]]                          # প্রথম অংশের পেছনের দেয়াল
    low1 = v[idx1[np.argmin(v[idx1, 2])]]
    gda_end = low1 + np.array([0, 4, -6])
    GDA = TB.path('aGDA', np.vstack([cha_end, cha_end + [-3, 4, -6], back1 + [0, 6, 0], gda_end]), AC['GDA'], 2.0, mk=.5)
    # supra-duodenal (artery of Wilkie): GDA-র উপরের অংশ থেকে প্রথম অংশের উপরের কিনারায়
    top1 = v[idx1[np.argmax(v[idx1, 2])]]
    o = GDA[len(GDA) // 4]
    TB.path('aSUP', np.vstack([o, (o + top1) / 2 + [0, -2, 6], top1 + vn[TV.query(top1)[1]] * 2]), AC['SUP'], 1.0, mk=.6)
    # retro-duodenal (কখনো): GDA থেকে প্রথম অংশের পেছনে
    o = GDA[len(GDA) // 2]
    TB.path('aRET', np.vstack([o, back1 + vn[TV.query(back1)[1]] * 2 + [-6, 0, 0]]), AC['RET'], .8, mk=.6)
    # right gastro-epiploic (stomach-এর দিকে শুরুটা) আর তার infra-duodenal শাখা
    st = nb['stomach'].vertices
    stg = st[np.argmin(np.linalg.norm(st - (pyl + [15, -10, -15]), axis=1))]
    RGE = TB.path('aRGE', np.vstack([gda_end, gda_end + [8, -8, -4], stg + [0, -4, -4]]), AC['RGE'], 1.4, mk=.7)
    o = RGE[len(RGE) // 4]
    TB.path('aINF', np.vstack([o, low1 + vn[TV.query(low1)[1]] * 2]), AC['INF'], .8, mk=.6)
    # pancreatico-duodenal arch: ventral (সামনে) আর dorsal (পেছনে), groove বরাবর ৬ মিমি সামনে/পেছনে
    jpap = int(np.argmin(np.abs(gb_ - b_pap)))
    smaJ = SMA[min(len(SMA) - 1, int(len(SMA) * .7))]               # SMA থেকে inferior PD
    chk = {}
    for nm, sg in (('A', -1), ('P', 1)):
        arch = gp_ + np.array([0, 6.0 * sg, 0]) + (pc - gp_) * .08
        Apt = arch[jpap]
        TB.path(f'aSPD{nm}', np.vstack([gda_end, arch[:jpap + 1]]), AC['SPD'], 1.1, mk=.4)
        TB.path(f'aIPD{nm}', np.vstack([smaJ, (smaJ + arch[-1]) / 2 + [0, 4 * sg, -4], arch[jpap:][::-1]]), AC['IPD'], 1.1, mk=.35)
        lm(f'ana{nm}', Apt, [0, sg, 0], 'blood')
        # vasa recta: arch থেকে duodenum-এর সেই পৃষ্ঠে, অসমান দূরত্বে
        rng = np.random.default_rng(3 if nm == 'A' else 5)
        k_ = 1
        while k_ < len(arch) - 1:
            b = gb_[k_]
            cand = np.where((bins == b) & ((vn[:, 1] * sg) > .2))[0]
            if len(cand):
                q = cand[np.argmax(-np.linalg.norm(v[cand] - arch[k_], axis=1) * 0 + (v[cand] - cl[b]) @ unit(cl[b] - pc))]
                Pq = [arch[k_]]
                for a_ in np.linspace(.3, 1, 4):
                    w = arch[k_] * (1 - a_) + v[q] * a_; j = TV.query(w)[1]; Pq.append(v[j] + vn[j] * .9)
                TB.path(f'vr{nm}{k_}', np.array(Pq), AC['VR'], .45, step=5)
            k_ += int(rng.integers(2, 4))
        # pancreatico-duodenal lymph node: arch বরাবর
        for j in np.linspace(1, len(arch) - 2, 4).astype(int):
            lay['spheres'].append(dict(key='lnPD', p=F.tf(arch[j] + [0, 3 * sg, 0]).round(2).tolist(), r=2.2, col='#9be15d', layer='lymph', group='lymph'))
    TB.path('aSMA', np.vstack([aon(s0), SMA]), AC['SMA'], 2.6, mk=.5)
    chk = TB.check([('CT←aorta', 'aCT', 'start', 'aorta'), ('CHA←CT', 'aCHA', 'start', 'aCT'), ('GDA←CHA', 'aGDA', 'start', 'aCHA'),
                    ('SUP←GDA', 'aSUP', 'start', 'aGDA'), ('RET←GDA', 'aRET', 'start', 'aGDA'), ('RGE←GDA', 'aRGE', 'start', 'aGDA'),
                    ('INF←RGE', 'aINF', 'start', 'aRGE'), ('SPDA←GDA', 'aSPDA', 'start', 'aGDA'), ('SPDP←GDA', 'aSPDP', 'start', 'aGDA'),
                    ('SMA←aorta', 'aSMA', 'start', 'aorta'), ('IPDA←SMA', 'aIPDA', 'start', 'aSMA'), ('IPDP←SMA', 'aIPDP', 'start', 'aSMA'),
                    ('archA meet', 'aIPDA', 'end', 'aSPDA'), ('archP meet', 'aIPDP', 'end', 'aSPDP')])
    print('artery check (mm):', chk)
    meas['artCheck'] = chk
    lm('lnPD', TB.pts['aSPDA'][-1] + [0, -8, 0], [0, -1, 0], 'blood')

    # ---------------- suspensory muscle of duodenum (Treitz): right crus (oesophageal opening-এর কাছে) → coeliac-এর পাশ দিয়ে → DJ flexure
    dv = nb['dia'].vertices; ev = nb['eso'].vertices; e_low = ev[np.argmin(ev[:, 2])]
    cr = dv[(np.linalg.norm(dv[:, :2] - e_low[:2], axis=1) < 30) & (dv[:, 0] < e_low[0]) & (np.abs(dv[:, 2] - e_low[2]) < 25)]
    crus = cr[np.argmax(cr[:, 1])] if len(cr) else e_low + [-15, 10, -10]
    djs = v[ringJ][np.argmax(v[ringJ, 2] + v[ringJ, 1])]          # DJ flexure-এর পেছন-উপরের পৃষ্ঠ
    TB.path('treitz', np.vstack([crus, tri + [-8, 8, 0], (tri + djs) / 2 + [-4, 10, 0], djs + [0, 3, 3]]), '#8e2a23', 2.2, 'treitz', 'treitzg', .45, ['treitz', 'blood'])
    lm('djFlex', dj, [1, -1, 0], ['parts', 'treitz'])
    lm('supFlex', cl[b_sup] + vn[TV.query(cl[b_sup])[1]] * 0, [-1, -1, .5], ['parts'])
    lm('infFlex', cl[b_inf], [-1, -1, -.5], ['parts'])
    for id_, q in (('supFlex', cl[b_sup]), ('infFlex', cl[b_inf])):
        LM[-1 if id_ == 'infFlex' else -2]['p'] = F.tf(v[TV.query(q + np.array([-25, -10, 0]))[1]]).round(2).tolist()
    # peritoneal recess (৪র্থ অংশের চারপাশে, স্কিম্যাটিক জায়গা)
    i4 = np.where(p == 4)[0]
    c4 = v[i4].mean(0) if len(i4) else dj
    for id_, off in (('recSup', [8, -6, 18]), ('recInf', [6, -6, -16]), ('recPara', [22, -2, 0]), ('recRetro', [0, 16, -6])):
        lm(id_, c4 + np.array(off), [0, -1, 0], 'treitz')
    # part ও relation বিন্দু
    for pid in np.unique(p):
        sel = np.where((p == pid) & front)[0]
        if len(sel) < 10:
            sel = np.where(p == pid)[0]
        c = v[sel].mean(0); i = sel[np.argmin(np.linalg.norm(v[sel] - c, axis=1))]
        lm(f'p~{int(pid)}', v[i], vn[i], 'parts')
    for rid in np.unique(r):
        sel = np.where(r == rid)[0]
        if len(sel) < 20 or rid in (1, 2):
            continue
        c = v[sel].mean(0); i = sel[np.argmin(np.linalg.norm(v[sel] - c, axis=1))]
        lm(f'r~{int(rid)}', v[i], vn[i], ['rel', 'relP'])
    lm('pylorus', pyl + np.array([0, -6, 0]), [0, -1, 0], ['parts'])

    e = pack(F, 'duodenum', 'bone', v, f, regions=r, key='duodenum')
    e['p'] = b64(p, np.uint8); e['t'] = b64(t, np.uint8); e['ch'] = dict(peri=b64(peri, np.uint8), dev=b64(dev, np.uint8))

    def addl(k, m, group, layer, nfaces, key=None, crop=None):
        if crop is not None:
            keep = crop(m.vertices)[m.faces].all(1)
            m = trimesh.Trimesh(m.vertices, m.faces[keep], process=False); m.remove_unreferenced_vertices()
            if not len(m.faces):
                return
        vv, ff = decimate(m, nfaces)
        ee = pack(F, k, group, vv, ff, key=key or k); ee['layer'] = layer
        lay['meshes'].append(ee)
    GRP = dict(stomach=('stomach', 'gi'), jej=('jej', 'gi'), liver=('liver', 'liver'), gb=('gb', 'liver'), panc=('panc', 'panc'), kidR=('kidney', 'kid'),
               kidL=('kidney', 'kid'), adrR=('adrenal', 'kid'), ivc=('vein', 'great'), aorta=('artery', 'great'), psoasR=('muscle', 'muscle'),
               psoasL=('muscle', 'muscle'), colon=('colon', 'gi'), sma=('artery', 'vess'), smv=('vein', 'vess'), rra=('artery', 'kid'), rrv=('vein', 'kid'),
               lra=('artery', 'kid'), lrv=('vein', 'kid'), ureR=('ureter', 'kid'), ureL=('ureter', 'kid'), coel=('artery', 'vess'), cha=('artery', 'vess'),
               splA=('artery', 'vess'), splV=('vein', 'vess'), ima=('artery', 'vess'), dia=('muscle', 'dia'), eso=('eso', 'gi'))
    NF = dict(liver=6000, colon=6000, jej=6000, dia=6000, stomach=3000, psoasR=2500, psoasL=2500, aorta=2500, ivc=2000)
    zlo, zhi = v[:, 2].min() - 60, v[:, 2].max() + 50
    for k, m in nb.items():
        g, lyr = GRP[k]
        crop = (lambda X, a=zlo, b=zhi: (X[:, 2] > a) & (X[:, 2] < b)) if k in ('colon', 'jej', 'aorta', 'ivc', 'psoasR', 'psoasL', 'ureR', 'ureL', 'dia') else None
        addl(k, m, g, lyr, NF.get(k, 2000), key={'kidR': 'kidney', 'kidL': 'kidney', 'ureR': 'ureter', 'ureL': 'ureter'}.get(k, k), crop=crop)
    for k, m in vert.items():
        addl(k, m, 'vert', 'vert', 1200)
    meas['cut'] = dict(x2=round(float(F.tf(cl[(b_sup + b_inf) // 2])[0]), 1), front=round(float(F.tf(cl[b_pap])[2]), 1))
    write_js(os.path.join(OUT, 'core.js'), 'window.DATA', dict(scale=0.02, meshes=[e], lm=LM, meas=meas))
    write_js(os.path.join(OUT, 'layers.js'), 'window.LAYERS', lay)
    print('মাপ:', json.dumps(meas, ensure_ascii=False))
    print('part:', dict(zip(*[x.tolist() for x in np.unique(p, return_counts=True)])), 'bins', b_sup, b_inf, b_34, b_pap)


if __name__ == '__main__':
    main()
