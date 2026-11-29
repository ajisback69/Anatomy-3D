"""Oesophagus: BodyParts3D FMA7131, ভাগ, সম্পর্ক, constriction আর বাঁক স্ক্যান থেকে মাপা।

ব্যবহার: python pipeline/oesophagus.py → bones/oesophagus/data/core.js, layers.js
লেখা: Datta I, Chapter 8 (Oesophagus), বইয়ের পৃ. 93–95; abdominal part পৃ. 160।
p: 1 cervical, 2 thoracic, 3 abdominal
r: পাশের structure-এর সাথে ছোঁয়া (REG id নিচে)
"""
import os, sys, json
import numpy as np
import trimesh
from scipy.spatial import cKDTree
sys.path.insert(0, os.path.dirname(__file__))
from common import load, Frame, decimate, pack, write_js, STL
from lungs import unit, b64

OUT = os.path.join(os.path.dirname(__file__), '..', 'bones', 'oesophagus', 'data')
VERT = [('C5', 'FMA12523'), ('C6', 'FMA12524'), ('C7', 'FMA12525'), ('T1', 'FMA9165'), ('T2', 'FMA9187'), ('T3', 'FMA9209'), ('T4', 'FMA9248'),
        ('T5', 'FMA9922'), ('T6', 'FMA9945'), ('T7', 'FMA9968'), ('T8', 'FMA9991'), ('T9', 'FMA10014'), ('T10', 'FMA10037'), ('T11', 'FMA10059'),
        ('T12', 'FMA10081'), ('L1', 'FMA13072')]
NB = dict(trachea='FMA7394', bronchus='FMA7409', aoArch='FMA3768', aoDesc='FMA3784', heart='FMA7274', lsca='FMA4694', lcca='FMA4058',
          dia='FMA13295', stomach='FMA7148', liver='FMA7197', pv='FMA66643', pa='FMA66326', rlungL='FMA7337', rlungU='FMA7333',
          llungL='FMA7371', llungU='FMA7370')
# REG id
R_PLAIN, R_TRACH, R_LBR, R_ARCH, R_DAO, R_HEART, R_VERT, R_DIA, R_RLUNG, R_LLUNG, R_STOM, R_LIVER, R_LSCA = 1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14


def main():
    raw = load('FMA7131')
    sub = raw.subdivide().subdivide()
    trimesh.smoothing.filter_taubin(sub, iterations=10)
    nb = {k: load(f) for k, f in NB.items()}
    vert = {k: load(f) for k, f in VERT}
    man = load('FMA7486')
    C0 = (raw.bounds[0] + raw.bounds[1]) / 2
    F = Frame(C0)
    LM, meas = [], {}

    def lm(id_, p, n, **kw):
        LM.append(dict(id=id_, p=F.tf(p).round(2).tolist(), n=unit(F.tf_dir(n)).round(3).tolist(), **kw))

    def level(z):
        best = None
        for k, m in vert.items():
            body_ = m.vertices[m.vertices[:, 1] < np.percentile(m.vertices[:, 1], 35)]
            lo, hi = body_[:, 2].min(), body_[:, 2].max()
            d = 0 if lo <= z <= hi else min(abs(z - lo), abs(z - hi))
            if best is None or d < best[1]:
                best = (k, d, lo, hi)
        k, d, lo, hi = best
        if d > 0:
            return f'{k} (কাছে)'
        f = (z - lo) / (hi - lo)
        return f'{k} ({"upper" if f > .66 else "lower" if f < .33 else "middle"} part)'

    v, f = sub.vertices, sub.faces
    vn = sub.vertex_normals
    # কেন্দ্ররেখা ও প্রস্থ
    zs = np.arange(v[:, 2].min() + 1.5, v[:, 2].max() - 1, 3)
    cl, wd = [], []
    for z in zs:
        b = v[np.abs(v[:, 2] - z) < 1.5]
        if len(b) < 6:
            cl.append(cl[-1] if cl else v.mean(0)); wd.append(np.nan); continue
        cl.append(b.mean(0)); wd.append(np.sqrt(np.ptp(b[:, 0]) * np.ptp(b[:, 1])))
    cl = np.array(cl); wd = np.array(wd)
    seg = np.r_[0, np.cumsum(np.linalg.norm(np.diff(cl[::-1], axis=0), axis=1))][::-1]   # উপর থেকে দূরত্ব
    top_z, bot_z = v[:, 2].max(), v[:, 2].min()
    meas['len'] = round(float(seg[0]) / 10, 1)
    # thoracic inlet: manubrium-এর উপরের কিনারা (jugular notch); hiatus: diaphragm-এর সাথে ছোঁয়ার মাঝখান
    inlet_z = man.vertices[:, 2].max()
    dd = cKDTree(nb['dia'].vertices).query(v)[0]
    hz = v[dd < 3, 2]
    hiatus_z = float(np.median(hz)) if len(hz) else bot_z + 15
    abd_z = float(hz.min()) if len(hz) else bot_z
    p = np.where(v[:, 2] > inlet_z, 1, np.where(v[:, 2] > abd_z, 2, 3)).astype(np.uint8)
    def L(z):
        i = int(np.argmin(np.abs(zs - z))); return float(seg[i])
    meas['cerv'] = round(L(inlet_z) / 10, 1)
    meas['thor'] = round((L(abd_z) - L(inlet_z)) / 10, 1)
    meas['abd'] = round((seg[0] - L(abd_z)) / 10, 1) if abd_z > bot_z else 0
    meas['topLevel'] = level(top_z); meas['hiatusLevel'] = level(hiatus_z); meas['endLevel'] = level(bot_z)

    # ---- সম্পর্ক (ছোঁয়া)
    r = np.full(len(v), R_PLAIN, np.uint8)
    D = {k: cKDTree(m.vertices).query(v)[0] for k, m in nb.items()}
    vt = cKDTree(np.vstack([m.vertices for m in vert.values()])); dv = vt.query(v)[0]
    r[dv < 6] = R_VERT
    for k, rid, th in (('rlungL', R_RLUNG, 4), ('rlungU', R_RLUNG, 4), ('llungL', R_LLUNG, 4), ('llungU', R_LLUNG, 4), ('heart', R_HEART, 5),
                       ('aoDesc', R_DAO, 4), ('aoArch', R_ARCH, 5), ('lsca', R_LSCA, 5), ('bronchus', R_LBR, 4), ('trachea', R_TRACH, 4),
                       ('liver', R_LIVER, 5), ('stomach', R_STOM, 4), ('dia', R_DIA, 3)):
        m_ = D[k] < th
        if k == 'bronchus':
            m_ &= v[:, 0] > C0[0] - 3     # left bronchus
        r[m_] = rid
    nbrs = sub.vertex_neighbors
    for _ in range(4):
        r2 = r.copy()
        for i, nb_ in enumerate(nbrs):
            vals, cnt = np.unique(r[nb_], return_counts=True)
            if cnt.max() > len(nb_) / 2:
                r2[i] = vals[np.argmax(cnt)]
        r = r2

    # ---- constriction: আসল সরু জায়গা আর বইয়ের চার জায়গা (শুরু, arch, left bronchus, diaphragm)
    arch_z = float(np.median(v[D['aoArch'] < 6, 2])) if (D['aoArch'] < 6).any() else None
    lbr_z = float(np.median(v[(D['bronchus'] < 5) & (v[:, 0] > C0[0] - 3), 2])) if ((D['bronchus'] < 5) & (v[:, 0] > C0[0] - 3)).any() else None
    cons = [('consStart', top_z - 3), ('consArch', arch_z), ('consBronchus', lbr_z), ('consDia', hiatus_z)]
    wmed = np.nanmedian(wd)
    meas['wMed'] = round(float(wmed) / 10, 1)
    for k, z in cons:
        if z is None:
            continue
        i = int(np.argmin(np.abs(zs - z)))
        meas[k] = dict(level=level(z), fromTop=round(L(z) / 10, 1), fromIncisor=round(15 + L(z) / 10, 1),
                       w=round(float(np.nanmean(wd[max(0, i - 1):i + 2])) / 10, 1))
        c = cl[i]; q = v[np.argmin(np.linalg.norm(v - (c + np.array([0, -25, 0])), axis=1))]
        lm(k, q, [0, -1, 0], show='cons')
    # ---- বাঁক: মধ্যরেখা (vertebral body-র x) থেকে বাঁয়ে কতটা
    def midx(z):
        best = None
        for k_, m in vert.items():
            b = m.vertices[np.abs(m.vertices[:, 2] - z) < 6]
            if len(b) > 20:
                b = b[b[:, 1] < np.percentile(b[:, 1], 40)]
                return float(b[:, 0].mean())
        return None
    dev = []
    for lv_ in ('C7', 'T1', 'T3', 'T5', 'T7', 'T9', 'T10'):
        m = vert[lv_].vertices; z = float(m[m[:, 1] < np.percentile(m[:, 1], 35), 2].mean())
        if z < bot_z or z > top_z:
            continue
        i = int(np.argmin(np.abs(zs - z))); mx = midx(z)
        if mx is None:
            continue
        dev.append(dict(level=lv_, dx=round(float(cl[i][0] - mx) / 10, 1)))
        lm('dev_' + lv_, cl[i] + np.array([0, -13, 0]), [0, -1, 0], show='curve')
    meas['dev'] = dev
    meas['archZ'] = arch_z is not None

    # region বিন্দু
    for rid in np.unique(r):
        sel = np.where(r == rid)[0]
        if len(sel) < 15 or rid == R_PLAIN:
            continue
        c = v[sel].mean(0); i = sel[np.argmin(np.linalg.norm(v[sel] - c, axis=1))]
        lm(f'r~{int(rid)}', v[i], vn[i], show='rel')
    for pid in (1, 2, 3):
        sel = np.where(p == pid)[0]
        if len(sel) < 10:
            continue
        c = v[sel].mean(0); i = sel[np.argmin(np.linalg.norm(v[sel] - c - np.array([0, -15, 0]), axis=1))]
        lm(f'p~{pid}', v[i], [0, -1, 0])
    lm('cardiacEnd', v[np.argmin(v[:, 2])], [0, -1, -.5])
    meas['endLeftOfMid'] = round(float(v[np.argmin(v[:, 2])][0] - (midx(bot_z + 5) or 0)) / 10, 1)

    e = pack(F, 'eso', 'bone', v, f, regions=r, key='eso')
    e['p'] = b64(p, np.uint8)
    lay = dict(meshes=[], tubes=[], spheres=[], anchors={})
    # কেন্দ্ররেখা (বাঁক দেখাতে)
    lay['tubes'].append(dict(key='centreline', layer='curve', group='curve', col='#ffd43b', r=.9, pts=F.tf(cl[::3]).round(2).tolist()))
    # মধ্যরেখা: vertebral body-র x বরাবর খাড়া রেখা
    mid_pts = [np.array([midx(z) or C0[0], cl[int(np.argmin(np.abs(zs - z)))][1] + 6, z]) for z in np.linspace(bot_z + 2, top_z - 2, 12)]
    lay['tubes'].append(dict(key='midline', layer='curve', group='mid', col='#8ecae6', r=.6, pts=F.tf(np.array(mid_pts)).round(2).tolist()))

    def addl(k, m, group, layer, nfaces, key=None):
        vv, ff = decimate(m, nfaces)
        ee = pack(F, k, group, vv, ff, key=key or k); ee['layer'] = layer
        lay['meshes'].append(ee)
    G = dict(trachea=('trachea', 'organ'), bronchus=('trachea', 'organ'), aoArch=('artery', 'great'), aoDesc=('artery', 'great'), heart=('heart', 'organ'),
             lsca=('artery', 'great'), lcca=('artery', 'great'), dia=('muscle', 'muscle'), stomach=('stomach', 'abd'), liver=('liver', 'abd'),
             pv=('pvein', 'pulm'), pa=('pa', 'pulm'), rlungL=('lung', 'lung'), rlungU=('lung', 'lung'), llungL=('lung', 'lung'), llungU=('lung', 'lung'))
    carina = nb['trachea'].vertices[np.argmin(nb['trachea'].vertices[:, 2])]
    bv = nb['bronchus']; keepf = (np.linalg.norm(bv.vertices - carina, axis=1) < 55)[bv.faces].all(1)
    nb['bronchus'] = trimesh.Trimesh(bv.vertices, bv.faces[keepf], process=False); nb['bronchus'].remove_unreferenced_vertices()
    for k, m in nb.items():
        g, lyr = G[k]
        addl(k, m, g, lyr, {'heart': 6000, 'dia': 9000, 'bronchus': 8000, 'liver': 6000}.get(k, 2500), key='lung' if g == 'lung' else k)
    for k, m in vert.items():
        addl(k, m, 'vert', 'vert', 1200)
    for i, x in enumerate(['FMA7486', 'FMA7487']):
        addl('sternum%d' % i, load(x), 'clav', 'vert', 1500, key='sternum')
    write_js(os.path.join(OUT, 'core.js'), 'window.DATA', dict(scale=0.02, meshes=[e], lm=LM, meas=meas))
    write_js(os.path.join(OUT, 'layers.js'), 'window.LAYERS', lay)
    print('মাপ:', json.dumps(meas, ensure_ascii=False))
    print('region:', dict(zip(*[x.tolist() for x in np.unique(r, return_counts=True)])))


if __name__ == '__main__':
    main()
