"""Stomach: BodyParts3D FMA7148; অংশ, curvature, surface, সম্পর্ক (stomach bed), রক্ত, lymph, vagus স্ক্যান থেকে মাপা।

ব্যবহার: python pipeline/stomach.py → bones/stomach/data/core.js, layers.js
লেখা: Datta I, The Alimentary System: Stomach, বইয়ের পৃ. 160–172 (PDF পৃ. = বই + 14)।

জ্যামিতি:
  cardia = oesophagus-এর ছোঁয়া, pylorus = duodenum-এর ছোঁয়া।
  s = geodesic(cardia) / (geodesic(cardia) + geodesic(pylorus)): cardia 0 → pylorus 1।
  lesser curvature = cardia থেকে pylorus-এ মেশের ওপর সবচেয়ে ছোট পথ (Dijkstra); greater curvature = প্রতিটা s-টুকরায় তার উল্টো দিকের সবচেয়ে দূরের বিন্দু।
  f = lesser থেকে greater-এর দিকে ভগ্নাংশ (geodesic)।
p: 1 fundus, 2 body, 3 pyloric antrum, 4 pyloric canal, 5 pylorus
r (সম্পর্ক, outward normal বরাবর ray-তে প্রথম structure): 1 antero-superior (মুক্ত), 2 postero-inferior (মুক্ত), 3 liver, 4 diaphragm,
   5 anterior abdominal wall (gastric triangle), 6 transverse colon, 9 left crus/diaphragm (bed), 10 left suprarenal, 11 left kidney,
   12 splenic artery, 13 pancreas, 14 transverse mesocolon/colon (bed), 15 spleen, 16 bare area, 17 oesophagus, 18 duodenum
t (artery): 1 left gastric, 2 right gastric, 3 short gastric, 4 left gastro-epiploic, 5 right gastro-epiploic
ch.surf: 1 antero-superior, 2 postero-inferior, 3 bare area
ch.lymph: 1 pancreatico-splenic, 2 left gastric, 3 right gastro-epiploic → pyloric, 4 pyloric part (hepatic, pyloric, left gastric)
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

OUT = os.path.join(os.path.dirname(__file__), '..', 'bones', 'stomach', 'data')
VERT = [('T9', 'FMA10014'), ('T10', 'FMA10037'), ('T11', 'FMA10059'), ('T12', 'FMA10081'), ('L1', 'FMA13072'), ('L2', 'FMA13073'), ('L3', 'FMA13074')]
DISC = [('T10/T11', 'FMA13507'), ('T11/T12', 'FMA13508'), ('T12/L1', 'FMA13509'), ('L1/L2', 'FMA16033'), ('L2/L3', 'FMA16034')]
NB = dict(eso='FMA7131', duo='FMA7206', liver='FMA7197', spleen='FMA7196', panc='FMA7198nsn', kidL='FMA7205', adrL='FMA15630',
          colon='FMA14543nsn', dia='FMA13295', splA='FMA14773', splV='FMA14331', lga='FMA14768', cha='FMA14771', coel='FMA50737',
          recL='FMA13378', recR='FMA13377', taL='FMA22345', eoL='FMA13337', aorta='FMA3784', ivc='FMA10951', gb='FMA7202', sma='FMA14749',
          smv='FMA14332', jej='FMA7207', ccL='BP24', heart='FMA7274', lLL='FMA7371', lLU='FMA7370')


def main():
    raw = load('FMA7148')
    st = raw.subdivide()
    trimesh.smoothing.filter_taubin(st, iterations=8)
    v, f = st.vertices, st.faces
    assert len(v) < 65535
    vn = st.vertex_normals
    nbrs = st.vertex_neighbors
    nb = {k: load(x) for k, x in NB.items()}
    nbt = {k: cKDTree(m.vertices) for k, m in nb.items()}
    vert = {k: load(x) for k, x in VERT}
    disc = {k: load(x) for k, x in DISC}
    C0 = (v.min(0) + v.max(0)) / 2
    F = Frame(C0)
    LM, meas = [], {}
    lay = dict(meshes=[], tubes=[], spheres=[], anchors={})

    def lm(id_, q, n, show, **kw):
        LM.append(dict(id=id_, p=F.tf(q).round(2).tolist(), n=unit(F.tf_dir(n)).round(3).tolist(), show=show, **kw))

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

    # ---------------- cardia, pylorus, geodesic
    dE = nbt['eso'].query(v)[0]; dD = nbt['duo'].query(v)[0]
    ringC = np.where(dE < 3)[0]; ringP = np.where(dD < 3)[0]
    cardia = v[ringC].mean(0); pylorus = v[ringP].mean(0)
    E = st.edges_unique; W = np.linalg.norm(v[E[:, 0]] - v[E[:, 1]], axis=1)
    G = coo_matrix((np.r_[W, W], (np.r_[E[:, 0], E[:, 1]], np.r_[E[:, 1], E[:, 0]])), shape=(len(v), len(v))).tocsr()
    gC, predC, _ = dijkstra(G, indices=ringC, min_only=True, return_predecessors=True)
    gP = dijkstra(G, indices=ringP, min_only=True)
    s = gC / (gC + gP + 1e-9)
    # lesser curvature: সবচেয়ে ছোট পথ
    tgt = ringP[np.argmin(gC[ringP])]
    path = [tgt]
    while predC[path[-1]] >= 0:
        path.append(predC[path[-1]])
    path = np.array(path[::-1])
    LC = v[path]
    meas['lesserLen'] = round(float(gC[tgt]) / 10, 1)
    # centreline আর greater curvature
    NBIN = 48
    bins = np.clip((s * NBIN).astype(int), 0, NBIN - 1)
    cl, gcv = [], []
    Ls = s[path]
    for b in range(NBIN):
        idx = np.where(bins == b)[0]
        c = v[idx].mean(0); cl.append(c)
        L = LC[np.argmin(np.abs(Ls - (b + .5) / NBIN))]
        u = c - L; u /= np.linalg.norm(u) + 1e-9
        gcv.append(idx[np.argmax((v[idx] - L) @ u)])
    cl = np.array(cl); gcv = np.array(gcv)
    # cardiac notch: oesophagus-এর বাঁ দেয়ালের পাশে stomach-এর বিন্দু; সেখান থেকে greater curvature শুরু
    near = np.where(dE < 7)[0]
    notch_i = near[np.argmax(v[near, 0])]
    notch = v[notch_i]
    # greater curvature-এর পথ: notch → fundus-এর চূড়া → প্রতিটা টুকরার greater বিন্দু → pylorus; Dijkstra দিয়ে জোড়া
    fund_i = int(np.argmax(v[:, 2] + .3 * (v[:, 0] - cardia[0])))
    way = [notch_i, fund_i] + [int(g) for g in gcv if s[g] > s[fund_i] + .04] + [int(ringP[np.argmax(gC[ringP])])]
    GCp = [way[0]]
    for a, b in zip(way[:-1], way[1:]):
        _, pr = dijkstra(G, indices=a, return_predecessors=True)
        seg = [b]
        while seg[-1] != a and pr[seg[-1]] >= 0:
            seg.append(pr[seg[-1]])
        GCp += seg[::-1][1:]
    GCp = np.array(GCp)
    meas['greaterLen'] = round(float(np.linalg.norm(np.diff(v[GCp], axis=0), axis=1).sum()) / 10, 1)
    gL = dijkstra(G, indices=path, min_only=True); gG = dijkstra(G, indices=GCp, min_only=True)
    fr = gL / (gL + gG + 1e-9)

    # ---------------- অংশ
    # incisura angularis: lesser curvature-এর সবচেয়ে তীক্ষ্ণ বাঁক (দুই পাশে ২ সেমি দূরের দিকের মধ্যে কোণ সবচেয়ে বড়)
    arc = np.r_[0, np.cumsum(np.linalg.norm(np.diff(LC, axis=0), axis=1))]
    best = (-1, 0)
    for k_ in range(len(LC)):
        if arc[k_] < .2 * arc[-1] or arc[k_] > .9 * arc[-1]:
            continue
        a_ = LC[np.argmin(np.abs(arc - (arc[k_] - 22)))]; b_ = LC[np.argmin(np.abs(arc - (arc[k_] + 22)))]
        ang = np.degrees(np.arccos(np.clip(unit(LC[k_] - a_) @ unit(b_ - LC[k_]), -1, 1)))
        if ang > best[0]:
            best = (ang, k_)
    inc_k = best[1]; meas['incAngle'] = round(180 - best[0])
    inc = LC[inc_k]; s_inc = Ls[inc_k]
    z_notch = notch[2]
    p = np.full(len(v), 2, np.uint8)
    p[(v[:, 2] > z_notch) & (v[:, 0] > cardia[0] - 6)] = 1
    p[s >= s_inc] = 3
    p[(gP < 25) & (s >= s_inc)] = 4
    p[gP < 7] = 5
    p = vote(p, 3)
    # centreline-এর দৈর্ঘ্য
    clc = np.array([v[bins == b].mean(0) for b in range(NBIN)])
    seg = np.linalg.norm(np.diff(clc, axis=0), axis=1)
    meas['pyloricLen'] = round(float(seg[int(s_inc * NBIN):].sum()) / 10, 1)
    meas['vol'] = round(float(raw.volume) / 1000, 0)
    meas['cardia'] = dict(level=level(cardia[2]), dx=round((cardia[0] - midx(cardia[2])) / 10, 1))
    meas['pylorus'] = dict(level=level(pylorus[2]), dx=round((pylorus[0] - midx(pylorus[2])) / 10, 1))
    rf = nb['recL'].vertices
    rr = rf[(np.abs(rf[:, 2] - cardia[2]) < 15)]
    if len(rr):
        meas['cardiaDepth'] = round(float(cardia[1] - rr[:, 1].min()) / 10, 1)
    fz = v[fund_i]
    meas['fundus'] = dict(level=level(fz[2]))
    meas['incisura'] = dict(level=level(inc[2]))
    meas['ratio'] = round(meas['greaterLen'] / meas['lesserLen'], 1)

    # ---------------- surface: lesser-greater তল ধরে সামনে-উপর বনাম পেছন-নিচ
    side = np.zeros(len(v), np.int8)
    for b in range(NBIN):
        idx = np.where(bins == b)[0]
        L = LC[np.argmin(np.abs(Ls - (b + .5) / NBIN))]; Gp = v[gcv[b]]
        tng = clc[min(b + 1, NBIN - 1)] - clc[max(b - 1, 0)]
        n = np.cross(Gp - L, tng); n /= np.linalg.norm(n) + 1e-9
        if n @ np.array([0, -1, .45]) < 0:
            n = -n
        side[idx] = np.where((v[idx] - (L + Gp) / 2) @ n > 0, 1, 2)
    side = vote(side, 4)
    # bare area: পেছনে cardia-র কাছে, diaphragm ছোঁয়া
    dDia = nbt['dia'].query(v)[0]
    bare = (side == 2) & (gC < 45) & (dDia < 6)
    surf = np.where(bare, 3, side).astype(np.uint8)

    print('geom ok', flush=True)
    # ---------------- সম্পর্ক: outward normal বরাবর ray, প্রথম structure
    RAY = [('liver', 3), ('dia', 4), ('recL', 5), ('recR', 5), ('taL', 5), ('eoL', 5), ('colon', 6), ('kidL', 11), ('adrL', 10),
           ('splA', 12), ('splV', 12), ('panc', 13), ('spleen', 15), ('duo', 18), ('eso', 17), ('jej', 6)]
    Ms, labs = [], []
    for k, rid in RAY:
        m = nb[k]
        if k in ('recL', 'recR', 'taL', 'eoL', 'colon', 'jej'):
            vv, ff = decimate(m, 6000); m = trimesh.Trimesh(vv, ff, process=False)
        Ms.append(m); labs.append(np.full(len(m.faces), rid))
    # outward normal বরাবর ২ মিমি করে এগিয়ে দেখা: প্রথম যেখানে কোনো structure-এর ৩ মিমির মধ্যে
    PTS = np.vstack([m.vertices if len(m.vertices) < 20000 else m.vertices[::3] for m in Ms])
    PL = np.concatenate([np.full(len(m.vertices) if len(m.vertices) < 20000 else len(m.vertices[::3]), lb[0]) for m, lb in zip(Ms, labs)])
    TT = cKDTree(PTS)
    hit = np.zeros(len(v), int); hitd = np.full(len(v), np.inf)
    for d_ in np.arange(1.5, 40, 2.0):
        todo = np.where(hit == 0)[0]
        if not len(todo):
            break
        dq, iq = TT.query(v[todo] + vn[todo] * d_)
        ok = dq < 3.5
        hit[todo[ok]] = PL[iq[ok]]; hitd[todo[ok]] = d_
    ir = np.where(hit > 0)[0]; it = None
    print('ray ok', flush=True)
    r = np.where(side == 1, 1, 2).astype(np.uint8)
    for i in ir:
        rid = hit[i]; dmax = 22 if side[i] == 1 else 38
        if hitd[i] > dmax:
            continue
        if side[i] == 2:
            rid = {4: 9, 6: 14}.get(rid, rid)
        elif rid in (11, 10, 12, 13):
            continue
        r[i] = rid
    r[bare] = 16
    r[(dE < 3)] = 17; r[(dD < 3)] = 18
    # ৯ মিমি বলের মধ্যে সংখ্যাগরিষ্ঠ (একই surface-এর) দিয়ে ছোপ মসৃণ করা
    TB = cKDTree(v); balls = TB.query_ball_point(v, 9.0)
    r2 = r.copy()
    for i, bl in enumerate(balls):
        bl = np.asarray(bl); bl = bl[side[bl] == side[i]]
        vals, cnt = np.unique(r[bl], return_counts=True)
        r2[i] = vals[np.argmax(cnt)]
    r = vote(r2, 3)
    meas['regN'] = {int(a): int(b) for a, b in zip(*np.unique(r, return_counts=True))}

    # ---------------- রক্ত (curvature-এর arcade থেকে দুই পৃষ্ঠে)
    gsv = s[GCp]
    gmid = GCp[np.argmin(np.abs(np.cumsum(np.r_[0, np.linalg.norm(np.diff(v[GCp], axis=0), axis=1)]) - .55 * meas['greaterLen'] * 10))]
    s_gmid = s[gmid]
    t = np.where(fr < .5, np.where(s < s_inc, 1, 2), np.where(p == 1, 3, np.where(s < s_gmid, 4, 5))).astype(np.uint8)
    t[(fr >= .5) & (s < s[fund_i] + .03) & (v[:, 2] > z_notch - 15)] = 3
    t = vote(t, 3)
    # ---------------- lymph zone (Datta-র চার ভাগ)
    # cardia থেকে body-র লম্বা অক্ষ বরাবর রেখা (জীবিত J-আকৃতির stomach-এ এটাই 'vertical line'); এর greater curvature-এর দিক = zone 1
    cb = clc[max(0, int(s_inc * NBIN) - 2)]; ct = clc[2]
    dax = unit(cb - ct)
    perp = (v[fund_i] - cardia) - ((v[fund_i] - cardia) @ dax) * dax; perp = unit(perp)
    left = (v - cardia) @ perp > 0
    # Datta: zone 1-এর lymph short gastric ও left gastro-epiploic artery-র সাথে যায়, zone 2 lesser curvature (left gastric) বরাবর,
    # zone 3 right gastro-epiploic বরাবর; তাই zone = artery territory (মাপা), pyloric part আলাদা
    lz = np.select([np.isin(t, [3, 4]), np.isin(t, [1, 2]), t == 5], [1, 2, 3], 2).astype(np.uint8)
    lz[p >= 3] = 4
    lz = vote(lz, 3)

    # ---------------- marker
    def surfpt(q):
        return v[cKDTree(v).query(q)[1]]
    lm('cardia', cardia + (cardia - C0) * .0 + np.array([-3, -6, 0]), [0, -1, .3], ['parts', 'curv'])
    lm('pylorusO', pylorus + np.array([0, -8, 0]), [0, -1, 0], ['parts', 'curv'])
    lm('notch', notch, [1, -.5, .5], ['parts', 'curv'])
    lm('incisura', inc, [-1, -.5, -.3], ['parts', 'curv'])
    lm('fundusTop', fz, [0, 0, 1], ['parts', 'curv'])
    # sulcus intermedius: greater curvature-এ antrum/canal সীমানা
    gi = GCp[np.argmin(np.abs(gP[GCp] - 25))]
    lm('sulcus', v[gi], vn[gi], ['parts', 'curv'])
    for pid in np.unique(p):
        sel = np.where((p == pid) & (side == 1))[0]
        if len(sel) < 10:
            sel = np.where(p == pid)[0]
        c = v[sel].mean(0); i = sel[np.argmin(np.linalg.norm(v[sel] - c, axis=1))]
        lm(f'p~{int(pid)}', v[i], vn[i], 'parts')
    for rid in np.unique(r):
        sel = np.where(r == rid)[0]
        if len(sel) < 20 or rid in (1, 2):
            continue
        c = v[sel].mean(0); i = sel[np.argmin(np.linalg.norm(v[sel] - c, axis=1))]
        lm(f'r~{int(rid)}', v[i], vn[i], 'rel')

    # ---------------- curvature রেখা (মসৃণ)
    def spl(P, n=60, sm=None, k=3):
        P = np.asarray(P, float)
        P = P[np.r_[True, np.linalg.norm(np.diff(P, axis=0), axis=1) > 1.0]]
        if len(P) < 2:
            return None
        if len(P) == 2:
            return P[0] + np.linspace(0, 1, n)[:, None] * (P[-1] - P[0])
        k = min(k, len(P) - 1)
        tck, _ = splprep(P.T, s=len(P) * (3.0 if sm is None else sm), k=k)
        return np.array(splev(np.linspace(0, 1, n), tck)).T

    def tube(key, P, col, r_=1.4, layer='curv', group='curv', mk=None, show=None):
        if P is None:
            return
        lay['tubes'].append(dict(key=key, layer=layer, group=group, col=col, r=r_, pts=F.tf(P).round(2).tolist()))
        lay['anchors'][key] = F.tf(P[len(P) // 2]).round(2).tolist()
        if layer in ('art', 'vag'):
            for q_ in (P[0], P[-1]):
                lay['spheres'].append(dict(key=key, p=F.tf(q_).round(2).tolist(), r=round(r_ * 1.02, 2), col=col, layer=layer, group=group))
        if mk is not None:
            q = P[int((len(P) - 1) * mk)]
            lm(key, q, [0, -1, 0], show)
    TV = cKDTree(v)

    def onsurf(P, off):
        i = TV.query(P)[1]
        return v[i] + vn[i] * off
    tube('lesserC', onsurf(spl(LC, 60, 6), 1.2), '#ffd43b', 1.5, mk=.5, show='curv')
    tube('greaterC', onsurf(spl(v[GCp], 90, 6), 1.2), '#7ee081', 1.5, mk=.55, show='curv')

    # ---------------- arteries: aorta থেকে শুরু করে প্রতিটা শাখা তার উৎস থেকে টানা (owner-এর অনুরোধ)
    # স্ক্যানে আছে: aorta, coeliac trunk, left gastric-এর শুরু, common hepatic, splenic artery → এদের কেন্দ্ররেখা মেশ থেকে মাপা।
    # স্ক্যানে নেই (স্কিম্যাটিক): left gastric-এর বাকি অংশ, proper hepatic, right gastric, gastro-duodenal, gastro-epiploic, short gastric, posterior gastric।
    rng = np.random.default_rng(7)

    def centreline(m, start, step=3.0):
        mm = m if len(m.vertices) > 200 else m.subdivide()
        V = mm.vertices; Eg = mm.edges_unique; Wg = np.linalg.norm(V[Eg[:, 0]] - V[Eg[:, 1]], axis=1)
        Gm = coo_matrix((np.r_[Wg, Wg], (np.r_[Eg[:, 0], Eg[:, 1]], np.r_[Eg[:, 1], Eg[:, 0]])), shape=(len(V), len(V))).tocsr()
        i0 = int(np.argmin(np.linalg.norm(V - start, axis=1)))
        gd = dijkstra(Gm, indices=[i0], min_only=True)
        gd[~np.isfinite(gd)] = 0
        out = []
        for d0 in np.arange(0, gd.max() + step, step):
            sel = (gd >= d0) & (gd < d0 + step)
            if sel.sum() >= 3:
                out.append(V[sel].mean(0))
        return np.array(out)

    def offline(idx, off):
        return v[idx] + vn[idx] * off
    ao = nb['aorta'].vertices
    coelm = nb['coel']
    c0 = coelm.vertices[np.argmin(cKDTree(ao).query(coelm.vertices)[0])]
    CT = centreline(coelm, c0)
    tri = CT[-1]                                                  # coeliac trunk-এর তিন ভাগ হওয়ার জায়গা
    aopt = ao[cKDTree(ao).query(c0)[1]]
    SPL = centreline(nb['splA'], tri); 
    if np.linalg.norm(SPL[0] - tri) > np.linalg.norm(SPL[-1] - tri):
        SPL = SPL[::-1]
    CHA = centreline(nb['cha'], tri)
    if np.linalg.norm(CHA[0] - tri) > np.linalg.norm(CHA[-1] - tri):
        CHA = CHA[::-1]
    LGA0 = centreline(nb['lga'], tri)
    if np.linalg.norm(LGA0[0] - tri) > np.linalg.norm(LGA0[-1] - tri):
        LGA0 = LGA0[::-1]
    spa_end = SPL[-1]; cha_end = CHA[-1]; coel_tip = tri
    lcs = path[Ls < s_inc]; lcs2 = path[Ls >= s_inc]
    AC = dict(CT='#b5121b', SPL='#c2185b', CHA='#fb8500', PHA='#ffb703', GDA='#f4a261', SPD='#f4a261', LG='#e63946', LGO='#e63946',
              RG='#ff9f1c', RGE='#2a9d8f', LGE='#1982c4', SG='#6a4c93', PG='#9d4edd')
    OFF = 4.0   # arcade curvature-এর একদম কাছে (Datta: close to the curvature)
    meas_art = {}

    ART_PTS = {}

    def art(key, P, col, r_, mk=None, sm=None, step=9.0):
        """শুরু আর শেষ বিন্দু ঠিক রেখে মসৃণ পথ: আগে মাঝের বিন্দু moving-average-এ মসৃণ, তারপর ~৯ মিমি পরপর নিয়ন্ত্রণ-বিন্দু, তাদের ভেতর দিয়ে spline"""
        P = np.asarray(P, float)
        P = P[np.r_[True, np.linalg.norm(np.diff(P, axis=0), axis=1) > .8]]
        Q = P.copy()
        for _ in range(4):
            Q[1:-1] = (Q[:-2] + 2 * Q[1:-1] + Q[2:]) / 4
        L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]
        nc = max(3, int(L[-1] / step) + 1)
        C = np.array([Q[np.argmin(np.abs(L - x))] for x in np.linspace(0, L[-1], nc)])
        C[0], C[-1] = P[0], P[-1]
        C = C[np.r_[True, np.linalg.norm(np.diff(C, axis=0), axis=1) > .5]]
        if len(C) == 2:
            out = C[0] + np.linspace(0, 1, 20)[:, None] * (C[1] - C[0])
        else:
            tck, _ = splprep(C.T, s=0, k=min(3, len(C) - 1))
            out = np.array(splev(np.linspace(0, 1, max(30, len(C) * 8)), tck)).T
        ART_PTS[key] = out
        tube(key, out, col, r_, 'art', 'art', mk, 'blood')
    # ১) aorta-র শুধু coeliac-এর আশপাশের অংশ (শুরু বোঝাতে)
    # aorta: coeliac-এর আশপাশের অংশ মসৃণ নল হিসেবে (কাটা মেশের এবড়োখেবড়ো কিনারা নয়)
    zs_ = np.arange(c0[2] - 35, c0[2] + 36, 5.0)
    acl, arr = [], []
    for z in zs_:
        sl = ao[np.abs(ao[:, 2] - z) < 2.5]
        if len(sl) > 6:
            c_ = sl.mean(0); acl.append(c_); arr.append(np.median(np.linalg.norm(sl[:, :2] - c_[:2], axis=1)))
    acl = np.array(acl)
    # সোজা-মসৃণ: z-এর ওপর x, y-কে দ্বিঘাত বহুপদীতে মেলানো (slice-এর গড়ের ঝাঁকুনি বাদ)
    zz = acl[:, 2]; acl = np.stack([np.polyval(np.polyfit(zz, acl[:, 0], 2), zz), np.polyval(np.polyfit(zz, acl[:, 1], 2), zz), zz], 1)
    lay['tubes'].append(dict(key='aorta', layer='art', group='art', col='#c62828', r=round(float(np.median(arr)), 1), pts=F.tf(acl[::-1]).round(2).tolist()))
    for q_ in (acl[0], acl[-1]):
        lay['spheres'].append(dict(key='aorta', p=F.tf(q_).round(2).tolist(), r=round(float(np.median(arr)), 1), col='#c62828', layer='art', group='art'))
    aopt = acl[np.argmin(np.abs(acl[:, 2] - c0[2]))]                 # coeliac-এর লেভেলে aorta-র কেন্দ্র: trunk এখান থেকে
    lm('aortaO', aopt + (aopt - c0) * 0 + np.array([0, -3, 22]), [0, -1, 0], 'blood')
    # ১) aorta → coeliac trunk
    art('aCT', np.vstack([aopt, CT]), AC['CT'], 3.0, .5, 2)
    # ২) splenic artery (মাপা): coeliac থেকে বাঁয়ে spleen-এর hilum পর্যন্ত
    art('aSPL', np.vstack([tri, SPL]), AC['SPL'], 2.6, .45, 4)
    # ৩) common hepatic (মাপা): coeliac থেকে ডানে
    art('aCHA', np.vstack([tri, CHA]), AC['CHA'], 2.5, .5, 3)
    # ৪) proper hepatic (স্কিম্যাটিক): common hepatic-এর শেষ থেকে উপরে porta hepatis-এর দিকে
    lv = nb['liver'].vertices
    porta = lv[np.argmin(np.linalg.norm(lv - (cha_end + [-8, 0, 40]), axis=1))]
    PHA = spl(np.vstack([cha_end, cha_end + [-3, -2, 14], porta + [3, 0, -3]]), 30, 0)
    art('aPHA', PHA, AC['PHA'], 2.0, .6, 0)
    # ৫) gastro-duodenal (স্কিম্যাটিক): common hepatic-এর শেষ থেকে duodenum-এর প্রথম অংশের পেছন দিয়ে নিচে
    duo = nb['duo'].vertices
    d1 = duo[np.argmin(np.linalg.norm(duo - (pylorus + [-18, 8, -2]), axis=1))]
    gp_ = GCp[-1]                                                   # greater curvature-এর pylorus প্রান্ত
    gda_end = v[gp_] + vn[gp_] * (OFF + 2) + np.array([-10, 3, -8])   # duodenum-এর প্রথম অংশের নিচের কিনারা, pylorus-এর ঠিক নিচে-ডানে
    GDA = spl(np.vstack([cha_end, cha_end + [-4, 4, -8], d1 + [0, 10, -4], gda_end]), 30, 0)
    art('aGDA', GDA, AC['GDA'], 1.9, .5, 0)
    art('aSPD', spl(np.vstack([gda_end, gda_end + [-6, 6, -14], gda_end + [-10, 8, -30]]), 20, 0), AC['SPD'], 1.2, .7, 0)
    # ৬) left gastric: coeliac থেকে (মাপা শুরু) উপরে-বাঁয়ে cardia-র দিকে, তারপর lesser curvature বরাবর নিচে
    lg_top = cardia + np.array([-6, 6, -8])
    A_L = offline(path[np.argmin(np.abs(Ls - s_inc))][None], OFF)[0]          # lesser curvature anastomosis (incisura-র কাছে)
    gm_i = GCp[np.argmin(np.abs(s[GCp] - s_gmid))]
    A_G = offline(np.array([gm_i]), OFF + 1)[0]                                 # greater curvature anastomosis
    LG = np.vstack([tri, LGA0, (LGA0[-1] + lg_top) / 2 + [0, 4, 6], lg_top, offline(lcs[len(lcs) // 10:-2], OFF), A_L])
    art('aLG', LG, AC['LG'], 1.8, .3, 12)
    eso_v = nb['eso'].vertices; eo = eso_v[(eso_v[:, 2] > cardia[2] + 5) & (eso_v[:, 2] < cardia[2] + 22)]
    if len(eo):
        eo = eo[np.argsort(eo[:, 2])]
        art('aLGO', np.vstack([lg_top, eo[len(eo) // 3] + [-2, -3, 0], eo[-1] + [-2, -3, 0]]), AC['LGO'], .9, .7, 2)
    # ৭) right gastric: proper hepatic থেকে নেমে pylorus-এর উপরে, lesser curvature বরাবর উপরে-বাঁয়ে
    rg0 = PHA[len(PHA) // 3]
    RG = np.vstack([rg0, (rg0 + pylorus) / 2 + [0, -2, 10], offline(lcs2[::-1][2:-2], OFF), A_L])
    art('aRG', RG, AC['RG'], 1.5, .35, 10)
    lm('anaL', A_L, [0, -1, 0], 'blood')
    # ৮) right gastro-epiploic: gastro-duodenal-এর শেষ থেকে greater curvature বরাবর বাঁয়ে (greater omentum-এ)
    gside = GCp[s[GCp] >= s_gmid][::-1]
    RGE = np.vstack([gda_end, offline(gside[7:-2], OFF + 1), A_G])
    art('aRGE', RGE, AC['RGE'], 1.6, .45, 12)
    # ৯) left gastro-epiploic: splenic artery-র শেষ দিক থেকে gastro-splenic ligament দিয়ে greater curvature বরাবর ডানে
    lside = GCp[(s[GCp] < s_gmid) & (s[GCp] > s[fund_i] + .06)]
    lge0 = SPL[int(len(SPL) * .9)]
    LGE = np.vstack([lge0, lge0 + (v[lside[0]] - lge0) * .5 + [0, -4, -6], offline(lside[2:-2], OFF + 1), A_G])
    art('aLGE', LGE, AC['LGE'], 1.6, .5, 12)
    lm('anaG', A_G, [0, -1, -.4], 'blood')
    # ১০) short gastric: splenic artery-র শেষ শাখা থেকে ৪টা, gastro-splenic ligament দিয়ে fundus-এ
    # greater curvature-এর fundus অংশ (fundus-এর চূড়া থেকে left gastro-epiploic শুরু হওয়ার আগ পর্যন্ত)
    gfi = list(GCp).index(fund_i) if fund_i in GCp else 0
    gfe = list(GCp).index(lside[0]) if len(lside) else gfi + 20
    seg_ = GCp[gfi:gfe + 1]
    # splenic artery-র উপরের terminal শাখা: hilum বরাবর উপরে (spleen-এর যে অংশ stomach-এর দিকে মুখ করা)
    spm = nb['spleen'].vertices
    dst = cKDTree(v).query(spm)[0]
    hz = spm[dst < np.percentile(dst, 25)]
    hz = hz[hz[:, 2] > SPL[-1][2]]
    H_up = hz[np.argmax(hz[:, 2])] if len(hz) else SPL[-1] + [0, 0, 30]
    to_st = unit(v[cKDTree(v).query(H_up)[1]] - H_up)
    TB_ = np.vstack([SPL[-1], (SPL[-1] + H_up) / 2 + to_st * 5, H_up + to_st * 4])
    art('aSPLup', TB_, AC['SPL'], 1.4, None, step=8)
    tb = ART_PTS['aSPLup']
    # লক্ষ্য: greater curvature-এর fundus অংশের যে টুকরা spleen-এর hilum-এর মুখোমুখি (সবচেয়ে কাছে) সেখানে ৪টা, পরপর
    gfund = GCp[max(0, gfi - 10):gfe + 1]
    dh_ = np.linalg.norm(v[gfund] - (SPL[-1] + H_up) / 2, axis=1)
    c_ = int(np.argmin(dh_)); span = max(6, len(gfund) // 5)
    win = gfund[max(0, c_ - span):c_ + span + 1]
    tg = win[np.linspace(0, len(win) - 1, 4).astype(int)]
    tg = tg[np.argsort(v[tg, 2])]                               # নিচের origin → নিচের লক্ষ্য, যাতে না কাটাকাটি
    for j, ti in enumerate(tg):
        q = v[ti] + vn[ti] * (OFF + 1)
        o = tb[int((len(tb) - 1) * (.35 + .2 * j))]
        ax_ = unit(q - o); bend = unit(np.cross(ax_, [0, 0, 1]) + 1e-6)
        if bend @ (o - cardia) < 0:
            bend = -bend
        mid = (o + q) / 2 + bend * (4 + 2 * j) + [0, 0, 2]
        art(f'aSG{j}', np.vstack([o, o + (q - o) * .2 + bend * 2, mid, q]), AC['SG'], .9, .5 if j == 1 else None, step=5)
    meas['sgLen'] = [round(float(np.linalg.norm(np.diff(ART_PTS[f'aSG{j}'], axis=0), axis=1).sum()) / 10, 1) for j in range(4)]
    # ১১) posterior gastric (কখনো থাকে): splenic artery-র মাঝখান থেকে উপরে, পেছনে fundus-এ
    pg0 = SPL[int(len(SPL) * .55)]
    post_f = np.where((side == 2) & (gC < 70) & (v[:, 0] > cardia[0]))[0]
    if len(post_f):
        q = post_f[np.argmax(v[post_f, 2])]
        P = np.vstack([pg0, pg0 + [0, -4, 18], v[q] + vn[q] * 2])
        art('aPG', P, AC['PG'], 1.0, .5, 0)
    # ১২) arcade থেকে দুই surface-এ ছোট শাখা: অসমান দূরত্ব আর দৈর্ঘ্য, প্রায় সমকোণে
    def twigs(lidx, col_fn, name):
        k_ = 5
        while k_ < len(lidx) - 4:
            i0 = lidx[k_]
            for sd in (1, 2):
                cand = np.where((side == sd) & (np.abs(s - s[i0]) < .015))[0]
                if not len(cand):
                    continue
                L_ = rng.uniform(18, 38)
                dd = np.linalg.norm(v[cand] - v[i0], axis=1)
                q = cand[np.argmin(np.abs(dd - L_))]
                P = [v[i0] + vn[i0] * OFF]
                for a_ in np.linspace(.2, 1, 5):
                    w = v[i0] * (1 - a_) + v[q] * a_
                    j = TV.query(w)[1]; P.append(v[j] + vn[j] * .9)
                tube(f'tw{name}{k_}{sd}', spl(P, 12, 2), col_fn(i0), rng.uniform(.4, .6), 'art', 'art')
            k_ += int(rng.integers(6, 12))
    # যাচাই: প্রতিটা artery-র শুরু তার উৎসের পথের ওপরে, শেষ যেখানে মেশার কথা সেখানে
    def near(pt, key):
        return float(np.min(np.linalg.norm(ART_PTS[key] - pt, axis=1)))
    chk = dict(SPL_from_CT=near(ART_PTS['aSPL'][0], 'aCT'), CHA_from_CT=near(ART_PTS['aCHA'][0], 'aCT'), LG_from_CT=near(ART_PTS['aLG'][0], 'aCT'),
               PHA_from_CHA=near(ART_PTS['aPHA'][0], 'aCHA'), GDA_from_CHA=near(ART_PTS['aGDA'][0], 'aCHA'), RG_from_PHA=near(ART_PTS['aRG'][0], 'aPHA'),
               RGE_from_GDA=near(ART_PTS['aRGE'][0], 'aGDA'), LGE_from_SPL=near(ART_PTS['aLGE'][0], 'aSPL'),
               LG_RG_meet=float(np.linalg.norm(ART_PTS['aLG'][-1] - ART_PTS['aRG'][-1])), GE_meet=float(np.linalg.norm(ART_PTS['aLGE'][-1] - ART_PTS['aRGE'][-1])))
    for j in range(4):
        if f'aSG{j}' in ART_PTS:
            chk[f'SG{j}_from_SPLup'] = near(ART_PTS[f'aSG{j}'][0], 'aSPLup')
    chk['SPLup_from_SPL'] = near(ART_PTS['aSPLup'][0], 'aSPL')
    if 'aPG' in ART_PTS:
        chk['PG_from_SPL'] = near(ART_PTS['aPG'][0], 'aSPL')
    print('artery check (mm):', {k: round(x, 1) for k, x in chk.items()})
    np.save('/tmp/artpts.npy', {k: v_ for k, v_ in ART_PTS.items()}, allow_pickle=True)
    twigs(path, lambda i: AC['LG'] if s[i] < s_inc else AC['RG'], 'L')
    twigs(GCp[s[GCp] > s[fund_i] + .06], lambda i: AC['LGE'] if s[i] < s_gmid else AC['RGE'], 'G')
    # ---------------- vagus (স্কিম্যাটিক): anterior trunk সামনে, posterior পেছনে
    ev = nb['eso'].vertices; ev = ev[ev[:, 2] < cardia[2] + 50]
    NV = '#ffe08a'
    for nm, sg in (('A', -1), ('P', 1)):
        top = ev[ev[:, 2] > ev[:, 2].max() - 6]; top = top[np.argmin(sg * -top[:, 1])] if sg == 1 else top[np.argmin(top[:, 1])]
        trunk_end = cardia + np.array([-4, 10 * sg, 2])
        sd = 1 if nm == 'A' else 2
        # Latarjet: lesser curvature-এর পাশে সেই পৃষ্ঠে, incisura পর্যন্ত
        lat = []
        for i0 in path[Ls <= s_inc][::4]:
            cand = np.where((side == sd) & (np.abs(s - s[i0]) < .02))[0]
            if len(cand):
                q = cand[np.argmin(np.abs(np.linalg.norm(v[cand] - v[i0], axis=1) - 12))]
                lat.append(v[q] + vn[q] * 2)
        P = np.vstack([top + [0, 3 * sg, 0], trunk_end] + lat)
        tube(f'vag{nm}', spl(P, 60, 8), NV, 1.1, 'vag', 'nerve', .15, 'nerve')
        lat = np.array(lat)
        # crow's foot: incisura থেকে antrum-এ ৩টা শাখা
        if len(lat):
            for j, ds in enumerate((.25, .45, .65)):
                cand = np.where((side == sd) & (np.abs(s - (s_inc + (1 - s_inc) * ds)) < .02))[0]
                if not len(cand):
                    continue
                q = cand[np.argmin(np.abs(fr[cand] - (.25 + .15 * j)))]
                P = [lat[-1]]
                for a in np.linspace(.25, 1, 5):
                    w = lat[-1] * (1 - a) + v[q] * a; jj = TV.query(w)[1]; P.append(v[jj] + vn[jj] * 1.2)
                tube(f'crow{nm}{j}', spl(P, 14, 2), NV, .6, 'vag', 'nerve', .9 if j == 1 else None, 'nerve')
        # surface-এ gastric শাখা (সামনে ৫টা)
        for j, i0 in enumerate(path[Ls <= s_inc][6::max(1, int(len(path[Ls <= s_inc]) / 6))][:5]):
            cand = np.where((side == sd) & (np.abs(s - s[i0]) < .02) & (fr > .35) & (fr < .6))[0]
            if not len(cand):
                continue
            q = cand[0]
            st_ = v[i0]
            P = [st_ + vn[i0] * 2]
            for a in np.linspace(.25, 1, 5):
                w = st_ * (1 - a) + v[q] * a; jj = TV.query(w)[1]; P.append(v[jj] + vn[jj] * 1.2)
            tube(f'gb{nm}{j}', spl(P, 14, 2), NV, .5, 'vag', 'nerve')
        if nm == 'A':
            # hepatic branch: lesser omentum দিয়ে ডানে porta hepatis-এর দিকে
            lv = nb['liver'].vertices
            ph = lv[np.argmin(np.linalg.norm(lv - (pylorus + [-25, 15, 45]), axis=1))]
            P = np.vstack([trunk_end, trunk_end + [-20, -2, 6], (trunk_end + ph) / 2 + [0, -4, 6], ph])
            tube('vagHep', spl(P, 30, 4), NV, .8, 'vag', 'nerve', .6, 'nerve')
        else:
            # coeliac branch: পেছনে নেমে coeliac trunk-এ
            P = np.vstack([trunk_end, trunk_end + [-4, 12, -15], coel_tip + [0, 6, 6]])
            tube('vagCoel', spl(P, 30, 0, 2), NV, .8, 'vag', 'nerve', .6, 'nerve')

    e = pack(F, 'stomach', 'bone', v, f, regions=r, key='stomach')
    e['p'] = b64(p, np.uint8); e['t'] = b64(t, np.uint8); e['ch'] = dict(surf=b64(surf, np.uint8), lymph=b64(lz, np.uint8))

    def addl(k, m, group, layer, nfaces, key=None, crop=None):
        if crop is not None:
            keep = crop(m.vertices)[m.faces].all(1)
            m = trimesh.Trimesh(m.vertices, m.faces[keep], process=False); m.remove_unreferenced_vertices()
            if not len(m.faces):
                return
        vv, ff = decimate(m, nfaces)
        ee = pack(F, k, group, vv, ff, key=key or k); ee['layer'] = layer
        lay['meshes'].append(ee)
    GRP = dict(eso=('eso', 'great'), duo=('duo', 'abd'), liver=('liver', 'liver'), spleen=('spleen', 'abd'), panc=('panc', 'bed'), kidL=('kidney', 'bed'),
               adrL=('adrenal', 'bed'), colon=('colon', 'abd'), dia=('muscle', 'dia'), splA=('artery', 'vess'), splV=('vein', 'vess'), lga=('artery', 'vess'),
               cha=('artery', 'vess'), coel=('artery', 'vess'), recL=('muscle', 'wall'), recR=('muscle', 'wall'), taL=('muscle', 'wall'), eoL=('muscle', 'wall'),
               aorta=('artery', 'great'), ivc=('vein', 'great'), gb=('gb', 'liver'), sma=('artery', 'vess'), smv=('vein', 'vess'), jej=('jej', 'abd'),
               ccL=('cart', 'rib'), heart=('heart', 'thor'), lLL=('lung', 'thor'), lLU=('lung', 'thor'))
    NF = dict(liver=7000, dia=7000, colon=6000, recL=3000, recR=3000, taL=3000, eoL=3000, jej=4000, heart=3000, lLL=2000, lLU=2000, ccL=3000, aorta=2500)
    zlo = v[:, 2].min() - 40
    for k, m in nb.items():
        g, lyr = GRP[k]
        crop = None
        if k in ('colon', 'jej', 'aorta', 'ivc', 'recL', 'recR', 'taL', 'eoL', 'smv', 'sma'):
            crop = lambda X, z=zlo: X[:, 2] > z
        addl(k, m, g, lyr, NF.get(k, 2000), key={'lLL': 'lung', 'lLU': 'lung'}.get(k, k), crop=crop)
    for n in range(5, 11):
        addl(f'rib{n}L', load(RIB['L'][n - 1]), 'rib', 'rib', 1200, key=f'rib{n}')
    for k, m in vert.items():
        addl(k, m, 'vert', 'vert', 1200)
    meas['cut'] = dict(ant=round(float(-(np.median(v[:, 1]) - C0[1])), 1))
    write_js(os.path.join(OUT, 'core.js'), 'window.DATA', dict(scale=0.02, meshes=[e], lm=LM, meas=meas))
    write_js(os.path.join(OUT, 'layers.js'), 'window.LAYERS', lay)
    print('মাপ:', json.dumps(meas, ensure_ascii=False))
    print('part:', dict(zip(*[x.tolist() for x in np.unique(p, return_counts=True)])))
    print('t:', dict(zip(*[x.tolist() for x in np.unique(t, return_counts=True)])), 'lz:', dict(zip(*[x.tolist() for x in np.unique(lz, return_counts=True)])))


if __name__ == '__main__':
    main()
