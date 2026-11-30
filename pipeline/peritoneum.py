"""Peritoneum। লেখা: Datta I, The Alimentary System: The peritoneum, বইয়ের পৃ. 235–245 (PDF = বই + 14)।

পদ্ধতি (ট্রান্সপারেন্ট খোলস নয়): peri_vox.py-র ২ মিমি voxel জগৎ থেকে
  cavity = দেয়ালের ভেতরের বন্ধ জায়গা; X = extra-peritoneal (retroperitoneal organ-এর পেছনে, pelvis-এ peritoneal floor-এর নিচে);
  fold (omentum, mesentery, mesocolon, ligament) = মাপা বিন্দু থেকে বানানো মোটা অস্বচ্ছ পর্দা, voxel-এ দেয়াল হিসেবেও বসে;
  P = peritoneal cavity = cavity − organ − X − fold। P-র সীমানাই peritoneum।
  lesser sac = stomach-এর পেছনে P-র যে অংশ (foramen, mesocolon, spleen-এর hilum পর্যন্ত বাক্সে flood)।
  নামের space (Morison, subphrenic, paracolic gutter, recto-vesical pouch) = P-র অংশ, নিরেট রঙিন মডেল।
  section-এর রেখা = কাটা তলে P-র সীমানা (contour), lesser sac-এর পাশে বেগুনি, বাকিটা লাল; ধীরে আঁকা হয় (grow)।
bone mesh = organ: p = organ, t = শ্রেণি (1 intra-peritoneal, 2 primary retro, 3 secondarily retro, 4 sub-/partly peritoneal),
  r = পৃষ্ঠ (1 greater sac-এর peritoneum, 2 lesser sac-এর peritoneum, 3 bare / extra-peritoneal)।
"""
import os, sys, json
import numpy as np
import trimesh
from scipy import ndimage as ndi
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from skimage.measure import marching_cubes, find_contours
sys.path.insert(0, os.path.dirname(__file__))
from common import load, Frame, pack, write_js, decimate
from lungs import b64
from vessels import unit, smooth_path, Tubes, aorta_tube
from organ import Levels, vote, add_ctx

OUT = os.path.join(os.path.dirname(__file__), '..', 'bones', 'peritoneum', 'data')
CACHE = os.path.join(os.path.dirname(__file__), '..', '.cache')
ST = ndi.generate_binary_structure(3, 1)


def unitr(X):
    X = np.asarray(X, float)
    return X / (np.linalg.norm(X, axis=-1, keepdims=True) + 1e-12)


def resample(P, step):
    P = np.asarray(P, float); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    n = max(2, int(d[-1] / step) + 1); s = np.linspace(0, d[-1], n)
    return np.stack([np.interp(s, d, P[:, k]) for k in range(3)], 1)


def grid_normals(G):
    du = np.gradient(G, axis=1); dv = np.gradient(G, axis=0)
    return unitr(np.cross(du, dv))


def slab(G, th):
    """(nv, nu, 3) জাল থেকে বন্ধ মোটা পাত (দুই পিঠ + চার কিনারা)"""
    nv, nu, _ = G.shape; N = grid_normals(G)
    A = (G + N * th / 2).reshape(-1, 3); Bq = (G - N * th / 2).reshape(-1, 3)
    V = np.vstack([A, Bq]); off = nv * nu; F = []
    idx = lambda a, b: a * nu + b
    for a in range(nv - 1):
        for b in range(nu - 1):
            q = idx(a, b); F += [[q, q + 1, q + nu], [q + 1, q + nu + 1, q + nu]]
            F += [[off + q, off + q + nu, off + q + 1], [off + q + 1, off + q + nu, off + q + nu + 1]]
    ring = [idx(0, b) for b in range(nu)] + [idx(a, nu - 1) for a in range(1, nv)] + [idx(nv - 1, b) for b in range(nu - 2, -1, -1)] + [idx(a, 0) for a in range(nv - 2, 0, -1)]
    for i in range(len(ring)):
        p, q = ring[i], ring[(i + 1) % len(ring)]
        F += [[p, off + p, q], [q, off + p, off + q]]
    return trimesh.Trimesh(V, np.array(F), process=False)


def coons(top, bot, left, right):
    nu, nv = len(top), len(left)
    U, Vv = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv))
    G = np.zeros((nv, nu, 3))
    for a in range(nv):
        for b in range(nu):
            u, w = U[a, b], Vv[a, b]
            G[a, b] = ((1 - w) * top[b] + w * bot[b] + (1 - u) * left[a] + u * right[a]
                       - ((1 - u) * (1 - w) * top[0] + u * (1 - w) * top[-1] + (1 - u) * w * bot[0] + u * w * bot[-1]))
    return G


def ruled(A, Bq, nv):
    A = np.asarray(A); Bq = np.asarray(Bq)
    return np.stack([A * (1 - w) + Bq * w for w in np.linspace(0, 1, nv)], 0)


def main():
    d = np.load(os.path.join(CACHE, 'peri_vox.npz'))
    ORG, W, cav, lo, shape = d['ORG'], d['W'], d['cav'], d['lo'], d['shape']
    names = [str(x) for x in d['names']]; NID = {k: i + 1 for i, k in enumerate(names)}
    PIT = 2.0
    world = lambda Ix: lo + np.asarray(Ix) * PIT

    def ix(P):
        return np.clip(np.floor((np.asarray(P) - lo) / PIT + .5).astype(int), 0, shape - 1)
    LV = Levels(); XM = LV.XM
    FMA = dict(liver='FMA7197', gb='FMA7202', stomach='FMA7148', eso='FMA7131', spleen='FMA7196', duo='FMA7206', panc='FMA7198nsn', jej='FMA7207',
               ile='FMA7208', colon='FMA14543nsn', app='FMA14542', rectum='FMA14544', kidR='FMA7204', kidL='FMA7205', adrR='FMA15629', adrL='FMA15630',
               bladder='FMA15900', aorta='FMA3784', ivc='FMA10951', ureR='FMA15571', ureL='FMA15572', svR='FMA19387', svL='FMA19388', prostate='FMA9600',
               dia='FMA13295', smv='FMA14332', splV='FMA14331', sma='FMA14749', ima='FMA14750', recR='FMA13377', recL='FMA13378', sacrum='FMA16202',
               hipR='FMA16586', hipL='FMA16587', ciaL='FMA14766', ciaR='FMA14765')
    M = {k: load(f) for k, f in FMA.items()}
    kd = {k: cKDTree(m.vertices) for k, m in M.items()}
    meas, LM = {}, []
    mask = lambda k: ORG == NID[k]

    # ---------------- stomach: cardia, pylorus, lesser ও greater curvature
    st = M['stomach']; v = st.vertices
    E_ = st.edges_unique; Wt = np.linalg.norm(v[E_[:, 0]] - v[E_[:, 1]], axis=1)
    G = coo_matrix((np.r_[Wt, Wt], (np.r_[E_[:, 0], E_[:, 1]], np.r_[E_[:, 1], E_[:, 0]])), shape=(len(v), len(v))).tocsr()
    dE = kd['eso'].query(v)[0]; dD = kd['duo'].query(v)[0]
    ringC = np.where(dE < 3)[0]; ringP = np.where(dD < 3)[0]
    cardia = v[ringC].mean(0); pylorus = v[ringP].mean(0)
    gC, predC, _ = dijkstra(G, indices=ringC, min_only=True, return_predecessors=True)
    gP = dijkstra(G, indices=ringP, min_only=True); s_st = gC / (gC + gP + 1e-9)
    tgt = ringP[np.argmin(gC[ringP])]; path = [tgt]
    while predC[path[-1]] >= 0:
        path.append(predC[path[-1]])
    LCv = v[np.array(path[::-1])]
    NB = 40; bins = np.clip((s_st * NB).astype(int), 0, NB - 1); Ls = s_st[np.array(path[::-1])]
    GCv = []
    fund_i = int(np.argmax(v[:, 2] + .3 * (v[:, 0] - cardia[0])))
    near = np.where(dE < 7)[0]; notch = v[near[np.argmax(v[near, 0])]]
    GCv.append(notch); GCv.append(v[fund_i])
    for b in range(NB):
        idx_ = np.where(bins == b)[0]
        if not len(idx_) or s_st[idx_].mean() < s_st[fund_i] + .04: continue
        c = v[idx_].mean(0); L_ = LCv[np.argmin(np.abs(Ls - (b + .5) / NB))]
        u = unit(c - L_); GCv.append(v[idx_[np.argmax((v[idx_] - L_) @ u)]])
    GCv.append(pylorus + [0, 0, -6])
    GCv = smooth_path(np.array(GCv), 5)
    LCv = smooth_path(LCv, 5)

    # duodenum: pylorus থেকে geodesic; প্রথম ২.৫ সেমি intra-peritoneal; DJ প্রান্ত = সবচেয়ে দূরে
    du = M['duo']; dv_ = du.vertices
    E2 = du.edges_unique; W2 = np.linalg.norm(dv_[E2[:, 0]] - dv_[E2[:, 1]], axis=1)
    G2 = coo_matrix((np.r_[W2, W2], (np.r_[E2[:, 0], E2[:, 1]], np.r_[E2[:, 1], E2[:, 0]])), shape=(len(dv_), len(dv_))).tocsr()
    rp = np.where(kd['stomach'].query(dv_)[0] < 3)[0]
    gD = dijkstra(G2, indices=rp, min_only=True)
    DJ = dv_[np.argsort(-np.where(np.isfinite(gD), gD, 0))[:30]].mean(0)
    duo_first = gD < 25

    # colon: geodesic s, ভাগ (colon.py-র নিয়ম)
    co = M['colon']; cv = co.vertices
    E3 = co.edges_unique; W3 = np.linalg.norm(cv[E3[:, 0]] - cv[E3[:, 1]], axis=1)
    G3 = coo_matrix((np.r_[W3, W3], (np.r_[E3[:, 0], E3[:, 1]], np.r_[E3[:, 1], E3[:, 0]])), shape=(len(cv), len(cv))).tocsr()
    right = cv[:, 0] < XM - 30; cae_i = np.where(right)[0][np.argmin(cv[right, 2])]
    dR = kd['rectum'].query(cv)[0]; ringS = np.where(dR < 4)[0]
    if len(ringS) < 5: ringS = np.argsort(dR)[:40]
    gA = dijkstra(G3, indices=[cae_i], min_only=True); ringCa = np.where(gA < 12)[0]
    gA = dijkstra(G3, indices=ringCa, min_only=True); gS = dijkstra(G3, indices=ringS, min_only=True)
    s_co = gA / (gA + gS + 1e-9); NBIN = 160
    cb = np.clip((s_co * NBIN).astype(int), 0, NBIN - 1)
    cl = np.array([cv[cb == b].mean(0) if (cb == b).any() else np.nan * np.ones(3) for b in range(NBIN)])
    for b in range(NBIN):
        if np.isnan(cl[b]).any(): cl[b] = cl[b - 1]
    for _ in range(4):
        cl[1:-1] = (cl[:-2] + 2 * cl[1:-1] + cl[2:]) / 4
    tg = unitr(np.gradient(cl, axis=0))
    dI = cKDTree(M['ile'].vertices).query(cv)[0]; icv = np.where(dI < 4)[0]
    icv = icv[s_co[icv] < .2] if (s_co[icv] < .2).any() else np.argsort(dI)[:30]
    icj = cv[icv].mean(0); b_ic = int(np.median(cb[icv]))
    b_rf = next((b for b in range(b_ic + 5, NBIN) if tg[b, 0] > .55 and cl[b, 2] > cl[b_ic, 2] + 40), int(NBIN * .25))
    b_lf = next((b for b in range(b_rf + 10, NBIN) if tg[b, 2] < -.55), int(NBIN * .6))
    b_sg = next((b for b in range(b_lf + 10, NBIN) if tg[b, 0] < -.45 and cl[b, 2] < cl[b_lf, 2] - 80), int(NBIN * .8))
    cpart = np.where(cb < b_ic, 1, np.where(cb < b_rf, 2, np.where(cb < b_lf, 4, np.where(cb < b_sg, 6, 7))))   # 1 caecum 2 asc 4 trans 6 desc 7 sig
    print('colon bins', b_ic, b_rf, b_lf, b_sg)

    # ---------------- voxel: organ-এর শ্রেণি
    Iorg = np.argwhere(ORG > 0)
    def vox_part(key, lab_fn):
        sel = np.argwhere(mask(key)); P_ = world(sel); _, ii = kd[key].query(P_)
        return sel, lab_fn(ii)
    RETRO = np.zeros(shape, bool)
    for k in ('kidR', 'kidL', 'adrR', 'adrL', 'aorta', 'ivc', 'ureR', 'ureL', 'rectum', 'svR', 'svL', 'prostate'):
        RETRO |= mask(k)
    sel, lab = vox_part('duo', lambda ii: ~duo_first[ii]); RETRO[tuple(sel[lab].T)] = True
    sel, lab = vox_part('colon', lambda ii: np.isin(cpart[ii], [2, 6])); RETRO[tuple(sel[lab].T)] = True
    spl_c = M['spleen'].vertices.mean(0)
    sel, lab = vox_part('panc', lambda ii: np.linalg.norm(M['panc'].vertices[ii] - spl_c, axis=1) > 45); RETRO[tuple(sel[lab].T)] = True
    INTRA = (ORG > 0) & ~RETRO & ~mask('bladder')
    # retro organ-এর সামনের কিনারা প্রতিটা (x,z) কলামে
    Rd = ndi.binary_dilation(RETRO, np.ones((5, 1, 5), bool))
    jj = np.arange(shape[1])[None, :, None]
    yfront = np.where(Rd.any(1), np.argmax(Rd, axis=1), shape[1])                  # (x, z)
    Xcol = jj >= yfront[:, None, :]
    intra_d = ndi.binary_dilation(INTRA, ST, iterations=2)
    X = cav & Xcol & ~intra_d & (ORG == 0)
    # pelvis: seminal vesicle-এর মাথার লেভেলে recto-vesical pouch-এর তলা; bladder-এর উপরের পৃষ্ঠ
    z_pouch = max(M['svR'].vertices[:, 2].max(), M['svL'].vertices[:, 2].max())
    anus = M['rectum'].vertices[np.argmin(M['rectum'].vertices[:, 2])]
    meas['pouch'] = round(float(z_pouch - anus[2]) / 10, 1)
    k_pouch = int(ix([0, 0, z_pouch])[2])
    Bm = mask('bladder'); Bfoot = ndi.binary_dilation(Bm.any(2), np.ones((5, 5), bool))
    kk = np.arange(shape[2])
    btop = np.where(Bm.any(2), shape[2] - 1 - np.argmax(Bm[:, :, ::-1], axis=2), -1)
    btop = ndi.maximum_filter(btop, 5)
    floor = np.where(Bfoot, np.maximum(btop, 0), k_pouch)
    brim_z = M['sacrum'].vertices[:, 2].max() - 15
    pel = kk[None, None, :] < ix([0, 0, brim_z])[2]
    X |= cav & pel & (kk[None, None, :] <= floor[:, :, None]) & (ORG == 0)
    print('X L', round(X.sum() * 8 / 1e6, 2))

    # ---------------- মাপা বিন্দু
    ivcv = M['ivc'].vertices
    ivc_at = lambda z: ivcv[np.abs(ivcv[:, 2] - z) < 3].mean(0)
    gbv = M['gb'].vertices; lv = M['liver']; lvv, lvn = lv.vertices, lv.vertex_normals
    neck = gbv[np.argmax(gbv[:, 2] + (gbv[:, 0] - gbv[:, 0].min()) * .6)]
    I_lo = ivc_at(neck[2] + 10)
    vis = np.where(lvn[:, 2] < -.25)[0]
    porta = lvv[vis[np.argmin(np.linalg.norm(lvv[vis] - np.array([(neck[0] + I_lo[0]) / 2 + 12, I_lo[1] - 28, neck[2] + 8]), axis=1))]]
    # falciform x: liver-এর ১/৬ বাঁয়ে
    Lvox = world(np.argwhere(mask('liver')))
    x_f = float(np.quantile(Lvox[:, 0], 5 / 6))
    # anterior wall-এর ভেতরের পৃষ্ঠ (cavity-র সামনের কিনারা)
    cav_front = np.where(cav.any(1), np.argmax(cav, axis=1), -1)               # (x, z) → j
    def wall_in(x, z):
        i_, k_ = ix([x, 0, z])[[0, 2]]
        j_ = cav_front[i_, k_]
        return np.array([x, lo[1] + j_ * PIT, z]) if j_ >= 0 else None
    z_umb = float(np.mean(LV.DZ['L3/L4'])) if 'L3/L4' in LV.DZ else float(np.mean(LV.BZ['L4']))
    umb = wall_in(XM, z_umb)
    # spleen hilum = splenic vein ছোঁয়া
    spv = M['spleen'].vertices; hil = spv[kd['splV'].query(spv)[0] < 6]
    if len(hil) < 10: hil = spv[np.argsort(kd['splV'].query(spv)[0])[:60]]
    hil_c = hil.mean(0)
    # portal confluence (SMV + splenic vein) আর porta
    smv = M['smv'].vertices; conf = smv[np.argmin(kd['splV'].query(smv)[0])]
    # sacro-iliac joint (ডান) সামনে
    sac = M['sacrum'].vertices; hR = M['hipR'].vertices
    si = sac[cKDTree(hR).query(sac)[0] < 4]; siR = si[si[:, 0] < XM].mean(0) if len(si) else sac.mean(0)
    siR = siR + np.array([0, -8, 0])

    # ---------------- fold (অস্বচ্ছ মোটা পাত)
    folds, FB = {}, np.zeros(shape, bool)

    def put(key, Gd, th, layer='fold', bar=True):
        m = slab(Gd, th); folds[key] = (m, layer)
        if bar:
            # voxel-এ দেয়াল: জাল ঘন করে ±th/2 নমুনা
            nv, nu, _ = Gd.shape
            fu = max(1, int(np.linalg.norm(np.diff(Gd, axis=1), axis=2).max() / 1.0)); fv = max(1, int(np.linalg.norm(np.diff(Gd, axis=0), axis=2).max() / 1.0))
            Gz = np.stack([ndi.zoom(Gd[..., c], (min(fv, 6), min(fu, 6)), order=1) for c in range(3)], -1)
            Nz = grid_normals(Gz)
            for o_ in np.linspace(-th / 2, th / 2, 3):
                q = ix((Gz + Nz * o_).reshape(-1, 3)); FB[q[:, 0], q[:, 1], q[:, 2]] = True
        return m

    def front_y(x, z, keys, pad=4):
        """(x,z) কলামে keys organ-এর সবচেয়ে সামনের y − pad; না থাকলে দেয়ালের ভেতর + pad"""
        i_, k_ = ix([x, 0, z])[[0, 2]]
        col = np.isin(ORG[max(0, i_ - 1):i_ + 2, :, max(0, k_ - 1):k_ + 2], [NID[k] for k in keys]).any((0, 2))
        wf = cav_front[i_, k_]
        if wf < 0: return np.nan
        wy = lo[1] + wf * PIT
        if col.any():
            return max(lo[1] + np.argmax(col) * PIT - pad, wy + 3)
        return wy + 4

    # ১. greater omentum: greater curvature থেকে ঝুলে small gut-এর সামনে, L4 পর্যন্ত; দুই পাশে colon পর্যন্ত চওড়া
    gc = resample(GCv[2:], 6)                                                 # fundus-এর পর থেকে pylorus
    gc = gc[gc[:, 2] < cardia[2] - 10] if (gc[:, 2] < cardia[2] - 10).sum() > 6 else gc
    gc = gc[::-1]                                                              # ডান (pylorus) → বাঁ
    z_bot = float(np.mean(LV.BZ['L4']))
    asc_x = cv[cpart == 2][:, 0].min() + 12; desc_x = cv[cpart == 6][:, 0].max() - 12
    nu = len(gc); nvg = 24
    Gm = np.zeros((nvg, nu, 3))
    for b in range(nu):
        T = gc[b]; xe = asc_x + (desc_x - asc_x) * b / (nu - 1)
        for a, w in enumerate(np.linspace(0, 1, nvg)):
            x = T[0] * (1 - w) + xe * w; z = T[2] + (z_bot - T[2]) * w
            y = front_y(x, z, ['jej', 'ile', 'colon', 'stomach', 'duo'], 9) if w > .05 else T[1] - 3
            if np.isnan(y): y = Gm[a - 1, b, 1] if a > 0 else T[1] - 3
            Gm[a, b] = [x, y, z]
    Y0m = Gm[..., 1].copy()
    for _ in range(6):                                                          # মসৃণ, কিন্তু কখনো পেছনের organ-এর চেয়ে পেছনে নয়
        sm_ = Gm[..., 1].copy()
        sm_[1:-1, 1:-1] = (Gm[:-2, 1:-1, 1] + Gm[2:, 1:-1, 1] + Gm[1:-1, :-2, 1] + Gm[1:-1, 2:, 1]) / 4
        Gm[..., 1] = np.minimum(sm_, Y0m)
    put('gOmentum', Gm, 7)
    meas['gom'] = round(float(gc[:, 2].mean() - z_bot) / 10, 1)
    # ২. lesser omentum: lesser curvature (+ duodenum-এর প্রথম ২ সেমি) ↔ porta (ডান) ও ligamentum venosum-এর fissure (বাঁ, cardia-র দিকে)
    lc = resample(LCv, 5)[::-1]                                                # pylorus → cardia
    d2 = dv_[(gD < 22) & (gD > 0)]; dup = d2[np.argmax(d2[:, 2])] if len(d2) else pylorus
    lc = np.vstack([dup + [0, 0, 4], lc])
    fiss_top = lvv[vis[np.argmin(np.linalg.norm(lvv[vis] - (cardia + [-12, -6, 22]), axis=1))]]
    liv = resample(np.vstack([porta, (porta + fiss_top) / 2 + [0, 6, 6], fiss_top]), 3)
    liv = np.array([lvv[np.argmin(np.linalg.norm(lvv - q, axis=1))] + [0, 0, -2] for q in resample(liv, 1)[np.linspace(0, len(resample(liv, 1)) - 1, len(lc)).astype(int)]])
    Gl = ruled(lc, liv, 14)
    put('lOmentum', Gl, 3)
    # free margin-এর তিনটা গঠন: portal vein (পেছনে), bile duct (ডানে-সামনে), hepatic artery proper (বাঁয়ে-সামনে)
    fm = Gl[:, 0]
    # ৩. transverse mesocolon: pancreas-এর সামনের-নিচের কিনারা ↔ transverse colon
    pv = M['panc'].vertices
    tcl = cl[b_rf + 6:b_lf - 4]
    root = []
    for q in tcl:
        sl = pv[np.abs(pv[:, 0] - q[0]) < 6]
        if len(sl) > 5:
            r_ = sl[np.argmin(sl[:, 1] * 1.0 + sl[:, 2] * .7)]
        else:
            kp = kd['kidR' if q[0] < XM else 'kidL']; r_ = None
        root.append(r_)
    good = [i for i, r_ in enumerate(root) if r_ is not None]
    root = np.array([root[i] if root[i] is not None else root[min(good, key=lambda g: abs(g - i))] for i in range(len(root))])
    root = smooth_path(root, 6)
    root = resample(root, 1)[np.linspace(0, len(resample(root, 1)) - 1, len(tcl)).astype(int)]
    tcl_m = np.array([q + unit(r_ - q) * 14 for q, r_ in zip(tcl, root)])
    put('tMesocolon', ruled(tcl_m, root + [0, 3, 0], 12), 3)
    # ৪. mesentery: root = DJ → ডান sacro-iliac joint (IC junction-এর দিকে); অন্ত্রের পথ = jejunum + ileum-এর টুকরো ক্রমে
    comps = []
    for key in ('jej', 'ile'):
        for c in M[key].split(only_watertight=False):
            if len(c.vertices) < 30: continue
            cc = c.vertices.mean(0); _, S_, Vt = np.linalg.svd(c.vertices - cc, full_matrices=False)
            t_ = (c.vertices - cc) @ Vt[0]
            comps.append([cc + Vt[0] * t_.min() * .8, cc, cc + Vt[0] * t_.max() * .8])
    chain, cur, used = [], DJ, set()
    while len(used) < len(comps):
        best = None
        for i_, (a_, c_, b_) in enumerate(comps):
            if i_ in used: continue
            for flip, e in ((False, a_), (True, b_)):
                dd = np.linalg.norm(e - cur)
                if best is None or dd < best[0]: best = (dd, i_, flip)
        _, i_, flip = best; used.add(i_)
        seg = comps[i_][::-1] if flip else comps[i_]
        chain += seg; cur = seg[-1]
    chain.append(icj)
    gut = resample(np.array(chain), 4)
    gsm = smooth_path(gut, 22)                                                # ভাঁজ বড় ও মসৃণ রাখতে অন্ত্রের পথ মসৃণ
    meas['gut'] = round(float(np.linalg.norm(np.diff(gut, axis=0), axis=1).sum()) / 10)
    r_end = (siR + icj) / 2 + [0, -6, 0]
    rootM = resample(np.vstack([DJ + [0, 6, 0], r_end]), 2)
    meas['rootM'] = round(float(np.linalg.norm(rootM[-1] - rootM[0])) / 10, 1)
    rr = rootM[np.linspace(0, len(rootM) - 1, len(gut)).astype(int)]
    gsm = resample(gsm, 1)[np.linspace(0, len(resample(gsm, 1)) - 1, len(gut)).astype(int)]
    gut_in = np.array([g - unit(g - r_) * 9 for g, r_ in zip(gsm, rr)])
    mesG = ruled(rr, gut_in, 10)
    put('mesentery', mesG, 2.4, layer='mes')
    # ৫. sigmoid mesocolon: উল্টো V root (বাঁ common iliac-এর ভাগের সামনে apex) ↔ sigmoid colon
    sgc = cl[b_sg:]
    cia = M['ciaL'].vertices; apex = cia[np.argmin(cia[:, 2])] + [0, -6, 4]
    j_ds = cl[b_sg]; lbrim = np.array([j_ds[0] + 6, apex[1] + 10, j_ds[2]])
    s3 = cl[-1] + [0, 10, 0]
    rootS = resample(np.vstack([lbrim, apex, s3]), 2)
    rootS = rootS[np.linspace(0, len(rootS) - 1, len(sgc)).astype(int)]
    sg_m = np.array([q + unit(r_ - q) * 13 for q, r_ in zip(sgc, rootS)])
    put('sMesocolon', ruled(sg_m, rootS, 10), 2.6)
    # ৬. gastro-splenic ও lieno-renal ligament
    gcp = GCv[np.linalg.norm(GCv - hil_c, axis=1) < 85]
    if len(gcp) < 4: gcp = GCv[np.argsort(np.linalg.norm(GCv - hil_c, axis=1))[:6]]
    gcp = resample(gcp, 3)
    hil_a = hil[hil[:, 1] <= np.median(hil[:, 1])]; hil_p = hil[hil[:, 1] > np.median(hil[:, 1])]
    hA = resample(hil_a[np.argsort(hil_a[:, 2])], 3); hA = hA[np.linspace(0, len(hA) - 1, len(gcp)).astype(int)]
    put('gsLig', ruled(gcp, hA, 8), 2.4)
    kL = M['kidL'].vertices; hP = resample(hil_p[np.argsort(hil_p[:, 2])], 3)
    kf = np.array([kL[np.argmin(np.linalg.norm(kL - (q + [-10, 25, 0]), axis=1))] + [0, -2, 0] for q in hP])
    put('lrLig', ruled(hP, kf, 8), 2.4)
    # ৭. falciform ligament: liver-এর সামনে-উপরে x_f রেখা ↔ সামনের দেয়াল ও diaphragm; free margin notch → umbilicus (ligamentum teres)
    sl = lvv[(np.abs(lvv[:, 0] - x_f) < 4)]
    cen = Lvox.mean(0)
    ang = np.arctan2(sl[:, 2] - cen[2], -(sl[:, 1] - cen[1]))
    order = np.argsort(ang); sl = sl[order]; ang = ang[order]
    pick = []
    for a_ in np.linspace(np.radians(-40), np.radians(80), 26):
        cand = sl[np.abs(ang - a_) < .08]
        if len(cand): pick.append(cand[np.argmax(np.linalg.norm((cand - cen)[:, 1:], axis=1))])
    lcur = smooth_path(np.array(pick), 4)                                      # notch (নিচে সামনে) → উপরে-পেছনে
    notch_l = lcur[0]
    wcur = []
    Dm = M['dia'].vertices; kdD = kd['dia']
    for q in lcur:
        nrm = unit(np.array([0, q[1] - cen[1], q[2] - cen[2]]))
        hit = None
        for t_ in np.arange(2, 80, 2):
            p_ = q + nrm * t_; i_ = ix(p_)
            if not cav[tuple(i_)] or kdD.query(p_)[0] < 3:
                hit = p_; break
        wcur.append(hit if hit is not None else q + nrm * 20)
    wcur = np.array(wcur)
    fr_m = resample(np.vstack([umb, notch_l]), 3)                              # free margin
    A_ = np.vstack([fr_m[:-1], lcur]); B_ = np.vstack([resample(np.vstack([umb, wcur[0]]), 3)[:-1], wcur])
    n_ = max(len(A_), len(B_)); A_ = resample(A_, 1); B_ = resample(B_, 1)
    A_ = A_[np.linspace(0, len(A_) - 1, n_).astype(int)]; B_ = B_[np.linspace(0, len(B_) - 1, n_).astype(int)]
    put('falciform', ruled(A_, B_, 8), 2.4)

    # ---------------- P আর lesser sac
    P = cav & (ORG == 0) & ~X & ~FB
    lab, n = ndi.label(P); sz = np.bincount(lab.ravel()); sz[0] = 0
    P = np.isin(lab, np.where(sz > 40)[0])
    print('P L', round(P.sum() * 8 / 1e6, 2))
    # box
    x_fm = porta[0] + 4                                                       # free margin-এর x (ডান সীমা)
    x_hil = hil_c[0] + 8
    z_lo = pv[:, 2].min() - 6; z_hi = cardia[2] + 25
    Sm = mask('stomach'); ys_back = np.where(Sm.any(1), shape[1] - 1 - np.argmax(Sm[:, ::-1, :], axis=1), -1)
    ii_, jj_, kk_ = np.meshgrid(np.arange(shape[0]), np.arange(shape[1]), np.arange(shape[2]), indexing='ij')
    xw = lo[0] + ii_ * PIT; zw = lo[2] + kk_ * PIT
    box = (xw > x_fm) & (xw < x_hil) & (zw > z_lo) & (zw < z_hi)
    behind = (ys_back[:, None, :] < 0) | (jj_ > ys_back[:, None, :])
    LSc = P & box & behind
    # seed: stomach-এর পেছন আর pancreas-এর body-র মাঝে
    pb = pv[np.abs(pv[:, 0] - (XM + 25)) < 8]; pbf = pb[np.argmin(pb[:, 1])]
    sbk = v[np.abs(v[:, 0] - pbf[0]) < 8]; sbk = sbk[np.argmax(sbk[:, 1] - np.abs(sbk[:, 2] - pbf[2]) * 2)]
    seed = (pbf + sbk) / 2
    lab, n = ndi.label(LSc)
    cand = np.argwhere(LSc); sidx = cand[np.argmin(np.linalg.norm(world(cand) - seed, axis=1))]
    LS = lab == lab[tuple(sidx)]
    LS = ndi.binary_closing(LS, ST, iterations=1) & P
    meas['ls'] = round(float(LS.sum() * 8 / 1000))
    print('lesser sac ml', meas['ls'])
    # epiploic foramen: free margin-এর পেছনে, IVC-র সামনে, duodenum-এর উপরে
    fz = porta[2] - 8
    ivz = ivc_at(fz)
    foramen = np.array([(porta[0] + ivz[0]) / 2, (fm[len(fm) // 2][1] + ivz[1]) / 2, fz])
    meas['foramen'] = LV(float(foramen[2]))
    # ---------------- নামের space
    Lm = mask('liver'); Km = mask('kidR') | mask('adrR')
    def within_dir(Mk, axis, n_vox, sign):
        """প্রতিটা voxel থেকে axis বরাবর sign দিকে n_vox-এর মধ্যে Mk আছে কি না"""
        out = np.zeros_like(Mk)
        for s_ in range(1, n_vox + 1):
            out |= np.roll(Mk, -sign * s_, axis=axis)
        return out
    MOR = P & within_dir(Lm, 2, 20, 1) & within_dir(Km | mask('duo') | mask('colon'), 1, 18, 1) & (xw < XM - 25) & (zw > M['kidR'].vertices[:, 2].min() + 15)
    Dm_ = np.zeros(shape, bool); q = ix(M['dia'].voxelized(2).points); Dm_[q[:, 0], q[:, 1], q[:, 2]] = True
    SUB = P & within_dir(Dm_ | W, 2, 10, 1) & ~LS & (zw > Lvox[:, 2].mean())
    SUBR = SUB & within_dir(Lm, 2, 12, -1) & (xw < x_f)
    SUBL = SUB & within_dir(Lm | Sm | mask('spleen'), 2, 12, -1) & (xw >= x_f)
    asc = world(np.argwhere(mask('colon'))); ai = kd['colon'].query(asc)[1]; asc_v = asc[cpart[ai] == 2]; des_v = asc[cpart[ai] == 6]
    def gutter(cvx, side):
        G_ = np.zeros(shape, bool)
        if not len(cvx): return G_
        zr = (cvx[:, 2].min() + 10, cvx[:, 2].max() - 15)
        CM = np.zeros(shape, bool); q = ix(cvx); CM[q[:, 0], q[:, 1], q[:, 2]] = True
        dist = ndi.distance_transform_edt(~CM) * PIT
        xl = {}
        for k_ in np.unique(q[:, 2]):
            xs = q[q[:, 2] == k_][:, 0]; xl[k_] = xs.min() if side < 0 else xs.max()
        xlim = np.array([xl.get(k_, -1 if side < 0 else 10 ** 6) for k_ in range(shape[2])])
        lat = (ii_ < xlim[None, None, :]) if side < 0 else (ii_ > xlim[None, None, :])
        return P & lat & (dist < 26) & (zw > zr[0]) & (zw < zr[1])
    PCR = gutter(asc_v, -1); PCL = gutter(des_v, 1)
    Bd = ndi.distance_transform_edt(~Bm) * PIT; Rcd = ndi.distance_transform_edt(~mask('rectum')) * PIT
    RVP = P & pel & (Bd < 30) & (Rcd < 30) & (zw < z_pouch + 45)
    # স্ক্যানে organ দেয়ালে লেগে থাকলে space শূন্য; তখন সম্ভাব্য space = organ-এর পৃষ্ঠের বাইরে ১.৫–৪.৫ মিমি পাতলা স্তর (স্কিম্যাটিক)
    def shell(key, sel_fn, t0=1.5, t1=4.5):
        m = M[key].subdivide() if len(M[key].vertices) < 40000 else M[key]
        vv_, nn_ = m.vertices, m.vertex_normals; sel = sel_fn(vv_, nn_)
        S_ = np.zeros(shape, bool)
        for t_ in np.arange(t0, t1 + .1, 1.0):
            q = ix(vv_[sel] + nn_[sel] * t_); S_[q[:, 0], q[:, 1], q[:, 2]] = True
        return S_ & (ORG == 0) & ~FB
    SCHEM = set()
    Lc = Lvox.mean(0)
    if SUBR.sum() < 400:
        SUBR = SUBR | shell('liver', lambda vv_, nn_: (vv_[:, 0] < x_f - 4) & (vv_[:, 2] > Lc[2] - 10) & ((nn_[:, 2] > .25) | (nn_[:, 1] < -.45)) & ~((nn_[:, 1] > .2) & (np.abs(vv_[:, 0] - I_lo[0]) < 75))); SCHEM.add('subR')
    if SUBL.sum() < 400:
        SUBL = SUBL | shell('liver', lambda vv_, nn_: (vv_[:, 0] > x_f + 4) & (nn_[:, 2] > .25)); SCHEM.add('subL')
    if MOR.sum() < 400:
        kRv = M['kidR'].vertices; kdK = cKDTree(kRv)
        MOR = MOR | shell('liver', lambda vv_, nn_: (nn_[:, 2] < -.3) & (kdK.query(vv_)[0] < 35) & (vv_[:, 0] < XM - 25)); SCHEM.add('mor')
    if PCR.sum() < 300:
        PCR = PCR | shell('colon', lambda vv_, nn_: (cpart[kd['colon'].query(vv_)[1]] == 2) & (nn_[:, 0] < -.55), 1.5, 6.5); SCHEM.add('pcR')
    if PCL.sum() < 300:
        PCL = PCL | shell('colon', lambda vv_, nn_: (cpart[kd['colon'].query(vv_)[1]] == 6) & (nn_[:, 0] > .55), 1.5, 6.5); SCHEM.add('pcL')
    meas['schem'] = sorted(SCHEM)
    SP = dict(ls=LS, mor=MOR, subR=SUBR, subL=SUBL, pcR=PCR, pcL=PCL, rvp=RVP)
    for k_, m_ in SP.items():
        meas['v_' + k_] = round(float(m_.sum() * 8 / 1000))
    print({k_: meas['v_' + k_] for k_ in SP})

    # ---------------- Frame, organ bone mesh
    allp = world(np.argwhere(cav))
    C0 = (allp.min(0) + allp.max(0)) / 2; F = Frame(C0)
    lay = dict(meshes=[], tubes=[], spheres=[], anchors={})
    TB = Tubes(lay, F, LM); lm = TB.lm
    LSd = ndi.binary_dilation(LS, ST, iterations=1); Pd = P
    CLS = dict(liver=1, gb=1, stomach=1, eso=1, spleen=1, jej=1, ile=1, app=1, kidR=2, kidL=2, adrR=2, adrL=2, aorta=2, ivc=2, ureR=2, ureL=2,
               duo=3, panc=3, colon=1, rectum=4, bladder=4)
    PID = {k: i for i, k in enumerate(['liver', 'gb', 'stomach', 'spleen', 'duo', 'panc', 'jej', 'ile', 'colon', 'app', 'rectum', 'kidR', 'kidL', 'adrR', 'adrL',
                                        'bladder', 'aorta', 'ivc', 'ureR', 'ureL', 'eso'], start=1)}
    NF = dict(liver=14000, jej=24000, ile=24000, colon=16000, stomach=9000, spleen=4000, kidR=4000, kidL=4000, duo=6000, panc=5000, rectum=4000, bladder=4000,
              aorta=3000, ivc=3000, gb=2500, app=1200, adrR=1200, adrL=1200, ureR=1500, ureL=1500, eso=1200)
    PIDN = {k: NID[k] for k in PID}
    meshes = []
    for k, pid in PID.items():
        vv, ff = decimate(M[k], NF[k]); m = trimesh.Trimesh(vv, ff, process=True)
        if len(m.vertices) > 65000: vv, ff = decimate(m, 60000); m = trimesh.Trimesh(vv, ff, process=True)
        v_, n_ = m.vertices, m.vertex_normals
        r = np.full(len(v_), 1 if CLS[k] == 1 else 3, np.uint8); got = np.zeros(len(v_), bool)
        for t_ in (2.0, 4.0, 6.0):
            q = ix(v_ + n_ * t_); Q3 = (q[:, 0], q[:, 1], q[:, 2])
            a_ = LSd[Q3] & ~got; r[a_] = 2; got |= a_
            b_ = (Pd[Q3] | (INTRA[Q3] & (ORG[Q3] != PIDN[k]))) & ~got; r[b_] = 1; got |= b_
            c_ = (X[Q3] | (RETRO[Q3] & (ORG[Q3] != PIDN[k]))) & ~got; r[c_] = 3; got |= c_
            w_ = W[Q3] & ~got; r[w_] = 1 if CLS[k] == 1 else 3; got |= w_
        if k == 'liver':
            bare_l = (kdD.query(v_)[0] < 4) & (n_[:, 1] > .2) & (np.abs(v_[:, 0] - I_lo[0]) < 75) & (v_[:, 2] > porta[2] + 15)
            r[bare_l] = 3
        r = vote(r, m.vertex_neighbors, 3)
        t = np.full(len(v_), CLS[k], np.uint8)
        if k == 'colon':
            pt = cpart[kd['colon'].query(v_)[1]]; t = np.where(np.isin(pt, [2, 6]), 3, 1).astype(np.uint8)
        if k == 'duo':
            t = np.where(duo_first[kd['duo'].query(v_)[1]], 1, 3).astype(np.uint8)
        if k == 'panc':
            t = np.where(np.linalg.norm(v_ - spl_c, axis=1) > 45, 3, 1).astype(np.uint8)
        e = pack(F, k, 'bone', v_, m.faces, regions=r, key=k)
        e['p'] = b64(np.full(len(v_), pid, np.uint8), np.uint8); e['t'] = b64(t, np.uint8)
        meshes.append(e)
        c = v_.mean(0); i = int(np.argmin(np.linalg.norm(v_ - c, axis=1) - (n_ @ [0, -1, 0]) * 20))
        lm(f'o~{k}', v_[i], n_[i], ['class', 'cover'])
        meas.setdefault('cov', {})[k] = [round(float((r == j).mean() * 100)) for j in (1, 2, 3)]

    # fold mesh
    for k, (m, layer) in folds.items():
        e = pack(F, k, k, m.vertices, m.faces, key=k); e['layer'] = layer; lay['meshes'].append(e)
    # space mesh
    def vox_mesh(Mk, sig=.7):
        Gp = np.pad(Mk.astype(np.float32), 3); Gp = ndi.gaussian_filter(Gp, sig)
        if Gp.max() < .5: return None
        vv, ff, _, _ = marching_cubes(Gp, .45)
        vv = (vv - 3) * PIT + lo
        m = trimesh.Trimesh(vv, ff[:, ::-1], process=True)
        trimesh.smoothing.filter_taubin(m, iterations=6)
        if len(m.vertices) > 60000:
            vv, ff = decimate(m, 100000); m = trimesh.Trimesh(vv, ff)
        return m
    SPC = {}
    for k, m_ in SP.items():
        mm = vox_mesh(ndi.binary_dilation(m_, ST) & ~ndi.binary_erosion(ORG > 0, ST))
        if mm is None: continue
        e = pack(F, 'sp_' + k, 'sp_' + k, mm.vertices, mm.faces, key='sp_' + k); e['layer'] = 'ls' if k == 'ls' else 'space'; lay['meshes'].append(e)
        q = world(np.argwhere(m_)); c = q[np.argmin(np.linalg.norm(q - q.mean(0), axis=1))]
        SPC[k] = c
        lm('sp_' + k, c + [0, -3, 0], [0, -1, 0], ['spaces', 'lesser'] if k == 'ls' else ['spaces'])

    # free margin-এর গঠন, epiploic foramen, falciform-এর ligamentum teres, coronary ইত্যাদি
    pvp = resample(np.vstack([conf, (conf + porta) / 2 + [-4, -3, 0], porta + [0, 4, -2]]), 3)
    TB.raw('portal', smooth_path(pvp, 6), '#3a0ca3', 5.0, 'fm', 'vein', .5, ['lesser', 'folds', 'omentum'])
    TB.raw('bileDuct', smooth_path(fm + [-6, -5, 0], 6), '#2a9d8f', 2.6, 'fm', 'duct', .4, ['lesser', 'folds', 'omentum'])
    TB.raw('hepArt', smooth_path(fm + [6, -5, 0], 6), '#e0443e', 2.0, 'fm', 'art', .6, ['lesser', 'folds', 'omentum'])
    TB.raw('ligTeres', smooth_path(fr_m + [0, 3, 0], 4), '#d8c3a5', 2.2, 'fold', 'fold', .5, ['folds'])
    lm('foramen', foramen, [1, -.3, 0], ['lesser', 'folds', 'omentum', 'traF'])
    lm('vestibule', foramen + [18, 8, 2], [0, -1, 0], ['lesser'])
    for k, P_, sh in (('gOmentum', Gm[nvg // 2, nu // 2], ['folds', 'omentum']), ('lOmentum', Gl[7, len(lc) // 2], ['folds', 'omentum', 'lesser']),
                      ('tMesocolon', (tcl_m[len(tcl_m) // 2] + root[len(root) // 2]) / 2, ['folds']), ('mesentery', mesG[5, len(gut) // 3], ['folds']),
                      ('sMesocolon', (sg_m[len(sg_m) // 2] + rootS[len(rootS) // 2]) / 2, ['folds']), ('gsLig', (gcp[len(gcp) // 2] + hA[len(hA) // 2]) / 2, ['folds', 'omentum']),
                      ('lrLig', (hP[len(hP) // 2] + kf[len(kf) // 2]) / 2, ['folds']), ('falciform', (A_[len(A_) // 2] + B_[len(B_) // 2]) / 2, ['folds', 'wall'])):
        lm(k, P_, [0, -1, 0], sh)
    lm('rootM', rootM[len(rootM) // 2] + [0, -4, 0], [0, -1, 0], ['folds'])
    lm('freeMargin', fm[len(fm) // 2] + [0, -4, 0], [-1, -.3, 0], ['lesser', 'omentum'])
    lm('apexSig', apex, [0, -1, 0], ['folds'])
    # bare area: liver-এর diaphragm-ছোঁয়া পেছন-উপরের অংশ → coronary/triangular marker
    ba = lvv[(kdD.query(lvv)[0] < 3) & (lvn[:, 1] > .2)]
    if len(ba):
        lm('bare', ba.mean(0), [0, 1, 0], ['cover'])
        lm('rtLig', ba[np.argmin(ba[:, 0])], [-1, .3, 0], ['cover', 'folds'])
        lm('corSup', ba[np.argmax(ba[:, 2])], [0, .3, 1], ['cover', 'folds'])
    lft = lvv[np.argmax(lvv[:, 0])]; lm('ltLig', lft, [1, 0, .3], ['folds'])
    # infra-colic, phrenico-colic, pararectal, umbilical folds
    tc_mid = cl[(b_rf + b_lf) // 2]
    lm('infraR', (icj + rootM[len(rootM) // 3]) / 2 + [-10, -25, 30], [0, -1, 0], ['spaces'])
    lm('infraL', np.array([desc_x - 30, gut[:, 1].min() + 10, z_umb + 20]), [0, -1, 0], ['spaces'])
    lfp = cl[b_lf]
    TB.raw('phrenicocolic', smooth_path(np.vstack([lfp + [6, 0, 12], lfp + [16, 6, 35]]), 6), '#cdb4db', 2.4, 'fold', 'fold', .5, ['folds'])
    bl = M['bladder'].vertices; apexB = bl[np.argmin(bl[:, 1] - bl[:, 2] * .5)]
    for k, pts in (('fMedUmb', [apexB, umb]),):
        P_ = np.array([wall_in(XM, z) + [0, 3, 0] for z in np.linspace(apexB[2] + 10, umb[2], 10) if wall_in(XM, z) is not None])
        TB.raw(k, smooth_path(P_, 6), '#d8c3a5', 3.0, 'awall', 'fold', .5, ['wall'])
    for s_, sg in (('R', -1), ('L', 1)):
        P_ = np.array([wall_in(XM + sg * (25 + (z - umb[2]) * -.25), z) + [0, 3, 0] for z in np.linspace(umb[2] - 95, umb[2], 10) if wall_in(XM + sg * (25 + (z - umb[2]) * -.25), z) is not None])
        TB.raw(f'fMedial{s_}', smooth_path(P_, 6), '#e9c46a', 2.6, 'awall', 'fold', .5, ['wall'])
        P_ = np.array([wall_in(XM + sg * (60 + (z - umb[2]) * -.35), z) + [0, 3, 0] for z in np.linspace(umb[2] - 110, umb[2] - 20, 10) if wall_in(XM + sg * (60 + (z - umb[2]) * -.35), z) is not None])
        TB.raw(f'fLateral{s_}', smooth_path(P_, 6), '#e63946', 2.4, 'awall', 'fold', .5, ['wall'])
    lm('fossaSV', wall_in(XM + 14, umb[2] - 70) + [0, 4, 0], [0, 1, 0], ['wall'])

    # ---------------- section-এর রেখা (P-র সীমানা)
    SEC = {}
    kR = M['kidR'].vertices.mean(0)
    planes = dict(sagL=('x', foramen[0] + 30), sagR=('x', kR[0]), traF=('z', foramen[2]), traB=('z', float(np.mean(LV.BZ['L3']))))
    LSd2 = ndi.binary_dilation(LS, ST, iterations=2)
    for key, (ax, val) in planes.items():
        a = 0 if ax == 'x' else 2; i0 = int(ix([val, 0, val])[a])
        sl_ = (lambda A3: A3[i0]) if a == 0 else (lambda A3: A3[:, :, i0])
        P2, IN2, RE2, X2, O2 = sl_(P), sl_(INTRA), sl_(RETRO), sl_(X), sl_(ORG)
        bad2 = ndi.binary_dilation(X2 | RE2, iterations=1)
        masks = [(P2 | IN2, None)]                                              # parietal + সব মোড়ানো organ-এর বাইরের সীমা
        for oid in np.unique(O2[IN2]):
            masks.append((O2 == oid, bad2))                                     # প্রতিটা intra-peritoneal organ (visceral layer)
        segs = []
        for Mk, bad in masks:
            cnt = find_contours(np.pad(ndi.binary_closing(Mk, iterations=1).astype(float), 1), .5)
            for c in cnt:
                c = c - 1
                if len(c) < 8: continue
                if a == 0:
                    Q = np.c_[np.full(len(c), val), lo[1] + c[:, 0] * PIT, lo[2] + c[:, 1] * PIT]; off = np.array([-1.4, 0, 0])
                else:
                    Q = np.c_[lo[0] + c[:, 0] * PIT, lo[1] + c[:, 1] * PIT, np.full(len(c), val)]; off = np.array([0, 0, 1.4])
                if np.linalg.norm(np.diff(Q, axis=0), axis=1).sum() < 16: continue
                Q = resample(Q, 2.5)
                for _ in range(2):
                    Q[1:-1] = (Q[:-2] + 2 * Q[1:-1] + Q[2:]) / 4
                qi = ix(Q); lsf = LSd2[qi[:, 0], qi[:, 1], qi[:, 2]].astype(int)
                if bad is not None:
                    q2 = qi[:, [1, 2]] if a == 0 else qi[:, [0, 1]]
                    lsf[bad[q2[:, 0], q2[:, 1]]] = -1                            # bare: আঁকা হবে না
                start = 0
                for i_ in range(1, len(Q) + 1):
                    if i_ == len(Q) or lsf[i_] != lsf[start]:
                        if i_ - start >= 3 and lsf[start] >= 0:
                            segs.append((Q[start:min(i_ + 1, len(Q))] + off, bool(lsf[start])))
                        start = i_
        segs.sort(key=lambda s: -len(s[0]))
        for j_, (Q, isL) in enumerate(segs[:260]):
            lay['tubes'].append(dict(key='trL' if isL else 'trG', layer='tr_' + key, group='trace', col='#9d4edd' if isL else '#e63946', r=1.0,
                                     pts=F.tf(Q).round(2).tolist(), grow=3.5))
        SEC[key] = dict(ax=ax, val=float(val), n=len(segs))
    print('sections', {k: v['n'] for k, v in SEC.items()})

    # ---------------- context (দেয়াল)
    CTX = dict(dia=('muscle', 'wall'), recR=('muscle', 'awall'), recL=('muscle', 'awall'), sacrum=('bone2', 'bone'), hipR=('bone2', 'bone'), hipL=('bone2', 'bone'))
    for k, (g_, lyr) in CTX.items():
        add_ctx(lay, F, k, M[k], g_, lyr, 3000 if k != 'dia' else 8000, key={'recR': 'rectus', 'recL': 'rectus', 'hipR': 'hip', 'hipL': 'hip'}.get(k, k))
    for k_, x in LV.vert.items():
        if k_ in ('T11', 'T12', 'L1', 'L2', 'L3', 'L4', 'L5'):
            add_ctx(lay, F, 'v' + k_, x, 'bone2', 'bone', 1200, key='vert')
    meas['planes'] = {k: dict(ax=v['ax'], o=round(float(F.tf(np.array([v['val'], 0, v['val']]))[0 if v['ax'] == 'x' else 1]), 1)) for k, v in SEC.items()}
    meas['c'] = dict(ls=F.tf(SPC.get('ls', foramen)).round(1).tolist(), foramen=F.tf(foramen).round(1).tolist(), mor=F.tf(SPC.get('mor', foramen)).round(1).tolist(),
                     pelv=F.tf(SPC.get('rvp', anus + [0, 0, 80])).round(1).tolist(), umb=F.tf(umb).round(1).tolist(), st=F.tf(v.mean(0)).round(1).tolist())
    write_js(os.path.join(OUT, 'core.js'), 'window.DATA', dict(scale=0.02, meshes=meshes, lm=LM, meas=meas))
    write_js(os.path.join(OUT, 'layers.js'), 'window.LAYERS', lay)
    print('মাপ:', json.dumps({k: v for k, v in meas.items() if k not in ('c',)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
