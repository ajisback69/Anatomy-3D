"""Diaphragm: BodyParts3D FMA13295; অংশ, central tendon, opening, সম্পর্ক, nerve supply স্ক্যান থেকে মাপা।

ব্যবহার: python pipeline/diaphragm.py → bones/diaphragm/data/core.js, layers.js
লেখা: Datta I, Abdomen and its Walls, বইয়ের পৃ. 146–149 (PDF পৃ. = বই + 14)।

p (অংশ): মাংসপেশি অংশ = উৎসের (origin) সবচেয়ে কাছের দল, মেশের ওপর geodesic দূরত্বে (Dijkstra), বীজ = হাড়/পেশির সাথে ছোঁয়া
   1 sternal, 2 costal R, 3 costal L, 4 right crus, 5 left crus, 6 medial arcuate R, 7 medial arcuate L, 13 lateral arcuate R, 14 lateral arcuate L
   central tendon (স্ক্যানে আলাদা নেই → স্কিম্যাটিক trefoil, IVC opening-এর জায়গা থেকে মাপা): 10 median, 11 right, 12 left leaflet
r (সম্পর্ক): thoracic surface 1 plain, 2 R lung, 3 L lung, 4 pericardium; abdominal surface 5 plain, 6 liver, 7 stomach, 9 spleen,
   10 R kidney, 11 L kidney, 12 R suprarenal, 13 L suprarenal, 14 psoas, 15 quadratus lumborum, 16 IVC, 17 oesophagus, 18 aorta,
   19 vertebra, 20 rib/costal cartilage, 21 xiphoid
t (nerve): 1 right phrenic (central), 2 left phrenic (central), 3 right phrenic + lower intercostal sensory (peripheral), 4 left ... (peripheral)
"""
import os, sys, json
import numpy as np
import trimesh
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.interpolate import splprep, splev
sys.path.insert(0, os.path.dirname(__file__))
from common import load, Frame, decimate, pack, write_js
from lungs import unit, b64, RIB

OUT = os.path.join(os.path.dirname(__file__), '..', 'bones', 'diaphragm', 'data')
VERT = [('T7', 'FMA9968'), ('T8', 'FMA9991'), ('T9', 'FMA10014'), ('T10', 'FMA10037'), ('T11', 'FMA10059'), ('T12', 'FMA10081'),
        ('L1', 'FMA13072'), ('L2', 'FMA13073'), ('L3', 'FMA13074')]
DISC = [('T8/T9', 'FMA13505'), ('T9/T10', 'FMA13506'), ('T10/T11', 'FMA13507'), ('T11/T12', 'FMA13508'), ('T12/L1', 'FMA13509'),
        ('L1/L2', 'FMA16033'), ('L2/L3', 'FMA16034'), ('L3/L4', 'FMA16035')]
NB = dict(ivc='FMA10951', eso='FMA7131', aorta='FMA3784', liver='FMA7197', stomach='FMA7148', spleen='FMA7196', kidR='FMA7204',
          kidL='FMA7205', adrR='FMA15629', adrL='FMA15630', heart='FMA7274', coeliac='FMA50737', psoasR='FMA22342', psoasL='FMA22343',
          qlR='FMA22348', qlL='FMA22349', taR='FMA22344', taL='FMA22345', xiph='FMA7488', stBody='FMA7487', ccR='BP28', ccL='BP24',
          lRL='FMA7337', lRM='FMA7383', lRU='FMA7333', lLL='FMA7371', lLU='FMA7370')
P_ST, P_CR, P_CL, P_RCR, P_LCR, P_MAR, P_MAL, P_LAR, P_LAL, P_TM, P_TR, P_TL = 1, 2, 3, 4, 5, 6, 7, 13, 14, 10, 11, 12


def main():
    raw = load('FMA13295')
    v, f = decimate(raw, 100000)
    d = trimesh.Trimesh(v, f, process=True)
    # decimation-এ তৈরি ভাঁজ (fold, পর্দায় ফাটলের মতো দেখায়) শুধু সেখানে মসৃণ করা; global smoothing ভাঁজ বাড়ায়
    for _ in range(40):
        sh = d.face_adjacency_angles > np.radians(70)
        if not sh.any():
            break
        bad = set(d.face_adjacency_edges[sh].ravel())
        for i in list(bad):
            bad |= set(d.vertex_neighbors[i])
        V = d.vertices.copy()
        for i in bad:
            V[i] = d.vertices[d.vertex_neighbors[i]].mean(0) * .7 + V[i] * .3
        d = trimesh.Trimesh(V, d.faces, process=False)
    assert d.is_watertight
    v, f = d.vertices, d.faces
    assert len(v) < 65535, len(v)
    vn = d.vertex_normals
    nb = {k: load(x) for k, x in NB.items()}
    nbt = {k: cKDTree(m.vertices) for k, m in nb.items()}
    vert = {k: load(x) for k, x in VERT}
    disc = {k: load(x) for k, x in DISC}
    ribs = {s: [load(x) for x in RIB[s][6:]] for s in 'RL'}           # 7th–12th
    C0 = (v.min(0) + v.max(0)) / 2
    F = Frame(C0)
    LM, meas = [], {}
    nbrs = d.vertex_neighbors

    def lm(id_, p, n, **kw):
        LM.append(dict(id=id_, p=F.tf(p).round(2).tolist(), n=unit(F.tf_dir(n)).round(3).tolist(), **kw))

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
            b = body(m)
            if BZ[k][0] - 3 <= z <= BZ[k][1] + 3:
                return float(b[:, 0].mean())
        return float(np.mean([body(m)[:, 0].mean() for m in vert.values()]))

    def vote(lab, it=6, keep=()):
        for _ in range(it):
            l2 = lab.copy()
            for i, nb_ in enumerate(nbrs):
                if lab[i] in keep or not nb_:
                    continue
                vals, cnt = np.unique(lab[nb_], return_counts=True)
                if cnt.max() > len(nb_) / 2:
                    l2[i] = vals[np.argmax(cnt)]
            lab = l2
        return lab

    # ---------------- opening (vessel ঘিরে diaphragm-এর রিং যেখানে সবচেয়ে পূর্ণ)
    T = cKDTree(v)

    def ring(m, zr):
        best = None
        for z in np.arange(*zr, 2.0):
            s = m.vertices[np.abs(m.vertices[:, 2] - z) < 2]
            if len(s) < 5:
                continue
            c = s.mean(0); r = np.sqrt(np.ptp(s[:, 0]) * np.ptp(s[:, 1])) / 2
            q = v[np.abs(v[:, 2] - z) < 3]
            dd = np.linalg.norm(q[:, :2] - c[:2], axis=1); near = q[dd < r + 12]
            if len(near) < 10:
                continue
            ang = np.arctan2(near[:, 1] - c[1], near[:, 0] - c[0])
            cov = len(np.unique(((ang + np.pi) / (np.pi / 12)).astype(int)))
            sc = cov - .01 * np.abs(dd[dd < r + 12] - r).mean()
            if best is None or sc > best[0]:
                best = (sc, c, r, z)
        return best

    _, ivc_c, ivc_r, ivc_z = ring(nb['ivc'], (1150, 1210))
    _, eso_c, eso_r, eso_z = ring(nb['eso'], (1160, 1200))
    ao = nb['aorta'].subdivide().subdivide().vertices
    # median arcuate: aorta-র সামনে diaphragm-এর সবচেয়ে নিচের বিন্দু (দুই crus মেলে)
    aoc = lambda z: ao[np.abs(ao[:, 2] - z) < 2].mean(0)
    best = None
    for z in np.arange(1040, 1150, 1.0):
        s = ao[np.abs(ao[:, 2] - z) < 2]
        if len(s) < 5:
            continue
        c = s.mean(0); yf = s[:, 1].min()
        q = v[(np.abs(v[:, 2] - z) < 1.5) & (np.abs(v[:, 0] - c[0]) < 4) & (v[:, 1] < yf) & (v[:, 1] > yf - 14)]
        if len(q):
            best = (z, c, yf); break
    ma_z, ao_c, ao_yf = best
    ao_r = 9.0
    meas['ivc'] = dict(level=level(ivc_z), dx=round((ivc_c[0] - midx(ivc_z)) / 10, 1))
    meas['eso'] = dict(level=level(eso_z), dx=round((eso_c[0] - midx(eso_z)) / 10, 1))
    meas['ao'] = dict(level=level(ma_z), dx=round((ao_c[0] - midx(ma_z)) / 10, 1))

    def nearest_on(p, sel=None):
        if sel is None:
            return int(T.query(p)[1])
        idx = np.where(sel)[0]
        return int(idx[np.argmin(np.linalg.norm(v[idx] - p, axis=1))])

    # ---------------- উৎস (origin) বীজ: হাড়/পেশির ছোঁয়া
    def dist(keys):
        return np.min([nbt[k].query(v)[0] for k in keys], axis=0)
    dv = np.min([cKDTree(m.vertices).query(v)[0] for m in list(vert.values()) + list(disc.values())], axis=0)
    drR = np.min([cKDTree(m.vertices).query(v)[0] for m in ribs['R']], axis=0)
    drL = np.min([cKDTree(m.vertices).query(v)[0] for m in ribs['L']], axis=0)
    dX = dist(['xiph']); dPR, dPL = dist(['psoasR']), dist(['psoasL']); dQR, dQL = dist(['qlR']), dist(['qlL'])
    dCR, dCL = dist(['ccR']), dist(['ccL'])
    xm = midx(ma_z)
    seeds = {P_ST: dX < 5, P_CR: ((drR < 5) | (dCR < 5)) & (dX >= 5), P_CL: ((drL < 5) | (dCL < 5)) & (dX >= 5),
             P_RCR: (dv < 5) & (v[:, 0] < xm), P_LCR: (dv < 5) & (v[:, 0] >= xm),
             P_MAR: (dPR < 6) & (dv >= 5), P_MAL: (dPL < 6) & (dv >= 5), P_LAR: (dQR < 6) & (dPR >= 6) & (drR >= 5),
             P_LAL: (dQL < 6) & (dPL >= 6) & (drL >= 5)}
    meas['seedN'] = {int(k): int(s.sum()) for k, s in seeds.items()}
    E = d.edges_unique; W = np.linalg.norm(v[E[:, 0]] - v[E[:, 1]], axis=1)
    G = coo_matrix((np.r_[W, W], (np.r_[E[:, 0], E[:, 1]], np.r_[E[:, 1], E[:, 0]])), shape=(len(v), len(v))).tocsr()
    ids = list(seeds)
    GD = np.full((len(ids), len(v)), np.inf)
    for j, k in enumerate(ids):
        src = np.where(seeds[k])[0]
        if len(src):
            GD[j] = dijkstra(G, indices=src, min_only=True)
    p = np.array(ids)[np.argmin(GD, axis=0)].astype(np.uint8)
    # crus: শুধু vertebral column-এর কাছের অংশ; দূরের dome-এ পরের সবচেয়ে কাছের origin
    jR, jL = ids.index(P_RCR), ids.index(P_LCR)
    farc = np.isin(p, [P_RCR, P_LCR]) & ((np.abs(v[:, 0] - xm) > 38) | (v[:, 1] < eso_c[1] - 18))
    G2 = GD.copy(); G2[[jR, jL]] = np.inf
    p[farc] = np.array(ids)[np.argmin(G2[:, farc], axis=0)]
    # sternal: xiphoid-এর পেছন থেকে দুই সরু slip; চওড়ায় xiphoid-এর মতো
    xx = nb['xiph'].vertices[:, 0]; xw = (xx.max() - xx.min()) / 2 + 6
    far = (p == P_ST) & (np.abs(v[:, 0] - xx.mean()) > xw)
    p[far] = np.where(v[far, 0] < xx.mean(), P_CR, P_CL)
    # oesophageal opening: right crus-এর fibre দুই ভাগ হয়ে তৈরি (Datta)
    dh = np.linalg.norm(v[:, :2] - eso_c[:2], axis=1)
    p[(dh < eso_r + 11) & (np.abs(v[:, 2] - eso_z) < 16) & np.isin(p, [P_LCR, P_RCR, P_MAL, P_MAR])] = P_RCR

    # ---------------- central tendon (স্কিম্যাটিক trefoil)
    Cx = ivc_c[:2] + np.array([22.0, -4.0])                 # decussation point: IVC opening-এর বাঁয়ে
    up = vn[:, 2] > -2  # সব
    rel = v[:, :2] - Cx; dpl = np.linalg.norm(rel, axis=1); phi = np.degrees(np.arctan2(rel[:, 1], rel[:, 0]))
    # প্রতিটা দিকে কিনারা পর্যন্ত দূরত্ব
    bins = np.arange(-180, 181, 6)
    Rr = np.array([dpl[(phi >= a) & (phi < a + 6)].max() if ((phi >= a) & (phi < a + 6)).any() else 60 for a in bins[:-1]])
    Rr = np.convolve(np.r_[Rr[-2:], Rr, Rr[:2]], np.ones(5) / 5, 'valid')
    Rphi = Rr[np.clip(((phi + 180) // 6).astype(int), 0, len(Rr) - 1)]
    LEAF = [(P_TM, -84, .72, 32), (P_TR, 150, .74, 32), (P_TL, 35, .68, 30)]
    def angd(a, b):
        return (a - b + 180) % 360 - 180
    gs = np.stack([a * np.exp(-(angd(phi, c) / w) ** 2) for _, c, a, w in LEAF])
    g = np.maximum(gs.max(0), .3)
    ztop = v[:, 2] > np.percentile(v[:, 2], 55)
    zC = np.median(v[(dpl < 20), 2]) if (dpl < 20).any() else v[:, 2].max()
    ten = (dpl < Rphi * g) & (v[:, 2] > zC - 34)
    ten |= (np.linalg.norm(v[:, :2] - ivc_c[:2], axis=1) < ivc_r + 9) & (np.abs(v[:, 2] - ivc_z) < 12)
    ten &= ~((dh < eso_r + 9) & (np.abs(v[:, 2] - eso_z) < 16))
    leaf = np.array([P_TM, P_TR, P_TL])[np.argmax(gs, axis=0)]
    p = np.where(ten, leaf, p).astype(np.uint8)
    p = vote(p, 5)
    meas['tendonPct'] = round(100 * float(np.isin(p, [P_TM, P_TR, P_TL]).mean()), 0)

    # ---------------- thoracic বনাম abdominal surface
    A = np.array([C0[0], C0[1] + 10, v[:, 2].min() - 60])
    side = np.einsum('ij,ij->i', vn, v - A) > 0
    # crus-এর পেছনের পৃষ্ঠ (vertebra-র দিকে) abdominal ধরা হয় না: পেছন-মুখী + নিচে
    lab = vote(side.astype(np.uint8), 6)
    thor = lab == 1
    r = np.where(thor, 1, 5).astype(np.uint8)
    D = {k: nbt[k].query(v)[0] for k in ('liver', 'stomach', 'spleen', 'kidR', 'kidL', 'adrR', 'adrL', 'heart', 'lRL', 'lRM', 'lRU', 'lLL', 'lLU',
                                       'psoasR', 'psoasL', 'qlR', 'qlL', 'ivc', 'eso', 'aorta')}
    rules = [(thor, ('lRL', 'lRM', 'lRU'), 2, 8), (thor, ('lLL', 'lLU'), 3, 8), (thor, ('heart',), 4, 9),
             (~thor, ('liver',), 6, 7), (~thor, ('stomach',), 7, 7), (~thor, ('spleen',), 9, 7), (~thor, ('kidR',), 10, 7), (~thor, ('kidL',), 11, 7),
             (~thor, ('adrR',), 12, 6), (~thor, ('adrL',), 13, 6), (None, ('psoasR', 'psoasL'), 14, 4), (None, ('qlR', 'qlL'), 15, 4),
             (None, ('ivc',), 16, 4), (None, ('eso',), 17, 4), (None, ('aorta',), 18, 4)]
    for m_, ks, rid, th in rules:
        dd = np.min([D[k] for k in ks], axis=0)
        s = dd < th
        if m_ is not None:
            s &= m_
        r[s] = rid
    r[dv < 4] = 19
    r[((drR < 4) | (drL < 4) | (dCR < 4) | (dCL < 4)) & (dX >= 4)] = 20
    r[dX < 4] = 21
    r = vote(r, 5)
    meas['regN'] = {int(a): int(b) for a, b in zip(*np.unique(r, return_counts=True))}

    # ---------------- nerve: x < oesophageal opening-এর x → right phrenic; peripheral (costal margin-এর ৪ সেমির মধ্যে) sensory: lower intercostal
    tside = np.where(v[:, 0] < eso_c[0], 1, 2)
    j_c = [ids.index(P_CR), ids.index(P_CL), ids.index(P_ST)]
    periph = GD[j_c].min(0) < 40
    t = np.where(periph, tside + 2, tside).astype(np.uint8)
    t = vote(t, 3)

    # ---------------- উচ্চতা: cupola
    for s_, sel in (('R', v[:, 0] < xm - 20), ('L', v[:, 0] > xm + 20)):
        i = np.where(sel & thor)[0]; i = i[np.argmax(v[i, 2])]
        meas['cup' + s_] = dict(level=level(v[i, 2]), z=float(v[i, 2]))
        lm('cup' + s_, v[i], [0, 0, 1], show=['parts', 'lm'])
    meas['cupDiff'] = round((meas['cupR']['z'] - meas['cupL']['z']) / 10, 1)
    # কোন rib-এর লেভেলে (সামনে, midclavicular line বরাবর নয়; শুধু সবচেয়ে কাছের cartilage/rib)
    for s_ in 'RL':
        meas['cup' + s_].pop('z')
    # crus-এর নিচের মাথা
    for k, pid in (('crusR', P_RCR), ('crusL', P_LCR)):
        i = np.where(p == pid)[0]; i = i[np.argmin(v[i, 2])]
        meas[k] = level(v[i, 2])
        lm(k, v[i], [0, -1, 0], show=['parts', 'lm'])
    # projected area (উপর থেকে) → ১.৫ সেমি নামলে কত বাতাস
    fa = d.area_faces; fn = d.face_normals
    upf = (fn[:, 2] > 0) & thor[f].all(1)
    meas['projArea'] = round(float((fa[upf] * fn[upf, 2]).sum()) / 100, 0)
    meas['vol15'] = round(meas['projArea'] * 1.5, 0)

    # ---------------- opening marker
    lm('opIVC', v[nearest_on(ivc_c + [0, -ivc_r - 3, 0], thor)], [0, 0, 1], show=['open', 'lm'])
    lm('opEso', v[nearest_on(eso_c + [0, -eso_r - 3, 0])], [0, -.5, .8], show=['open', 'lm'])
    q = np.array([ao_c[0], ao_yf - 4, ma_z])
    lm('opAo', v[nearest_on(q)], [0, -1, 0], show=['open', 'lm'])
    # sternocostal gap: sternal আর costal অংশের মিলনে, সামনের কিনারায়
    for s_, pc in (('R', P_CR), ('L', P_CL)):
        b = np.array([i for i in range(len(v)) if p[i] == P_ST and (p[nbrs[i]] == pc).any()])
        if len(b):
            i = b[np.argmin(v[b, 2])]
            lm('gapSC' + s_, v[i], [0, -1, -.3], show=['open', 'lm'])

    # ---------------- arcuate ligament (স্কিম্যাটিক, মাপা বিন্দু ধরে)
    L1 = vert['L1'].vertices; T12 = vert['T12'].vertices
    lay = dict(meshes=[], tubes=[], spheres=[], anchors={})

    def spl(pts, n=24):
        P = np.asarray(pts, float)
        tck, _ = splprep(P.T, s=0, k=min(3, len(P) - 1))
        return np.array(splev(np.linspace(0, 1, n), tck)).T

    def tube(key, pts, col='#fff4cf', r=2.6):
        lay['tubes'].append(dict(key=key, layer='lig', group='lig', col=col, r=r, pts=F.tf(pts).round(2).tolist()))
        lay['anchors'][key] = F.tf(pts[len(pts) // 2]).round(2).tolist()
        lm(key, pts[len(pts) // 2], [0, -1, 0], show=['lm', 'open'])

    zL1 = np.median(body(vert['L1'])[:, 2])
    ligmeas = {}
    for s_, sg in (('R', -1), ('L', 1)):
        # L1 body-র পাশের পৃষ্ঠ (medial arcuate-এর medial attachment)
        b = body(vert['L1']); bb = b[np.abs(b[:, 2] - zL1) < 4]
        a = bb[np.argmax(sg * (bb[:, 0] - xm))]
        # L1 transverse process-এর মাথা
        tp = L1[np.argmax(sg * (L1[:, 0] - xm))]
        ps = nb['psoas' + s_].vertices; ps = ps[np.abs(ps[:, 2] - (a[2] + tp[2]) / 2) < 6]
        xmid = (a[0] + tp[0]) / 2
        pm = ps[np.abs(ps[:, 0] - xmid) < 5]
        pm = pm[np.argmin(pm[:, 1])] if len(pm) else (a + tp) / 2 + [0, -10, 0]
        tube('ligMA' + s_, spl([a + [0, -2, 0], pm + [0, -3, 2], tp + [0, -2, 0]]))
        # lateral arcuate: TP মাথা → 12th rib-এর নিচের কিনারা, quadratus lumborum-এর সামনে দিয়ে
        q = nb['ql' + s_].vertices; r12 = ribs[s_][5].vertices
        qz = q[np.abs(q[:, 2] - tp[2]) < 8]; xl = qz[np.argmax(sg * (qz[:, 0] - xm))][0] + sg * 4
        rr = r12[np.abs(r12[:, 0] - xl) < 5]
        rb = rr[np.argmin(rr[:, 2])] if len(rr) else r12[np.argmin(r12[:, 2])]
        qm = q[(np.abs(q[:, 0] - (tp[0] + rb[0]) / 2) < 5) & (np.abs(q[:, 2] - (tp[2] + rb[2]) / 2) < 8)]
        qm = qm[np.argmin(qm[:, 1])] if len(qm) else (tp + rb) / 2 + [0, -8, 0]
        tube('ligLA' + s_, spl([tp + [0, -2, 0], qm + [0, -3, 1], rb + [0, -2, 0]]))
        ligmeas[s_] = dict(ma=round(float(np.linalg.norm(a - tp)) / 10, 1), la=round(float(np.linalg.norm(tp - rb)) / 10, 1))
    meas['lig'] = ligmeas
    # median arcuate: aorta-র সামনে দুই crus জুড়ে
    cr = v[(np.abs(v[:, 2] - ma_z - 3) < 3)]
    cR = cr[cr[:, 0] < ao_c[0]]; cL = cr[cr[:, 0] >= ao_c[0]]
    pr = cR[np.argmin(np.linalg.norm(cR - [ao_c[0] - ao_r - 2, ao_c[1], ma_z], axis=1))]
    pl = cL[np.argmin(np.linalg.norm(cL - [ao_c[0] + ao_r + 2, ao_c[1], ma_z], axis=1))]
    tube('ligMed', spl([pr + [0, -1, -3], [ao_c[0], ao_yf - 3, ma_z + 1], pl + [0, -1, -3]]), r=2.2)

    # region/part বিন্দু
    for rid in np.unique(r):
        sel = np.where(r == rid)[0]
        if len(sel) < 25 or rid in (1, 5):
            continue
        c = v[sel].mean(0); i = sel[np.argmin(np.linalg.norm(v[sel] - c, axis=1))]
        lm(f'r~{int(rid)}', v[i], vn[i], show='rel')
    for pid in np.unique(p):
        sel = np.where(p == pid)[0]
        if len(sel) < 20:
            continue
        c = v[sel].mean(0); i = sel[np.argmin(np.linalg.norm(v[sel] - c, axis=1) - 3 * (vn[sel] @ unit(v[sel].mean(0) - A)))]
        lm(f'p~{int(pid)}', v[i], vn[i], show='parts')

    e = pack(F, 'dia', 'bone', v, f, regions=r, key='dia')
    e['p'] = b64(p, np.uint8); e['t'] = b64(t, np.uint8)

    def addl(k, m, group, layer, nfaces, key=None):
        vv, ff = decimate(m, nfaces)
        ee = pack(F, k, group, vv, ff, key=key or k); ee['layer'] = layer
        lay['meshes'].append(ee)
    GRP = dict(ivc=('vein', 'great'), eso=('eso', 'great'), aorta=('artery', 'great'), coeliac=('artery', 'great'), liver=('liver', 'abd'),
               stomach=('stomach', 'abd'), spleen=('spleen', 'abd'), kidR=('kidney', 'kid'), kidL=('kidney', 'kid'), adrR=('adrenal', 'kid'),
               adrL=('adrenal', 'kid'), heart=('heart', 'heart'), psoasR=('muscle', 'muscle'), psoasL=('muscle', 'muscle'), qlR=('muscle', 'muscle'),
               qlL=('muscle', 'muscle'), taR=('muscle', 'wall'), taL=('muscle', 'wall'), xiph=('clav', 'stern'), stBody=('clav', 'stern'),
               ccR=('cart', 'stern'), ccL=('cart', 'stern'), lRL=('lung', 'thor'), lRM=('lung', 'thor'), lRU=('lung', 'thor'), lLL=('lung', 'thor'),
               lLU=('lung', 'thor'))
    KEYN = dict(kidR='kidney', kidL='kidney', adrR='adrenal', adrL='adrenal', psoasR='psoas', psoasL='psoas', qlR='ql', qlL='ql', taR='ta', taL='ta',
                ccR='cart', ccL='cart', lRL='lung', lRM='lung', lRU='lung', lLL='lung', lLU='lung')
    NF = dict(liver=7000, heart=5000, stomach=4000, taR=5000, taL=5000, psoasR=3000, psoasL=3000, lRL=3000, lLL=3000, lRU=1500, lLU=1500, lRM=1500,
              ccR=4000, ccL=4000, aorta=3000)
    for k, m in nb.items():
        g_, lyr = GRP[k]
        addl(k, m, g_, lyr, NF.get(k, 2000), key=KEYN.get(k, k))
    for s_ in 'RL':
        for i, m in enumerate(ribs[s_]):
            addl(f'rib{i + 7}{s_}', m, 'rib', 'rib', 1500, key=f'rib{i + 7}')
    for k, m in vert.items():
        addl(k, m, 'vert', 'vert', 1500)
    for k, m in disc.items():
        addl('disc' + k.replace('/', ''), m, 'disc', 'vert', 400, key='disc')
    meas['nerve'] = nerve_trace(lay, F, v, vn, thor, p, t, nb, vert, xm, ivc_c, ivc_z, LM, unit)
    meas['C0'] = C0.round(1).tolist()
    meas['cut'] = dict(ivcX=round(float(F.tf(ivc_c)[0]), 1), esoX=round(float(F.tf(eso_c)[0]), 1), aoX=round(float(F.tf(ao_c)[0]), 1),
                       vfront=round(float(-(body(vert['T12'])[:, 1].min() - C0[1])), 1), t10=round(float(np.mean(BZ['T10']) - C0[2]), 1))
    write_js(os.path.join(OUT, 'core.js'), 'window.DATA', dict(scale=0.02, meshes=[e], lm=LM, meas=meas))
    write_js(os.path.join(OUT, 'layers.js'), 'window.LAYERS', lay)
    print('মাপ:', json.dumps(meas, ensure_ascii=False))
    print('part:', dict(zip(*[x.tolist() for x in np.unique(p, return_counts=True)])))


NECK = dict(c3='FMA12521', c4='FMA12522', c5='FMA12523', c6='FMA12524', scaR='FMA13392', scaL='FMA13393', svc='FMA4720', rbcv='FMA4751',
            lbcv='FMA4761', rscv='FMA4755', lscv='FMA4763', rsca='FMA3953', lsca='FMA4694', rcca='FMA3941', lcca='FMA4058', arch='FMA3768')
THV = dict(T6='FMA9945', T7='FMA9968', T8='FMA9991', T9='FMA10014', T10='FMA10037', T11='FMA10059')


def nerve_trace(lay, F, v, vn, thor, p, t, nb, vert, xm, ivc_c, ivc_z, LM, unit):
    """Phrenic (C3–C5 থেকে diaphragm পর্যন্ত) আর নিচের intercostal nerve-এর স্কিম্যাটিক পথ, মাপা structure-এর গা ঘেঁষে।
    স্ক্যানে কোনো nerve নেই: পথ Datta-র বর্ণনা মেনে আশপাশের মেশ থেকে মাপা বিন্দু দিয়ে আঁকা।"""
    nk = {k: load(x) for k, x in NECK.items()}
    heart = nb['heart']
    T = cKDTree(v)

    def lm(id_, q, n, show):
        LM.append(dict(id=id_, p=F.tf(q).round(2).tolist(), n=unit(F.tf_dir(n)).round(3).tolist(), show=show))

    def spl(P, n=60, s=None):
        P = np.asarray(P, float)
        P = P[np.r_[True, np.linalg.norm(np.diff(P, axis=0), axis=1) > 1.5]]
        if len(P) < 2:
            return None
        if len(P) == 2:
            return P[0] + np.linspace(0, 1, n)[:, None] * (P[1] - P[0])
        k = min(3, len(P) - 1)
        tck, _ = splprep(P.T, s=len(P) * 4.0 if s is None else s, k=k)
        return np.array(splev(np.linspace(0, 1, n), tck)).T

    def tube(key, P, col, r=1.3, mk=None):
        if P is None:
            print('skip', key); return
        lay['tubes'].append(dict(key=key, layer='ntr', group='ntr', col=col, r=r, pts=F.tf(P).round(2).tolist()))
        lay['anchors'][key] = F.tf(P[len(P) // 2]).round(2).tolist()
        if mk is not None:
            q = P[int(len(P) * mk)]
            lm(key, q, [0, -1, 0], 'nerve')

    def side_pt(m, z, sg, off, band=3, front=None):
        b = m.vertices[np.abs(m.vertices[:, 2] - z) < band]
        if front is not None:
            b = b[b[:, 1] < np.percentile(b[:, 1], front)] if len(b) > 8 else b
        if not len(b):
            return None
        q = b[np.argmax(sg * b[:, 0])].copy(); q[0] += sg * off
        return q

    def foramen(m, sg):
        """ventral ramus বেরোয়: transverse process-এর সামনের দিক, vertebra-র মাঝ-উচ্চতায়"""
        V = m.vertices; zc = np.median(V[:, 2])
        b = V[(np.abs(V[:, 2] - zc) < 6)]
        b = b[b[:, 1] < np.percentile(b[:, 1], 45)]
        q = b[np.argmax(sg * b[:, 0])].copy(); q[1] -= 3; q[2] -= 3
        return q

    COL = {'R': '#3a86ff', 'L': '#fb8500'}
    meas = {}
    for s_, sg in (('R', -1), ('L', 1)):
        sca = nk['sca' + s_].vertices
        # ১) C3, C4, C5 root → scalenus anterior-এর lateral কিনারায় মেলে
        top = sca[sca[:, 2] > np.percentile(sca[:, 2], 80)]
        form = top[np.argmax(sg * top[:, 0])].copy(); form[1] -= 4
        roots = []
        for c in ('c3', 'c4', 'c5'):
            fo = foramen(nk[c], sg)
            P = spl([fo, (fo + form) / 2 + [0, -3, 0], form], 20, s=0)
            tube(f'root{c.upper()}{s_}', P, '#ffe08a', .9, mk=.35)
            roots.append(fo)
        # ২) scalenus anterior-এর সামনে দিয়ে lateral থেকে medial কিনারায় নামে
        path = [form]
        for z in np.linspace(form[2] - 8, sca[:, 2].min() + 6, 5):
            b = sca[np.abs(sca[:, 2] - z) < 4]
            if len(b) < 5:
                continue
            fr = (form[2] - z) / (form[2] - sca[:, 2].min())   # নিচে নামতে নামতে medial-এর দিকে
            xlat, xmed = b[:, 0][np.argmax(sg * b[:, 0])], b[:, 0][np.argmin(sg * b[:, 0])]
            x = xlat + (xmed - xlat) * min(1, fr * 1.1)
            bb = b[np.abs(b[:, 0] - x) < 4]
            q = bb[np.argmin(bb[:, 1])] if len(bb) else b[np.argmin(b[:, 1])]
            path.append(q + [0, -3, 0])
        # ৩) subclavian vein-এর পেছনে, subclavian artery-র সামনে দিয়ে thorax-এ
        scv, sca_ = nk[('r' if s_ == 'R' else 'l') + 'scv'].vertices, nk[('r' if s_ == 'R' else 'l') + 'sca'].vertices
        x0 = path[-1][0]
        a = scv[np.abs(scv[:, 0] - x0) < 6]; b2 = sca_[np.abs(sca_[:, 0] - x0) < 6]
        if len(a) and len(b2):
            path.append(np.array([x0, (a[:, 1].max() + b2[:, 1].min()) / 2, (np.median(a[:, 2]) + np.median(b2[:, 2])) / 2 - 4]))
        if s_ == 'R':
            # ৪R) right brachiocephalic vein আর SVC-র ডান পাশ ঘেঁষে
            for m, zz in ((nk['rbcv'], np.linspace(nk['rbcv'].vertices[:, 2].max() - 10, nk['rbcv'].vertices[:, 2].min() + 4, 4)),
                          (nk['svc'], np.linspace(nk['svc'].vertices[:, 2].max() - 4, nk['svc'].vertices[:, 2].min() + 2, 4))):
                for z in zz:
                    q = side_pt(m, z, sg, 3)
                    if q is not None:
                        path.append(q)
            # ৫R) right atrium-এর pericardium-এর ডান পাশ দিয়ে
            hz = heart.vertices[:, 2]
            for z in np.linspace(nk['svc'].vertices[:, 2].min() - 6, hz.min() + 10, 6):
                q = side_pt(heart, z, sg, 4, band=4)
                if q is not None:
                    path.append(q)
            # ৬R) IVC-র ডান পাশে central tendon ফোঁড়ে (vena caval opening-এর কাছে)
            pierce = v[T.query(ivc_c[:3] * [1, 1, 0] + [ivc_c[0] - 14, 0, 0] + [0, 0, ivc_z] - [ivc_c[0], 0, 0] + [ivc_c[0], 0, 0])[1]]
            ii = np.where(thor & (np.linalg.norm(v[:, :2] - (ivc_c[:2] + [-14, 0]), axis=1) < 8))[0]
            pierce = v[ii[np.argmax(v[ii, 2])]] if len(ii) else pierce
        else:
            # ৪L) left common carotid আর left subclavian artery-র মাঝে নেমে arch of aorta-র বাঁ পাশ দিয়ে
            cc, sa = nk['lcca'].vertices, nk['lsca'].vertices
            for z in np.linspace(min(path[-1][2] - 6, 1350), nk['arch'].vertices[:, 2].max() + 3, 3):
                a = cc[np.abs(cc[:, 2] - z) < 3]; b2 = sa[np.abs(sa[:, 2] - z) < 3]
                if len(a) and len(b2):
                    q = (a.mean(0) + b2.mean(0)) / 2; q[1] -= 4; path.append(q)
            ar = nk['arch'].vertices
            for z in np.linspace(ar[:, 2].max() - 4, ar[:, 2].min() + 4, 3):
                q = side_pt(nk['arch'], z, sg, 4, front=50)
                if q is not None:
                    path.append(q)
            # ৫L) left ventricle-এর pericardium-এর বাঁ পাশ দিয়ে
            hz = heart.vertices[:, 2]
            for z in np.linspace(ar[:, 2].min() - 8, hz.min() + 8, 7):
                q = side_pt(heart, z, sg, 4, band=4)
                if q is not None:
                    path.append(q)
            # ৬L) central tendon-এর সামনে-বাঁয়ে left cupola-র muscular অংশ ফোঁড়ে
            ii = np.where(thor & ~np.isin(p, [10, 11, 12]) & (v[:, 0] > xm + 20))[0]
            pierce = v[ii[np.argmin(np.linalg.norm(v[ii] - path[-1], axis=1))]]
        path.append(pierce + [0, 0, 3])
        P = spl(path, 110)
        tube('phrenic' + s_, P, COL[s_], 1.6, mk=.45)
        lm('pierce' + s_, pierce, [0, 0, 1], 'nerve')
        meas['len' + s_] = round(float(np.linalg.norm(np.diff(P, axis=0), axis=1).sum()) / 10, 1)
        # ৭) abdominal surface-এ চার শাখা: surface-এর ওপর দিয়ে হেঁটে লক্ষ্যে
        ab = np.where(~thor)[0]; TA = cKDTree(v[ab])
        start = v[ab[TA.query(pierce)[1]]]
        sideM = (v[:, 0] - xm) * sg > 0

        def cen(mask):
            i = np.where(mask & sideM & ~thor)[0]
            return v[i].mean(0) if len(i) else None
        anter = v[:, 1] < np.percentile(v[:, 1], 25); poster = v[:, 1] > np.percentile(v[:, 1], 70)
        lat = np.abs(v[:, 0] - xm) > np.percentile(np.abs(v[:, 0] - xm), 75)
        tgt = {'AM': cen(np.isin(p, [1]) | (anter & (np.abs(v[:, 0] - xm) < 35))),
               'AL': cen(anter & lat),
               'PM': cen(np.isin(p, [4, 5]) & (v[:, 2] > np.percentile(v[:, 2], 30))),
               'PL': cen(poster & lat)}
        for k, g in tgt.items():
            if g is None:
                continue
            cur = start.copy(); P2 = [cur]
            for _ in range(80):
                d = g - cur
                if np.linalg.norm(d) < 10:
                    break
                j = TA.query(cur + 6 * d / np.linalg.norm(d))[1]
                cur = v[ab[j]]; P2.append(cur)
            P2 = np.array(P2)
            nn = vn[T.query(P2)[1]]
            P2 = P2 + nn * 2.5
            if len(P2) >= 4:
                tube(f'br{k}{s_}', spl(P2, 40), COL[s_], 1.0, mk=.7)
        # ৮) নিচের intercostal nerve (T6–T11): intervertebral foramen থেকে rib-এর নিচের কিনারা (costal groove) ধরে, শেষে diaphragm-এর peripheral অংশে শাখা
        cen_ax = np.array([xm, np.mean(v[:, 1]), 0])
        for n in range(6, 12):
            rib = load(RIB[s_][n - 1]).vertices
            ang = np.degrees(np.arctan2(rib[:, 1] - cen_ax[1], sg * (rib[:, 0] - cen_ax[0])))   # পেছন (+90) থেকে সামনে (-90)
            pts = []
            for a0 in np.arange(ang.max() - 2, ang.min() + 2, -7):
                b = rib[(ang <= a0) & (ang > a0 - 7)]
                if len(b) < 4:
                    continue
                rin = np.linalg.norm(b[:, :2] - cen_ax[:2], axis=1)
                b = b[rin < np.percentile(rin, 60)]                   # ভেতরের পৃষ্ঠ
                q = b[np.argmin(b[:, 2])].copy()
                dirin = cen_ax[:2] - q[:2]; dirin /= np.linalg.norm(dirin)
                q[:2] += dirin * 2.5; q[2] -= 1.5
                pts.append(q)
            if len(pts) < 4:
                continue
            fo = foramen(load(THV[f'T{n}']), sg)
            P = spl([fo] + pts, 60, s=len(pts) * 8.0)
            tube(f'ic{n}{s_}', P, '#ffe08a', .8, mk=.25)
            # diaphragm-এর peripheral অংশে সবচেয়ে কাছের জায়গায় শাখা
            per = np.where(np.isin(t, [3, 4]) & sideM)[0]
            if len(per):
                dd = cKDTree(v[per]).query(P)
                k = int(np.argmin(dd[0]))
                if dd[0][k] < 25:
                    q = v[per[dd[1][k]]]
                    tw = spl([P[k], (P[k] + q) / 2, q + vn[T.query(q)[1]] * 1.5], 12, s=0)
                    tube(f'tw{n}{s_}', tw, '#ffe08a', .6)
    for k, m in nk.items():
        g, key = (('vert', 'cv') if k[0] == 'c' and k[1].isdigit() else ('muscle', 'scalene') if k.startswith('sca') else
                  ('vein', k) if k.endswith('cv') or k in ('svc',) else ('artery', k))
        vv, ff = decimate(m, 1500)
        ee = pack(F, k, g, vv, ff, key=key); ee['layer'] = 'neck'
        lay['meshes'].append(ee)
    for n in (6,):
        for s_ in 'RL':
            vv, ff = decimate(load(RIB[s_][n - 1]), 1500)
            ee = pack(F, f'rib{n}{s_}', 'rib', vv, ff, key=f'rib{n}'); ee['layer'] = 'rib'
            lay['meshes'].append(ee)
    vv, ff = decimate(load(THV['T6']), 1500)
    ee = pack(F, 'T6', 'vert', vv, ff, key='T6'); ee['layer'] = 'vert'; lay['meshes'].append(ee)
    print('nerve:', meas)
    return meas


if __name__ == '__main__':
    main()
