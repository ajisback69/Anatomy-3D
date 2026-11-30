"""Female genital organs। BodyParts3D-এ নারী দেহ নেই, তাই ovary, uterine tube, uterus, vagina, ligament আর vulva স্কিম্যাটিক নিরেট মডেল,
স্ক্যানের pelvis (hip bone, sacrum, ureter, iliac vessel, levator ani, obturator internus, bladder, rectum) থেকে মাপা জায়গায় বসানো।
লেখা: Datta I, The Genital System: Female, বইয়ের পৃ. 300–321 (PDF = বই + 14)।

স্ক্যানটা পুরুষের: bladder আর rectum গায়ে গায়ে (মাঝে prostate/seminal vesicle)। Vagina আর cervix-এর জায়গা করতে bladder-এর পেছনের দিক
আর rectum-এর সামনের দেয়াল সামনে-পেছনে চাপা হয়েছে (squeeze()), পেজে লেখা থাকে।

মাপ (Datta): ovary 3 × 1.5 × 1 সেমি; tube 10 সেমি (intramural 1, isthmus 3, ampulla 5, infundibulum 1); uterus 7.5 × 5 × 2.5 সেমি
(body+fundus 5, cervix 2.5), anteversion 90°, anteflexion 125° (খালি bladder-এ); vagina সামনের দেয়াল 7.5, পেছনের 9 সেমি।
p: ovary 1–6, tube 71–75, uterus 61–65, vagina 81–85। ch.surf (uterus): 1 anterior (vesical), 2 posterior (intestinal), 3/4 lateral border R/L।
r: 1 মুক্ত, 3 bladder, 4 rectum, 5 levator ani, 6 pelvic wall (hip bone, obturator internus), 12 ureter, 18 sigmoid colon, 19 vagina, 20 uterus।
t: 1 ovarian artery, 2 uterine artery, 3 vaginal artery, 4 middle rectal / internal pudendal
"""
import os, sys, json
import numpy as np
import trimesh
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter
from skimage.measure import marching_cubes
sys.path.insert(0, os.path.dirname(__file__))
from common import load, Frame, pack, write_js
from lungs import b64
from vessels import unit, centreline, oriented, smooth_path, Tubes, aorta_tube
from organ import Levels, vote, ball_major, march, add_ctx

OUT = os.path.join(os.path.dirname(__file__), '..', 'bones', 'genital-f', 'data')
NB = dict(bladder='FMA15900', rectum='FMA14544', pcR='FMA45854', pcL='FMA45855', icR='FMA45858', icL='FMA45859', hipR='FMA16586', hipL='FMA16587',
          ureR='FMA15571', ureL='FMA15572', eiaR='FMA18806', eiaL='FMA18807', eivR='FMA18885', eivL='FMA18886', aorta='FMA3784', ivc='FMA10951',
          lrv='FMA14336', raR='FMA14752', raL='FMA14753', ciaR='FMA14765', ciaL='FMA14766', iiaR='FMA18809', iiaL='FMA18810', iivR='FMA18887',
          iivL='FMA18888', sacrum='FMA16202', oiR='FMA22324', oiL='FMA22325', prR='FMA45856', prL='FMA45857', psoasR='FMA22342', psoasL='FMA22343',
          colon='FMA14543nsn', vasR='FMA19235', vasL='FMA19236', cc='FMA19618', piR='FMA22340', piL='FMA22341', eas='FMA21930')
SQ_B, SQ_R, SQ_Z = .62, .8, .7
DEBUG = os.environ.get('DBG')                                    # bladder-এর পেছন, rectum-এর সামনে কতটা চাপা


def unitr(X):
    X = np.asarray(X, float)
    return X / (np.linalg.norm(X, axis=-1, keepdims=True) + 1e-12)


def rotx(v, deg):
    """sagittal তলে ঘোরানো: +deg = উপরমুখী ভেক্টর সামনে (−y) হেলে"""
    a = np.radians(deg); y, z = v[1], v[2]
    return np.array([v[0], y * np.cos(a) - z * np.sin(a), y * np.sin(a) + z * np.cos(a)])


def ang_h(v):
    """অনুভূমিক থেকে কোণ (সামনের দিকে মাপা, উপরে +)"""
    return float(np.degrees(np.arctan2(v[2], -v[1])))


def frames(P, ref=np.array([1.0, 0, 0])):
    T = unitr(np.gradient(P, axis=0))
    E1 = unitr(ref - (T @ ref)[:, None] * T)
    E2 = np.cross(T, E1)
    return T, E1, E2


def resample(P, step=.5):
    P = np.asarray(P, float); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    s = np.arange(0, d[-1] + 1e-9, step)
    return np.stack([np.interp(s, d, P[:, k]) for k in range(3)], 1), s


class Loft:
    """কেন্দ্ররেখা + প্রতি বিন্দুতে উপবৃত্ত (a = e1 বরাবর, b = e2 বরাবর); দুই মাথায় গোল cap"""

    def __init__(self, P, a_fn, b_fn, cap0=0., cap1=0., ref=np.array([1.0, 0, 0])):
        self.C, self.s = resample(smooth_path(P, 4) if len(P) > 2 else P, .5)
        self.L = self.s[-1]; self.f = self.s / self.L
        self.T, self.E1, self.E2 = frames(self.C, ref)
        self.a = a_fn(self.f); self.b = b_fn(self.f); self.cap0, self.cap1 = cap0, cap1
        self.kd = cKDTree(self.C)

    def local(self, Q):
        _, i = self.kd.query(Q)
        D = Q - self.C[i]
        return i, (D * self.E1[i]).sum(1), (D * self.E2[i]).sum(1), (D * self.T[i]).sum(1)

    def g(self, Q):
        i, dx, dy, dt = self.local(Q)
        g = (dx / self.a[i]) ** 2 + (dy / self.b[i]) ** 2
        c0 = (i == 0) & (dt < 0); c1 = (i == len(self.C) - 1) & (dt > 0)
        if self.cap0: g = g + np.where(c0, (dt / self.cap0) ** 2, 0)
        else: g = np.where(c0, 9, g)
        if self.cap1: g = g + np.where(c1, (dt / self.cap1) ** 2, 0)
        else: g = np.where(c1, 9, g)
        return g, i, dx, dy


def ring_loft(P, r_fn, nS=18, step=1.0, caps=True):
    """নলের মতো mesh (ব্যাসার্ধ বদলায়), parallel-transport frame"""
    C, s = resample(P, step); f = s / max(s[-1], 1e-9); r = r_fn(f)
    T = unitr(np.gradient(C, axis=0))
    n0 = unit(np.cross(T[0], [0, 0, 1] if abs(T[0][2]) < .9 else [1, 0, 0])); N = [n0]
    for k in range(1, len(C)):
        n = N[-1] - (N[-1] @ T[k]) * T[k]; N.append(unit(n))
    N = np.array(N); Bn = np.cross(T, N)
    th = np.linspace(0, 2 * np.pi, nS, endpoint=False)
    V = (C[:, None, :] + r[:, None, None] * (np.cos(th)[None, :, None] * N[:, None, :] + np.sin(th)[None, :, None] * Bn[:, None, :])).reshape(-1, 3)
    Fc = []
    for i in range(len(C) - 1):
        for j in range(nS):
            a = i * nS + j; b = i * nS + (j + 1) % nS
            Fc += [[a, b, a + nS], [b, b + nS, a + nS]]
    if caps:
        c0 = len(V); c1 = c0 + 1; V = np.vstack([V, C[0], C[-1]]); last = (len(C) - 1) * nS
        for j in range(nS):
            Fc += [[c0, (j + 1) % nS, j], [c1, last + j, last + (j + 1) % nS]]
    return trimesh.Trimesh(V, np.array(Fc), process=False), C, f


def vox_mesh(mask, origin, pitch, sig=.8, it=8):
    G = np.pad(mask.astype(np.float32), 3)
    G = gaussian_filter(G, sig)
    vv, ff, _, _ = marching_cubes(G, .5)
    vv = (vv - 3) * pitch + origin
    m = trimesh.Trimesh(vv, ff[:, ::-1], process=True)
    if m.volume < 0:
        m.invert()
    trimesh.smoothing.filter_taubin(m, iterations=it)
    return m


def main():
    nb = {k: load(x) for k, x in NB.items()}
    LV = Levels(); XM = LV.XM
    LM, meas = [], {}

    # ---------------- bladder, ureter, rectum চাপা (জায়গা বানানো)
    bv = nb['bladder'].vertices; Y0 = bv[:, 1].min(); ZB, ZT = bv[:, 2].min(), bv[:, 2].max()
    rv = nb['rectum'].vertices; Y1 = rv[:, 1].max()

    def wB(z): return np.clip((z - 845) / 40, 0, 1)

    def squeeze(m, kind):
        v = m.vertices.copy()
        if kind == 'B':
            f = SQ_B + (1 - SQ_B) * wB(v[:, 2]); v[:, 1] = Y0 + (v[:, 1] - Y0) * f
            # খালি bladder: উপরের দিক নিচে চাপা (ureter-এ ধীরে মিলিয়ে যায়)
            sh = (1 - SQ_Z) * (np.minimum(v[:, 2], ZT) - ZB) * np.clip(1 - (v[:, 2] - ZT) / 40, 0, 1) * (v[:, 2] > ZB)
            v[:, 2] = v[:, 2] - sh
        else:
            w = np.clip((870 - v[:, 2]) / 30, 0, 1) * np.clip((v[:, 2] - 762) / 12, 0, 1)
            f = 1 - (1 - SQ_R) * w; v[:, 1] = Y1 + (v[:, 1] - Y1) * f
        return trimesh.Trimesh(v, m.faces, process=False)
    nb['bladder'] = squeeze(nb['bladder'], 'B'); nb['ureR'] = squeeze(nb['ureR'], 'B'); nb['ureL'] = squeeze(nb['ureL'], 'B')
    nb['rectum'] = squeeze(nb['rectum'], 'R')
    bl, rc = nb['bladder'], nb['rectum']
    meas['squeeze'] = dict(B=SQ_B, R=SQ_R, Z=SQ_Z, vol=round(float(bl.volume) / 1000))

    hip = np.vstack([nb['hipR'].vertices, nb['hipL'].vertices])
    mid = hip[np.abs(hip[:, 0] - XM) < 6]
    sym_top = mid[np.argmax(mid[:, 2] - mid[:, 1] * .2)]; sym_bot = mid[np.argmin(mid[:, 2] + mid[:, 1] * .2)]
    sv = nb['sacrum'].vertices
    anus = rc.vertices[np.argmin(rc.vertices[:, 2])]
    kdB = cKDTree(bl.vertices); kdR = cKDTree(rc.vertices)
    soft = [(bl, kdB), (rc, kdR)]

    def clear(Q, which=(0, 1)):
        out = []
        for k in which:
            m, kd = soft[k]
            d = kd.query(Q)[0]; ins = m.contains(Q[::3]) if len(Q) else np.zeros(0, bool)
            out.append(-1.0 if ins.any() else float(d.min()))
        return min(out)

    # ---------------- vagina: orifice থেকে উপরে-পেছনে; কোণ আর orifice-এর জায়গা খুঁজে বের (bladder ও rectum থেকে ফাঁক)
    a_v = lambda f: 11 + 7 * np.minimum(f / .5, 1) + 5 * np.clip((f - .7) / .3, 0, 1)
    b_v = lambda f: 6.5 + 1.5 * np.minimum(f / .5, 1) + 7 * np.clip((f - .68) / .32, 0, 1) ** 1.3
    LVAG = 84.0
    best = None
    for y0 in np.arange(-100, -74, 2.0):
        for phi in np.arange(58, 88, 2.0):
            V0 = np.array([XM, y0, anus[2] + 2])
            dv = np.array([0, np.cos(np.radians(phi)), np.sin(np.radians(phi))])
            lv = Loft(np.array([V0, V0 + dv * LVAG]), a_v, b_v, 0, 10)
            # উপবৃত্তের পৃষ্ঠের বিন্দু
            th = np.linspace(0, 2 * np.pi, 16, endpoint=False)
            Q = (lv.C[::8, None, :] + lv.a[::8, None, None] * np.cos(th)[None, :, None] * lv.E1[::8, None, :]
                 + lv.b[::8, None, None] * np.sin(th)[None, :, None] * lv.E2[::8, None, :]).reshape(-1, 3)
            c = clear(Q)
            sc = (c >= 2.5) * 100 - abs(phi - 66) - abs(y0 + 88) * .3 + min(c, 6)
            if best is None or sc > best[0]:
                best = (sc, y0, phi, c)
    _, y0, phi, cv = best
    V0 = np.array([XM, y0, anus[2] + 2]); dv = np.array([0, np.cos(np.radians(phi)), np.sin(np.radians(phi))])
    print('vagina: orifice y', y0, 'angle', phi, 'clearance', round(cv, 1))
    vag = Loft(np.array([V0, V0 + dv * LVAG]), a_v, b_v, 0, 10)
    npost = rotx(dv, -90)                                      # vagina-র অক্ষের লম্ব, পেছনের দিকে
    Vq = V0 + dv * (LVAG - 6)

    # ---------------- uterus: external os vault-এ; cervix সামনে-উপরে (anteversion 90°); body আরও সামনে (anteflexion)
    uc = rotx(dv, 90)
    E = Vq - npost * 3.5
    I = E + uc * 25
    a_u = lambda f: np.interp(f, [0, .3, .36, .55, .8, 1], [12.5, 12, 11, 17, 24, 25])
    b_u = lambda f: np.interp(f, [0, .3, .36, .6, 1], [11, 10.5, 10, 12.5, 12.5])
    ubest = None
    for ver in np.arange(90, 20, -5.0):
        ucv = rotx(dv, ver)
        for flex in np.arange(55, -31, -5.0):
            Ev = Vq - npost * 3.5; Iv = Ev + ucv * 25
            ub = rotx(ucv, flex)
            P = np.vstack([Ev, Iv - ucv * 4, Iv, Iv + ub * 6, Iv + ub * 37])
            lu = Loft(P, a_u, b_u, 6, 13)
            th = np.linspace(0, 2 * np.pi, 14, endpoint=False)
            Q = (lu.C[::6, None, :] + lu.a[::6, None, None] * np.cos(th)[None, :, None] * lu.E1[::6, None, :]
                 + lu.b[::6, None, None] * np.sin(th)[None, :, None] * lu.E2[::6, None, :]).reshape(-1, 3)
            Q = np.vstack([Q, lu.C[-1] + lu.T[-1] * 13])
            fQ = np.r_[lu.f[::6].repeat(14), 1.0]
            c = clear(Q[fQ > .2])
            sc = (c >= 1.5) * 1000 - abs(90 - ver) - abs(55 - flex) * .6 + min(c, 4)
            if DEBUG and c >= 1.5: print('  ok ver', ver, 'flex', flex, round(c, 1))
            if ubest is None or sc > ubest[0]:
                ubest = (sc, ver, flex, ucv, ub, lu, c)
    _, ver, flex, uc, ub, ute, cu = ubest
    E = Vq - npost * 3.5; I = E + uc * 25
    print('uterus: version', ver, 'flexion', flex, 'clearance', round(cu, 1))
    if DEBUG: sys.exit(0)
    meas['ang'] = dict(vag=round(phi), version=int(ver), flexion=int(round(180 - flex)), cervix=round(ang_h(uc)), body=round(ang_h(ub)))
    # cavity: cervical canal (fusiform) + body-র ত্রিকোণ cavity
    a_c = lambda f: np.interp(f, [0, .02, .16, .34, .38, .62, .83, 1], [2.2, 2.6, 3.6, 1.4, 1.8, 7, 17, 17])
    b_c = lambda f: np.interp(f, [0, .16, .34, .5, 1], [2.0, 2.6, 1.2, 1.6, 1.8])
    cav = Loft(ute.C[ute.f < .9][::4] if False else np.vstack([E - uc * 2, I - uc * 4, I, I + ub * 6, I + ub * 33]), a_c, b_c, 0, 2.5)
    # vagina-র lumen: নিচের ১/৩ H, মাঝে আড়াআড়ি ফাটল, উপরে গোল (vault, fornix)
    def lumen(Q):
        g, i, dx, dy = vag.g(Q)
        f = vag.f[i]; ai = vag.a[i] - 3; bi = vag.b[i] - 3
        slit = (np.abs(dx) < ai) & (np.abs(dy) < 1.1)
        H = slit | ((np.abs(dx) > ai - 5) & (np.abs(dx) < ai) & (np.abs(dy) < bi * .8))
        rnd = (dx / ai) ** 2 + (dy / bi) ** 2 < 1
        inside_end = (i < len(vag.C) - 1) | (g < 1)
        top = (i == len(vag.C) - 1)
        capin = top & ((dx / ai) ** 2 + (dy / bi) ** 2 + ((Q - vag.C[-1]) @ dv / 7.5) ** 2 < 1)
        out = np.where(f < .33, H, np.where(f < .62, slit, rnd)) & inside_end & ~top
        return out | capin | ((i == 0) & ((Q - V0) @ dv < 0) & (np.abs(dx) < ai) & (np.abs(dy) < 1.1))

    # ---------------- voxel: uterus wall, cavity, vagina wall
    lo = np.minimum(np.vstack([ute.C, vag.C]).min(0), (ute.C[-1] + ute.T[-1] * 14)) - 30
    hi = np.maximum(np.vstack([ute.C, vag.C]).max(0), (ute.C[-1] + ute.T[-1] * 14)) + 30
    PIT = .7
    gx, gy, gz = [np.arange(lo[k], hi[k], PIT) for k in range(3)]
    G = np.stack(np.meshgrid(gx, gy, gz, indexing='ij'), -1).reshape(-1, 3)
    gU, iU, dxU, dyU = ute.g(G); U = gU < 1
    gC, _, _, _ = cav.g(G); Cv = (gC < 1) & U | ((gC < 1) & (np.arange(len(G)) < 0))
    Cv = (gC < 1) & (U | (((G - E) @ uc) < 2))
    gV, iV, _, _ = vag.g(G); Vo = gV < 1
    Lm = np.zeros(len(G), bool); sel = np.where(Vo | (gV < 1.6))[0]; Lm[sel] = lumen(G[sel])
    Vw = Vo & ~Lm & ~U
    Uw = U & ~Cv
    sh = (len(gx), len(gy), len(gz))
    mU = vox_mesh(Uw.reshape(sh), lo, PIT); mC = vox_mesh((Cv & U).reshape(sh), lo, PIT, .6, 4); mV = vox_mesh(Vw.reshape(sh), lo, PIT)
    print('uterus verts', len(mU.vertices), 'vagina', len(mV.vertices), 'cavity', len(mC.vertices))
    for m_ in (mU, mV):
        assert len(m_.vertices) < 65535
    meas['ut'] = dict(L=round(float(ute.L + 13 + 6) / 10, 1), cx=2.5, B=round(float(2 * ute.a.max()) / 10, 1), T=round(float(2 * ute.b.max()) / 10, 1),
                      vol=round(float(mU.volume + mC.volume) / 1000, 1), cav=round(float(np.linalg.norm(ute.C[-1] + ute.T[-1] * 10 - E)) / 10, 1))

    # ---------------- ovary: ovarian fossa, ureter-এর সামনে, pelvic wall-এ লেগে; লম্বা অক্ষ খাড়া
    z0 = 870.0
    OV, meshes = {}, []
    TBL = {}
    for s_, sg in (('R', -1), ('L', 1)):
        uv = nb['ure' + s_].vertices; ul = uv[np.argsort(np.abs(uv[:, 2] - z0))[:30]].mean(0)
        hp = nb['hip' + s_].vertices
        near = hp[(np.abs(hp[:, 1] - (ul[1] - 14)) < 7) & (np.abs(hp[:, 2] - z0) < 8)]
        wall_x = near[:, 0].max() if sg < 0 else near[:, 0].min()
        c = np.array([ul[0] + sg * 16, ul[1] - 10, z0])
        if (sg < 0 and c[0] - 5 < wall_x) or (sg > 0 and c[0] + 5 > wall_x): c[0] = wall_x - sg * 6
        el = trimesh.creation.icosphere(4, 1.0)
        rng = np.random.default_rng(7 if s_ == 'R' else 8)
        bump = 1 + .035 * np.sin(el.vertices @ rng.normal(size=(3, 6)) * 3.1).sum(1) / 3
        el.vertices = el.vertices * bump[:, None] * np.array([5, 7.5, 15]) + c
        trimesh.smoothing.filter_taubin(el, iterations=3)
        OV[s_] = dict(c=c, top=c + [0, 0, 15], bot=c + [0, 0, -15], ant=c + [0, -7.5, 0], post=c + [0, 7.5, 0], med=c + [sg * -5, 0, 0], m=el, ul=ul)
        meas['ov' + s_] = dict(c=None, ure=round(float(np.linalg.norm((c - ul)[:2])) / 10, 1))

    # ---------------- cornu, tube-এর পথ
    i_c = int(np.argmax(ute.a)); fc = ute.C[i_c]
    for s_, sg in (('R', -1), ('L', 1)):
        cor = fc + ute.E1[i_c] * sg * (ute.a[i_c] - 2) + ute.T[i_c] * 4
        o = OV[s_]
        start = fc + ute.E1[i_c] * sg * 15 + ute.T[i_c] * 2            # cavity-র cornu থেকে intramural শুরু
        p_is = cor + np.array([sg * 30, 6, 2])
        path = [start, cor, cor + np.array([sg * 10, 2, 1]), p_is, o['ant'] + [0, -6, -10], o['ant'] + [0, -6, 6], o['top'] + [0, -3, 6], o['top'] + [0, 6, 4],
                o['post'] + [0, 6, 4], o['post'] + [sg * -3, 4, -4], o['med'] + [sg * -5, 2, -8]]
        P = smooth_path(np.array(path), 2)
        C, s = resample(P, .5)
        # দৈর্ঘ্য অনুযায়ী অংশ
        d_int = np.argmin(np.linalg.norm(C - cor, axis=1)); L_int = s[d_int]
        d_is = np.argmin(np.linalg.norm(C - p_is, axis=1)); L_is = s[d_is]
        L_tot = s[-1]; L_inf = 10.0
        rfn = lambda f, L_int=L_int, L_is=L_is, L_tot=L_tot: np.interp(f * L_tot, [0, L_int, L_is, L_is + 8, L_tot - L_inf, L_tot - 3, L_tot], [1.3, 1.5, 1.8, 3.0, 3.6, 5.5, 6.5])
        tm, Ct, ft = ring_loft(C, rfn, nS=16, step=.8, caps=True)
        st = ft * L_tot
        pid = np.where(st < L_int, 71, np.where(st < L_is, 72, np.where(st < L_tot - L_inf, 73, 74))).repeat(16)
        pid = np.r_[pid, 71, 74].astype(np.uint8)
        # fimbriae: infundibulum-এর মুখ থেকে ছড়ানো আঙুল; ovarian fimbria লম্বা, ovary-র tubal end পর্যন্ত
        Te = unit(C[-1] - C[-6]); n1 = unit(np.cross(Te, [0, 0, 1])); n2 = np.cross(Te, n1)
        parts = [tm]; pids = [pid]
        for j in range(10):
            th = 2 * np.pi * j / 10
            q0 = C[-1] + 5.5 * (np.cos(th) * n1 + np.sin(th) * n2)
            if j == 0:
                tgt = o['top'] + [sg * -4, 2, -2]; Pf = np.array([q0, (q0 + tgt) / 2 + [sg * -3, 0, 0], tgt])
            else:
                Pf = np.array([q0, q0 + Te * 4 + (np.cos(th) * n1 + np.sin(th) * n2) * 3, q0 + Te * 8 + (np.cos(th) * n1 + np.sin(th) * n2) * 4 + [0, 0, -3]])
            fm, _, ff_ = ring_loft(smooth_path(Pf, 1.5), lambda f: .9 - .5 * f, nS=8, step=.7)
            parts.append(fm); pids.append(np.full(len(fm.vertices), 75, np.uint8))
        allv = np.vstack([p_.vertices for p_ in parts]); offs = np.cumsum([0] + [len(p_.vertices) for p_ in parts[:-1]])
        allf = np.vstack([p_.faces + o_ for p_, o_ in zip(parts, offs)])
        TBL[s_] = dict(m=trimesh.Trimesh(allv, allf, process=False), p=np.concatenate(pids), C=C, s=s, cor=cor, p_is=p_is, Lint=L_int, Lis=L_is, L=L_tot)
        meas['tube' + s_] = dict(total=round(float(L_tot) / 10, 1), intra=round(float(L_int) / 10, 1), isth=round(float(L_is - L_int) / 10, 1),
                                 amp=round(float(L_tot - L_inf - L_is) / 10, 1), inf=1.0)

    # ---------------- bone mesh যোগ
    allM = [('uterus', mU), ('vagina', mV), ('ovR', OV['R']['m']), ('ovL', OV['L']['m']), ('tubeR', TBL['R']['m']), ('tubeL', TBL['L']['m'])]
    C0 = (np.vstack([m.vertices for _, m in allM]).min(0) + np.vstack([m.vertices for _, m in allM]).max(0)) / 2
    F = Frame(C0)
    lay = dict(meshes=[], tubes=[], spheres=[], anchors={})
    TB = Tubes(lay, F, LM); lm = TB.lm
    ec = pack(F, 'cav', 'cav', mC.vertices, mC.faces, key='cav'); ec['layer'] = 'inside'; lay['meshes'].append(ec)
    RAY = [(bl, 3), (rc, 4), (nb['pcR'], 5), (nb['pcL'], 5), (nb['icR'], 5), (nb['icL'], 5), (nb['prR'], 5), (nb['prL'], 5), (nb['hipR'], 6), (nb['hipL'], 6),
           (nb['oiR'], 6), (nb['oiL'], 6), (nb['ureR'], 12), (nb['ureL'], 12), (mV, 19), (mU, 20)]
    colon = nb['colon']; ck = colon.vertices[:, 2] < 905
    sig = trimesh.Trimesh(colon.vertices, colon.faces[ck[colon.faces].all(1)], process=False); sig.remove_unreferenced_vertices()
    RAY.append((sig, 18))

    def rel(m, skip, maxd=12):
        v, vn = m.vertices, m.vertex_normals
        hit, hitd = march(v, vn, [x for x in RAY if x[1] not in skip], maxd=maxd + 4)
        r = np.ones(len(v), np.uint8); ok = (hit > 0) & (hitd < maxd); r[ok] = hit[ok]
        return vote(ball_major(v, r, 3.0), m.vertex_neighbors, 2)

    def add(key, m, p, r, t, surf=None):
        e = pack(F, key, 'bone', m.vertices, m.faces, regions=r, key=key); n = len(m.vertices)
        e['p'] = b64(p, np.uint8); e['t'] = b64(t, np.uint8)
        e['ch'] = dict(surf=b64(surf if surf is not None else np.zeros(n), np.uint8))
        meshes.append(e)

    def mk_parts(m, p, show, pre='p'):
        v, vn = m.vertices, m.vertex_normals
        for pid in np.unique(p):
            sel = np.where(p == pid)[0]
            if len(sel) < 6:
                continue
            c = v[sel].mean(0); i = sel[np.argmin(np.linalg.norm(v[sel] - c, axis=1))]
            lm(f'{pre}~{int(pid)}~{len(LM)}', v[i], vn[i], show)

    # uterus-এর অংশ
    v, vn = mU.vertices, mU.vertex_normals
    gq, iq, dxq, dyq = ute.g(v)
    sq = ute.s[iq] + np.where(iq == len(ute.C) - 1, ((v - ute.C[-1]) * ute.T[-1]).sum(1), 0)
    s_cor = ute.s[i_c] + 2
    s_I = float(np.linalg.norm(I - E)) + 4 + 0
    in_vag = vag.g(v)[0] < 1.0
    p = np.where(sq > s_cor, 61, np.where(sq > s_I + 4, 62, np.where(sq > s_I - 2, 63, np.where(in_vag & (sq < s_I - 8), 65, 64)))).astype(np.uint8)
    p = vote(p, mU.vertex_neighbors, 2)
    side = dxq / (ute.a[iq] + 1e-9)
    surf = np.where(side < -.78, 3, np.where(side > .78, 4, np.where(dyq < 0, 2, 1))).astype(np.uint8)   # e2 = cross(T, x): body-তে e2 মোটামুটি নিচে-সামনে
    # e2-এর দিক যাচাই: anterior (vesical) surface = bladder-এর দিকে
    if (vn[surf == 1] @ (bl.vertices.mean(0) - E)).mean() < 0:
        surf = np.where(surf == 1, 2, np.where(surf == 2, 1, surf)).astype(np.uint8)
    surf = vote(surf, mU.vertex_neighbors, 2)
    t_u = np.where((sq > s_cor - 6) & (np.abs(side) > .55), 1, 2).astype(np.uint8)
    add('uterus', mU, p, rel(mU, [20, 19]), t_u, surf)
    mk_parts(mU, p, ['parts', 'uterus'])
    for k in (1, 2, 3, 4):
        sel = np.where(surf == k)[0]; c = v[sel].mean(0); i = sel[np.argmin(np.linalg.norm(v[sel] - c, axis=1) + (p[sel] == 65) * 50)]
        lm(f'surf~{k}', v[i], vn[i], ['uterus'])
    # vagina-র অংশ
    v, vn = mV.vertices, mV.vertex_normals
    gq, iq, dxq, dyq = vag.g(v); fq = vag.f[iq]
    p = np.where(fq > .86, 84, np.where(fq < .08, 85, np.where(np.abs(dxq) > vag.a[iq] * .8, 83, np.where((v - vag.C[iq]) @ npost > 0, 82, 81)))).astype(np.uint8)
    p = vote(p, mV.vertex_neighbors, 2)
    t_v = np.where(fq > .7, 2, np.where(fq > .3, 3, 4)).astype(np.uint8)
    add('vagina', mV, p, rel(mV, [19, 20]), t_v)
    mk_parts(mV, p, ['parts', 'vagina'])
    meas['vag'] = dict(ant=round(float(np.linalg.norm(Vq - npost * 9 - V0) + 0) / 10 - .6, 1), post=round(float(LVAG + 8) / 10, 1), ang=round(phi))
    # ovary
    for s_, sg in (('R', -1), ('L', 1)):
        m = OV[s_]['m']; v, vn = m.vertices, m.vertex_normals; c = OV[s_]['c']
        fr = (v[:, 2] - v[:, 2].min()) / np.ptp(v[:, 2])
        p = np.where(fr > .85, 1, np.where(fr < .15, 2, np.where(vn[:, 1] < -.55, 3, np.where(vn[:, 1] > .55, 4, np.where((v[:, 0] - c[0]) * sg < 0, 5, 6))))).astype(np.uint8)
        p = vote(p, m.vertex_neighbors, 2)
        add('ov' + s_, m, p, rel(m, [], 10), np.ones(len(v), np.uint8))
        mk_parts(m, p, ['parts', 'ovary'])
        meas['ov' + s_]['dims'] = [round(float(x) / 10, 1) for x in np.ptp(v, 0)[[2, 1, 0]]]
        t = TBL[s_]; tv = t['m'].vertices
        st_ = np.r_[np.repeat(resample(t['C'], .8)[1], 16), 0, t['L']]
        st_ = np.r_[st_, np.full(len(tv) - len(st_), t['L'])] if len(st_) < len(tv) else st_[:len(tv)]
        t_t = np.where(st_ > t['L'] * 2 / 3, 1, 2).astype(np.uint8)
        add('tube' + s_, t['m'], t['p'], np.ones(len(tv), np.uint8), t_t)
        mk_parts(t['m'], t['p'], ['parts', 'tube'])

    # ---------------- ligament
    LGC = '#d8c3a5'
    hp_all = hip
    for s_, sg in (('R', -1), ('L', 1)):
        o = OV[s_]; t = TBL[s_]
        # suspensory ligament: tubal end → brim (external iliac vessel-এর উপরে)
        eiv = nb['eiv' + s_].vertices; br = eiv[np.argmin(np.linalg.norm(eiv - (o['top'] + [sg * 12, -8, 25]), axis=1))] + [0, 0, 6]
        SUS = TB.path(f'lSus{s_}', np.vstack([o['top'], (o['top'] + br) / 2 + [sg * 3, 0, 4], br]), LGC, 2.2, 'lig', 'lig', mk=.5, show=['lig', 'ovary'], step=4)
        # ligament of ovary: uterine end → uterus-এর পাশ (cornu-র নিচে-পেছনে)
        ut_side = mU.vertices[np.argmin(np.linalg.norm(mU.vertices - (t['cor'] + [0, 6, -9]), axis=1))]
        TB.path(f'lOv{s_}', np.vstack([o['bot'] + [sg * -2, 0, 2], (o['bot'] + ut_side) / 2 + [0, 3, -4], ut_side]), LGC, 2.0, 'lig', 'lig', mk=.5, show=['lig', 'ovary'], step=4)
        # round ligament: cornu-র নিচে-সামনে → deep ring → canal → superficial ring → labium majus
        vas = nb['vas' + s_].vertices; deep = vas[np.argmax(vas[:, 2])]
        tub = hp_all[np.argmin(hp_all[:, 1] + (np.abs(hp_all[:, 0] - (XM + sg * 25)) > 10) * 1e3)]
        sup = vas[np.argmin(np.linalg.norm(vas - tub, axis=1))] + [0, -4, 4]
        r0 = mU.vertices[np.argmin(np.linalg.norm(mU.vertices - (t['cor'] + [0, -6, -8]), axis=1))]
        lab = np.array([XM + sg * 20, -128, 772])
        RND = TB.path(f'lRnd{s_}', np.vstack([r0, r0 + [sg * 25, -25, 4], deep + [sg * -4, 4, -6], deep, (deep + sup) / 2 + [0, -3, 0], sup, sup + [sg * -4, -8, -14], lab]),
                      LGC, 2.0, 'lig', 'lig', mk=.3, show=['lig'], step=5)
        meas['rnd' + s_] = round(float(np.sum(np.linalg.norm(np.diff(RND, axis=0), axis=1))) / 10, 1)
        OV[s_].update(br=br, deep=deep, sup=sup, lab=lab, ut_side=ut_side)
    # broad ligament: Coons patch, উপরের কিনারায় tube, ovary পেছনে (mesovarium), চারপাশ মাপা বিন্দু; অস্বচ্ছ
    for s_, sg in (('R', -1), ('L', 1)):
        o = OV[s_]; t = TBL[s_]
        nU, nV = 22, 12
        top = resample(np.vstack([t['cor'], t['p_is'], o['top'] + [0, -9, 2], o['br']]), 1)[0]
        top = top[np.linspace(0, len(top) - 1, nU).astype(int)]
        uv_ = mU.vertices
        med = np.array([uv_[np.argmin(np.linalg.norm(uv_ - (E + uc * u + ute.E1[0] * sg * 13), axis=1) + 0)] + [sg * 1, 0, 0] for u in np.linspace(12, 0, 2)])
        med = resample(np.vstack([t['cor'] + [0, 0, -2], I + ute.E1[0] * sg * 12, E + uc * 10 + ute.E1[0] * sg * 13]), 1)[0]
        med = med[np.linspace(0, len(med) - 1, nV).astype(int)]
        wall_b = med[-1] + np.array([sg * 45, 6, 0])
        hpv = nb['oi' + s_].vertices; wall_b = hpv[np.argmin(np.linalg.norm(hpv - wall_b, axis=1))]
        bot = np.linspace(med[-1], wall_b, nU)
        lat = np.linspace(o['br'], wall_b, nV)
        Ug, Vg = np.meshgrid(np.linspace(0, 1, nU), np.linspace(0, 1, nV))
        Pc = np.zeros((nV, nU, 3))
        for a_ in range(nV):
            for b_ in range(nU):
                u, w = Ug[a_, b_], Vg[a_, b_]
                Pc[a_, b_] = ((1 - w) * top[b_] + w * bot[b_] + (1 - u) * med[a_] + u * lat[a_]
                              - ((1 - u) * (1 - w) * top[0] + u * (1 - w) * top[-1] + (1 - u) * w * bot[0] + u * w * bot[-1]))
        Pv = Pc.reshape(-1, 3)
        # ovary পেছনে থাকবে: ovary-র কাছের বিন্দু সামনে ঠেলা
        oc = o['c']; dd = np.linalg.norm((Pv - oc)[:, [0, 2]] / [8, 17], axis=1)
        Pv[:, 1] = np.where(dd < 1.4, np.minimum(Pv[:, 1], oc[1] - 9.5 + (dd - 1) * 0), Pv[:, 1])
        Fq = []
        for a_ in range(nV - 1):
            for b_ in range(nU - 1):
                q = a_ * nU + b_; Fq += [[q, q + 1, q + nU], [q + 1, q + nU + 1, q + nU]]
        Fq = np.array(Fq); nrm = np.zeros_like(Pv)
        tm_ = trimesh.Trimesh(Pv, Fq, process=False); nrm = tm_.vertex_normals
        V2 = np.vstack([Pv + nrm * 1.0, Pv - nrm * 1.0]); F2 = np.vstack([Fq, Fq[:, ::-1] + len(Pv)])
        e = pack(F, 'broad', 'broad', V2, F2, key='broad'); e['layer'] = 'broad'; lay['meshes'].append(e)
        q = Pc[nV // 2, nU // 2]
        lm(f'broad{s_}', q + [0, -2, 0], [0, -1, 0], ['lig'])
        lm(f'meso{s_}', Pc[1, nU // 3] + [0, -2, 0], [0, -1, 0], ['lig'])
        # Mackenrodt (cardinal): cervix-এর পাশ থেকে pelvic wall, broad ligament-এর গোড়ায়; মোটা পাখার মতো পর্দা
        A = np.array([E + uc * u_ + ute.E1[0] * sg * 12 for u_ in np.linspace(-4, 16, 6)])
        Bw = np.array([hpv[np.argmin(np.linalg.norm(hpv - (q_ + [sg * 45, 8, -6]), axis=1))] for q_ in A])
        Bw = np.array([b_ if np.linalg.norm(b_ - q_) < 60 else q_ + [sg * 45, 8, -6] for b_, q_ in zip(Bw, A)])
        Pm = np.vstack([A * (1 - u) + Bw * u for u in np.linspace(0, 1, 7)])
        Fm = []
        for ui in range(6):
            for k in range(len(A) - 1):
                a_ = ui * len(A) + k; Fm += [[a_, a_ + 1, a_ + len(A)], [a_ + 1, a_ + len(A) + 1, a_ + len(A)]]
        Fm = np.array(Fm); nrm = trimesh.Trimesh(Pm, Fm, process=False).vertex_normals
        e = pack(F, 'mack', 'mack', np.vstack([Pm + nrm * 2.2, Pm - nrm * 2.2]), np.vstack([Fm, Fm[:, ::-1] + len(Pm)]), key='mack'); e['layer'] = 'lig'; lay['meshes'].append(e)
        lm(f'mack{s_}', Pm[len(A) * 3 + 2] + [0, -3, 0], [sg, -.3, 0], ['lig'])
        # utero-sacral: cervix-এর পেছন-পাশ → rectum-এর পাশ দিয়ে → sacrum (S2–S3)
        sz = sv[(sv[:, 2] > 845) & (sv[:, 2] < 872) & (np.abs(sv[:, 0] - (XM + sg * 16)) < 5)]
        sac_pt = sz[np.argmin(sz[:, 1])] + [0, -2, 0]
        rcz = rc.vertices[np.abs(rc.vertices[:, 2] - (E[2] + 8)) < 4]
        rside = rcz[np.argmax(rcz[:, 0] * sg)] + [sg * 8, 0, 0]
        c_post = E + uc * 8 + ute.E1[0] * sg * 8 + npost * 0 + (-ute.E2[0]) * 0
        c_post = mU.vertices[np.argmin(np.linalg.norm(mU.vertices - (I + npost * 9 + ute.E1[0] * sg * 7 - uc * 8), axis=1))]
        TB.path(f'lUS{s_}', np.vstack([c_post, rside, (rside + sac_pt) / 2 + [sg * 4, 0, 0], sac_pt]), LGC, 2.6, 'lig', 'lig', mk=.4, show=['lig'], step=5)
        # pubo-cervical: cervix-এর সামনে-পাশ → bladder neck-এর পাশ → pubis-এর পেছন
        c_ant = mU.vertices[np.argmin(np.linalg.norm(mU.vertices - (I - npost * 9 + ute.E1[0] * sg * 7 - uc * 8), axis=1))]
        pub = mid[np.argmin(np.linalg.norm(mid - (sym_bot + [sg * 14, 8, 8]), axis=1))] + [sg * 10, 8, 0]
        hpp = nb['hip' + s_].vertices; pub = hpp[np.argmin(np.linalg.norm(hpp - pub, axis=1))]
        bnk = bl.vertices[np.argmin(bl.vertices[:, 2])]
        TB.path(f'lPC{s_}', np.vstack([c_ant, bnk + [sg * 16, 2, 0], pub]), LGC, 2.0, 'lig', 'lig', mk=.5, show=['lig'], step=5)

    # ---------------- artery
    AC = dict(AO='#c62828', OV='#e63946', IIA='#9d0208', UT='#ff006e', VG='#b5179e', IP='#7209b7', CL='#e85d04')
    ao = nb['aorta'].vertices
    ra0 = nb['raR'].vertices[np.argmin(cKDTree(ao).query(nb['raR'].vertices)[0])]
    acl_, ar_ = aorta_tube(ao, ao[:, 2].min() + 60, half=70)
    TB.raw('aorta', acl_, AC['AO'], ar_, 'art', 'art', .5, 'blood')
    aon = lambda q: acl_[np.argmin(np.abs(acl_[:, 2] - q[2]))]
    lowp = acl_[np.argmin(acl_[:, 2])]
    chk, meet = [], {}
    for s_, sg in (('R', -1), ('L', 1)):
        o = OV[s_]; t = TBL[s_]
        ps = nb['psoas' + s_].vertices
        org = aon(ra0 + [0, 0, -30])
        zm = (org[2] + o['br'][2]) / 2
        psl = ps[np.abs(ps[:, 2] - zm) < 5]; mid_ps = np.array([psl[:, 0].mean(), psl[:, 1].min() - 4, zm])
        # anastomosis বিন্দু: uterus-এর পাশে, cornu-র নিচে (ovarian আর uterine এখানে মেলে)
        anas = mU.vertices[np.argmin(np.linalg.norm(mU.vertices - (t['cor'] + [0, 2, -6]), axis=1))] + unit(np.array([sg, 0, 0])) * 2.5
        hil = o['ant'] + [sg * -1, 1, 0]
        mes = (hil + anas) / 2 + [0, 0, -6]
        OVA = TB.path(f'aOV{s_}', np.vstack([org, (org + mid_ps) / 2 + [sg * 8, -4, 0], mid_ps, o['br'] + [0, -3, 6], o['br'], (o['br'] + o['top']) / 2, o['top'] + [0, -6, 0], hil,
                                            mes, anas]), AC['OV'], 1.1, mk=.2, step=6)
        CIA = TB.path(f'aCIA{s_}', np.vstack([lowp, oriented(centreline(nb['cia' + s_], nb['cia' + s_].vertices[np.argmax(nb['cia' + s_].vertices[:, 2])]),
                                                                   nb['cia' + s_].vertices[np.argmax(nb['cia' + s_].vertices[:, 2])])]), AC['IIA'], 3.0, mk=.5)
        iia = nb['iia' + s_]; i0 = iia.vertices[np.argmax(iia.vertices[:, 2])]
        IIA = TB.path(f'aIIA{s_}', np.vstack([CIA[-1], oriented(centreline(iia, i0), i0)]), AC['IIA'], 2.4, mk=.5)
        # uterine artery: IIA → pelvic floor বরাবর ভেতরে → ureter-এর উপর দিয়ে-সামনে (cervix-এর ২ সেমি বাইরে) → isthmus → পাশ দিয়ে আঁকাবাঁকা উপরে → anastomosis
        uv = nb['ure' + s_].vertices
        uz = uv[np.abs(uv[:, 2] - I[2]) < 3]
        upt = uz[np.argmin(np.abs(uz[:, 0] - (XM + sg * 25)))] if len(uz) else uv[np.argmin(np.abs(uv[:, 2] - I[2]))]
        xing = upt + np.array([0, -5, 5])
        isth = mU.vertices[np.argmin(np.linalg.norm(mU.vertices - (I + ute.E1[0] * sg * 12), axis=1))] + np.array([sg * 2.5, 0, 0])
        asc = []
        for k_, u_ in enumerate(np.linspace(0, 1, 9)[1:-1]):
            q_ = isth + (anas - isth) * u_
            asc.append(q_ + np.array([sg * (2.5 + 2 * (k_ % 2)), (-1) ** k_ * 3, 0]))
        UT = TB.path(f'aUT{s_}', np.vstack([IIA[-1], IIA[-1] + [sg * -6, -6, -12], (IIA[-1] + xing) / 2 + [0, 0, -10], xing, (xing + isth) / 2 + [0, 0, 2], isth, asc, anas]),
                     AC['UT'], 1.3, mk=.25, step=4)
        meas['xing' + s_] = dict(lat=round(float(abs(upt[0] - E[0]) - 0) / 10, 1), z=round(float(upt[2]), 1))
        lm(f'xing{s_}', xing, [sg, -.5, 0], ['blood', 'rel'])
        # uterine-এর শাখা: tubal (tube-এর নিচে), ovarian (ligament of ovary বরাবর), descending cervico-vaginal
        ia = int(np.argmin(np.linalg.norm(UT - anas, axis=1)))
        tub_pts = [t['C'][int(k)] + np.array([0, 2, -3]) for k in np.linspace(np.argmin(np.linalg.norm(t['C'] - t['cor'], axis=1)), np.argmin(np.linalg.norm(t['C'] - t['p_is'], axis=1)) + 30, 5)]
        TB.path(f'aUTt{s_}', np.vstack([UT[ia - 2], tub_pts]), AC['UT'], .6, step=4)
        TB.path(f'aUTo{s_}', np.vstack([UT[ia - 3], (UT[ia - 3] + o['bot']) / 2 + [0, 3, -3], o['bot'] + [0, -2, 2]]), AC['UT'], .6, step=4)
        ii = int(np.argmin(np.linalg.norm(UT - isth, axis=1)))
        vside = [vag.C[int(k)] + vag.E1[int(k)] * sg * (vag.a[int(k)] + 2) for k in np.linspace(len(vag.C) * .85, len(vag.C) * .55, 4)]
        TB.path(f'aUTd{s_}', np.vstack([UT[ii], vside]), AC['UT'], .7, step=5)
        # arcuate শাখা: পাশ থেকে সামনে ও পেছনের দেয়ালে
        for k_, u_ in enumerate(np.linspace(.2, .85, 4)):
            j_ = int(ii + (ia - ii) * u_); q_ = UT[j_]
            for sd in (-1, 1):
                tgt = mU.vertices[np.argmin(np.linalg.norm(mU.vertices - (q_ + npost * sd * 14 + np.array([sg * -12, 0, 0])), axis=1))]
                TB.raw(f'aARC{s_}', smooth_path(np.vstack([q_, (q_ + tgt) / 2 + npost * sd * 4, tgt]), 2), AC['UT'], .45, 'art', 'art', caps=True)
        # vaginal artery
        VG = TB.path(f'aVG{s_}', np.vstack([IIA[-1], IIA[-1] + [sg * -4, -2, -20], vag.C[int(len(vag.C) * .55)] + vag.E1[0] * sg * (vag.a[int(len(vag.C) * .55)] + 6),
                                           vag.C[int(len(vag.C) * .25)] + vag.E1[0] * sg * (vag.a[int(len(vag.C) * .25)] + 2)]), AC['VG'], 1.0, mk=.5, step=5)
        # internal pudendal → artery to bulb of vestibule, deep ও dorsal artery of clitoris
        hpp = nb['hip' + s_].vertices
        spine = hpp[np.argmin(np.linalg.norm(hpp - (E + [sg * 45, 25, -35]), axis=1))]
        IP = TB.path(f'aIP{s_}', np.vstack([IIA[-1], IIA[-1] + [sg * 10, 14, -18], spine + [sg * 6, 6, 0], spine + [-sg * 3, -12, -10], V0 + [sg * 22, -6, 4]]), AC['IP'], 1.2, mk=.4, step=7)
        OV[s_].update(IP=IP, UT=UT, anas=anas)
        meet[s_] = float(np.linalg.norm(TB.pts[f'aOV{s_}'][-1] - TB.pts[f'aUT{s_}'][-1]))
        chk += [(f'OV{s_}←aorta', f'aOV{s_}', 'start', 'aorta'), (f'CIA{s_}', f'aCIA{s_}', 'start', 'aorta'), (f'IIA{s_}', f'aIIA{s_}', 'start', f'aCIA{s_}'),
                (f'UT{s_}←IIA', f'aUT{s_}', 'start', f'aIIA{s_}'), (f'UTt{s_}←UT', f'aUTt{s_}', 'start', f'aUT{s_}'), (f'UTo{s_}←UT', f'aUTo{s_}', 'start', f'aUT{s_}'),
                (f'UTd{s_}←UT', f'aUTd{s_}', 'start', f'aUT{s_}'), (f'VG{s_}←IIA', f'aVG{s_}', 'start', f'aIIA{s_}'), (f'IP{s_}←IIA', f'aIP{s_}', 'start', f'aIIA{s_}')]
    ck_ = TB.check(chk); ck_.update({f'anastomosis {k}': round(x, 2) for k, x in meet.items()})
    print('artery check (mm):', ck_); meas['artMax'] = max(ck_.values())

    # ---------------- vulva (স্কিম্যাটিক) আর female urethra
    G0 = np.array([XM, sym_bot[1] - 12, sym_bot[2] - 16])                 # glans clitoridis
    Uo = np.array([XM, (G0[1] + V0[1]) / 2 + 2, (G0[2] + V0[2]) / 2 - 2])  # external urethral orifice
    bnk = bl.vertices[np.argmin(bl.vertices[:, 2] + np.abs(bl.vertices[:, 0] - XM) * .3)]
    UR = TB.path('urethraF', np.vstack([bnk, (bnk + Uo) / 2 + [0, -4, 0], Uo]), '#f2e8cf', 3.2, 'pel', 'pel', mk=.5, show=['parts', 'vulva', 'rel'], step=3)
    meas['urethra'] = round(float(np.sum(np.linalg.norm(np.diff(UR, axis=0), axis=1))) / 10, 1)
    cc = nb['cc'].vertices
    VLV = []

    def vm(key, m, layer='vulva'):
        e = pack(F, key, key, m.vertices, m.faces, key=key); e['layer'] = layer; lay['meshes'].append(e)
    body_top = np.array([XM, sym_bot[1] + 2, sym_bot[2] - 6])
    for s_, sg in (('R', -1), ('L', 1)):
        root = cc[(cc[:, 1] > -110) & ((cc[:, 0] - XM) * sg > 3)]
        order = np.argsort(-root[:, 1]); rp = root[order]
        crus = np.array([rp[(np.abs(rp[:, 1] - yy) < 3)].mean(0) for yy in np.linspace(rp[:, 1].max() - 4, -110, 6) if (np.abs(rp[:, 1] - yy) < 3).any()])
        crus = np.vstack([crus * [1, 1, 1] + [0, 0, 2], body_top + [sg * 3, 0, 0]])
        m, _, _ = ring_loft(smooth_path(crus, 3), lambda f: 3.2 - .6 * f, nS=14)
        vm('clitCrus', m)
        if s_ == 'R': lm('clitCrus', crus[2], [0, -1, 0], ['vulva'])
        # bulb of vestibule: vaginal orifice-এর পাশে, পেছনের মাথায় greater vestibular gland
        bc = (Uo + V0) / 2 + np.array([sg * 13, 4, 0])
        el = trimesh.creation.icosphere(3, 1.0); el.vertices *= [5, 15, 8]
        R_ = trimesh.geometry.align_vectors([0, 1, 0], unit(V0 - Uo + [0, 6, 0])); el.apply_transform(R_); el.apply_translation(bc)
        vm('bulb', el)
        if s_ == 'R': lm('bulb', bc + [sg * 5, 0, -4], [sg, -.3, -.5], ['vulva'])
        gv = trimesh.creation.icosphere(2, 5.0); gv.apply_translation(V0 + np.array([sg * 12, 12, 2]))
        vm('gvg', gv)
        if s_ == 'R': lm('gvg', V0 + np.array([sg * 16, 12, 0]), [sg, 0, -.4], ['vulva'])
        # labium majus আর minus: সামনে থেকে পেছনে লম্বা ভাঁজ
        mons_c = np.array([XM, sym_top[1] - 18, sym_top[2] - 22])
        per = np.array([XM, V0[1] + 22, V0[2] - 4])
        LJ = np.array([mons_c + [sg * 12, 2, -12], G0 + [sg * 19, -2, -8], Uo + [sg * 21, 0, -8], V0 + [sg * 19, 4, -8], per + [sg * 8, 0, -4]])
        m, _, _ = ring_loft(smooth_path(LJ, 3), lambda f: 3 + 5 * np.sin(np.pi * np.clip(f, 0, 1)) ** .7, nS=20)
        m.vertices[:] = m.vertices + np.c_[np.zeros(len(m.vertices)), np.zeros(len(m.vertices)), -np.abs(m.vertices[:, 0] - XM) * 0]
        vm('labMaj', m)
        if s_ == 'R': lm('labMaj', LJ[2] + [sg * 9, 0, -4], [sg, 0, -.5], ['vulva'])
        LN = np.array([G0 + [sg * 4, 2, -3], Uo + [sg * 8, 0, -5], V0 + [sg * 8, 2, -6], V0 + [sg * 3, 12, -5]])
        m, _, _ = ring_loft(smooth_path(LN, 2), lambda f: 1.2 + 3 * np.sin(np.pi * np.clip(f, 0, 1)), nS=14)
        m.vertices[:] = XM + (m.vertices - [XM, 0, 0]) * [1, 1, 1]
        m.vertices[:, 0] = np.where(True, m.vertices[:, 0], 0)
        vm('labMin', m)
        if s_ == 'R': lm('labMin', LN[1] + [sg * 3, 0, -4], [sg, 0, -.5], ['vulva'])
    m, _, _ = ring_loft(np.vstack([body_top, (body_top + G0) / 2 + [0, -3, 2], G0]), lambda f: 4.0 - 1.0 * f, nS=16)
    vm('clitBody', m); lm('clitBody', (body_top + G0) / 2 + [0, -6, 2], [0, -1, .3], ['vulva'])
    gl = trimesh.creation.icosphere(3, 4.2); gl.apply_translation(G0); vm('clitGlans', gl); lm('clitGlans', G0 + [0, -4, -1], [0, -1, -.3], ['vulva'])
    mo = trimesh.creation.icosphere(3, 1.0); mo.vertices *= [32, 12, 20]; mo.apply_translation(np.array([XM, sym_top[1] - 16, sym_top[2] - 6])); vm('mons', mo)
    lm('mons', np.array([XM, sym_top[1] - 28, sym_top[2] - 4]), [0, -1, 0], ['vulva'])
    hy = [V0 + np.array([np.cos(a) * 9, 0, 0]) + rotx(np.array([0, 0, 1.0]), 0) * 0 + npost * np.sin(a) * 6 for a in np.linspace(0, 2 * np.pi, 25)]
    TB.raw('hymen', np.array(hy), '#ffc2d1', 1.2, 'vulva', 'vulva', caps=False)
    lm('hymen', hy[6], [0, -.3, -1], ['vulva'])
    lm('extUo', Uo, [0, -.4, -1], ['vulva', 'parts'])
    lm('vagOr', V0 + npost * 6 - dv * 2, [0, -.2, -1], ['vulva', 'vagina'])
    lm('perBody', (V0 + anus) / 2 + [0, 0, -4], [0, 0, -1], ['vulva', 'rel'])
    meas['perineum'] = round(float(np.linalg.norm(V0 - anus)) / 10, 1)

    # ---------------- vein, lymph
    for s_, sg in (('R', -1), ('L', 1)):
        o = OV[s_]
        for j in range(4):
            ph = j * np.pi / 2
            pts = [o['ant'] + np.array([sg * np.cos(ph) * 3, -2, np.sin(ph) * 5])] + [o['top'] + [sg * np.cos(ph + u * 7) * 4, -5 + np.sin(ph + u * 7) * 3, 4 + u * 14] for u in np.linspace(0, 1, 6)]
            TB.path(f'vPP{j}{s_}', np.vstack([pts, o['br'] + [sg * 3, -2, 2]]), '#4361ee', .7, 'vein', 'vein', mk=.4 if j == 0 else None, show='vein', step=4)
        dst = nb['ivc'].vertices if s_ == 'R' else nb['lrv'].vertices
        dpt = dst[np.argmin(np.linalg.norm(dst - (ra0 + [sg * 10, 0, -15 if s_ == 'R' else 0]), axis=1))]
        ps = nb['psoas' + s_].vertices; zm = (o['br'][2] + dpt[2]) / 2; psl = ps[np.abs(ps[:, 2] - zm) < 5]
        TB.path(f'vOV{s_}', np.vstack([o['br'] + [sg * 3, -2, 2], np.array([psl[:, 0].mean() + sg * -4, psl[:, 1].min() - 3, zm]), dpt]), '#4361ee', 1.5, 'vein', 'vein', mk=.6, show='vein')
        UT = o['UT']; iv = nb['iiv' + s_].vertices
        ivp = iv[np.argmin(np.linalg.norm(iv - (UT[0] + [0, 8, -6]), axis=1))]
        plex = [mU.vertices[np.argmin(np.linalg.norm(mU.vertices - (I + ute.E1[0] * sg * 13 + uc * u_ + ute.T[0] * 0), axis=1))] + np.array([sg * 4, 3, 0]) for u_ in np.linspace(-10, 20, 6)]
        TB.raw(f'vUP{s_}', smooth_path(np.array(plex), 3), '#4361ee', 1.4, 'vein', 'vein', .5, 'vein')
        TB.path(f'vUT{s_}', np.vstack([plex[2], (plex[2] + ivp) / 2 + [0, 6, -8], ivp]), '#4361ee', 1.4, 'vein', 'vein', mk=.6, show='vein')
    NODES = dict(lnPA=[ra0 + [-20, -8, -25], ra0 + [30, -8, -25]], lnEI=[nb['eiaR'].vertices.mean(0) + [8, 6, 0], nb['eiaL'].vertices.mean(0) + [-8, 6, 0]],
                 lnII=[nb['iiaR'].vertices.mean(0), nb['iiaL'].vertices.mean(0)], lnSac=[sv[np.argmin(sv[:, 1] + np.abs(sv[:, 2] - 870) * 2)] + [s * 10, -4, 0] for s in (-1, 1)],
                 lnSI=[OV['R']['sup'] + [-25, -8, -10], OV['L']['sup'] + [25, -8, -10]], lnPC=[TB.pts['aUTR'][0] * 0 + (OV['R']['UT'][len(OV['R']['UT']) // 3]), OV['L']['UT'][len(OV['L']['UT']) // 3]])
    for k, pts in NODES.items():
        for q in pts:
            lay['spheres'].append(dict(key=k, p=F.tf(q).round(2).tolist(), r=3.0 if k != 'lnPC' else 2.2, col='#70e000', layer='lymph', group='lymph'))
        lm(k, pts[0], [0, -1, 0], ['lymph'])

    # ---------------- পাউচ আর বিশেষ বিন্দু
    lm('pouchD', E + npost * 16 + uc * 2, npost, ['rel', 'section'])
    lm('pouchUV', I - npost * 12 + ub * 10, -npost, ['rel', 'section'])
    lm('extOs', E - uc * 1.5, -uc, ['section', 'uterus'])
    lm('intOs', I - uc * 3, [1, 0, 0], ['section'])
    lm('fornA', Vq - npost * 9 + dv * 2, -npost, ['section', 'vagina'])
    lm('fornP', Vq + npost * 10 + dv * 2, npost, ['section', 'vagina'])
    lm('fornL', Vq + vag.E1[-1] * 16, [1, 0, 0], ['vagina'])
    lm('cavity', ute.C[int(len(ute.C) * .75)], [1, 0, 0], ['section'])
    lm('canal', (E + I) / 2, [1, 0, 0], ['section'])
    for s_, sg in (('R', -1), ('L', 1)):
        lm(f'fossa{s_}', OV[s_]['c'] + [sg * 4, 8, -10], [sg, 0, 0], ['ovary'])
        lm(f'ureX{s_}', OV[s_]['ul'], [0, 1, 0], ['ovary', 'rel'])
    meas['pouch'] = round(float(((Vq + npost * 10)[2] - anus[2])) / 10, 1)

    # ---------------- context
    GRP = dict(bladder=('bladder', 'pel'), rectum=('rectum', 'pel'), pcR=('muscle', 'mus'), pcL=('muscle', 'mus'), icR=('muscle', 'mus'), icL=('muscle', 'mus'),
               prR=('muscle', 'mus'), prL=('muscle', 'mus'), eas=('muscle', 'mus'), oiR=('muscle', 'mus'), oiL=('muscle', 'mus'), piR=('muscle', 'mus'), piL=('muscle', 'mus'),
               hipR=('bone2', 'bone'), hipL=('bone2', 'bone'), sacrum=('bone2', 'bone'), ureR=('ureter', 'pel'), ureL=('ureter', 'pel'),
               eiaR=('artery', 'vmesh'), eiaL=('artery', 'vmesh'), eivR=('vein', 'vmesh'), eivL=('vein', 'vmesh'), iivR=('vein', 'vmesh'), iivL=('vein', 'vmesh'),
               ivc=('vein', 'vmesh'), lrv=('vein', 'vmesh'), psoasR=('muscle', 'post'), psoasL=('muscle', 'post'))
    KEY = dict(pcR='levator', pcL='levator', icR='levator', icL='levator', prR='puborectalis', prL='puborectalis', oiR='oi', oiL='oi', piR='piri', piL='piri',
               hipR='hip', hipL='hip', ureR='ureter', ureL='ureter', eiaR='eia', eiaL='eia', eivR='eiv', eivL='eiv', iivR='iiv', iivL='iiv', psoasR='psoas', psoasL='psoas')
    NF = dict(hipR=3000, hipL=3000, sacrum=2500)
    for k, (g_, lyr) in GRP.items():
        crop = (lambda q: q[:, 2] > nb['raR'].vertices[:, 2].min() - 220) if k in ('ivc', 'psoasR', 'psoasL') else None
        add_ctx(lay, F, k, nb[k], g_, lyr, NF.get(k, 1500), key=KEY.get(k, k), crop=crop)
    add_ctx(lay, F, 'sigmoid', sig, 'colon', 'pel', 1500, key='sigmoid')
    meas['c'] = dict(ut=F.tf(ute.C[int(len(ute.C) * .6)]).round(1).tolist(), cx=F.tf(E).round(1).tolist(), ovR=F.tf(OV['R']['c']).round(1).tolist(),
                     vul=F.tf(Uo).round(1).tolist())
    meas['cut'] = dict(x=round(float(F.tf(np.array([XM, 0, 0]))[0]), 1))
    for s_ in 'RL':
        meas['ov' + s_]['c'] = F.tf(OV[s_]['c']).round(1).tolist()
    write_js(os.path.join(OUT, 'core.js'), 'window.DATA', dict(scale=0.02, meshes=meshes, lm=LM, meas=meas))
    write_js(os.path.join(OUT, 'layers.js'), 'window.LAYERS', lay)
    for e_ in meshes: print(e_['name'], sorted(set(np.frombuffer(__import__('base64').b64decode(e_['p']), np.uint8).tolist())), sorted(set(np.frombuffer(__import__('base64').b64decode(e_['r']), np.uint8).tolist())))
    print('মাপ:', json.dumps(meas, ensure_ascii=False))


if __name__ == '__main__':
    main()
