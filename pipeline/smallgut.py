"""Jejunum ও ileum: BodyParts3D FMA7207 (jejunum), FMA7208 (ileum)। স্ক্যানে small gut অনেকগুলো আলাদা টুকরা (coil);
টুকরাগুলো ক্রমে সাজিয়ে (DJ flexure থেকে greedy chain, ileum উল্টো দিক থেকে ileo-caecal junction থেকে) দৈর্ঘ্য, ব্যাস, quarter মাপা।

ব্যবহার: python pipeline/smallgut.py → bones/smallgut/data/core.js, layers.js
লেখা: Datta I, The Alimentary System: Jejunum and Ileum, Mesentery, বইয়ের পৃ. 177–183 (PDF পৃ. = বই + 14)।
bone mesh: jej, ile; p: 1 jejunum, 2 ileum; t: 1 jejunal branches, 2 ileal branches, 3 ileocolic (শেষ অংশ)
ch.qtr: 1–4 quarter (arcade সংখ্যা); ch.border: 1 mesenteric, 2 antimesenteric; ch.peyer: 1 Peyer's patch (স্কিম্যাটিক)
"""
import os, sys, json
import numpy as np
import trimesh
from scipy.spatial import cKDTree
sys.path.insert(0, os.path.dirname(__file__))
from common import load, Frame, decimate, pack, write_js
from lungs import b64
from vessels import unit, centreline, oriented, smooth_path, Tubes, aorta_tube

OUT = os.path.join(os.path.dirname(__file__), '..', 'bones', 'smallgut', 'data')
VERT = [('L1', 'FMA13072'), ('L2', 'FMA13073'), ('L3', 'FMA13074'), ('L4', 'FMA13075'), ('L5', 'FMA13076')]
NB = dict(duo='FMA7206', colon='FMA14543nsn', app='FMA14542', aorta='FMA3784', ivc='FMA10951', sma='FMA14749', smv='FMA14332',
          sacrum='FMA16202', hipR='FMA16586', hipL='FMA16587', ureR='FMA15571', ureL='FMA15572', psoasR='FMA22342', psoasL='FMA22343',
          bladder='FMA15900', stomach='FMA7148', liver='FMA7197', panc='FMA7198nsn', kidR='FMA7204', kidL='FMA7205', recR='FMA13377', recL='FMA13378')


def main():
    nb = {k: load(x) for k, x in NB.items()}
    jej = load('FMA7207'); ile = load('FMA7208')
    vert = {}
    for k, x in VERT:
        try:
            vert[k] = load(x)
        except Exception:
            pass
    # ---------------- টুকরা আর তাদের কেন্দ্ররেখা
    segs = []
    for name, m in (('J', jej), ('I', ile)):
        for c in m.split(only_watertight=False):
            V = c.vertices; a = V[np.argmax(np.linalg.norm(V - V.mean(0), axis=1))]
            cl = centreline(c, a, 4.0)
            if len(cl) < 3:
                cl = np.array([V.min(0), V.mean(0), V.max(0)])
            segs.append(dict(n=name, m=c, cl=cl))
    dv = nb['duo'].vertices; td = cKDTree(dv)
    # duodenum-এর DJ প্রান্ত: duodenum-এর যে বিন্দু সবচেয়ে কাছের jejunum টুকরার প্রান্তের সবচেয়ে কাছে
    J = [i for i, s in enumerate(segs) if s['n'] == 'J']; I = [i for i, s in enumerate(segs) if s['n'] == 'I']
    cv = nb['colon'].vertices; tc = cKDTree(cv)

    def chain(ids, start_tree):
        d0 = [min(start_tree.query(segs[i]['cl'][0])[0], start_tree.query(segs[i]['cl'][-1])[0]) for i in ids]
        cur = ids[int(np.argmin(d0))]
        if start_tree.query(segs[cur]['cl'][-1])[0] < start_tree.query(segs[cur]['cl'][0])[0]:
            segs[cur]['cl'] = segs[cur]['cl'][::-1]
        order, gaps, left = [cur], [], set(ids) - {cur}
        while left:
            tip = segs[order[-1]]['cl'][-1]
            best = min(((np.linalg.norm(segs[j]['cl'][fl * -1 if fl else 0] - tip), j, fl) for j in left for fl in (0, 1)))
            d, j, fl = best
            if fl:
                segs[j]['cl'] = segs[j]['cl'][::-1]
            order.append(j); gaps.append(d); left.remove(j)
        return order, gaps
    oJ, gJ = chain(J, td)
    oI, gI = chain(I, tc)                 # ileo-caecal junction থেকে উল্টো দিকে
    oI = oI[::-1]
    for i in oI:
        segs[i]['cl'] = segs[i]['cl'][::-1]
    order = oJ + oI
    seglen = {i: float(np.linalg.norm(np.diff(segs[i]['cl'], axis=0), axis=1).sum()) for i in order}
    total = sum(seglen.values()); lenJ = sum(seglen[i] for i in oJ)
    cum, acc = {}, 0.0
    for i in order:
        cum[i] = acc; acc += seglen[i]
    allv = np.vstack([s['m'].vertices for s in segs]); C0 = (allv.min(0) + allv.max(0)) / 2
    F = Frame(C0)
    LM, meas = [], {}
    lay = dict(meshes=[], tubes=[], spheres=[], anchors={})
    TB = Tubes(lay, F, LM); lm = TB.lm
    meas['total'] = round(total / 10, 0); meas['jej'] = round(lenJ / 10, 0); meas['ile'] = round((total - lenJ) / 10, 0)
    meas['jejPct'] = round(100 * lenJ / total, 0)
    meas['nseg'] = len(segs); meas['gapMed'] = round(float(np.median(gJ + gI)), 1)
    # গড় ব্যাস: ক্ষেত্রফল / (π × দৈর্ঘ্য)
    for k, ids in (('dJ', oJ), ('dI', oI)):
        A = sum(segs[i]['m'].area for i in ids); Lk = sum(seglen[i] for i in ids)
        meas[k] = round(A / (np.pi * Lk) / 10, 1)

    # gut-এর কেন্দ্ররেখা বরাবর অবস্থান (০ = DJ flexure, ১ = ileo-caecal junction)
    GC, GP = [], []
    for i in order:
        cl = segs[i]['cl']; a = np.r_[0, np.cumsum(np.linalg.norm(np.diff(cl, axis=0), axis=1))]
        GC.append(cl); GP.append((cum[i] + a) / total)
    GC = np.vstack(GC); GP = np.concatenate(GP)
    def gc(pos):
        return GC[int(np.argmin(np.abs(GP - pos)))]

    # ---------------- root of mesentery: DJ flexure → right sacro-iliac joint (ileo-caecal junction-এর কাছে)
    dj = segs[oJ[0]]['cl'][0]
    sa = nb['sacrum'].vertices; hr = nb['hipR'].vertices
    si = sa[cKDTree(hr).query(sa)[0] < 5]
    si = si[si[:, 1] < np.percentile(si[:, 1], 30)] if len(si) > 10 else si
    sij = si.mean(0) if len(si) else segs[oI[-1]]['cl'][-1]
    icj = segs[oI[-1]]['cl'][-1]
    # root-এর পথ: posterior abdominal wall-এর সামনে, DJ থেকে sacro-iliac joint-এর দিকে (ileo-caecal junction-এর উপর দিয়ে)
    rootA = dj + np.array([0, 4, 0]); rootB = sij + (icj - sij) * .55
    root = np.array([rootA + (rootB - rootA) * t for t in np.linspace(0, 1, 40)])
    # posterior wall-এর সামনে টেনে আনা: vertebra/psoas/aorta-র সামনে ৮ মিমি
    wall = np.vstack([nb['aorta'].vertices, nb['ivc'].vertices, nb['psoasR'].vertices, nb['psoasL'].vertices] + [m.vertices for m in vert.values()])
    tw = cKDTree(wall)
    for k in range(1, len(root) - 1):
        q = root[k]
        near = wall[np.abs(wall[:, 0] - q[0]) < 8]
        near = near[np.abs(near[:, 2] - q[2]) < 8]
        if len(near):
            root[k, 1] = min(q[1], near[:, 1].min() - 8)
    root = smooth_path(root, 15)
    meas['root'] = round(float(np.linalg.norm(np.diff(root, axis=0), axis=1).sum()) / 10, 1)
    rootP = np.linspace(0, 1, len(root))
    def rt(t):
        return root[int(np.clip(round(t * (len(root) - 1)), 0, len(root) - 1))]
    lay['tubes'].append(dict(key='mesRoot', layer='mes', group='mesroot', col='#f2c14e', r=3.0, pts=F.tf(root).round(2).tolist()))
    for q in (root[0], root[-1]):
        lay['spheres'].append(dict(key='mesRoot', p=F.tf(q).round(2).tolist(), r=3.0, col='#f2c14e', layer='mes', group='mesroot'))
    lm('mesRoot', root[len(root) // 2], [0, -1, 0], ['mes'])
    # root যেসব structure পার হয় (কাছের structure, ক্রমে)
    cross = []
    for k_, nm in (('duo', 'duo3'), ('aorta', 'aorta'), ('ivc', 'ivc'), ('ureR', 'ureR'), ('psoasR', 'psoasR')):
        t_ = cKDTree(nb[k_].vertices); d, ix = t_.query(root)
        j = int(np.argmin(d))
        cross.append((nm, j, float(d[j])))
        lm('x_' + nm, root[j] + np.array([0, -4, 0]), [0, -1, 0], ['mes'])
    lm('x_sij', sij, [0, -1, 0], ['mes'])
    meas['cross'] = [c[0] for c in sorted(cross, key=lambda c: c[1])]

    # ---------------- প্রতিটা vertex: অবস্থান, quarter, mesenteric/antimesenteric border
    out_meshes = []
    for name, ids in (('jej', oJ), ('ile', oI)):
        Vs, Fs, POS, BR, off = [], [], [], [], 0
        for i in ids:
            m = segs[i]['m']; cl = segs[i]['cl']
            a = np.r_[0, np.cumsum(np.linalg.norm(np.diff(cl, axis=0), axis=1))]
            tcl = cKDTree(cl); _, ix = tcl.query(m.vertices)
            pos = (cum[i] + a[ix]) / total
            # mesenteric border: centreline থেকে root-এর দিকে মুখ
            rp = np.array([rt(pp) for pp in pos])
            br = np.einsum('ij,ij->i', m.vertices - cl[ix], np.array([unit(x) for x in (rp - cl[ix])]))
            rad = np.linalg.norm(m.vertices - cl[ix], axis=1) + 1e-6
            Vs.append(m.vertices); Fs.append(m.faces + off); POS.append(pos); BR.append(br / rad); off += len(m.vertices)
        V = np.vstack(Vs); Fc = np.vstack(Fs); POS = np.concatenate(POS); BR = np.concatenate(BR)
        out_meshes.append((name, V, Fc, POS, BR))

    # ---------------- arteries: aorta → SMA → root-এ নেমে → jejunal/ileal শাখা, arcade, vasa recta; শেষে ileocolic
    AC = dict(AO='#c62828', SMA='#9d0208', J='#e63946', I='#7b2cbf', IC='#2a9d8f', VR='#ff8fa3')
    ao = nb['aorta'].vertices; sma = nb['sma']
    s0 = sma.vertices[np.argmin(cKDTree(ao).query(sma.vertices)[0])]
    acl, ar = aorta_tube(ao, s0[2], half=40)
    TB.raw('aorta', acl, AC['AO'], ar, 'art', 'art', .3, 'blood')
    SMA0 = oriented(centreline(sma, s0), s0)
    aon = acl[np.argmin(np.abs(acl[:, 2] - s0[2]))]
    # root-এ ঢোকার জায়গা: duodenum-এর third part-এর সামনে
    tdu = cKDTree(dv); jx = int(np.argmin(tdu.query(root)[0]))
    entry = root[jx] + np.array([0, -6, 0])
    trunk = np.vstack([aon, SMA0, (SMA0[-1] + entry) / 2 + [0, -6, 0], entry] + [root[k] + np.array([3, -5, 0]) for k in range(jx + 2, len(root) - 2)])
    T = TB.path('aSMA', trunk, AC['SMA'], 2.8, mk=.25, step=10)
    Tlen = np.r_[0, np.cumsum(np.linalg.norm(np.diff(T, axis=0), axis=1))]
    i_entry = int(np.argmin(np.linalg.norm(T - entry, axis=1)))
    NBR = 16
    branches = []
    GR = 10.0                                                         # gut-এর গড় ব্যাসার্ধ (মিমি), vasa recta শেষ হয় এর গায়ে

    def toward_root(pos):
        g = gc(pos); return g, unit(rt(pos) - g)

    def dlast(pos):
        return 40.0 if pos < lenJ / total else 12.5                   # vasa recta: jejunum ~৪ সেমি, ileum ~১.২৫ সেমি (Datta)

    def ntier(pos):
        return min(4, 1 + int(pos * 4))                               # quarter অনুযায়ী arcade ১ → ৪

    def tier_pt(pos, i, n):
        g, dr = toward_root(pos)
        return g + dr * (GR + dlast(pos) + 16 * (n - 1 - i))          # i = 0 root-এর দিকের স্তর, n-1 = gut-এর সবচেয়ে কাছের
    for k in range(NBR):
        pos_k = (k + .5) / NBR
        o = T[int(i_entry + (len(T) - 1 - i_entry) * (.05 + .85 * k / (NBR - 1)))]
        n = ntier(pos_k)
        t0 = tier_pt(pos_k, 0, n)
        col = AC['J'] if pos_k < lenJ / total else AC['I']
        key = f'br{k}'
        mid = (o + t0) / 2 + unit(np.cross(t0 - o, [0, 0, 1]) + 1e-6) * 6
        TB.path(key, np.vstack([o, mid, t0]), col, 1.5 if n < 3 else 1.3, mk=.5 if k in (2, 12) else None)
        # শাখার রেখা বরাবর স্তরগুলো জোড়া (arcade-এর পায়া)
        for i in range(1, n):
            TB.path(f'tr{k}_{i}', np.vstack([tier_pt(pos_k, i - 1, n), tier_pt(pos_k, i, n)]), col, 1.0)
        branches.append(dict(pos=pos_k, n=n, col=col))
    # arcade: প্রতিটা স্তর gut-এর পাশ বরাবর (mesenteric border-এর সমান্তরাল) এক শাখা থেকে পরের শাখা পর্যন্ত
    for k in range(NBR - 1):
        b, c = branches[k], branches[k + 1]
        n = min(b['n'], c['n'])
        for i in range(n):
            ib, ic_ = b['n'] - n + i, c['n'] - n + i
            P = [tier_pt(b['pos'], ib, b['n'])]
            for pp in np.linspace(b['pos'], c['pos'], 9)[1:-1]:
                g, dr = toward_root(pp); P.append(g + dr * (GR + dlast(pp) + 16 * (n - 1 - i)))
            P.append(tier_pt(c['pos'], ic_, c['n']))
            TB.path(f'arc{k}_{i}', np.array(P), b['col'], .9, mk=.5 if (k, i) in ((1, 0), (13, 2)) else None, step=7)
    # vasa recta: শেষ arcade থেকে gut-এ, প্রায় ১৬ মিমি পরপর (বাস্তবে আরও ঘন), পর্যায়ক্রমে দুই পাশে (alternate)
    vr = 0
    for pp in np.arange(branches[0]['pos'], branches[-1]['pos'], 16.0 / total):
        g, dr = toward_root(pp)
        start = g + dr * (GR + dlast(pp))
        perp = unit(np.cross(dr, gc(min(1, pp + 4 / total)) - gc(max(0, pp - 4 / total))) + 1e-6)
        sd = 1 if vr % 2 else -1
        end = g + dr * GR * .45 + perp * sd * GR * .8
        TB.path(f'vr{vr}', np.vstack([start, (start + end) / 2 + perp * sd * 2, end]), AC['VR'], .4, mk=.5 if vr in (7, 150) else None, step=4)
        vr += 1
    meas['nvr'] = vr
    # ileocolic: trunk-এর শেষ থেকে ileo-caecal junction
    ic = TB.path('aIC', np.vstack([T[-1], (T[-1] + icj) / 2 + [0, -4, 0], icj]), AC['IC'], 1.6, mk=.5)
    meas['nbr'] = NBR
    chk = TB.check([('SMA←aorta', 'aSMA', 'start', 'aorta'), ('IC←SMA', 'aIC', 'start', 'aSMA')] +
                   [(f'br{k}←SMA', f'br{k}', 'start', 'aSMA') for k in range(NBR)])
    print('artery check (mm):', chk); meas['artCheck'] = max(chk.values())
    # mesenteric lymph node (১০০–২০০; এখানে ৬০টা নমুনা) আর superior mesenteric node
    rng = np.random.default_rng(11)
    for _ in range(60):
        pp = rng.uniform(.03, .97); g, dr = toward_root(pp)
        lo_ = GR + dlast(pp) + 20; q = g + dr * rng.uniform(lo_, max(lo_ + 5, np.linalg.norm(rt(pp) - g) * .8 + 30)) + rng.normal(0, 4, 3)
        lay['spheres'].append(dict(key='lnMes', p=F.tf(q).round(2).tolist(), r=round(float(rng.uniform(1.3, 2.4)), 1), col='#9be15d', layer='lymph', group='lymph'))
    lm('lnMes', q, [0, -1, 0], ['blood', 'lymph'])

    # ---------------- mesentery: root থেকে gut-এর mesenteric border পর্যন্ত পাতলা পর্দা (স্কিম্যাটিক)
    NS = 260
    ps = np.linspace(0, 1, NS)
    A_ = np.array([rt(p_) for p_ in ps]); B_ = np.array([gc(p_) for p_ in ps])
    NU = 6
    MV = np.vstack([A_ * (1 - u) + B_ * u for u in np.linspace(0, .97, NU)])
    MF = []
    for ui in range(NU - 1):
        for k in range(NS - 1):
            a = ui * NS + k; b2 = a + 1; c = a + NS; d = c + 1
            MF += [[a, b2, c], [b2, d, c]]
    me = pack(F, 'mesentery', 'mesentery', MV, np.array(MF), key='mesentery'); me['layer'] = 'mes'
    lay['meshes'].append(me)

    # ---------------- Meckel's diverticulum (২% মানুষে): ileo-caecal junction থেকে ২ ফুট (৬০ সেমি) আগে, antimesenteric border-এ (স্কিম্যাটিক)
    p_mk = 1 - 600 / total
    g = gc(p_mk); rr = rt(p_mk)
    ax = unit(g - rr)
    mk0 = g + ax * 10
    lay['tubes'].append(dict(key='meckel', layer='meckel', group='meckel', col='#f4978e', r=6.5, pts=F.tf(np.array([g + ax * 4, mk0 + ax * 20, mk0 + ax * 40])).round(2).tolist()))
    lay['spheres'].append(dict(key='meckel', p=F.tf(mk0 + ax * 40).round(2).tolist(), r=6.6, col='#f4978e', layer='meckel', group='meckel'))
    lm('meckel', mk0 + ax * 30, ax, ['meckel'])
    meas['meckelPos'] = round(p_mk * 100, 0)

    # ---------------- bone mesh লেখা
    BONES = []
    for name, V, Fc, POS, BR in out_meshes:
        tree = cKDTree(V)
        nb_ = trimesh.Trimesh(V, Fc, process=False)
        n = len(V)
        p = np.full(n, 1 if name == 'jej' else 2, np.uint8)
        qtr = np.clip((POS * 4).astype(int) + 1, 1, 4).astype(np.uint8)
        border = np.where(BR > .35, 1, 2).astype(np.uint8)
        t = np.where(POS < lenJ / total, 1, 2).astype(np.uint8)
        t[POS > 1 - 150 / total] = 3                                  # শেষ ~১৫ সেমি ileocolic
        peyer = np.zeros(n, np.uint8)
        if name == 'ile':
            rng2 = np.random.default_rng(5)
            for _ in range(24):
                c = rng2.uniform(lenJ / total + .03, .98); w = rng2.uniform(20, 70) / total
                peyer[(np.abs(POS - c) < w / 2) & (BR < -.35)] = 1
        e = pack(F, name, 'bone', V, Fc, regions=np.zeros(n, np.uint8), key=name)
        e['p'] = b64(p, np.uint8); e['t'] = b64(t, np.uint8)
        e['ch'] = dict(qtr=b64(qtr, np.uint8), border=b64(border, np.uint8), peyer=b64(peyer, np.uint8))
        if len(V) > 65535:
            e['i32'] = True
        BONES.append(e)
        # marker
        cen = V[np.argmin(np.linalg.norm(V - V.mean(0), axis=1))]
        lm(f'p~{1 if name == "jej" else 2}', V[tree.query(V.mean(0) + np.array([0, -40, 0]))[1]], [0, -1, 0], ['parts'])
    lm('djFlex', dj, [0, -1, 0], ['parts', 'mes'])
    lm('icJ', icj, [0, -1, 0], ['parts', 'mes'])
    for qi in range(4):
        q = gc((qi + .5) / 4)
        lm(f'q~{qi + 1}', q + np.array([0, -14, 0]), [0, -1, 0], ['arc'])

    def addl(k, m, group, layer, nfaces, key=None, crop=None):
        if crop is not None:
            keep = crop(m.vertices)[m.faces].all(1)
            m = trimesh.Trimesh(m.vertices, m.faces[keep], process=False); m.remove_unreferenced_vertices()
            if not len(m.faces):
                return
        vv, ff = decimate(m, nfaces)
        ee = pack(F, k, group, vv, ff, key=key or k); ee['layer'] = layer
        lay['meshes'].append(ee)
    GRP = dict(duo=('duo', 'gi'), colon=('colon', 'gi'), app=('colon', 'gi'), aorta=('artery', 'great'), ivc=('vein', 'great'), sma=('artery', 'great'),
               smv=('vein', 'great'), sacrum=('bone2', 'pelvis'), hipR=('bone2', 'pelvis'), hipL=('bone2', 'pelvis'), ureR=('ureter', 'post'),
               ureL=('ureter', 'post'), psoasR=('muscle', 'post'), psoasL=('muscle', 'post'), bladder=('bladder', 'pelvis'), stomach=('stomach', 'upper'),
               liver=('liver', 'upper'), panc=('panc', 'upper'), kidR=('kidney', 'post'), kidL=('kidney', 'post'), recR=('muscle', 'wall'), recL=('muscle', 'wall'))
    NF = dict(colon=8000, liver=5000, hipR=4000, hipL=4000, sacrum=3000, aorta=2500, psoasR=2500, psoasL=2500, recR=2500, recL=2500)
    zlo = allv[:, 2].min() - 40
    for k, m in nb.items():
        g_, lyr = GRP[k]
        crop = (lambda X, a=zlo: X[:, 2] > a) if k in ('aorta', 'ivc', 'recR', 'recL') else None
        addl(k, m, g_, lyr, NF.get(k, 2000), key={'hipR': 'hip', 'hipL': 'hip', 'ureR': 'ureter', 'ureL': 'ureter', 'kidR': 'kidney', 'kidL': 'kidney',
                                                 'recR': 'rectus', 'recL': 'rectus', 'psoasR': 'psoas', 'psoasL': 'psoas'}.get(k, k), crop=crop)
    for k, m in vert.items():
        addl(k, m, 'vert', 'vert', 1200)
    write_js(os.path.join(OUT, 'core.js'), 'window.DATA', dict(scale=0.02, meshes=BONES, lm=LM, meas=meas))
    write_js(os.path.join(OUT, 'layers.js'), 'window.LAYERS', lay)
    print('মাপ:', json.dumps(meas, ensure_ascii=False))


if __name__ == '__main__':
    main()
