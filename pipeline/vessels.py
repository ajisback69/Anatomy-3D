"""Vessel/nerve আঁকার কমন টুল (stomach থেকে শেখা নিয়ম, এখন সব organ-এ):
  - scan-এর vessel মেশের কেন্দ্ররেখা (geodesic টুকরার গড়)
  - শুরু ও শেষ বিন্দু স্থির রেখে মসৃণ পথ (শাখা ঠিক উৎসের গায়ে, anastomosis ঠিক এক বিন্দুতে)
  - দুই মাথায় একই রঙের গোল টুপি (খোলা নলের মুখ বা জোড়ের ফাঁক দেখা যায় না)
  - প্রতিটা জোড়ার দূরত্ব যাচাই
"""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.interpolate import splprep, splev


def unit(x):
    x = np.asarray(x, float)
    return x / (np.linalg.norm(x) + 1e-12)


def centreline(m, start, step=3.0):
    mm = m if len(m.vertices) > 200 else m.subdivide()
    V = mm.vertices; E = mm.edges_unique; W = np.linalg.norm(V[E[:, 0]] - V[E[:, 1]], axis=1)
    G = coo_matrix((np.r_[W, W], (np.r_[E[:, 0], E[:, 1]], np.r_[E[:, 1], E[:, 0]])), shape=(len(V), len(V))).tocsr()
    i0 = int(np.argmin(np.linalg.norm(V - start, axis=1)))
    gd = dijkstra(G, indices=[i0], min_only=True)
    gd[~np.isfinite(gd)] = 0
    out = []
    for d0 in np.arange(0, gd.max() + step, step):
        sel = (gd >= d0) & (gd < d0 + step)
        if sel.sum() >= 3:
            out.append(V[sel].mean(0))
    return np.array(out)


def oriented(C, origin):
    """কেন্দ্ররেখা origin-এর কাছের মাথা থেকে শুরু হোক"""
    return C if np.linalg.norm(C[0] - origin) <= np.linalg.norm(C[-1] - origin) else C[::-1]


def smooth_path(P, step=9.0, it=4):
    P = np.asarray(P, float)
    P = P[np.r_[True, np.linalg.norm(np.diff(P, axis=0), axis=1) > .8]]
    if len(P) < 2:
        return P
    Q = P.copy()
    for _ in range(it):
        Q[1:-1] = (Q[:-2] + 2 * Q[1:-1] + Q[2:]) / 4
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]
    nc = max(3, int(L[-1] / step) + 1)
    C = np.array([Q[np.argmin(np.abs(L - x))] for x in np.linspace(0, L[-1], nc)])
    C[0], C[-1] = P[0], P[-1]
    C = C[np.r_[True, np.linalg.norm(np.diff(C, axis=0), axis=1) > .5]]
    if len(C) == 2:
        return C[0] + np.linspace(0, 1, 20)[:, None] * (C[1] - C[0])
    tck, _ = splprep(C.T, s=0, k=min(3, len(C) - 1))
    return np.array(splev(np.linspace(0, 1, max(30, len(C) * 8)), tck)).T


class Tubes:
    """layers.js-এর tube/sphere আর core.js-এর marker একসাথে লেখে"""
    def __init__(self, lay, F, LM):
        self.lay, self.F, self.LM, self.pts = lay, F, LM, {}

    def lm(self, id_, q, n, show):
        self.LM.append(dict(id=id_, p=self.F.tf(q).round(2).tolist(), n=unit(self.F.tf_dir(n)).round(3).tolist(), show=show))

    def raw(self, key, P, col, r, layer, group, mk=None, show=None, caps=True):
        F = self.F
        P = np.asarray(P, float)
        if len(P) < 2 or np.linalg.norm(P[-1] - P[0]) < .5 and len(P) < 4:
            return
        self.pts[key] = P
        self.lay['tubes'].append(dict(key=key, layer=layer, group=group, col=col, r=round(float(r), 2), pts=F.tf(P).round(2).tolist()))
        self.lay['anchors'][key] = F.tf(P[len(P) // 2]).round(2).tolist()
        if caps:
            for q in (P[0], P[-1]):
                self.lay['spheres'].append(dict(key=key, p=F.tf(q).round(2).tolist(), r=round(float(r) * 1.02, 2), col=col, layer=layer, group=group))
        if mk is not None:
            self.lm(key, P[int((len(P) - 1) * mk)], [0, -1, 0], show)

    def path(self, key, P, col, r, layer='art', group='art', mk=None, show='blood', step=9.0):
        P = smooth_path(P, step)
        self.raw(key, P, col, r, layer, group, mk, show)
        return P

    def near(self, pt, key):
        return float(np.min(np.linalg.norm(self.pts[key] - pt, axis=1)))

    def check(self, pairs):
        """pairs: [(নাম, child_key, 'start'|'end', parent_key)] → দূরত্ব মিমি"""
        out = {}
        for nm, ck, end, pk in pairs:
            if ck in self.pts and pk in self.pts:
                q = self.pts[ck][0 if end == 'start' else -1]
                out[nm] = round(self.near(q, pk), 1)
        return out


def aorta_tube(ao_vertices, zc, half=35):
    """aorta-র কেন্দ্ররেখা (z-এর ওপর দ্বিঘাত মিল) আর ব্যাসার্ধ"""
    acl, arr = [], []
    for z in np.arange(zc - half, zc + half + 1, 5.0):
        sl = ao_vertices[np.abs(ao_vertices[:, 2] - z) < 2.5]
        if len(sl) > 6:
            c = sl.mean(0); acl.append(c); arr.append(np.median(np.linalg.norm(sl[:, :2] - c[:2], axis=1)))
    acl = np.array(acl); zz = acl[:, 2]
    acl = np.stack([np.polyval(np.polyfit(zz, acl[:, 0], 2), zz), np.polyval(np.polyfit(zz, acl[:, 1], 2), zz), zz], 1)
    return acl[::-1], float(np.median(arr))
