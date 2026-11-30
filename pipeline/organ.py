"""Organ pipeline-এর কমন টুল (rectum থেকে শুরু): vertebra লেভেল, normal বরাবর relation, ভোটে মসৃণ, নলাকার organ-এর কেন্দ্ররেখা,
দেয়ালের বিন্দু, আশেপাশের context মেশ যোগ।"""
import numpy as np
import trimesh
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from common import load, decimate, pack
from vessels import unit

VERT = [('T9', 'FMA10014'), ('T10', 'FMA10037'), ('T11', 'FMA10059'), ('T12', 'FMA10081'), ('L1', 'FMA13072'), ('L2', 'FMA13073'), ('L3', 'FMA13074'), ('L4', 'FMA13075'),
        ('L5', 'FMA13076')]
DISC = [('T9/T10', 'FMA13506'), ('T10/T11', 'FMA13507'), ('T11/T12', 'FMA13508'), ('T12/L1', 'FMA13509'), ('L1/L2', 'FMA16033'), ('L2/L3', 'FMA16034'), ('L3/L4', 'FMA16035'), ('L4/L5', 'FMA16036'), ('L5/S1', 'FMA16037')]


class Levels:
    def __init__(self, names=None):
        self.vert = {}
        for k, x in VERT:
            if names and k not in names:
                continue
            try:
                self.vert[k] = load(x)
            except Exception:
                pass
        self.disc = {}
        for k, x in DISC:
            try:
                self.disc[k] = load(x)
            except Exception:
                pass
        body = lambda m: m.vertices[m.vertices[:, 1] < np.percentile(m.vertices[:, 1], 35)]
        self.BZ = {k: (body(m)[:, 2].min(), body(m)[:, 2].max()) for k, m in self.vert.items()}
        self.DZ = {k: (body(m)[:, 2].min(), body(m)[:, 2].max()) for k, m in self.disc.items()}
        self.XM = float(np.mean([body(m)[:, 0].mean() for m in self.vert.values()]))

    def __call__(self, z):
        for k, (lo, hi) in self.DZ.items():
            if lo + 1 <= z <= hi - 1:
                return f'{k} disc'
        best = None
        for k, (lo, hi) in self.BZ.items():
            dd = 0 if lo <= z <= hi else min(abs(z - lo), abs(z - hi))
            if best is None or dd < best[1]:
                best = (k, dd, lo, hi)
        k, dd, lo, hi = best
        if dd > 0:
            low = min(v[0] for v in self.BZ.values())
            if z < low - 10:
                return 'L5-এর নিচে (pelvis)'
            return f'{k} (কাছে)' if dd < 25 else f'{k}-এর উপরে'
        fr = (z - lo) / (hi - lo)
        return f'{k} ({"upper" if fr > .66 else "lower" if fr < .33 else "middle"} part)'


def graph(m):
    v = m.vertices; E = m.edges_unique; W = np.linalg.norm(v[E[:, 0]] - v[E[:, 1]], axis=1)
    return coo_matrix((np.r_[W, W], (np.r_[E[:, 0], E[:, 1]], np.r_[E[:, 1], E[:, 0]])), shape=(len(v), len(v))).tocsr()


def vote(lab, nbrs, it=4):
    lab = np.asarray(lab).copy()
    for _ in range(it):
        l2 = lab.copy()
        for i, nb_ in enumerate(nbrs):
            vals, cnt = np.unique(lab[nb_], return_counts=True)
            if cnt.max() > len(nb_) / 2:
                l2[i] = vals[np.argmax(cnt)]
        lab = l2
    return lab


def ball_major(v, lab, r=8.0, keep=None):
    t = cKDTree(v); out = lab.copy()
    for i, bl in enumerate(t.query_ball_point(v, r)):
        if keep is not None and lab[i] in keep:
            continue
        vals, cnt = np.unique(lab[bl], return_counts=True); out[i] = vals[np.argmax(cnt)]
    return out


def march(v, vn, ray, maxd=30, hit_r=3.5, step=2.0, start=1.5, sub=20000):
    """ray: [(মেশ, id)] → প্রতিটা vertex থেকে normal বরাবর প্রথম structure (id, দূরত্ব)"""
    PTS, PL = [], []
    for m, rid in ray:
        mv = m.vertices if hasattr(m, 'vertices') else np.asarray(m)
        if len(mv) > sub:
            mv = mv[::int(np.ceil(len(mv) / sub))]
        PTS.append(mv); PL.append(np.full(len(mv), rid))
    PTS = np.vstack(PTS); PL = np.concatenate(PL); TT = cKDTree(PTS)
    hit = np.zeros(len(v), int); hitd = np.full(len(v), np.inf)
    for d_ in np.arange(start, maxd, step):
        todo = np.where(hit == 0)[0]
        if not len(todo):
            break
        dq, iq = TT.query(v[todo] + vn[todo] * d_)
        ok = dq < hit_r
        hit[todo[ok]] = PL[iq[ok]]; hitd[todo[ok]] = d_
    return hit, hitd


def tube_axis(m, i_start, i_end_set, nbin=120):
    """নলাকার organ: শুরুর vertex আর শেষের vertex-সেট থেকে geodesic ratio s, bin-এর কেন্দ্ররেখা, arc, tangent, ব্যাসার্ধ"""
    v = m.vertices; G = graph(m)
    gA = dijkstra(G, indices=[i_start], min_only=True)
    ringA = np.where(gA < 8)[0]
    gA = dijkstra(G, indices=ringA, min_only=True); gB = dijkstra(G, indices=np.atleast_1d(i_end_set), min_only=True)
    s = gA / (gA + gB + 1e-9)
    bins = np.clip((s * nbin).astype(int), 0, nbin - 1)
    cl = np.array([v[bins == b].mean(0) if (bins == b).any() else np.full(3, np.nan) for b in range(nbin)])
    for b in range(nbin):
        if np.isnan(cl[b]).any():
            cl[b] = cl[b - 1] if b else cl[~np.isnan(cl).any(1)][0]
    rb = np.array([np.median(np.linalg.norm(v[bins == b] - cl[b], axis=1)) if (bins == b).sum() > 3 else 10 for b in range(nbin)])
    for _ in range(4):
        cl[1:-1] = (cl[:-2] + 2 * cl[1:-1] + cl[2:]) / 4
    arc = np.r_[0, np.cumsum(np.linalg.norm(np.diff(cl, axis=0), axis=1))]
    tg = np.gradient(cl, axis=0); tg /= np.linalg.norm(tg, axis=1)[:, None]
    return s, bins, cl, arc, tg, rb


def wall(v, vn, bins, cl, b, d, inset=0.0):
    """bin b-তে দিক d-র দিকে দেয়ালের বিন্দু (inset > 0 = ভেতরে, < 0 = বাইরে)"""
    idx = np.where(bins == b)[0]
    if not len(idx):
        return cl[b]
    q = idx[np.argmax((v[idx] - cl[b]) @ unit(d))]
    return v[q] - vn[q] * inset


def frame_at(t_, ref=(0, -1.0, 0)):
    a = np.asarray(ref, float); a = a - (a @ t_) * t_
    a = unit(a) if np.linalg.norm(a) > 1e-6 else unit(np.cross(t_, [0, 0, 1]))
    return a, unit(np.cross(t_, a))


def ring_pts(v, vn, bins, cl, tg, b, inset=1.0, n=24, arc=(0, 360), ref=(0, -1.0, 0)):
    a, c = frame_at(tg[b], ref)
    out = []
    for th in np.radians(np.linspace(arc[0], arc[1], n)):
        out.append(wall(v, vn, bins, cl, b, np.cos(th) * a + np.sin(th) * c, inset))
    return np.array(out)


def add_ctx(lay, F, k, m, group, layer, nfaces=2000, key=None, crop=None):
    if crop is not None:
        keep = crop(m.vertices)[m.faces].all(1)
        m = trimesh.Trimesh(m.vertices, m.faces[keep], process=False); m.remove_unreferenced_vertices()
        if not len(m.faces):
            return
    vv, ff = decimate(m, nfaces)
    if len(vv) > 65000:
        vv, ff = decimate(trimesh.Trimesh(vv, ff), 60000)
    ee = pack(F, k, group, vv, ff, key=key or k); ee['layer'] = layer
    lay['meshes'].append(ee)


def sheet(lay, F, key, group, layer, A, B, n=6):
    """দুই রেখা A, B (সমান বিন্দু) জুড়ে পর্দা"""
    A = np.asarray(A); B = np.asarray(B); m_ = len(A)
    V = np.vstack([A * (1 - u) + B * u for u in np.linspace(0, 1, n)]); Fc = []
    for ui in range(n - 1):
        for k in range(m_ - 1):
            a_ = ui * m_ + k; Fc += [[a_, a_ + 1, a_ + m_], [a_ + 1, a_ + m_ + 1, a_ + m_]]
    Fc = np.array(Fc); Fc = np.vstack([Fc, Fc[:, ::-1] + len(V)])     # উল্টো পিঠের জন্য আলাদা vertex, নইলে normal কাটাকাটি হয়ে দাগ পড়ে
    e = pack(F, key, group, np.vstack([V, V]), Fc, key=key); e['layer'] = layer; lay['meshes'].append(e)
    return V


def ring_tube(TB, key, P, col, r, layer, group, closed=True, mk=None, show=None):
    P = np.asarray(P)
    if closed:
        P = np.vstack([P, P[:1]])
    TB.raw(key, P, col, r, layer, group, mk, show, caps=not closed)
