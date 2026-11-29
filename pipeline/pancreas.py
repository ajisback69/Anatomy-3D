"""Pancreas। BodyParts3D pancreas FMA7198nsn, main pancreatic duct FMA10419।
লেখা: Datta I, The Alimentary System: Pancreas, বইয়ের পৃ. 220–227 (PDF = বই + 14)।

জ্যামিতি: neck = portal vein গঠনের (SMV + splenic vein-এর মিলন, স্ক্যান) সামনের ফালি (±১০ মিমি); head তার ডানে (duodenum-এর C-এর ভেতরে);
uncinate process = head-এর যে অংশ SMV-র পেছনে ও মিলনের নিচে; body neck থেকে left kidney-র কেন্দ্র পর্যন্ত; tail তার বাঁয়ে (spleen-এর দিকে)।
p: 1 head, 2 uncinate process, 3 neck, 4 body, 5 tail
r: 1 সামনের মুক্ত পৃষ্ঠ (lesser sac), 2 নিচের মুক্ত পৃষ্ঠ (greater sac), 3 stomach, 4 transverse colon / mesocolon, 5 duodenum, 6 jejunum,
   7 IVC, 9 aorta, 10 left kidney, 11 left suprarenal, 12 spleen, 13 splenic vein, 14 SMV / portal vein, 15 left renal vein, 16 crus of diaphragm,
   17 right renal vein, 18 left psoas, 19 SMA, 20 liver
t: 1 superior pancreatico-duodenal, 2 inferior pancreatico-duodenal, 3 splenic artery-র pancreatic branch
ch.surf: 1 anterior (antero-superior), 2 inferior, 3 posterior
ch.lymph: 1 pancreatico-duodenal node, 2 pancreatico-splenic node
"""
import os, sys, json
import numpy as np
import trimesh
from scipy.spatial import cKDTree
sys.path.insert(0, os.path.dirname(__file__))
from common import load, Frame, pack, write_js
from lungs import b64
from vessels import unit, centreline, oriented, smooth_path, Tubes, aorta_tube
from organ import Levels, vote, ball_major, march, add_ctx

OUT = os.path.join(os.path.dirname(__file__), '..', 'bones', 'pancreas', 'data')
NB = dict(pd='FMA10419', duo='FMA7206', stomach='FMA7148', colon='FMA14543nsn', jej='FMA7207', ivc='FMA10951', aorta='FMA3784', kidL='FMA7205',
          kidR='FMA7204', adrL='FMA15630', spleen='FMA7196', splV='FMA14331', smv='FMA14332', lrv='FMA14336', rrv='FMA14335', dia='FMA13295',
          psoasL='FMA22343', sma='FMA14749', liver='FMA7197', splA='FMA14773', coel='FMA50737', cha='FMA14771', lga='FMA14768', lra='FMA14753', gb='FMA7202')


def main():
    raw = load('FMA7198nsn')
    pm = raw.subdivide()
    trimesh.smoothing.filter_taubin(pm, iterations=6)
    v, f = pm.vertices, pm.faces
    assert len(v) < 65535, len(v)
    vn = pm.vertex_normals; nbrs = pm.vertex_neighbors
    nb = {k: load(x) for k, x in NB.items()}
    LV = Levels()
    C0 = (v.min(0) + v.max(0)) / 2
    F = Frame(C0)
    LM, meas = [], {}
    lay = dict(meshes=[], tubes=[], spheres=[], anchors={})
    TB = Tubes(lay, F, LM); lm = TB.lm
    meas['vol'] = round(float(raw.volume) / 1000); meas['wt'] = round(float(raw.volume) / 1000 * 1.05)

    smv = nb['smv'].vertices; spv = nb['splV'].vertices
    s_top = smv[np.argmax(smv[:, 2])]; sv_r = spv[np.argmin(spv[:, 0])]
    pvj = (s_top + sv_r) / 2
    kc = nb['kidL'].vertices.mean(0); spl = nb['spleen'].vertices
    xn0, xn1 = pvj[0] - 10, pvj[0] + 10
    p = np.where(v[:, 0] < xn0, 1, np.where(v[:, 0] < xn1, 3, np.where(v[:, 0] < min(kc[0], v[:, 0].max() - 28), 4, 5))).astype(np.uint8)
    unc = (v[:, 0] < xn1) & (v[:, 0] > smv[:, 0].min() - 18) & (v[:, 1] > np.median(smv[:, 1])) & (v[:, 2] < pvj[2] - 6)
    p[unc] = 2
    p = vote(p, nbrs, 3)
    # দৈর্ঘ্য: অক্ষ বরাবর (head থেকে tail-এর কেন্দ্ররেখা)
    order = np.argsort(v[:, 0]); xs = np.linspace(v[:, 0].min() + 3, v[:, 0].max() - 3, 40)
    axisP = np.array([v[np.abs(v[:, 0] - x) < 4].mean(0) for x in xs])
    meas['len'] = round(float(np.linalg.norm(np.diff(axisP, axis=0), axis=1).sum()) / 10, 1)
    th = [np.ptp(v[np.abs(v[:, 0] - x) < 4][:, 1]) for x in xs]
    meas['thick'] = round(float(np.median(th)) / 10, 1)
    meas['headLv'] = LV(float(v[p == 1][:, 2].mean())); meas['tailLv'] = LV(float(v[p == 5][:, 2].mean()))
    meas['tailHigher'] = round(float(v[p == 5][:, 2].mean() - v[p == 1][:, 2].mean()) / 10, 1)
    meas['neckLv'] = LV(float(pvj[2]))
    meas['tailToSpleen'] = round(float(cKDTree(spl).query(v[p == 5])[0].min()) / 10, 1)

    # ---------------- surface আর relation
    surf = np.where(vn[:, 1] > .3, 3, np.where(vn[:, 2] < -.2, 2, 1)).astype(np.uint8)
    surf = vote(surf, nbrs, 3)
    ray = [(nb['stomach'], 3), (nb['colon'], 4), (nb['duo'], 5), (nb['jej'], 6), (nb['ivc'], 7), (nb['aorta'], 9), (nb['kidL'], 10), (nb['adrL'], 11),
           (nb['spleen'], 12), (nb['splV'], 13), (nb['smv'], 14), (nb['lrv'], 15), (nb['dia'], 16), (nb['rrv'], 17), (nb['psoasL'], 18), (nb['sma'], 19),
           (nb['liver'], 20)]
    hit, hitd = march(v, vn, ray, maxd=26)
    r = np.where(surf == 2, 2, 1).astype(np.uint8)
    lim = np.where(np.isin(hit, [13, 14, 19]), 8, np.where(hit == 6, 8, 20))
    ok = (hit > 0) & (hitd < lim); r[ok] = hit[ok]
    r = vote(ball_major(v, r, 4.0), nbrs, 2)
    meas['regN'] = {int(a): int(b) for a, b in zip(*np.unique(r, return_counts=True))}
    # artery territory, lymph
    t = np.where(np.isin(p, [1, 2, 3]), np.where(v[:, 2] > pvj[2] - 12, 1, 2), 3).astype(np.uint8)
    t[p == 2] = 2
    t = vote(t, nbrs, 3)
    lymph = np.where(np.isin(p, [1, 2, 3]), 1, 2).astype(np.uint8)

    # ---------------- duct: main (স্ক্যান), accessory (স্কিম্যাটিক), herring-bone শাখা
    pdv = nb['pd'].vertices; tail_end = pdv[np.argmax(pdv[:, 0])]; pd_r = pdv[np.argmin(pdv[:, 0])]
    du = nb['duo']; dv = du.vertices; dn = du.vertex_normals
    amp_i = cKDTree(dv).query(pd_r)[1]; amp = dv[amp_i]
    MD = TB.path('dMain', np.vstack([oriented(centreline(nb['pd'], tail_end, 3.0), tail_end), amp - dn[amp_i] * 1.5]), '#e9c46a', 1.5, 'duct', 'duct', mk=.4, show='duct')
    meas['ductLen'] = round(float(np.linalg.norm(np.diff(MD, axis=0), axis=1).sum()) / 10, 1)
    # herring-bone: প্রতি ৮ মিমি-তে দুই দিকে ছোট শাখা
    for j in range(4, len(MD) - 8, 4):
        tg = unit(MD[j + 1] - MD[j - 1])
        for sd, d in ((1, [0, 0, 1]), (-1, [0, 0, -1])):
            q = MD[j] + unit(np.cross(tg, np.cross(d, tg))) * 6 - tg * 3
            TB.raw(f'hb{j}{"u" if sd > 0 else "d"}', np.array([MD[j], (MD[j] + q) / 2, q]), '#f6d98b', .45, 'duct', 'duct', caps=False)
    lm('hb4u', MD[8], [0, -1, 0], ['duct'])
    # accessory duct: uncinate/head-এর নিচ থেকে উপরে-ডানে main duct-এর সামনে, ২ সেমি উপরে-সামনে minor papilla-য়
    minp_t = amp + np.array([0, -5, 20])
    mp_i = cKDTree(dv).query(minp_t)[1]; minp = dv[mp_i]
    hd = v[p == 2]; acc0 = hd[np.argmin(hd[:, 2])] + np.array([0, -4, 4]) if len(hd) else amp + [15, -6, -15]
    mid = (acc0 + minp) / 2 + np.array([3, -8, 0])
    AD = TB.path('dAcc', np.vstack([acc0, mid, minp - dn[mp_i] * 1.2]), '#f4a261', 1.0, 'duct', 'duct', mk=.5, show='duct')
    md_mid = MD[np.argmin(np.linalg.norm(MD - AD[len(AD) // 2], axis=1))]
    TB.path('dComm', np.vstack([AD[len(AD) // 2], md_mid]), '#f4a261', .8, 'duct', 'duct', mk=.5, show='duct')
    for k, q, n_ in (('papMaj', amp, -dn[amp_i]), ('papMin', minp, -dn[mp_i])):
        lay['spheres'].append(dict(key=k, p=F.tf(q - n_ * 1.5).round(2).tolist(), r=3.0 if k == 'papMaj' else 2.0, col='#ffd166', layer='duct', group='duct'))
        lm(k, q, n_, ['duct'])
    # bile duct (স্কিম্যাটিক): head-এর পেছনের খাঁজ দিয়ে ampulla-য়
    hb = v[(p == 1) & (surf == 3)]
    bd_top = hb[np.argmax(hb[:, 2])] + np.array([0, 4, 6]) if len(hb) else amp + [10, 15, 40]
    bd_mid = hb[np.argmin(np.linalg.norm(hb - (bd_top + amp) / 2, axis=1))] + np.array([0, 4, 0]) if len(hb) else (bd_top + amp) / 2
    TB.path('dBile', np.vstack([bd_top + [0, 0, 18], bd_top, bd_mid, MD[-1]]), '#2a9d8f', 2.2, 'duct', 'duct', mk=.4, show='duct')

    # ---------------- artery: aorta → coeliac → splenic (স্ক্যান) → pancreatic branch, arteria pancreatica magna, dorsal pancreatic;
    #                  → CHA → GDA → anterior/posterior superior PD; aorta → SMA → anterior/posterior inferior PD; দুই arch head-এর খাঁজে
    AC = dict(AO='#c62828', CT='#d00000', SP='#7209b7', CHA='#e85d04', GD='#9d0208', SPD='#e63946', IPD='#3a0ca3', SMA='#6a040f', PB='#b5179e')
    ao = nb['aorta'].vertices
    coel = nb['coel']; c0 = coel.vertices[np.argmin(cKDTree(ao).query(coel.vertices)[0])]
    sma = nb['sma']; s0 = sma.vertices[np.argmin(cKDTree(ao).query(sma.vertices)[0])]
    acl_, ar_ = aorta_tube(ao, (c0[2] + s0[2]) / 2, half=45)
    TB.raw('aorta', acl_, AC['AO'], ar_, 'art', 'art', .5, 'blood')
    aon = lambda q: acl_[np.argmin(np.abs(acl_[:, 2] - q[2]))]
    CT = TB.path('aCT', np.vstack([aon(c0), oriented(centreline(coel, c0, 2.0), c0)]), AC['CT'], 3.0, mk=.6)
    spa = nb['splA']; sp0 = spa.vertices[np.argmin(np.linalg.norm(spa.vertices - CT[-1], axis=1))]
    SP = TB.path('aSPL', np.vstack([CT[-1], oriented(centreline(spa, sp0, 3.0), CT[-1])]), AC['SP'], 2.4, mk=.5, step=6)
    cha = nb['cha']; h0 = cha.vertices[np.argmin(np.linalg.norm(cha.vertices - CT[-1], axis=1))]
    CHA = TB.path('aCHA', np.vstack([CT[-1], oriented(centreline(cha, h0, 2.0), CT[-1])]), AC['CHA'], 2.4, mk=.5)
    # pancreatic branch: splenic artery থেকে body ও tail-এ নিচে নামে
    bt = np.where(np.isin(p, [4, 5]))[0]
    for j, fr in enumerate((.25, .42, .58, .75, .9)):
        o = SP[int(len(SP) * fr)]
        tg_ = bt[np.argmin(np.linalg.norm(v[bt] - (o + [0, 0, -14]), axis=1))]
        q = v[tg_] - vn[tg_] * 3
        key = 'aPM' if j == 2 else f'aPB{j}'
        TB.path(key, np.vstack([o, (o + q) / 2 + [0, -2, 0], q]), AC['PB'], 1.1 if key == 'aPM' else .8, mk=.6 if j in (0, 2) else None)
    # arteria pancreatica magna duct-এর পাশ দিয়ে চলে
    PM = TB.pts['aPM']; mq = MD[np.argmin(np.linalg.norm(MD - PM[-1], axis=1))]
    TB.path('aPMd', np.vstack([PM[-1], mq + [0, -3, 3], MD[max(0, np.argmin(np.linalg.norm(MD - PM[-1], axis=1)) + 8)] + [0, -3, 3]]), AC['PB'], .7)
    # dorsal pancreatic: splenic-এর শুরু থেকে neck-এর পেছনে
    nk = v[(p == 3) & (surf == 3)]
    dpq = nk[np.argmax(nk[:, 2])] + np.array([0, 3, 0]) if len(nk) else pvj + [0, 6, 10]
    TB.path('aDP', np.vstack([SP[3], (SP[3] + dpq) / 2 + [0, 4, 0], dpq]), AC['PB'], .9, mk=.6)
    # GDA → superior PD; arch ধরে head-এর সামনে আর পেছনে (duodenum আর head-এর খাঁজে)
    split = CHA[-1]
    groove = v[(p == 1) & (cKDTree(dv).query(v)[0] < 8)]
    zt, zb = groove[:, 2].max() - 4, groove[:, 2].min() + 4
    def arch(front):
        pts = []
        for z in np.linspace(zt, zb, 7):
            sl = groove[np.abs(groove[:, 2] - z) < 4]
            if not len(sl):
                continue
            q = sl[np.argmin(sl[:, 1])] if front else sl[np.argmax(sl[:, 1])]
            pts.append(q + np.array([0, -4 if front else 4, 0]))
        return np.array(pts)
    AA, PA = arch(True), arch(False)
    meetA, meetP = AA[len(AA) // 2], PA[len(PA) // 2]
    GDA = TB.path('aGDA', np.vstack([split, split + [-3, -4, -12], AA[0] + [4, -4, 8]]), AC['GD'], 1.7, mk=.5)
    TB.path('aASPD', np.vstack([GDA[-1], AA[0], AA[1:len(AA) // 2], meetA]), AC['SPD'], 1.1, mk=.4)
    TB.path('aPSPD', np.vstack([GDA[len(GDA) * 2 // 3], PA[0], PA[1:len(PA) // 2], meetP]), AC['SPD'], 1.1, mk=.4)
    SM = TB.path('aSMA', np.vstack([aon(s0), oriented(centreline(sma, s0), s0)]), AC['SMA'], 2.8, mk=.3)
    o = SM[min(len(SM) - 1, 10)]
    TB.path('aIPD', np.vstack([o, o + [-10, 2, -6]]), AC['IPD'], 1.3, mk=.5)
    io = TB.pts['aIPD'][-1]
    TB.path('aAIPD', np.vstack([io, AA[-1], AA[len(AA) // 2 + 1:][::-1], meetA]), AC['IPD'], 1.0, mk=.5)
    TB.path('aPIPD', np.vstack([io, PA[-1], PA[len(PA) // 2 + 1:][::-1], meetP]), AC['IPD'], 1.0, mk=.5)
    lm('archA', meetA, [0, -1, 0], ['blood']); lm('archP', meetP, [0, 1, 0], ['blood'])
    # vein: splenic vein (body-র পেছনে খাঁজে), SMV, portal vein (neck-এর পেছনে)
    TB.path('vSPL', np.vstack([oriented(centreline(nb['splV'], spv[np.argmax(spv[:, 0])], 3.0), spv[np.argmax(spv[:, 0])]), pvj]), '#5a189a', 3.0, 'vein', 'vein', mk=.4, show=['blood', 'vein'])
    TB.path('vSMV', np.vstack([oriented(centreline(nb['smv'], smv[np.argmin(smv[:, 2])], 2.0), smv[np.argmin(smv[:, 2])]), pvj]), '#5a189a', 3.0, 'vein', 'vein', mk=.4, show=['blood', 'vein'])
    TB.path('vPV', np.vstack([pvj, pvj + [-6, 2, 25], pvj + [-14, -4, 45]]), '#5a189a', 4.0, 'vein', 'vein', mk=.6, show=['blood', 'vein'])
    chk = TB.check([('CT←aorta', 'aCT', 'start', 'aorta'), ('SPL←CT', 'aSPL', 'start', 'aCT'), ('CHA←CT', 'aCHA', 'start', 'aCT'), ('PM←SPL', 'aPM', 'start', 'aSPL'),
                    ('PB0←SPL', 'aPB0', 'start', 'aSPL'), ('DP←SPL', 'aDP', 'start', 'aSPL'), ('GDA←CHA', 'aGDA', 'start', 'aCHA'), ('ASPD←GDA', 'aASPD', 'start', 'aGDA'),
                    ('PSPD←GDA', 'aPSPD', 'start', 'aGDA'), ('SMA←aorta', 'aSMA', 'start', 'aorta'), ('IPD←SMA', 'aIPD', 'start', 'aSMA'), ('AIPD←IPD', 'aAIPD', 'start', 'aIPD'),
                    ('PIPD←IPD', 'aPIPD', 'start', 'aIPD'), ('AIPD→ASPD', 'aAIPD', 'end', 'aASPD'), ('PIPD→PSPD', 'aPIPD', 'end', 'aPSPD'),
                    ('PV←SMV', 'vPV', 'start', 'vSMV'), ('PV←SPL', 'vPV', 'start', 'vSPL'), ('acc→main', 'dComm', 'end', 'dMain'), ('bile→main end', 'dBile', 'end', 'dMain')])
    print('vessel check (mm):', chk); meas['artMax'] = max(chk.values())
    # lymph node
    rng = np.random.default_rng(2)
    for k, pts in (('lnPD', [meetA + [0, -6, 0], meetP + [0, 6, 0], AA[1] + [0, -6, 0]]), ('lnPS', [SP[int(len(SP) * x)] + [0, -2, -6] for x in (.4, .6, .8)]),
                   ('lnCoel', [CT[0] + [0, -10, -4]]), ('lnSM', [SM[2] + [6, -6, -4]])):
        for q in pts:
            lay['spheres'].append(dict(key=k, p=F.tf(q + rng.normal(0, 1, 3)).round(2).tolist(), r=2.6, col='#70e000', layer='lymph', group='lymph'))
        lm(k, pts[0], [0, -1, 0], ['lymph'])
    # tuber omentale (body-র উপরের কিনারায় neck-এর কাছে উঁচু অংশ)
    bb = np.where((p == 4) & (v[:, 0] < pvj[0] + 40))[0]
    to = bb[np.argmax(v[bb, 2] - v[bb, 1] * .3)]
    lm('tuber', v[to], vn[to], ['parts'])

    # ---------------- marker
    for pid in np.unique(p):
        sel = np.where((p == pid) & (vn[:, 1] < 0))[0]
        if len(sel) < 10:
            sel = np.where(p == pid)[0]
        c = v[sel].mean(0); i = sel[np.argmin(np.linalg.norm(v[sel] - c, axis=1))]
        lm(f'p~{int(pid)}', v[i], vn[i], ['parts'])
    for rid in np.unique(r):
        sel = np.where(r == rid)[0]
        if rid in (1, 2) or len(sel) < 15:
            continue
        c = v[sel].mean(0); i = sel[np.argmin(np.linalg.norm(v[sel] - c, axis=1))]
        lm(f'r~{int(rid)}', v[i], vn[i], ['rel', 'relP'])
    # ---------------- মেশ লেখা
    e = pack(F, 'pancreas', 'bone', v, f, regions=r, key='pancreas')
    e['p'] = b64(p, np.uint8); e['t'] = b64(t, np.uint8); e['ch'] = dict(surf=b64(surf, np.uint8), lymph=b64(lymph, np.uint8))
    GRP = dict(duo=('duo', 'duo'), stomach=('stomach', 'gi'), colon=('colon', 'colon'), jej=('ileum', 'colon'), ivc=('vein', 'great'), kidL=('kidney', 'retro'),
               kidR=('kidney', 'retro'), adrL=('adrenal', 'retro'), spleen=('spleen', 'spleen'), lrv=('vein', 'renal'), rrv=('vein', 'renal'), lra=('artery', 'renal'),
               dia=('muscle', 'dia'), psoasL=('muscle', 'retro'), liver=('liver', 'liver'), gb=('gb', 'liver'), lga=('artery', 'vmesh'))
    NF = dict(dia=6000, colon=3000, jej=3000, liver=4000, stomach=3000)
    for k, (g_, lyr) in GRP.items():
        crop = (lambda q: (q[:, 2] > C0[2] - 90) & (q[:, 2] < C0[2] + 80)) if k in ('colon', 'ivc', 'jej', 'dia', 'psoasL') else None
        add_ctx(lay, F, k, nb[k], g_, lyr, NF.get(k, 1800), crop=crop)
    meas['c'] = dict(head=F.tf(v[p == 1].mean(0)).round(1).tolist(), amp=F.tf(amp).round(1).tolist())
    meas['cut'] = dict(y=round(float(F.tf(MD[len(MD) // 2])[2]), 1))
    write_js(os.path.join(OUT, 'core.js'), 'window.DATA', dict(scale=0.02, meshes=[e], lm=LM, meas=meas))
    write_js(os.path.join(OUT, 'layers.js'), 'window.LAYERS', lay)
    print('মাপ:', json.dumps(meas, ensure_ascii=False))
    print('p', dict(zip(*[x.tolist() for x in np.unique(p, return_counts=True)])))


if __name__ == '__main__':
    main()
