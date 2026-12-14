"""Hip joint পেজ (Datta, Superior & Inferior Extremities, পৃ. ২২৫–২৩২)।
হাড় দুটো (hip bone আর femur) তাদের নিজের পেজের মাপা মেশ থেকে নেওয়া (bones/hipbone, bones/femur-এর data/core.js),
তাই muscle-এর এলাকা, অংশ আর landmark একই থাকে। স্ক্যানে যা নেই (cartilage, labrum, transverse ligament,
ligament of head, Haversian fat, capsule, Y-ligament, pubo-femoral, ischio-femoral, zona orbicularis, synovial membrane,
thigh-এর artery ও nerve) সব মাপা বিন্দু থেকে স্কিম্যাটিক।
ব্যবহার: python pipeline/hipjoint.py
"""
import os, sys, json, base64
import numpy as np
import trimesh
from scipy.spatial import cKDTree, ConvexHull

import limb
import lowerlimb as LL
from limb import unit, LAT, MED, ANT, POST, UP, DOWN
from common import load, Frame, decimate, pack, write_js
from vessels import centreline, oriented, smooth_path, Tubes, aorta_tube

ROOT = limb.ROOT
OUT = 'hipjoint'
FOFF_R, FOFF_P = 40, 10          # femur-এর REG আর PARTS-এর নম্বর এতটা সরিয়ে (hip bone-এর সাথে না মেলে)


# ---------------------------------------------------------------- হাড়ের পেজ থেকে মেশ পড়া
def read_core(b):
    s = open(os.path.join(ROOT, b, 'data', 'core.js')).read()
    d = json.loads(s[s.index('=') + 1:].rstrip().rstrip(';'))
    m = d['meshes'][0]
    q = np.frombuffer(base64.b64decode(m['v']), np.int16).reshape(-1, 3).astype(float) * d['scale']
    f = np.frombuffer(base64.b64decode(m['f']), np.uint16).reshape(-1, 3).astype(np.int64)
    r = np.frombuffer(base64.b64decode(m['r']), np.uint8).copy()
    p = np.frombuffer(base64.b64decode(m['p']), np.uint8).copy()
    C0 = load(LL.LB[b][0]).bounds.mean(0)
    w = lambda x: np.stack([x[..., 0] + C0[0], C0[1] - x[..., 2], x[..., 1] + C0[2]], -1)
    wd = lambda x: np.stack([x[..., 0], -x[..., 2], x[..., 1]], -1)
    lm = {l['id']: (w(np.array(l['p'])), wd(np.array(l['n']))) for l in d['lm']}
    return w(q), f, r, p, lm


# ---------------------------------------------------------------- ছোট জ্যামিতি টুল
def loft(rings, closed_ring=True, caps=True):
    """rings: (n, k, 3) — প্রতিটা ring-এ k বিন্দু (বহুভুজ)। নল + দুই মুখে ঢাকনা → বন্ধ মেশ"""
    R = np.asarray(rings, float); n, k, _ = R.shape
    V = R.reshape(-1, 3); F = []
    kk = k if closed_ring else k - 1
    for i in range(n - 1):
        for j in range(kk):
            a, b = i * k + j, i * k + (j + 1) % k
            c, d = a + k, b + k
            F += [[a, b, d], [a, d, c]]
    if caps:
        c0 = len(V); V = np.vstack([V, R[0].mean(0), R[-1].mean(0)])
        for j in range(k):
            F.append([c0, (j + 1) % k, j])
            F.append([c0 + 1, (n - 1) * k + j, (n - 1) * k + (j + 1) % k])
    m = trimesh.Trimesh(V, np.array(F), process=False)
    if m.volume < 0:
        m.invert()
    return m


def ribbon(P, N, w, th):
    """পথ P বরাবর চ্যাপ্টা ফিতা: N = পুরুত্বের দিক, w = প্রস্থ, th = পুরুত্ব (প্রতি বিন্দুতে)"""
    P = np.asarray(P, float); N = np.asarray(N, float)
    w = np.broadcast_to(np.asarray(w, float), (len(P),)); th = np.broadcast_to(np.asarray(th, float), (len(P),))
    T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9
    S = np.cross(T, N); S /= np.linalg.norm(S, axis=1)[:, None] + 1e-9
    Nn = np.cross(S, T)
    rings = [[P[i] - S[i] * w[i] / 2 - Nn[i] * th[i] / 2, P[i] + S[i] * w[i] / 2 - Nn[i] * th[i] / 2,
              P[i] + S[i] * w[i] / 2 + Nn[i] * th[i] / 2, P[i] - S[i] * w[i] / 2 + Nn[i] * th[i] / 2] for i in range(len(P))]
    return loft(rings)


def extrude_patch(V, F, Nv, sel_faces, thick, base=.15):
    """হাড়ের তলের একটা অংশ (sel_faces) বাইরে ঠেলে পুরু খোলস (cartilage)। thick = প্রতি vertex-এর পুরুত্ব"""
    Fp = F[sel_faces]
    ids = np.unique(Fp); mp = -np.ones(len(V), int); mp[ids] = np.arange(len(ids))
    vb = V[ids] + Nv[ids] * base; vt = V[ids] + Nv[ids] * (base + thick[ids])[:, None]
    n = len(ids); f = mp[Fp]
    faces = [f, f[:, ::-1] + n]
    e = np.sort(np.vstack([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]), 1)
    eo = np.vstack([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]])
    u, inv, cnt = np.unique(e, axis=0, return_inverse=True, return_counts=True)
    bnd = eo[cnt[inv.ravel()] == 1]
    side = [[a + n, b + n, b] for a, b in bnd] + [[a + n, b, a] for a, b in bnd]
    m = trimesh.Trimesh(np.vstack([vt, vb]), np.vstack(faces + [np.array(side)]), process=False)
    return m


def big_component(m):
    parts = m.split(only_watertight=False)
    return max(parts, key=lambda x: len(x.faces)) if len(parts) else m


def rot(v, ax, ang):
    ax = unit(ax); v = np.asarray(v, float)
    return v * np.cos(ang) + np.cross(ax, v) * np.sin(ang) + np.outer(v @ ax, ax) * (1 - np.cos(ang)) if v.ndim == 2 else \
        v * np.cos(ang) + np.cross(ax, v) * np.sin(ang) + ax * (ax @ v) * (1 - np.cos(ang))


# ================================================================ main
def main():
    np.random.seed(0)
    vH, fH, rH, pH, lmH = read_core('hipbone')
    vF, fF, rF, pF, lmF = read_core('femur')
    nH = trimesh.Trimesh(vH, fH, process=False).vertex_normals
    nF = trimesh.Trimesh(vF, fF, process=False).vertex_normals
    P = lambda d, k: d[k][0]
    # femur-এর head: গোলক ফিট (head অংশ = p 1)
    C, R = LL.sphere_fit(vF[pF == 1])
    F = Frame(C)
    meta = dict(headR=round(R, 1))
    print('head centre', C.round(1), 'R', round(R, 1))
    # neck-এর অক্ষ: intertrochanteric line আর crest-এর মাঝখান → head-এর কেন্দ্র
    # neck-এর অক্ষ: head-এর কেন্দ্র থেকে neck-এর প্রস্থচ্ছেদের কেন্দ্রগুলো (s = −৫ … −২৫ মিমি) বরাবর, কয়েকবার মিলিয়ে
    u = unit(C - vF[pF == 2].mean(0))
    for _ in range(5):
        cs = []
        for s0 in np.arange(-25, -4, 2.5):
            sel = np.abs((vF - C) @ u - s0) < 1.5
            if sel.sum() > 20:
                cs.append(vF[sel].mean(0))
        cs = np.array(cs)
        u = unit(-np.linalg.lstsq(((cs - C) @ np.eye(3)).reshape(-1, 3)[:, :1] * 0 + 1, (C - cs).sum(0)[None] / len(cs), rcond=None)[0][0]) if False else unit(C - cs.mean(0))
    Q2 = C - u * 50
    shaft = unit(vF[pF == 5].mean(0) - vF[pF >= 6].mean(0)) if (pF >= 6).any() else UP
    meta['neckShaft'] = round(float(np.degrees(np.arccos(np.clip(u @ -shaft, -1, 1)))), 0)
    e1 = unit(ANT - (ANT @ u) * u); e2 = np.cross(u, e1)
    psi_of = lambda X: np.arctan2((X - C) @ e2, (X - C) @ e1)
    psi_dir = lambda d: float(np.arctan2(unit(d) @ e2, unit(d) @ e1))
    s_of = lambda X: (X - C) @ u
    rad_of = lambda X: np.linalg.norm((X - C) - np.outer((X - C) @ u, u) if np.ndim(X) == 2 else (X - C) - ((X - C) @ u) * u, axis=-1)
    cyl = lambda s, ps, r: C + np.outer(s, u) + np.outer(r * np.cos(ps), e1) + np.outer(r * np.sin(ps), e2) if np.ndim(s) else \
        C + s * u + r * (np.cos(ps) * e1 + np.sin(ps) * e2)

    # ---------------- acetabulum: অক্ষ, কিনারা (margin), notch
    acet = pH == 4
    A_ = vH[acet]
    a = unit(A_.mean(0) - C)                 # C থেকে fossa-র গভীরে
    f1 = unit(np.cross(a, UP)); f2 = np.cross(a, f1)
    X = A_ - C
    th = np.degrees(np.arccos(np.clip(unit_rows(X) @ a, -1, 1)))
    ph = np.arctan2(X @ f2, X @ f1)
    rr = np.linalg.norm(X, axis=1)
    NS = 96
    phs = np.linspace(-np.pi, np.pi, NS, endpoint=False)
    rim, rimth = [], []
    for p0 in phs:
        d = np.angle(np.exp(1j * (ph - p0)))
        sel = (np.abs(d) < np.pi / NS * 1.6) & (rr < R + 14)
        if sel.sum() == 0:
            rim.append(None); rimth.append(np.nan); continue
        i = np.argmax(th[sel]); rim.append(A_[sel][i]); rimth.append(th[sel][i])
    rimth = np.array(rimth)
    ok = ~np.isnan(rimth)
    rimth[~ok] = np.interp(np.where(~ok)[0], np.where(ok)[0], rimth[ok], period=NS)
    rimth = np.convolve(np.r_[rimth[-2:], rimth, rimth[:2]], np.ones(5) / 5, 'valid')
    rimr = np.array([np.linalg.norm(q - C) if q is not None else np.nan for q in rim])
    okr = ~np.isnan(rimr); rimr[~okr] = np.interp(np.where(~okr)[0], np.where(okr)[0], rimr[okr], period=NS)
    rimr = np.convolve(np.r_[rimr[-3:], rimr, rimr[:3]], np.ones(7) / 7, 'valid')
    sph = lambda thd, p0, r_: C + r_ * (np.cos(np.radians(thd)) * a + np.sin(np.radians(thd)) * (np.cos(p0) * f1 + np.sin(p0) * f2))
    # notch: কিনারা যেখানে সবচেয়ে নিচু (θ কম) সেই টানা অংশ
    base_th = np.median(rimth)
    i0 = int(np.argmin(rimth))
    lo = hi = i0
    while rimth[(lo - 1) % NS] < base_th - 9 and (i0 - lo) < NS // 4:
        lo -= 1
    while rimth[(hi + 1) % NS] < base_th - 9 and (hi - i0) < NS // 4:
        hi += 1
    lo -= 1; hi += 1
    th_lab = base_th
    meta['acetV'] = unit(F.tf_dir(-a) + F.tf_dir(DOWN) * .15).round(3).tolist()
    meta['notchDeg'] = round(float(np.degrees((hi - lo) * 2 * np.pi / NS)), 0)
    meta['acetDepthDeg'] = round(float(base_th), 0)
    rimP = np.array([sph(rimth[i], phs[i], rimr[i]) for i in range(NS)])
    A_end, B_end = sph(rimth[lo % NS], phs[lo % NS], rimr[lo % NS]), sph(rimth[hi % NS], phs[hi % NS], rimr[hi % NS])

    lay = dict(meshes=[], tubes=[], spheres=[], anchors={})
    LM = []
    TB = Tubes(lay, F, LM)
    _p = TB.path
    TB.path = lambda key, P, col, r, layer='artery', group='artery', mk=None, show=None, step=9.0: _p(key, P, col, r, layer, group, mk, show, step)

    def addm(key, m, group, layer, nf=None):
        v_, f_ = (m.vertices, m.faces) if nf is None or len(m.faces) <= nf else decimate(m, nf)
        if nf is not None and m.is_watertight and len(m.faces) > nf:      # কমানোর পর ফুটো হলে (কাটা মুখ ভুল ঢাকে) পুরোটাই রাখি
            t_ = trimesh.Trimesh(v_, f_, process=True)
            if not t_.is_watertight:
                v_, f_ = (m.vertices, m.faces) if len(m.vertices) < 60000 else decimate(m, 2 * nf)
        e = pack(F, key, group, v_, f_, key=key); e['layer'] = layer; lay['meshes'].append(e)
        lay['anchors'][key] = F.tf(np.asarray(v_).mean(0)).round(2).tolist()

    def lm(id_, q, n):
        LM.append(dict(id=id_, p=F.tf(q).round(2).tolist(), n=unit(F.tf_dir(n)).round(3).tolist()))

    # ---------------- cartilage (দুই হাড়ের ফাঁকের অর্ধেকের বেশি নয়; head-এ মাঝে পুরু, acetabulum-এ postero-superior-এ পুরু)
    gapF, _ = cKDTree(vH).query(vF); gapH, _ = cKDTree(vF).query(vH)
    selF = np.where(((rF[fF] == 8) & (pF[fF] == 1)).all(1))[0]
    dF = unit_rows(vF - C)
    tF = np.clip((0.9 + 1.8 * np.clip(dF @ a, 0, 1)), 0, None)
    tF = np.minimum(tF, np.maximum(.35, gapF * .5 - .25))
    cartF = extrude_patch(vF, fF, nF, selF, tF)
    lunate_v = (rH == 8) & (pH == 4) & (np.linalg.norm(vH - C, axis=1) < R + gapH.min() + 6) & (gapH < 7)
    selH = np.where(lunate_v[fH].all(1))[0]
    ps_ = unit(POST + UP)
    tH = 0.9 + 1.5 * np.clip(unit_rows(vH - C) @ ps_, 0, 1)
    tH = np.minimum(tH, np.maximum(.35, gapH * .5 - .25))
    cartH = extrude_patch(vH, fH, nH, selH, tH)
    meta['gap'] = round(float(np.median(gapF[pF == 1][gapF[pF == 1] < 12])), 1)

    # ---------------- acetabular labrum (ত্রিকোণ প্রস্থচ্ছেদ, notch বাদে) আর transverse acetabular ligament
    rings = []
    order = [(hi + j) % NS for j in range(NS - (hi - lo) + 1)]
    for i in order:
        t0, p0, r0 = rimth[i], phs[i], rimr[i]
        rings.append([sph(t0 - 2.5, p0, r0 - .6), sph(t0 + 3, p0, r0 + 3.8), sph(t0 + 12, p0, R + 1.6)])
    rings = np.array(rings)
    for _ in range(2):
        rings[1:-1] = (rings[:-2] + 2 * rings[1:-1] + rings[2:]) / 4
    lab = loft(rings, closed_ring=True)
    addm('labrum', lab, 'lab', 'lab')
    meta['labrumLen'] = round(float(np.sum(np.linalg.norm(np.diff(rings[:, 2], axis=0), axis=1))) / 10, 1)
    # TAL: notch-এর দুই প্রান্ত জুড়ে, একটু বাইরে উত্তল
    tal_c = np.array([A_end * (1 - s) + B_end * s for s in np.linspace(0, 1, 16)])
    bul = unit(((A_end + B_end) / 2) - C)
    tal_c = tal_c + np.outer(np.sin(np.linspace(0, np.pi, 16)), bul) * 2.0
    tal = ribbon(tal_c, unit_rows(tal_c - C), 5.5, 3.2)
    addm('tal', tal, 'lab', 'lab')
    # ---------------- ligament of the head: fovea → notch (ত্রিকোণ, গোড়া notch-এর দুই প্রান্তে)
    fov = P(lmF, 'fovea')
    mid = (A_end + B_end) / 2 + a * 2
    dfv, dmd = unit(fov - C), unit(mid - C)
    ang = np.arccos(np.clip(dfv @ dmd, -1, 1))
    ss = np.linspace(0, 1, 22)
    dirs = np.array([unit(np.sin((1 - s) * ang) * dfv + np.sin(s * ang) * dmd) if ang > 1e-3 else dfv for s in ss])
    rads = R + .8 + ss ** 1.5 * (np.linalg.norm(mid - C) - R - .8)
    LT = C + dirs * rads[:, None]
    lt = ribbon(LT, dirs, 3.5 + ss ** 2 * (np.linalg.norm(A_end - B_end) * .75), 2.2)
    addm('ligTeres', lt, 'lig', 'lig')
    meta['ligTeres'] = round(float(np.sum(np.linalg.norm(np.diff(LT, axis=0), axis=1))) / 10, 1)
    # ---------------- Haversian fat: acetabular fossa (non-articular মেঝে) আর head-এর মাঝের ফাঁক
    fos = acet & ~lunate_v & (np.linalg.norm(vH - C, axis=1) > R + 4) & (np.degrees(np.arccos(np.clip(unit_rows(vH - C) @ a, -1, 1))) < base_th - 14)
    fp = vH[fos]
    dd = np.linalg.norm(fp - C, axis=1)
    keep = dd > R + 2.6
    if keep.sum() > 10:
        proj = C + unit_rows(fp[keep] - C) * (R + 1.8)
        pts = np.vstack([fp[keep] - unit_rows(fp[keep] - C) * .4, proj])
        hull = ConvexHull(pts)
        fat = trimesh.Trimesh(pts, hull.simplices, process=True); fat.fix_normals()
        addm('fat', fat, 'fat', 'fat')
        meta['fatMl'] = round(float(fat.volume) / 1000, 1)

    # ---------------- capsule: neck-এর অক্ষ ঘিরে (s, ψ) গ্রিড
    NPS, NT = 72, 26
    psis = np.linspace(-np.pi, np.pi, NPS, endpoint=False)
    # femur/head/labrum-এর অক্ষ থেকে সর্বোচ্চ দূরত্ব, (s, ψ) খোপে
    src = np.vstack([vF[(pF <= 3) | ((vF - C) @ u > -60)], rings.reshape(-1, 3), cartF.vertices])
    S_ = s_of(src); Rr = rad_of(src); Ps = psi_of(src)
    sb = np.arange(-80, R + 20, 2.0)
    prof = np.zeros((len(sb), NPS))
    si = np.clip(np.searchsorted(sb, S_) - 1, 0, len(sb) - 1); pi_ = ((Ps + np.pi) / (2 * np.pi) * NPS).astype(int) % NPS
    np.maximum.at(prof, (si, pi_), Rr)
    for _ in range(2):
        prof = np.maximum(prof, (np.roll(prof, 1, 1) + np.roll(prof, -1, 1)) / 2 * .97)
    Rf = lambda s, ps: prof[np.clip(np.searchsorted(sb, s) - 1, 0, len(sb) - 1), ((ps + np.pi) / (2 * np.pi) * NPS).astype(int) % NPS]
    # femur-এ attachment: সামনে intertrochanteric line, পেছনে crest-এর ১ সেমি ভেতরে
    s_front = s_of(P(lmF, 'itLine')); s_back = s_of(P(lmF, 'itCrest')) + 15
    s_att = s_back + (s_front - s_back) * (1 + np.cos(psis)) / 2
    # hip bone-এ attachment: labrum-এর ৫–৬ মিমি বাইরে, notch-এ transverse ligament-এর ওপর
    prox = []
    for i in range(NS):
        if lo < i < hi or lo < i - NS < hi or lo < i + NS < hi:
            s_ = (i - lo) / (hi - lo); q = A_end * (1 - s_) + B_end * s_ + bul * (2 + 3.2) + np.sin(np.pi * s_) * bul * 2
        else:
            q = sph(rimth[i] + 7.5, phs[i], rimr[i] + 2.0)
        prox.append(q)
    prox = np.array(prox)
    pps = psi_of(prox); order_p = np.argsort(pps)
    pp_s, pp_r, pp_ps = s_of(prox)[order_p], rad_of(prox)[order_p], pps[order_p]
    ext_ps = np.r_[pp_ps - 2 * np.pi, pp_ps, pp_ps + 2 * np.pi]
    s_prox = np.interp(psis, ext_ps, np.tile(pp_s, 3)); r_prox = np.interp(psis, ext_ps, np.tile(pp_r, 3))
    tt = np.linspace(0, 1, NT)
    G_s = np.zeros((NT, NPS)); G_r = np.zeros((NT, NPS))
    r0s = np.array([Rf(np.array([s_att[j]]), np.array([psis[j]]))[0] for j in range(NPS)])
    r0s = np.array([np.median(np.take(r0s, range(j - 3, j + 4), mode='wrap')) for j in range(NPS)])
    for _ in range(3):
        r0s = (np.roll(r0s, 1) + 2 * r0s + np.roll(r0s, -1)) / 4
    for j, ps in enumerate(psis):
        s0 = s_att[j]; r0 = r0s[j] + 1.2
        s1, r1 = s_prox[j], r_prox[j]
        sl = s0 + (s1 - s0) * tt
        rl = r0 + (r1 - r0) * tt
        req = Rf(sl, np.full(NT, ps)) + 2.6
        r_ = np.maximum(rl, req)
        G_s[:, j] = sl; G_r[:, j] = r_
    for _ in range(6):                     # মসৃণ, তবু ভেতরের জিনিসের বাইরে
        G_r[1:-1] = (G_r[:-2] + 2 * G_r[1:-1] + G_r[2:]) / 4
        G_r[1:-1] = (np.roll(G_r[1:-1], 1, 1) + 2 * G_r[1:-1] + np.roll(G_r[1:-1], -1, 1)) / 4
        for i in range(1, NT - 1):
            G_r[i] = np.maximum(G_r[i], Rf(G_s[i], psis) + 2.4)
    OUTg = np.stack([cyl(G_s[i], psis, G_r[i]) for i in range(NT)])             # (NT, NPS, 3)
    THK = 2.4
    INg = np.stack([cyl(G_s[i], psis, G_r[i] - THK) for i in range(NT)])
    SYNo = np.stack([cyl(G_s[i], psis, G_r[i] - THK - .05) for i in range(NT)])
    SYNi = np.stack([cyl(G_s[i], psis, G_r[i] - THK - .75) for i in range(NT)])

    def shell(O, I):
        n_, k = O.shape[:2]; V = np.vstack([O.reshape(-1, 3), I.reshape(-1, 3)]); Fc = []
        off = n_ * k
        for i in range(n_ - 1):
            for j in range(k):
                a_, b_ = i * k + j, i * k + (j + 1) % k
                Fc += [[a_, b_, b_ + k], [a_, b_ + k, a_ + k], [off + a_, off + b_ + k, off + b_], [off + a_, off + a_ + k, off + b_ + k]]
        for i in (0, n_ - 1):
            for j in range(k):
                a_, b_ = i * k + j, i * k + (j + 1) % k
                Fc += [[a_, off + b_, b_], [a_, off + a_, off + b_]] if i == 0 else [[a_, b_, off + b_], [a_, off + b_, off + a_]]
        m = trimesh.Trimesh(V, np.array(Fc), process=False)
        if m.volume < 0:
            m.invert()
        return m
    # ---- capsule-এর আসল আকার: voxel জগতে জোড়ার ভেতরের জিনিস (head, attachment-এর ওপরের neck, cartilage, labrum, TAL)
    #      ৬ মিমি closing করে খাঁজ ভরানো, তার থেকে ১.০–৩.৪ মিমি দূরের খোলস; হাড়ের ভেতরে আর socket-এর মুখের ভেতরে বাদ
    from scipy import ndimage as ndi
    from skimage import measure
    PIT = .7; HB = 72
    lo_ = C - HB; dims = (np.ones(3) * 2 * HB / PIT).astype(int)
    def rast(m, fill=True, n=None):
        pts, _ = trimesh.sample.sample_surface_even(m, n or int(m.area / (PIT * PIT / 9)) + 1000) if False else trimesh.sample.sample_surface(m, n or int(m.area / (PIT * PIT / 6)) + 1000, seed=0)
        pts = np.vstack([pts, m.vertices])
        ijk = np.floor((pts - lo_) / PIT).astype(int); ok_ = ((ijk >= 0) & (ijk < dims)).all(1); ijk = ijk[ok_]
        g = np.zeros(dims, bool); g[ijk[:, 0], ijk[:, 1], ijk[:, 2]] = True
        g = ndi.binary_dilation(g, iterations=1)
        if fill:
            for z in range(dims[2]):
                g[:, :, z] = ndi.binary_fill_holes(g[:, :, z])
        return g
    mF = trimesh.Trimesh(vF, fF, process=False); mH = trimesh.Trimesh(vH, fH, process=False)
    gF = rast(mF); gH = rast(mH)
    gi = np.indices(dims).reshape(3, -1).T * PIT + lo_ + PIT / 2
    sv = (gi - C) @ u; pv_ = np.arctan2((gi - C) @ e2, (gi - C) @ e1)
    satt_v = s_back + (s_front - s_back) * (1 + np.cos(pv_)) / 2
    above = (sv > satt_v).reshape(dims)
    J = (gF & above) | rast(lab) | rast(tal) | rast(cartF, False) | rast(cartH, False)
    J &= (np.linalg.norm(gi - C, axis=1) < 70).reshape(dims)
    dJ = ndi.distance_transform_edt(~J, sampling=PIT)
    Jc = ndi.distance_transform_edt(dJ <= 6.0, sampling=PIT) > 6.0           # closing (৬ মিমি)
    dC = ndi.distance_transform_edt(~Jc, sampling=PIT)
    # socket-এর মুখের ভেতরে (কিনারার θ-এর চেয়ে কম কোণ) খোলস নয়
    Xg = gi - C; thg = np.degrees(np.arccos(np.clip(unit_rows(Xg) @ a, -1, 1)))
    phg = np.arctan2(Xg @ f2, Xg @ f1)
    rimth_g = np.interp(phg, np.r_[phs - 2 * np.pi, phs, phs + 2 * np.pi], np.tile(rimth, 3))
    sock = ((thg < rimth_g + 1.0) & (np.linalg.norm(Xg, axis=1) < R + 16)).reshape(dims)
    bad = ndi.binary_dilation(gH, iterations=1) | gF | sock | ~(np.linalg.norm(gi - C, axis=1) < 68).reshape(dims)
    print("vox", gF.sum(), gH.sum(), J.sum(), Jc.sum(), sock.sum(), bad.sum(), ((dC > 1) & (dC < 3.4) & ~bad).sum(), dims)
    def shell_mesh(d0, d1, sig=.9):
        fld = np.minimum(dC - d0, d1 - dC)
        fld[bad] = -1.5
        fld = ndi.gaussian_filter(fld, sig)
        vv, ff, _, _ = measure.marching_cubes(fld, 0, spacing=(PIT,) * 3)
        m = trimesh.Trimesh(vv + lo_, ff[:, ::-1], process=True)
        m = big_component(m)
        trimesh.smoothing.filter_taubin(m, iterations=8)
        if m.volume < 0:
            m.invert()
        return m
    cap = shell_mesh(1.0, 3.6)
    syn = shell_mesh(.2, 1.5, .55)
    # cartilage-এর নিরেট খোলস (কাটলে ঠিকমতো ঢাকনা হয়): হাড়ের গায়ে, দুই হাড়ের মাঝের ফাঁকের মাঝ-রেখা পর্যন্ত
    dFv = ndi.distance_transform_edt(~gF, sampling=PIT); dHv = ndi.distance_transform_edt(~gH, sampling=PIT)
    def cart_mesh(dA, dB, pmask, Vb, tmax):
        cand = ((dA > 0) & (dA < 3.4) & (dA < dB - .35)).ravel()
        idx = np.where(cand)[0]
        _, nn = cKDTree(Vb).query(gi[idx])
        keep = pmask[nn] & (dA.ravel()[idx] < tmax(gi[idx]))
        fld = np.full(dims[0] * dims[1] * dims[2], -1.0); fld[idx[keep]] = 1.0
        fld = ndi.gaussian_filter(fld.reshape(dims), .7)
        vv, ff, _, _ = measure.marching_cubes(fld, 0, spacing=(PIT,) * 3)
        m = trimesh.Trimesh(vv + lo_, ff[:, ::-1], process=True)
        m = big_component(m); trimesh.smoothing.filter_taubin(m, iterations=6)
        if m.volume < 0:
            m.invert()
        return m
    cartF = cart_mesh(dFv, dHv, (rF == 8) & (pF == 1), vF, lambda X: 1.1 + 1.8 * np.clip(unit_rows(X - C) @ a, 0, 1))
    cartH = cart_mesh(dHv, dFv, lunate_v, vH, lambda X: 1.1 + 1.5 * np.clip(unit_rows(X - C) @ ps_, 0, 1))
    print('cart', len(cartF.faces), cartF.is_watertight, cartF.euler_number, len(cartH.faces), cartH.is_watertight, cartH.euler_number, 'syn', len(syn.faces), syn.is_watertight, syn.euler_number)
    addm('cartF', cartF, 'hyal', 'cart', 9000); addm('cartH', cartH, 'hyal', 'cart', 6000)
    addm('capsule', cap, 'cap', 'cap', 14000); addm('synovial', syn, 'syn', 'syn', 9000)
    capn = cap.vertex_normals
    capR = np.linalg.norm((cap.vertices - C) - np.outer((cap.vertices - C) @ u, u), axis=1)
    outer = (np.einsum('ij,ij->i', capn, unit_rows((cap.vertices - C) - np.outer((cap.vertices - C) @ u, u))) > .2)
    capT = cKDTree(cap.vertices[outer]); capO, capON = cap.vertices[outer], capn[outer]
    meta['capArea'] = round(float(cap.area / 2) / 100, 1)
    meta['capArea'] = round(float(cap.area / 2) / 100, 1)
    # capsule-এর বাইরের তলের normal (ফিতাগুলো এর ওপর বসে)
    dT = np.gradient(OUTg, axis=0); dP = np.gradient(OUTg, axis=1)
    NO = np.cross(dP, dT); NO /= np.linalg.norm(NO, axis=2)[..., None] + 1e-9
    radial = OUTg - (C + np.einsum('ij,k->ijk', G_s, u))
    NO *= np.sign(np.einsum('ijk,ijk->ij', NO, radial))[..., None]

    def on_cap(t, ps, lift=2.5):
        t = np.clip(t, 0, 1) * (NT - 1); i = np.clip(np.floor(t).astype(int), 0, NT - 2); ft = t - i
        x = (np.asarray(ps) + np.pi) / (2 * np.pi) * NPS; j = np.floor(x).astype(int) % NPS; fj = x - np.floor(x); j2 = (j + 1) % NPS
        bil = lambda G: ((G[i, j] * (1 - fj)[..., None] + G[i, j2] * fj[..., None]) * (1 - ft)[..., None] + (G[i + 1, j] * (1 - fj)[..., None] + G[i + 1, j2] * fj[..., None]) * ft[..., None])
        q = bil(OUTg)
        _, ix = capT.query(q.reshape(-1, 3))
        n_ = capON[ix].reshape(q.shape)
        return capO[ix].reshape(q.shape) + n_ * lift, n_

    def cap_path(ctrl, n=40):
        """ctrl = [(t, ψ)]: ψ লাফ না দিয়ে (unwrap) সমান ভাগে"""
        c = np.array(ctrl, float); c[:, 1] = np.unwrap(c[:, 1])
        L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(c * [60, 25], axis=0), axis=1))]
        x = np.linspace(0, L[-1], n)
        tq = np.interp(x, L, c[:, 0]); pq = np.interp(x, L, c[:, 1])
        q, n_ = on_cap(tq, pq, 0)
        q = smooth_path(q, 4)[np.linspace(0, len(smooth_path(q, 4)) - 1, n).astype(int)] if len(q) > 3 else q
        _, ix = capT.query(q); n_ = unit_rows(np.array([capON[np.argsort(np.linalg.norm(capO - p_, axis=1))[:8]].mean(0) for p_ in q]))
        return q + n_ * 2.6, n_

    # ---------------- ligaments
    aiis = P(lmH, 'aiis'); aiis_n = lmH['aiis'][1]
    ps_ant_up = psi_dir(ANT + UP * .9 + LAT * .2)
    ps_ant_lo = psi_dir(ANT + DOWN * .55)
    ps_aiis = float(psi_of(aiis))
    def resample(Pp, step=1.0):
        L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Pp, axis=0), axis=1))]
        x = np.linspace(0, L[-1], max(2, int(L[-1] / step) + 1))
        return np.stack([np.interp(x, L, Pp[:, k]) for k in range(3)], 1)
    def band(path, w0, w1, th, mesh, mask):
        path = resample(np.asarray(path, float), 1.0)
        V = mesh.vertices; Nn = mesh.vertex_normals
        d, ix = cKDTree(path).query(V)
        w = w0 + (w1 - w0) * ix / (len(path) - 1)
        selv = (d < w / 2) & mask
        thick = th * np.clip(1 - (d / (w / 2)) ** 4, 0, 1) + .25
        fs = np.where(selv[mesh.faces].any(1) & mask[mesh.faces].all(1))[0]
        if len(fs) < 3:
            print('band empty', len(path), d.min().round(1))
            return None
        bm = extrude_patch(V, mesh.faces, Nn, fs, thick, base=.05)
        bm.merge_vertices(); trimesh.smoothing.filter_taubin(bm, iterations=12)
        return bm
    # capsule-এর বাইরের তলের ওপর সবচেয়ে ছোট পথ (geodesic): ligament-এর মাঝরেখা
    from scipy.sparse import coo_matrix as _coo
    from scipy.sparse.csgraph import dijkstra as _dij
    capm = cap
    outer_all = np.zeros(len(cap.vertices), bool); outer_all[np.where(outer)[0]] = True
    OV = np.where(outer_all)[0]
    Eg = cap.edges_unique
    Wg = np.linalg.norm(cap.vertices[Eg[:, 0]] - cap.vertices[Eg[:, 1]], axis=1) * np.where(outer_all[Eg].all(1), 1.0, 8.0)
    Gc = _coo((np.r_[Wg, Wg], (np.r_[Eg[:, 0], Eg[:, 1]], np.r_[Eg[:, 1], Eg[:, 0]])), shape=(len(cap.vertices),) * 2).tocsr()
    def geo(i0, i1):
        _, pr = _dij(Gc, indices=i0, return_predecessors=True)
        pth = [i1]
        while pth[-1] != i0 and pr[pth[-1]] >= 0:
            pth.append(pr[pth[-1]])
        Pp = resample(cap.vertices[pth[::-1]], 1.0)
        for _ in range(12):
            Pp[1:-1] = (Pp[:-2] + 2 * Pp[1:-1] + Pp[2:]) / 4
        _, ix = cKDTree(cap.vertices[OV]).query(Pp)
        Nn = unit_rows(np.array([capn[OV[np.argsort(np.linalg.norm(cap.vertices[OV] - q, axis=1))[:10]]].mean(0) for q in Pp]))
        return Pp, Nn
    nearO = lambda q: int(OV[np.argmin(np.linalg.norm(cap.vertices[OV] - q, axis=1))])
    dFc = cKDTree(vF).query(cap.vertices)[0]
    edge = OV[(dFc[OV] < 3.8) & (s_of(cap.vertices[OV]) < s_front + 14)]
    Xe = cap.vertices[edge] - C
    up_end = int(edge[np.argmax(Xe @ unit(UP * .8 + ANT + LAT * .45))])       # intertrochanteric line-এর উপরের tubercle
    lo_end = int(edge[np.argmax(Xe @ unit(DOWN * .9 + ANT + LAT * .15))])     # line-এর নিচের অংশ
    pf_end = int(edge[np.argmax(Xe @ unit(DOWN + MED * .25 + ANT * .45))])
    is_end = int(edge[np.argmax(Xe @ unit(UP + POST * .55 + LAT * .2))])
    aiis = P(lmH, 'aiis'); aiis_n = lmH['aiis'][1]
    top = nearO(aiis + DOWN * 8)
    # Y: stem AIIS থেকে capsule পর্যন্ত (hip bone-এর গায়ে), তারপর দুই band
    yl, yln = geo(top, up_end); ym, ymn = geo(top, lo_end)
    st0 = aiis + DOWN * 3
    hipmask = np.linalg.norm(vH - aiis, axis=1) < 45
    hp = np.linspace(st0, cap.vertices[top], 8)
    print('stem gap', np.linalg.norm(st0 - cap.vertices[top]).round(1), 'yl', len(yl), 'ym', len(ym))
    stem_line = np.vstack([hp, yl[:max(3, len(yl) // 4)]])
    stem_m = trimesh.util.concatenate([x for x in (band(hp, 17, 16, 2.6, mH, hipmask), band(yl[:max(3, len(yl) // 3)], 17, 14, 2.6, capm, outer_all)) if x is not None])
    addm('ilfemStem', stem_m, 'caplig', 'caplig')
    addm('ilfemLat', band(yl[len(yl) // 4:], 13, 10, 2.3, capm, outer_all), 'caplig', 'caplig')
    addm('ilfemMed', band(ym[len(ym) // 4:], 13, 10, 2.3, capm, outer_all), 'caplig', 'caplig')
    meta['yStem'] = round(float(np.sum(np.linalg.norm(np.diff(yl, axis=0), axis=1))) / 10, 1)
    # pubo-femoral: ilio-pubic eminence (+ obturator crest) → capsule-এর নিচ-ভেতর, medial band-এর নিচে মেশে
    pf0 = nearO(P(lmH, 'ipEmin') + DOWN * 6)
    print('pf', pf0, pf_end, 'is', '?')
    pf, pfn = geo(pf0, pf_end)
    addm('pubofem', band(pf, 20, 9, 2.0, capm, outer_all), 'caplig', 'caplig')
    # ischio-femoral: acetabular margin-এর কাছে ischium → পেছন দিয়ে প্যাঁচিয়ে উপরে-বাইরে → greater trochanter-এর গোড়া / zona
    is0 = nearO(C + unit(POST + DOWN * .9 + MED * .2) * (R + 14))
    print('is', is0, is_end)
    isf, isfn = geo(is0, is_end)
    addm('ischfem', band(isf, 19, 9, 2.0, capm, outer_all), 'caplig', 'caplig')
    yl, ym, pf, isf = yl + yln * 3, ym + ymn * 3, pf + pfn * 3, isf + isfn * 3
    stem_line = stem_line + 0
    ps_ant_up = float(psi_of(cap.vertices[up_end])); ps_ant_lo = float(psi_of(cap.vertices[lo_end])); ps_pub = float(psi_of(cap.vertices[pf_end]))
    # zona orbicularis: neck সবচেয়ে সরু যেখানে, voxel capsule-এর ভেতরের তলের ঠিক ভেতরে আংটি
    cv_ = cap.vertices; cs_ = (cv_ - C) @ u; cps = np.arctan2((cv_ - C) @ e2, (cv_ - C) @ e1); crr = rad_of(cv_)
    nk = vF[pF <= 2]; nks = (nk - C) @ u
    s_z = min(np.arange(-30, -6, 1.0), key=lambda z: np.mean(rad_of(nk[np.abs(nks - z) < 1.5])) if (np.abs(nks - z) < 1.5).sum() > 10 else 99)
    zr = []
    for ps in psis:
        sel = (np.abs(cs_ - s_z) < 2.0) & (np.abs(np.angle(np.exp(1j * (cps - ps)))) < .12)
        if sel.sum():
            zr.append(cyl(s_z, ps, crr[sel].min() + .5))
    zr = smooth_path(np.array(zr + zr[:1]), 3)
    meta['zonaS'] = round(float(s_z), 0)
    TB.raw('zona', zr, '#bfae86', 1.2, 'cap', 'cap', caps=False)
    # ---------------- markers
    lm('labrum', rings[len(rings) // 2, 1], unit(rings[len(rings) // 2, 1] - C))
    lm('tal', tal_c[8] + bul * 3, bul)
    lm('ligTeres', LT[11], dirs[11])
    if 'fat' in lay['anchors']:
        q = fp[keep].mean(0); lm('fat', C + unit(q - C) * (R + 3), -unit(q - C))
    lm('fovea', fov, unit(fov - C))
    for k, t_, ps in (('capAnt', .5, 0.0), ('capPost', .5, np.pi), ('capInf', .55, psi_dir(DOWN))):
        q, n_ = on_cap(np.array(t_), np.array(ps), .2); lm(k, q, n_)
    lm('ilfemStem', stem_line[1], aiis_n)
    lm('ilfemLat', yl[len(yl) * 2 // 3], yln[len(yl) * 2 // 3]); lm('ilfemMed', ym[len(ym) * 2 // 3], ymn[len(ym) * 2 // 3])
    q, n_ = cap_path([(.42, (ps_ant_up + ps_ant_lo) / 2), (.42, (ps_ant_up + ps_ant_lo) / 2 + .01)], 2); lm('interStratum', q[0], n_[0])
    lm('pubofem', pf[len(pf) // 3], pfn[len(pf) // 3]); lm('ischfem', isf[len(isf) // 2], isfn[len(isf) // 2])
    q, n_ = cap_path([(.55, (ps_ant_lo + ps_pub) / 2 + .1), (.55, (ps_ant_lo + ps_pub) / 2 + .11)], 2); lm('psoasBursa', q[0], n_[0])
    q, n_ = cap_path([(.04, psi_dir(POST + DOWN * .9)), (.04, psi_dir(POST + DOWN * .9) + .01)], 2); lm('oeBursa', q[0], n_[0])
    lm('zona', zr[int(NPS * .75)], unit(zr[int(NPS * .75)] - C))
    q = SYNi[NT // 2, NPS // 2]; lm('synovial', q, unit(q - C))
    lm('cartF', cartF.vertices[np.argmax(unit_rows(cartF.vertices - C) @ unit(-a + UP * .3))], unit(-a + UP * .3))
    lm('cartH', cartH.vertices[np.argmax(unit_rows(cartH.vertices - C) @ unit(a + UP + POST * .6) - np.abs(np.linalg.norm(cartH.vertices - C, axis=1) - R - 3) * .05)], -unit(a + UP + POST * .6))
    for k in ('asis', 'aiis', 'ipEmin', 'ischTub', 'acetNotch', 'lunate', 'acet', 'obtGroove', 'gsn', 'spine', 'symph'):
        lm(k, *lmH[k])
    for k in ('head', 'neck', 'gt', 'trochFossa', 'lt', 'itLine', 'itCrest', 'quadTub'):
        lm('f_' + k, *lmF[k])

    # ---------------- muscles (স্ক্যান), joint-এর চারপাশে কাটা
    MK = ['psoas', 'iliacus', 'pect', 'rf', 'gmax', 'gmin', 'pir', 'oi', 'gsup', 'ginf', 'oe', 'qf']
    mus = {}
    for k in MK:
        for i, fm in enumerate(limb.M[k]):
            m = load(fm); mus[k] = m
            near = np.linalg.norm(m.vertices - C, axis=1) < 125
            kf = near[m.faces].all(1)
            if kf.sum() < 40:
                continue
            mm = trimesh.Trimesh(m.vertices, m.faces[kf], process=False); mm.remove_unreferenced_vertices()
            v_, f_ = decimate(mm, 2200 if k in ('gmax', 'gmed', 'am', 'psoas', 'iliacus') else 1300)
            e = pack(F, f'{k}{i}', 'muscle', v_, f_, key=k); e['layer'] = 'muscle'; lay['meshes'].append(e)
            lay['anchors'][k] = F.tf(mm.vertices.mean(0)).round(2).tolist()
    # context: sacrum, L5, বাঁ hip bone (pelvis সম্পূর্ণ দেখাতে)
    for k, fm, nf in (('sacrum', LL.SACRUM, 3000), ('l5', LL.L5, 1500), ('hipL', LL.LB['hipbone'][1], 5000)):
        m = load(fm); v_, f_ = decimate(m, nf); e = pack(F, k, 'ctx', v_, f_, key=k); e['layer'] = 'vert'; lay['meshes'].append(e)
        lay['anchors'][k] = F.tf(m.vertices.mean(0)).round(2).tolist()
    ing = load(LL.INGLIG); v_, f_ = decimate(ing, 800); e = pack(F, 'inglig', 'ctx', v_, f_, key='inglig'); e['layer'] = 'organ'; lay['meshes'].append(e)
    lay['anchors']['inglig'] = F.tf(ing.vertices.mean(0)).round(2).tolist()

    # ---------------- artery: aorta → CIA → EIA → femoral → profunda → circumflex; CIA → IIA → obturator, gluteal
    AC = dict(AO='#c62828', IL='#d00000', FEM='#e5383b', PF='#9d0208', LC='#f48c06', MC='#7209b7', OB='#3a86ff', SG='#2a9d8f', IG='#e76f51', RET='#b5179e')
    ao = load('FMA3784').vertices
    bif = ao[np.argmin(ao[:, 2])]
    acl_, ar_ = aorta_tube(ao, bif[2] + 30, half=35)
    TB.raw('aorta', acl_, AC['AO'], ar_, 'artery', 'artery', .5, None)
    lowp = acl_[np.argmin(acl_[:, 2])]
    cia, eia, iia = load('FMA14765'), load('FMA18806'), load('FMA18809')
    c0 = cia.vertices[np.argmax(cia.vertices[:, 2])]
    CIA = TB.path('aCIA', np.vstack([lowp, oriented(centreline(cia, c0), c0)]), AC['IL'], 4.0, mk=.5)
    e0 = eia.vertices[np.argmax(eia.vertices[:, 2])]
    EIA0 = oriented(centreline(eia, e0), e0)
    EIA = TB.path('aEIA', np.vstack([CIA[-1], EIA0]), AC['IL'], 3.6, mk=.5)
    ii0 = iia.vertices[np.argmax(iia.vertices[:, 2])]
    IIA0 = oriented(centreline(iia, ii0), ii0)
    IIA = TB.path('aIIA', np.vstack([CIA[-1], IIA0]), AC['IL'], 3.0, mk=.5)
    asis, symph = P(lmH, 'asis'), P(lmH, 'symph')
    mip = (asis + symph) / 2
    ing_v = ing.vertices
    mip = ing_v[np.argmin(np.linalg.norm(ing_v - mip, axis=1))] + DOWN * 2 + POST * 2
    psv = mus['psoas'].vertices; pev = mus['pect'].vertices
    sl = psv[np.abs(psv[:, 2] - C[2]) < 6]
    psT = sl[np.argmax(sl @ ANT)] if len(sl) else C + ANT * 30 + MED * 15
    fa1 = psT + ANT * 5
    fa2 = fa1 + DOWN * 45 + MED * 8 + ANT * 2
    fa3 = fa2 + DOWN * 55 + MED * 4 + POST * 6
    FEM = TB.path('aFem', np.vstack([EIA[-1], mip, fa1, fa2, fa3]), AC['FEM'], 3.4, mk=.35)
    FE = lambda z: FEM[np.argmin(np.abs(FEM[:, 2] - z))]
    pf0 = FE(mip[2] - 40)
    PF = TB.path('aProf', np.vstack([pf0, pf0 + LAT * 6 + POST * 10 + DOWN * 15, pf0 + LAT * 4 + POST * 22 + DOWN * 60, pf0 + POST * 26 + DOWN * 110]), AC['PF'], 2.8, mk=.6)
    PFs = lambda f: PF[int(f * (len(PF) - 1))]
    # lateral circumflex: profunda → বাইরে (sartorius আর rectus femoris-এর পেছনে) → ascending branch intertrochanteric line ধরে উপরে
    lc0 = PFs(.12)
    itl_lo, _ = on_cap(np.array(.02), np.array(ps_ant_lo), 3)
    itl_hi, _ = on_cap(np.array(.03), np.array(ps_ant_up), 3)
    mid_it, _ = on_cap(np.array(.15), np.array((ps_ant_up + ps_ant_lo) / 2), 3.5)
    LCF = TB.path('aLCF', np.vstack([lc0, lc0 + LAT * 18 + ANT * 6 + DOWN * 4, itl_lo + LAT * 6 + DOWN * 10]), AC['LC'], 2.0, mk=.5)
    TB.path('aLCFasc', np.vstack([LCF[-1], mid_it, itl_hi, P(lmF, 'gt') + ANT * 6]), AC['LC'], 1.4, mk=.5)
    TB.path('aLCFdesc', np.vstack([LCF[-1], LCF[-1] + LAT * 8 + DOWN * 40, LCF[-1] + LAT * 12 + DOWN * 85]), AC['LC'], 1.3, mk=.5)
    q_in, _ = on_cap(np.array(.42), np.array((ps_ant_up + ps_ant_lo) / 2), -THK - .6)      # intermediate stratum ফুঁড়ে capsule-এর ভেতরে
    TB.path('aLCFcap', np.vstack([mid_it, (mid_it + q_in) / 2 + ANT * 1.5, q_in]), AC['LC'], .8)
    # medial circumflex: profunda → ভেতরে-পেছনে (pectineus আর iliopsoas-এর মাঝে) → neck-এর নিচ দিয়ে পেছনে → trochanteric fossa
    mc0 = PFs(.05)
    tf_ = P(lmF, 'trochFossa')
    below, _ = on_cap(np.array(.15), np.array(psi_dir(DOWN + ANT * .3)), 6)
    behind, _ = on_cap(np.array(.12), np.array(psi_dir(POST + DOWN * .6)), 5)
    MCF = TB.path('aMCF', np.vstack([mc0, mc0 + MED * 10 + POST * 8 + UP * 2, below, behind, tf_ + POST * 4]), AC['MC'], 2.0, mk=.4)
    # retinacular: neck-এর ওপর synovial membrane-এর নিচে (capsule-এর ভেতরে); উপরের তিনটা head-এ ঢোকে = lateral epiphyseal
    hn = -R * .55                                       # head–neck জোড় (s)
    def on_neck(s, ps, lift=1.0):
        r_ = Rf(np.atleast_1d(s), np.atleast_1d(ps)) + lift
        return cyl(np.atleast_1d(s), np.atleast_1d(ps), r_)
    for j, dps in enumerate((-.35, 0, .35)):
        ps0 = psi_dir(UP + POST * .8) + dps
        s_line = np.linspace(s_back - 4, hn + 2, 12)
        pts = np.vstack([on_neck(s_line, np.full(12, ps0), 1.2)])
        TB.path(f'aRetS{j}', np.vstack([MCF[-1], pts, cyl(hn + 7, ps0, R * .82)]), AC['RET'], .7, mk=.7 if j == 1 else None)
    s_line = np.linspace(s_att[np.argmin(np.abs(np.angle(np.exp(1j * (psis - psi_dir(DOWN + MED * .3))))))] + 3, hn - 4, 10)
    psI = psi_dir(DOWN + POST * .3)
    TB.path('aRetI', np.vstack([MCF[np.argmin(np.linalg.norm(MCF - below, axis=1))], on_neck(s_line, np.full(10, psI), 1.2)]), AC['RET'], .7, mk=.6)
    # obturator: IIA → pelvic wall → obturator groove → canal → acetabular branch → notch (TAL-এর নিচ দিয়ে) → ligament of head বরাবর fovea (medial epiphyseal)
    og = P(lmH, 'obtGroove')
    ob1 = IIA[-1] + DOWN * 12 + ANT * 20 + LAT * 6
    ob2 = og + MED * 6 + UP * 2
    ob3 = og + LAT * 6 + DOWN * 6 + ANT * 4
    OBT = TB.path('aObt', np.vstack([IIA[-1], ob1, (ob1 + ob2) / 2 + LAT * 4, ob2, og + DOWN * 2, ob3]), AC['OB'], 1.8, mk=.4)
    nmid = (A_end + B_end) / 2
    notch_out = nmid + bul * 7 + (unit(nmid - C) * 0)
    ACB = TB.path('aAcet', np.vstack([OBT[-1], (OBT[-1] + notch_out) / 2 + DOWN * 3, notch_out, nmid - bul * 1.0]), AC['OB'], 1.0, mk=.5)
    TB.path('aLT', np.vstack([ACB[-1], LT[::-1][1:-1] + dirs[::-1][1:-1] * 1.4, fov + unit(fov - C) * .2]), AC['OB'], .6, mk=.5)
    # superior gluteal: IIA → greater sciatic notch, piriformis-এর উপরে → capsule-এর উপরে twig; inferior gluteal: piriformis-এর নিচে → পেছনে twig
    gsn = P(lmH, 'gsn')
    sacv = load(LL.SACRUM).vertices
    BV = np.vstack([vH, sacv]); BN = np.vstack([nH, trimesh.load(os.devnull, file_type='stl') if False else load(LL.SACRUM).vertex_normals]); BT = cKDTree(BV)
    def clear(P_, gap=4.0, keep_ends=True):
        Q = np.array(P_, float)
        for _ in range(6):
            _, ix = BT.query(Q); d_ = np.einsum('ij,ij->i', Q - BV[ix], BN[ix])
            push = d_ < gap
            if keep_ends:
                push[0] = push[-1] = False
            Q[push] += BN[ix[push]] * (gap - d_[push])[:, None]
            Q[1:-1] = (Q[:-2] + 2 * Q[1:-1] + Q[2:]) / 4 * .5 + Q[1:-1] * .5
        return Q
    piv = mus['pir'].vertices
    pir_n = piv[np.argmin(np.linalg.norm(piv - gsn, axis=1))]
    sq = sacv[np.argmin(np.linalg.norm(sacv - gsn, axis=1))]
    fcen = gsn + .35 * (sq - gsn)                          # greater sciatic foramen-এর মাঝখান
    acr = unit(POST + LAT * .6)
    glut = vH[np.argmin(np.linalg.norm(vH - (gsn + LAT * 35 + UP * 22 + POST * 5), axis=1))]
    glut = glut + nH[np.argmin(np.linalg.norm(vH - glut, axis=1))] * 8
    cap_top, _ = on_cap(np.array(.75), np.array(psi_dir(UP + LAT * .2)), 3)
    sgP = clear(smooth_path(np.vstack([IIA[-1], fcen + UP * 7 - acr * 12, fcen + UP * 7, fcen + UP * 9 + acr * 12, glut]), 4))
    SG = TB.path('aSG', sgP, AC['SG'], 2.0, mk=.55)
    TB.path('aSGcap', clear(np.vstack([SG[len(SG) * 3 // 4], (SG[len(SG) * 3 // 4] + cap_top) / 2 + LAT * 6, cap_top])), AC['SG'], .8)
    cap_post, _ = on_cap(np.array(.6), np.array(psi_dir(POST + UP * .1)), 3)
    igP = clear(smooth_path(np.vstack([IIA[-1], fcen + DOWN * 12 - acr * 12, fcen + DOWN * 12, fcen + DOWN * 14 + acr * 14, fcen + DOWN * 45 + acr * 22]), 4))
    IG = TB.path('aIG', igP, AC['IG'], 1.9, mk=.55)
    TB.path('aIGcap', clear(np.vstack([IG[len(IG) * 2 // 3], (IG[len(IG) * 2 // 3] + cap_post) / 2 + POST * 4, cap_post])), AC['IG'], .8)
    art_chk = TB.check([('CIA←aorta', 'aCIA', 'start', 'aorta'), ('EIA←CIA', 'aEIA', 'start', 'aCIA'), ('IIA←CIA', 'aIIA', 'start', 'aCIA'),
                        ('femoral←EIA', 'aFem', 'start', 'aEIA'), ('profunda←femoral', 'aProf', 'start', 'aFem'), ('LCF←profunda', 'aLCF', 'start', 'aProf'),
                        ('MCF←profunda', 'aMCF', 'start', 'aProf'), ('obturator←IIA', 'aObt', 'start', 'aIIA'), ('acetabular←obturator', 'aAcet', 'start', 'aObt'),
                        ('a. lig teres←acetabular', 'aLT', 'start', 'aAcet'), ('SG←IIA', 'aSG', 'start', 'aIIA'), ('IG←IIA', 'aIG', 'start', 'aIIA'),
                        ('retS←MCF', 'aRetS1', 'start', 'aMCF'), ('retI←MCF', 'aRetI', 'start', 'aMCF')])
    print('artery check (mm):', art_chk)
    # vein: femoral vein (pectineus-এর সামনে, artery-র ভেতরে), EIV স্ক্যান
    eiv = load('FMA18885'); v0 = eiv.vertices[np.argmax(eiv.vertices[:, 2])]
    EIV = oriented(centreline(eiv, v0), v0)
    sl = pev[np.abs(pev[:, 2] - (C[2] - 10)) < 6]
    peT = sl[np.argmax(sl @ ANT)] if len(sl) else fa1 + MED * 14
    TB.path('vFem', np.vstack([EIV, mip + MED * 12, peT + ANT * 5, peT + ANT * 3 + DOWN * 50 + MED * 2, fa3 + MED * 12 + POST * 4]), '#2b59c3', 3.6, 'vein', 'vein', mk=.5, show=None)
    # ---------------- nerve: femoral (psoas আর iliacus-এর খাঁজে), obturator, sciatic, nerve to quadratus femoris, superior gluteal
    NC = '#f2c230'
    l5 = load(LL.L5).vertices; zl5 = l5[:, 2].mean()
    ilv = mus['iliacus'].vertices
    fn = []
    for z in np.linspace(zl5, mip[2] + 8, 7):
        a1 = psv[np.abs(psv[:, 2] - z) < 4]; b1 = ilv[np.abs(ilv[:, 2] - z) < 4]
        if len(a1) and len(b1):
            pa = a1[np.argmax(a1 @ (LAT + ANT * .5))]; pb = b1[np.argmax(b1 @ (MED + ANT * .5))]
            fn.append((pa + pb) / 2 + ANT * 3)
        elif len(a1):
            fn.append(a1[np.argmax(a1 @ (LAT + ANT * .5))] + ANT * 3)
    fn = np.array(fn)
    fn_end = mip + LAT * 12 + DOWN * 25 + ANT * 4
    FN = TB.path('nFem', np.vstack([fn, mip + LAT * 11 + ANT * 2, fn_end]), NC, 2.2, 'nerve', 'nerve', mk=.6, show=None)
    rfv = mus['rf'].vertices
    rf_t = rfv[np.argmin(np.linalg.norm(rfv - (fn_end + DOWN * 25 + LAT * 10), axis=1))]
    NRF = TB.path('nRF', np.vstack([FN[-1], (FN[-1] + rf_t) / 2 + ANT * 2, rf_t]), NC, 1.0, 'nerve', 'nerve', mk=.5, show=None)
    cap_ant, _ = on_cap(np.array(.55), np.array(psi_dir(ANT + UP * .2)), .4)
    TB.path('nFemCap', np.vstack([NRF[len(NRF) // 2], (NRF[len(NRF) // 2] + cap_ant) / 2 + ANT * 2, cap_ant]), NC, .6, 'nerve', 'nerve')
    # obturator: psoas-এর ভেতরের কিনারা → pelvic wall → obturator canal (artery-র ওপরে) → anterior division → capsule-এর নিচ-ভেতরে
    a1 = psv[np.abs(psv[:, 2] - zl5) < 5]
    on0 = a1[np.argmax(a1 @ (MED + POST * .3))] if len(a1) else IIA[0]
    ON_ = TB.path('nObt', np.vstack([on0, OBT[len(OBT) // 2] + UP * 6 + MED * 3, og + UP * 3 + MED * 4, og + UP * 1, og + LAT * 8 + DOWN * 4 + ANT * 6]), NC, 1.8, 'nerve', 'nerve', mk=.4, show=None)
    cap_inf, _ = on_cap(np.array(.5), np.array(psi_dir(DOWN + ANT * .4)), .4)
    ONA = TB.path('nObtA', np.vstack([ON_[-1], ON_[-1] + ANT * 8 + DOWN * 30 + MED * 2]), NC, 1.2, 'nerve', 'nerve', mk=.5, show=None)
    TB.path('nObtCap', np.vstack([ONA[3], (ONA[3] + cap_inf) / 2, cap_inf]), NC, .6, 'nerve', 'nerve')
    # sciatic: piriformis-এর নিচে greater sciatic foramen → obturator internus, gemelli, quadratus femoris-এর পেছনে নিচে
    oiv, qfv = mus['oi'].vertices, mus['qf'].vertices
    sl = oiv[np.abs(oiv[:, 2] - C[2]) < 6]; oiP = sl[np.argmax(sl @ POST)] if len(sl) else C + POST * 40
    sl = qfv[np.abs(qfv[:, 2] - (C[2] - 35)) < 8]; qfP = sl[np.argmax(sl @ POST)] if len(sl) else C + POST * 40 + DOWN * 35
    sc0 = fcen - acr * 16 + DOWN * 6 + UP * 8
    SC = TB.path('nSci', clear(smooth_path(np.vstack([sc0, fcen + DOWN * 16, fcen + DOWN * 18 + acr * 14, oiP + POST * 6, qfP + POST * 6, qfP + POST * 8 + DOWN * 60]), 5), 5), NC, 3.4, 'nerve', 'nerve', mk=.5, show=None)
    # nerve to quadratus femoris: sciatic-এর সামনে, ischium-এর গায়ে → quadratus femoris; একটা twig capsule-এর পেছনে
    nq0 = SC[len(SC) // 5]
    NQF = TB.path('nQF', np.vstack([nq0, oiP - POST * 6 + DOWN * 6, qfP - POST * 2]), NC, 1.0, 'nerve', 'nerve', mk=.5, show=None)
    cap_pi, _ = on_cap(np.array(.5), np.array(psi_dir(POST + DOWN * .3)), .4)
    TB.path('nQFcap', np.vstack([NQF[len(NQF) // 2], (NQF[len(NQF) // 2] + cap_pi) / 2, cap_pi]), NC, .6, 'nerve', 'nerve')
    # superior gluteal nerve: superior gluteal artery-র সাথে → gluteus medius আর minimus-এর মাঝে → capsule-এ twig
    SGN = TB.path('nSG', clear(SG + UP * 3 + POST * 1.5, 3), NC, 1.3, 'nerve', 'nerve', mk=.7, show=None)
    TB.path('nSGcap', np.vstack([SGN[len(SGN) * 3 // 4], (SGN[len(SGN) * 3 // 4] + cap_top) / 2 + UP * 3, cap_top + UP * 2]), NC, .6, 'nerve', 'nerve')

    # ---------------- applied: Nelaton's line, Bryant's line, Shenton's line, Babcock's triangle
    ist = P(lmH, 'ischTub')
    gt_top = vF[pF == 3][np.argmax(vF[pF == 3][:, 2])]
    TB.raw('nelaton', np.array([asis + (ist - asis) * s for s in np.linspace(0, 1, 30)]) + LAT * 2, '#ffd166', 1.1, 'app', 'app', caps=True)
    w_ = unit(ist - asis); dvec = gt_top - asis; perp = dvec - (dvec @ w_) * w_
    meta['nelaton'] = round(float(np.linalg.norm(perp)) / 10, 1)
    meta['nelatonSide'] = 'above' if perp[2] > 0 else 'below'
    asisL = load(LL.LB['hipbone'][1]).vertices
    asisL = asisL[np.argmax(asisL @ (ANT + UP * .3))]
    TB.raw('bryantH', np.array([asis + (asisL - asis) * s for s in np.linspace(-.15, 1.0, 30)]) * [1, 1, 0] + [0, 0, asis[2]] + ANT * 2, '#06d6a0', 1.0, 'app', 'app')
    TB.raw('bryantV', np.array([gt_top + (np.array([gt_top[0], gt_top[1], asis[2]]) - gt_top) * s for s in np.linspace(0, 1, 20)]) + LAT * 3, '#06d6a0', 1.0, 'app', 'app')
    meta['bryant'] = round(float(asis[2] - gt_top[2]) / 10, 1)
    # Shenton: সামনে থেকে x-ray-এর মতো: obturator foramen-এর উপরের কিনারা → neck-এর নিচের কিনারা, একটানা বাঁক
    ofc = P(lmH, 'obtForamen')
    cols = []
    xs = np.linspace(ofc[0] + 14, ofc[0] - 4, 10)              # ভেতর (+x, বাম দিক) থেকে বাইরে
    for x0 in xs:
        sel = (np.abs(vH[:, 0] - x0) < 1.5) & (vH[:, 2] > ofc[2]) & (vH[:, 2] < ofc[2] + 30)
        if sel.sum():
            q = vH[sel][np.argmin(vH[sel][:, 2])]; cols.append([x0, q[2]])
    neck_v = vF[(pF == 2) | (pF == 1)]
    for x0 in np.linspace(C[0] - R * .4, Q2[0] + 2, 8):
        sel = np.abs(neck_v[:, 0] - x0) < 1.5
        if sel.sum():
            q = neck_v[sel][np.argmin(neck_v[sel][:, 2])]; cols.append([x0, q[2]])
    cols = np.array(cols)
    cols = cols[np.argsort(-cols[:, 0])]
    yfront = min(vH[:, 1].min(), vF[:, 1].min()) - 4
    sh = np.c_[cols[:, 0], np.full(len(cols), yfront), cols[:, 1]]
    TB.raw('shenton', smooth_path(sh, 6), '#ef476f', 1.0, 'app', 'app')
    babc = cyl(hn - 3, psi_dir(DOWN + POST * .1), Rf(np.array([hn - 3]), np.array([psi_dir(DOWN + POST * .1)]))[0] + .5)
    lm('babcock', babc, DOWN); lm('gtTop', gt_top, UP); lm('nelatonL', (asis + ist) / 2 + LAT * 2, LAT); lm('bryantL', (gt_top + np.array([gt_top[0], gt_top[1], asis[2]])) / 2 + LAT * 3, LAT)
    lm('shentonL', sh[len(sh) // 2], ANT)

    # ---------------- নড়াচড়ার অক্ষ (ভিউয়ারের স্থানাঙ্কে; ধনাত্মক কোণ = নামের নড়াচড়া)
    knee = vF[np.argmin(vF[:, 2])]
    latC = P(lmF, 'latCond') if 'latCond' in lmF else knee
    def signed(axis_w, probe_w, want_w):
        ax = unit(F.tf_dir(axis_w)); p0 = F.tf(probe_w); p1 = rot(p0, ax, .1)
        return (ax if (p1 - p0) @ F.tf_dir(want_w) > 0 else -ax).round(4).tolist()
    meta['axes'] = dict(flex=signed(np.array([1., 0, 0]), knee, ANT), abd=signed(np.array([0., 1, 0]), knee, LAT),
                        medrot=signed(latC - C, gt_top, ANT), neck=F.tf_dir(u).round(3).tolist())
    meta['neckAx'] = [F.tf(C).round(2).tolist(), F.tf(Q2).round(2).tolist()]
    TB.raw('axNeck', np.array([Q2 + (C - Q2) * s for s in np.linspace(-.2, 1.6, 20)]), '#ffd166', .8, 'axis', 'axis')
    meta['cut'] = unit(np.cross(u, UP)).round(4).tolist()
    meta['cutV'] = unit(F.tf_dir(np.cross(u, UP))).round(4).tolist()

    # ---------------- দুই হাড়: hip bone (REG/PARTS আগের মতো), femur (REG +40, PARTS +10)
    rF2 = np.where((rF == 0) | (rF == 8), rF, rF + FOFF_R).astype(np.uint8)
    pF2 = (pF + FOFF_P).astype(np.uint8)
    eH = pack(F, 'hip', 'bone', vH, fH, rH); eH['p'] = base64.b64encode(pH.astype(np.uint8).tobytes()).decode()
    eF = pack(F, 'femur', 'bone', vF, fF, rF2); eF['p'] = base64.b64encode(pF2.tobytes()).decode()
    # joint মোডের ডান | বাম: বাম পাশের দুই হাড়
    core = dict(scale=limb.SCALE, meshes=[eH, eF], lm=LM, meta=meta)
    regx = {}
    for b, off in (('hipbone', 0), ('femur', FOFF_R)):
        d = json.loads(os.popen(f'node {ROOT}/../tools/dump_bone.js {ROOT}/{b}/content.js').read())
        for k, o in d['REG'].items():
            k = int(k)
            if k == 8:
                continue
            o['bone'] = b
            regx[k + off] = o
        for k, o in d['PARTS'].items():
            regx.setdefault('parts', {})[int(k) + (FOFF_P if b == 'femur' else 0)] = o
    core['regx'] = regx
    meta['artery'] = art_chk
    write_js(os.path.join(ROOT, OUT, 'data', 'core.js'), 'window.DATA', core)
    write_js(os.path.join(ROOT, OUT, 'data', 'layers.js'), 'window.LAYERS', lay)
    print('meta', {k: v for k, v in meta.items() if k not in ('axes',)})


def unit_rows(X):
    X = np.asarray(X, float)
    return X / (np.linalg.norm(X, axis=1)[:, None] + 1e-12)


if __name__ == '__main__':
    main()
