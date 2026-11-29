"""Spleen। BodyParts3D spleen FMA7196। লেখা: Datta I, The Alimentary System: Spleen, বইয়ের পৃ. 227–233 (PDF = বই + 14)।

জ্যামিতি: লম্বা অক্ষ = PCA; medial end (posterior extremity) = vertebral column-এর দিকের মাথা; impression = normal বরাবর march;
hilum = splenic artery/vein-এর ছোঁয়া; border = impression আর diaphragmatic surface-এর সীমারেখা; rib-এর সম্পর্ক = diaphragmatic surface-এর
সবচেয়ে কাছের left rib (৮–১২)।
p: 1 medial end, 2 lateral end, 3 diaphragmatic surface, 4 visceral surface
r: 1 diaphragmatic surface (মুক্ত), 2 visceral মুক্ত, 3 gastric impression, 4 renal impression, 5 colic impression, 6 pancreatic impression,
   7 hilum, 9 diaphragm, 10 suprarenal
t: segmental artery 1–5 (end artery; স্কিম্যাটিক ভাগ অক্ষ বরাবর)
ch.rib: 8–12 = কোন left rib-এর সবচেয়ে কাছে
"""
import os, sys, json
import numpy as np
import trimesh
from scipy.spatial import cKDTree
sys.path.insert(0, os.path.dirname(__file__))
from common import load, Frame, pack, write_js
from lungs import b64
from vessels import unit, centreline, oriented, smooth_path, Tubes, aorta_tube
from organ import Levels, vote, ball_major, march, add_ctx, sheet

OUT = os.path.join(os.path.dirname(__file__), '..', 'bones', 'spleen', 'data')
RIB = {8: 'FMA8310', 9: 'FMA8391', 10: 'FMA8472', 11: 'FMA8532', 12: 'FMA8534'}
NB = dict(stomach='FMA7148', kidL='FMA7205', colon='FMA14543nsn', panc='FMA7198nsn', dia='FMA13295', adrL='FMA15630', splA='FMA14773',
          splV='FMA14331', coel='FMA50737', aorta='FMA3784', lung='FMA7371', T10='FMA10037', cha='FMA14771', lga='FMA14768', liver='FMA7197')


def boundary_line(v, nbrs, lab, a, b, axis_c, axis):
    """lab==a আর lab==b-এর সীমার vertex → অক্ষ বরাবর সাজানো মসৃণ রেখা"""
    B = [i for i in np.where(lab == a)[0] if (lab[nbrs[i]] == b).any()]
    if len(B) < 8:
        return None
    P = v[B]; s_ = (P - axis_c) @ axis
    o = np.argsort(s_); P = P[o]; s_ = s_[o]
    bins = np.array_split(np.arange(len(P)), max(4, len(P) // 12))
    Q = np.array([P[bb].mean(0) for bb in bins if len(bb)])
    return smooth_path(Q, 8)


def main():
    raw = load('FMA7196')
    sp = raw.subdivide()
    trimesh.smoothing.filter_taubin(sp, iterations=5)
    v, f = sp.vertices, sp.faces
    assert len(v) < 65535, len(v)
    vn = sp.vertex_normals; nbrs = sp.vertex_neighbors
    nb = {k: load(x) for k, x in NB.items()}
    ribs = {k: load(x) for k, x in RIB.items()}
    LV = Levels()
    C0 = (v.min(0) + v.max(0)) / 2
    F = Frame(C0)
    LM, meas = [], {}
    lay = dict(meshes=[], tubes=[], spheres=[], anchors={})
    TB = Tubes(lay, F, LM); lm = TB.lm
    meas['vol'] = round(float(raw.volume) / 1000); meas['wt'] = round(float(raw.volume) / 1000 * 1.05)
    c = v.mean(0); U, S, Vt = np.linalg.svd(v - c, full_matrices=False)
    ax = Vt[0]
    if ax[1] > 0:                                                            # ax: medial (পেছনে) → lateral (সামনে) দিকে
        ax = -ax
    th_ax = Vt[2]
    pr = (v - c) @ ax
    meas['size'] = dict(L=round(float(np.ptp(pr)) / 10, 1), B=round(float(np.ptp((v - c) @ Vt[1])) / 10, 1), T=round(float(np.ptp((v - c) @ Vt[2])) / 10, 1))
    med = v[np.argmin(pr)]; lat = v[np.argmax(pr)]
    # medial end: T10 spine-এর লেভেল, মধ্যরেখা থেকে দূরত্ব
    t10 = nb['T10'].vertices; spine = t10[np.argmax(t10[:, 1])]
    meas['medEnd'] = dict(level=LV(float(med[2])), dx=round(float(med[0] - spine[0]) / 10, 1), dz=round(float(med[2] - spine[2]) / 10, 1))
    # অক্ষ বনাম left 10th rib: spleen-এর কাছের rib অংশের দিক
    r10 = ribs[10].vertices; near10 = r10[cKDTree(v).query(r10)[0] < 40]
    if len(near10) > 10:
        rc = near10.mean(0); _, _, Vr = np.linalg.svd(near10 - rc, full_matrices=False); rd = Vr[0]
        meas['axRib10'] = round(float(np.degrees(np.arccos(abs(rd @ ax)))))
        meas['axRib10dist'] = round(float(np.linalg.norm(np.cross(c - rc, rd))) / 10, 1)

    # ---------------- impression
    ray = [(nb['stomach'], 3), (nb['kidL'], 4), (nb['colon'], 5), (nb['panc'], 6), (nb['splA'], 7), (nb['splV'], 7), (nb['dia'], 9), (nb['adrL'], 10)]
    hit, hitd = march(v, vn, ray, maxd=24)
    lim = np.where(hit == 9, 6, np.where(hit == 7, 10, 18))
    r = np.ones(len(v), np.uint8)
    ok = (hit > 0) & (hitd < lim); r[ok] = hit[ok]
    # diaphragm যেদিকে = diaphragmatic surface; বাকিটা visceral
    r = vote(ball_major(v, r, 5.0), nbrs, 3)
    hil0 = np.where(r == 7)[0]
    u_ = unit((v[hil0].mean(0) if len(hil0) else v[np.isin(r, [3, 4])].mean(0)) - c)
    visf = ((vn @ u_) > -.05) | np.isin(r, [3, 4, 5, 6, 7, 10])
    visf = vote(visf.astype(np.uint8), nbrs, 6).astype(bool)
    r[(~visf) & np.isin(r, [3, 4, 5, 6, 10])] = 1
    r[(r == 1) & visf] = 2
    r[r == 9] = 1
    meas['regN'] = {int(a): int(b) for a, b in zip(*np.unique(r, return_counts=True))}
    p = np.where(visf, 4, 3).astype(np.uint8)
    fr = (pr - pr.min()) / np.ptp(pr)
    p[fr < .1] = 1; p[fr > .9] = 2
    p = vote(p, nbrs, 2)
    # segment (t): অক্ষ বরাবর ৫ ভাগ
    t = np.clip((fr * 5).astype(int) + 1, 1, 5).astype(np.uint8)
    # rib
    rd_ = np.full(len(v), np.inf); rib = np.zeros(len(v), np.uint8)
    for k, m in ribs.items():
        d = cKDTree(m.vertices).query(v)[0]; better = d < rd_; rd_[better] = d[better]; rib[better] = k
    rib[p == 4] = 0
    rib = np.where(rib == 0, 1, rib).astype(np.uint8)              # 1 = visceral (rib নয়)
    meas['ribPct'] = {int(k): round(100 * float((rib[p == 3] == k).mean())) for k in (8, 9, 10, 11, 12)}

    # ---------------- border, angle
    gas = r == 3; ren = r == 4
    lab = np.where(p == 3, 1, np.where(gas, 2, np.where(ren, 3, 4)))
    SB = boundary_line(v, nbrs, lab, 1, 2, c, ax); IB = boundary_line(v, nbrs, lab, 1, 3, c, ax); MB = boundary_line(v, nbrs, lab, 2, 3, c, ax)
    for k, P, col in (('supBorder', SB, '#ffb703'), ('infBorder', IB, '#219ebc'), ('intBorder', MB, '#8ecae6')):
        if P is not None and len(P) > 3:
            TB.raw(k, P + 0, col, 1.2, 'border', 'border', .5, ['parts'])
    # superior border-এর notch: lateral মাথার কাছে দুটো
    if SB is not None:
        for j, fr_ in enumerate((.72, .85)):
            lm(f'notch{j}', SB[int(len(SB) * fr_)], [0, 1, 0], ['parts'])
    # anterior basal angle = superior border + lateral end; posterior basal angle = inferior border + lateral end
    aba = SB[-1] if SB is not None else lat; pba = IB[-1] if IB is not None else lat
    lm('aba', aba, ax, ['parts', 'ribs']); lm('pba', pba, ax, ['parts'])
    # anterior basal angle কোন intercostal space-এ
    dd = sorted(((float(cKDTree(m.vertices).query(aba)[0]), k) for k, m in ribs.items()))
    meas['aba'] = dict(ribs=sorted([dd[0][1], dd[1][1]]), level=LV(float(aba[2])))
    lm('medEnd', med, -ax, ['parts']); lm('latEnd', lat, ax, ['parts'])

    # ---------------- vessel: aorta → coeliac → splenic (স্ক্যান) → hilum-এ ৫টা segmental; short gastric, left gastro-epiploic, pancreatic
    AC = dict(AO='#c62828', CT='#d00000', SP='#7209b7', SEG='#b5179e', SG='#e76f51', LGE='#f4a261', PB='#ffafcc')
    ao = nb['aorta'].vertices
    coel = nb['coel']; c0 = coel.vertices[np.argmin(cKDTree(ao).query(coel.vertices)[0])]
    acl_, ar_ = aorta_tube(ao, c0[2], half=35)
    TB.raw('aorta', acl_, AC['AO'], ar_, 'art', 'art', .5, 'blood')
    aon = lambda q: acl_[np.argmin(np.abs(acl_[:, 2] - q[2]))]
    CT = TB.path('aCT', np.vstack([aon(c0), oriented(centreline(coel, c0, 2.0), c0)]), AC['CT'], 3.0, mk=.6)
    spa = nb['splA']; sp0 = spa.vertices[np.argmin(np.linalg.norm(spa.vertices - CT[-1], axis=1))]
    hil = np.where(r == 7)[0]
    hc = v[hil].mean(0) if len(hil) else c + (v[np.argmin((v - c) @ th_ax)] - c) * .8
    SPc = oriented(centreline(spa, sp0, 3.0), CT[-1])
    cut = int(np.argmin(np.linalg.norm(SPc - hc, axis=1)))
    SP = TB.path('aSPL', np.vstack([CT[-1], SPc[:max(cut - 2, 3)]]), AC['SP'], 2.5, mk=.5, step=6)
    div = SP[-1]
    # hilum বরাবর ৫টা বিন্দু (অক্ষ বরাবর), প্রতিটা সেই segment-এর ভেতরের কেন্দ্রে
    vox = raw.voxelized(3.0).fill().points
    vfr = ((vox - c) @ ax - pr.min()) / np.ptp(pr)
    for k in range(1, 6):
        segc = vox[(vfr >= (k - 1) / 5) & (vfr < k / 5)].mean(0)
        hpt = v[hil[np.argmin(np.abs(fr[hil] - (k - .5) / 5))]] if len(hil) else hc
        TB.path(f'aSeg{k}', np.vstack([div, (div + hpt) / 2, hpt, segc]), AC['SEG'], 1.1, mk=.7 if k == 3 else None)
    # short gastric (৪টা) আর left gastro-epiploic: splenic-এর শেষ থেকে gastro-splenic ligament দিয়ে stomach-এ
    st = nb['stomach'].vertices; stt = cKDTree(st)
    hup = v[hil[np.argmax(fr[hil])]] if len(hil) else hc
    SPT = TB.path('aSPT', np.vstack([div, (div + hup) / 2 + [0, -3, 3], hup]), AC['SP'], 1.4, mk=.5)
    for j in range(4):
        o = SPT[int((len(SPT) - 1) * (.3 + .2 * j))]
        q = st[stt.query(o + [-10, -15, 15 + 6 * j])[1]]
        TB.path(f'aSG{j}', np.vstack([o, (o + q) / 2 + [0, -4, 4], q]), AC['SG'], .8, mk=.6 if j == 1 else None)
    lo = v[hil[np.argmin(fr[hil])]] if len(hil) else hc
    q = st[stt.query(lo + [-25, -20, -25])[1]]
    TB.path('aLGE', np.vstack([div, (div + q) / 2 + [0, -6, -6], q]), AC['LGE'], 1.1, mk=.6)
    pc = nb['panc'].vertices
    for j, fr_ in enumerate((.6, .8)):
        o = SP[int(len(SP) * fr_)]; q = pc[cKDTree(pc).query(o + [0, 0, -12])[1]]
        TB.path(f'aPB{j}', np.vstack([o, q]), AC['PB'], .7, mk=.5 if j == 0 else None)
    # splenic vein (স্ক্যান) hilum থেকে
    spv = nb['splV'].vertices
    TB.path('vSPL', oriented(centreline(nb['splV'], spv[np.argmax(spv[:, 0])], 3.0), hc), '#5a189a', 3.0, 'vein', 'vein', mk=.4, show='blood')
    chk = TB.check([('CT←aorta', 'aCT', 'start', 'aorta'), ('SPL←CT', 'aSPL', 'start', 'aCT')] + [(f'Seg{k}←SPL', f'aSeg{k}', 'start', 'aSPL') for k in range(1, 6)] +
                   [('SPT←SPL', 'aSPT', 'start', 'aSPL')] + [(f'SG{j}←SPT', f'aSG{j}', 'start', 'aSPT') for j in range(4)] + [('LGE←SPL', 'aLGE', 'start', 'aSPL'), ('PB0←SPL', 'aPB0', 'start', 'aSPL')])
    print('artery check (mm):', chk); meas['artMax'] = max(chk.values())
    # lymph node: hilum-এর node → pancreatico-splenic → coeliac
    for k, pts in (('lnHil', [hc + [-6, -4, 0]]), ('lnPS', [SP[int(len(SP) * x)] + [0, -4, -6] for x in (.4, .7)]), ('lnCoel', [CT[0] + [0, -10, -4]])):
        for q in pts:
            lay['spheres'].append(dict(key=k, p=F.tf(q).round(2).tolist(), r=2.8, col='#70e000', layer='lymph', group='lymph'))
        lm(k, pts[0], [0, -1, 0], ['blood'])

    # ---------------- ligament (স্কিম্যাটিক পর্দা)
    if len(hil) > 10:
        H = v[hil]; hs = (H - c) @ ax; o_ = np.argsort(hs); H = H[o_]
        lineH = np.array([H[int(i)] for i in np.linspace(0, len(H) - 1, 10)])
        # gastro-splenic: hilum-এর সামনের ঠোঁট → stomach
        front = lineH + np.array([-4, -6, 0])
        Gs = np.array([st[stt.query(q + [-20, -20, 0])[1]] for q in front])
        sheet(lay, F, 'gsLig', 'fold', 'lig', front, Gs, n=4); lm('gsLig', (front[5] + Gs[5]) / 2, [0, -1, 0], ['lig'])
        # lieno-renal: hilum-এর পেছনের ঠোঁট → left kidney-র সামনের পৃষ্ঠ
        kv = nb['kidL'].vertices; kt = cKDTree(kv)
        back = lineH + np.array([-2, 6, 0])
        Ks = np.array([kv[kt.query(q + [-15, 10, -10])[1]] for q in back])
        sheet(lay, F, 'lrLig', 'fold', 'lig', back, Ks, n=4); lm('lrLig', (back[5] + Ks[5]) / 2, [0, 1, 0], ['lig'])
        # lieno-phrenic: hilum-এর medial মাথা → diaphragm
        dv_ = nb['dia'].vertices; top = lineH[0]
        dq = dv_[cKDTree(dv_).query(top + [0, 15, 25])[1]]
        TB.raw('lpLig', smooth_path(np.array([top, (top + dq) / 2 + [0, 3, 0], dq]), 5), '#cdb4db', 1.6, 'lig', 'lig', .5, ['lig'])
    # phrenico-colic: left colic flexure → diaphragm (lateral end-এর নিচে)
    cv = nb['colon'].vertices; lf = cv[np.argmax(cv[:, 2] * .5 + cv[:, 0])]
    dq = nb['dia'].vertices[cKDTree(nb['dia'].vertices).query(lat + [10, 0, -20])[1]]
    TB.raw('pcLig', smooth_path(np.array([lf, (lf + dq) / 2 + [6, 0, 0], dq]), 6), '#cdb4db', 2.0, 'lig', 'lig', .5, ['lig'])

    # ---------------- marker
    for pid in np.unique(p):
        sel = np.where(p == pid)[0]; cc = v[sel].mean(0); i = sel[np.argmin(np.linalg.norm(v[sel] - cc, axis=1))]
        lm(f'p~{int(pid)}', v[i], vn[i], ['parts'])
    for rid in np.unique(r):
        sel = np.where(r == rid)[0]
        if rid in (1, 2) or len(sel) < 15:
            continue
        cc = v[sel].mean(0); i = sel[np.argmin(np.linalg.norm(v[sel] - cc, axis=1))]
        lm(f'r~{int(rid)}', v[i], vn[i], ['feat'])
    for k in (9, 10, 11):
        sel = np.where(rib == k)[0]
        if len(sel) > 15:
            cc = v[sel].mean(0); i = sel[np.argmin(np.linalg.norm(v[sel] - cc, axis=1))]
            lm(f'c~{k}', v[i], vn[i], ['ribs'])
    # ---------------- মেশ লেখা
    e = pack(F, 'spleen', 'bone', v, f, regions=r, key='spleen')
    e['p'] = b64(p, np.uint8); e['t'] = b64(t, np.uint8); e['ch'] = dict(rib=b64(rib, np.uint8))
    for k, m in ribs.items():
        add_ctx(lay, F, f'rib{k}', m, 'bone2', 'ribs', 1500, key=f'rib{k}')
    GRP = dict(stomach=('stomach', 'gi'), kidL=('kidney', 'retro'), adrL=('adrenal', 'retro'), colon=('colon', 'gi'), panc=('panc', 'retro'),
               dia=('muscle', 'dia'), lung=('lung', 'lung'), T10=('bone2', 'ribs'), liver=('liver', 'liver'))
    NF = dict(dia=6000, colon=3000, stomach=3000, lung=4000, liver=3000)
    for k, (g_, lyr) in GRP.items():
        crop = (lambda q: (q[:, 2] > C0[2] - 90) & (q[:, 2] < C0[2] + 90)) if k in ('colon', 'lung', 'dia') else None
        add_ctx(lay, F, k, nb[k], g_, lyr, NF.get(k, 1800), crop=crop)
    meas['c'] = dict(hil=F.tf(hc).round(1).tolist())
    write_js(os.path.join(OUT, 'core.js'), 'window.DATA', dict(scale=0.02, meshes=[e], lm=LM, meas=meas))
    write_js(os.path.join(OUT, 'layers.js'), 'window.LAYERS', lay)
    print('মাপ:', json.dumps(meas, ensure_ascii=False))


if __name__ == '__main__':
    main()
