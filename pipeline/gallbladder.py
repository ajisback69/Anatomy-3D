"""Gall bladder ও extra-hepatic biliary apparatus। BodyParts3D gall bladder FMA7202, main pancreatic duct FMA10419।
লেখা: Datta I, The Alimentary System: Biliary apparatus, Gall bladder, বইয়ের পৃ. 214–219 (PDF = বই + 14)।

জ্যামিতি: gall bladder-এর অক্ষ = fundus (porta থেকে সবচেয়ে দূরের মাথা) → neck; fundus = liver-এর inferior border-এর বাইরে বেরোনো অংশ
(liver থেকে > ৫ মিমি দূরে, অক্ষের প্রথম ভাগে), neck = শেষ ২২%, মাঝে body।
Ampulla = main pancreatic duct (স্ক্যান)-এর ডান মাথার কাছের duodenum দেয়াল। Bile duct-এর পথ: porta-র কাছে (cystic + common hepatic) →
lesser omentum-এর free margin-এ নিচে → duodenum-এর first part-এর পেছনে → pancreas-এর head-এর পেছনের খাঁজে → duodenum-এর দেয়ালে → ampulla।
p: 1 fundus, 2 body, 3 neck
r: 1 মুক্ত peritoneal পৃষ্ঠ, 3 liver (fossa), 4 duodenum, 5 transverse colon / right colic flexure, 6 stomach (pyloric part), 7 anterior abdominal wall
t: 1 cystic artery-র superficial branch (নিচের peritoneal পৃষ্ঠ), 2 deep branch (উপরের non-peritoneal পৃষ্ঠ)
ch.peri: 1 peritoneum, 2 non-peritoneal (fossa)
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

OUT = os.path.join(os.path.dirname(__file__), '..', 'bones', 'gallbladder', 'data')
NB = dict(liver='FMA7197', duo='FMA7206', colon='FMA14543nsn', stomach='FMA7148', recR='FMA13377', recL='FMA13378', panc='FMA7198nsn', pd='FMA10419',
          ivc='FMA10951', cha='FMA14771', coel='FMA50737', aorta='FMA3784', sma='FMA14749', smv='FMA14332', splV='FMA14331', kidR='FMA7204')


def main():
    raw = load('FMA7202')
    g = raw.subdivide()
    trimesh.smoothing.filter_taubin(g, iterations=5)
    v, f = g.vertices, g.faces
    assert len(v) < 65535
    vn = g.vertex_normals; nbrs = g.vertex_neighbors
    nb = {k: load(x) for k, x in NB.items()}
    nbt = {k: cKDTree(m.vertices) for k, m in nb.items()}
    LV = Levels()
    C0 = (v.min(0) + v.max(0)) / 2 + np.array([10, 0, -15])
    F = Frame(C0)
    LM, meas = [], {}
    lay = dict(meshes=[], tubes=[], spheres=[], anchors={})
    TB = Tubes(lay, F, LM); lm = TB.lm
    lvv = nb['liver'].vertices; ivv = nb['ivc'].vertices
    meas['vol'] = round(float(raw.volume) / 1000, 1)

    # ---------------- অক্ষ: PCA, fundus = নিচে-সামনে-ডানের মাথা
    c = v.mean(0); U, S, Vt = np.linalg.svd(v - c, full_matrices=False); ax = Vt[0]
    if ax @ np.array([-.3, -1, -1]) < 0:
        ax = -ax                                                             # ax: neck → fundus দিকে
    proj = (v - c) @ ax
    s = (proj.max() - proj) / np.ptp(proj)                                  # 0 = fundus, 1 = neck
    meas['len'] = round(float(np.ptp(proj)) / 10, 1)
    perp = v - c - np.outer(proj, ax)
    meas['breadth'] = round(float(2 * np.percentile(np.linalg.norm(perp, axis=1), 98)) / 10, 1)
    dL = nbt['liver'].query(v)[0]
    # liver-এর inferior border পেরিয়ে fundus: অক্ষ বরাবর liver-ছোঁয়া শেষ হওয়ার জায়গা
    sl = np.linspace(0, .5, 26)
    edge = next((x for x in sl if (dL[(s >= x) & (s < x + .04)] < 4).mean() > .15), .2)
    p = np.where(s < max(edge, .12), 1, np.where(s > .78, 3, 2)).astype(np.uint8)
    p = vote(p, nbrs, 2)
    fund = v[np.argmin(s)]; neckp = v[s > .9].mean(0)
    meas['fundusOut'] = round(float(edge * np.ptp(proj)) / 10, 1)
    meas['fundusLv'] = LV(float(fund[2]))

    # ---------------- সম্পর্ক, peritoneum, cystic artery branch
    ray = [(nb['liver'], 3), (nb['duo'], 4), (nb['colon'], 5), (nb['stomach'], 6), (nb['recR'], 7), (nb['recL'], 7)]
    hit, hitd = march(v, vn, ray, maxd=24)
    r = np.ones(len(v), np.uint8)
    ok = (hit > 0) & (hitd < np.where(hit == 3, 5, 18)); r[ok] = hit[ok]
    r = vote(ball_major(v, r, 4.0), nbrs, 2)
    peri = np.where((dL < 3.5) & (p != 1), 2, 1).astype(np.uint8)
    peri = vote(peri, nbrs, 3)
    t = np.where(peri == 2, 2, 1).astype(np.uint8)
    meas['fossaPct'] = round(100 * float((peri == 2).mean()))

    # ---------------- porta (liver pipeline-এর মতো): gall bladder-এর neck থেকে IVC-র দিকে
    zl = ivv[(ivv[:, 2] > lvv[:, 2].min()) & (ivv[:, 2] < lvv[:, 2].max())]
    I_lo = zl[np.argsort(zl[:, 2])][:40].mean(0)
    lvm = nb['liver']; lvn = lvm.vertex_normals
    cand = np.where(lvn[:, 2] < -.25)[0]
    tgt = np.array([min((neckp[0] + I_lo[0]) / 2, I_lo[0] - 8), I_lo[1] - 16, neckp[2] + 8])
    porta = lvv[cand[np.argmin(np.linalg.norm(lvv[cand] - tgt, axis=1))]]
    # ---------------- duct
    DC = dict(H='#2a9d8f', CHD='#21867a', CY='#52b788', BD='#1b7a5e', PD='#e9c46a')
    bd_o = porta + np.array([0, -6, -4])
    rhd0 = bd_o + np.array([-22, 4, 6]); lhd0 = bd_o + np.array([24, 4, 8])
    TB.path('dRH', np.vstack([rhd0, (rhd0 + bd_o) / 2 + [0, -2, 0], bd_o]), DC['H'], 1.6, 'duct', 'duct', mk=.4, show=['ducts', 'calot'])
    TB.path('dLH', np.vstack([lhd0, (lhd0 + bd_o) / 2 + [0, -2, 0], bd_o]), DC['H'], 1.6, 'duct', 'duct', mk=.4, show=['ducts', 'calot'])
    # common hepatic duct ~৩ সেমি নিচে, একটু বাঁয়ে-সামনে; cystic duct ডান দিক থেকে তীক্ষ্ণ কোণে মেশে
    du = nb['duo']; dv = du.vertices; dn = du.vertex_normals
    st = nb['stomach'].vertices
    pyl = dv[cKDTree(st).query(dv)[0] < 4]
    pyl = pyl.mean(0) if len(pyl) else dv[np.argmax(dv[:, 0])]
    d1 = dv[np.linalg.norm(dv - pyl, axis=1) < 35]
    cj = bd_o + np.array([-2, 4, -30])                                         # common hepatic duct ~৩ সেমি
    CHD = TB.path('dCHD', np.vstack([bd_o, (bd_o + cj) / 2 + [1, -1, 0], cj]), DC['CHD'], 2.0, 'duct', 'duct', mk=.5, show=['ducts', 'calot'])
    neck_tip = v[np.argmax(s)]
    cy1 = neck_tip + unit(cj - neck_tip) * 8 + np.array([0, 0, 4])
    CY = TB.path('dCY', np.vstack([neck_tip, cy1, (cy1 + cj) / 2 + [-3, -2, -6], cj + [-4, 0, 4], cj]), DC['CY'], 1.2, 'duct', 'duct', mk=.5, show=['ducts', 'calot'])
    meas['chd'] = round(float(np.linalg.norm(np.diff(CHD, axis=0), axis=1).sum()) / 10, 1)
    meas['cy'] = round(float(np.linalg.norm(np.diff(CY, axis=0), axis=1).sum()) / 10, 1)
    # spiral valves of Heister: cystic duct-এর ভেতরে ছোট আংটি
    for j, q in enumerate(CY[2:-3:max(1, len(CY) // 8)]):
        lay['spheres'].append(dict(key='heister', p=F.tf(q).round(2).tolist(), r=1.5, col='#b7e4c7', layer='inside', group='valve'))
    lm('heister', CY[len(CY) // 2], [0, -1, 0], ['ducts', 'inside'])
    # bile duct-এর পথ
    dz = dv[(dv[:, 2] < cj[2] - 8) & (dv[:, 2] > cj[2] - 30) & (np.abs(dv[:, 0] - cj[0]) < 25)]
    d1p = (dz[np.argmax(dz[:, 1])] if len(dz) else cj + [0, 10, -15]) + np.array([0, 4, 0])     # first part-এর পেছন
    pdv = nb['pd'].vertices; pd_r = pdv[np.argmin(pdv[:, 0])]
    amp_i = cKDTree(dv).query(pd_r)[1]; amp = dv[amp_i]
    meas['ampLv'] = LV(float(amp[2]))
    pc = nb['panc'].vertices
    head = pc[(pc[:, 0] < amp[0] + 30) & (np.abs(pc[:, 2] - (d1p[2] + amp[2]) / 2) < 10)]
    hp = head[np.argmax(head[:, 1])] + np.array([0, 3, 0]) if len(head) else (d1p + amp) / 2 + [0, 8, 0]
    sup_end = cj + (d1p - cj) * .45 + np.array([0, -2, 4])
    BD1 = TB.path('dBD1', np.vstack([cj, cj + (sup_end - cj) * .5 + [-2, 2, 0], sup_end]), DC['BD'], 2.6, 'duct', 'duct', mk=.5, show='ducts')
    BD2 = TB.path('dBD2', np.vstack([sup_end, d1p, d1p + [0, 2, -8]]), DC['BD'], 2.6, 'duct', 'duct', mk=.5, show='ducts')
    wall_in = amp + dn[amp_i] * 6 + np.array([0, 0, 14])
    BD3 = TB.path('dBD3', np.vstack([BD2[-1], hp, wall_in]), DC['BD'], 2.6, 'duct', 'duct', mk=.5, show='ducts')
    BD4 = TB.path('dBD4', np.vstack([wall_in, (wall_in + amp) / 2 + [0, 1, 0], amp - dn[amp_i] * 1.5]), DC['BD'], 2.2, 'duct', 'duct', mk=.5, show=['ducts', 'sph'])
    bdl = sum(float(np.linalg.norm(np.diff(P, axis=0), axis=1).sum()) for P in (BD1, BD2, BD3, BD4))
    meas['bd'] = round(bdl / 10, 1); meas['bdParts'] = [round(float(np.linalg.norm(np.diff(P, axis=0), axis=1).sum()) / 10, 1) for P in (BD1, BD2, BD3, BD4)]
    # main pancreatic duct (স্ক্যান) → ampulla-য় মেশে
    PDc = oriented(centreline(nb['pd'], pdv[np.argmax(pdv[:, 0])], 3.0), pdv[np.argmax(pdv[:, 0])])
    TB.path('dPD', np.vstack([PDc, BD4[-1]]), DC['PD'], 1.6, 'duct', 'duct', mk=.8, show=['ducts', 'sph'])
    lm('ampulla', amp, -dn[amp_i], ['ducts', 'sph'])
    lay['spheres'].append(dict(key='ampulla', p=F.tf(amp - dn[amp_i] * 1.5).round(2).tolist(), r=3.4, col='#ffd166', layer='duct', group='duct'))
    # sphincters (স্কিম্যাটিক আংটি)
    def ring(key, P, i, rad, col):
        tg = unit(P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]); a = unit(np.cross(tg, [0, 0, 1])); b_ = np.cross(tg, a)
        R = np.array([P[i] + rad * (np.cos(th) * a + np.sin(th) * b_) for th in np.linspace(0, 2 * np.pi, 25)])
        TB.raw(key, R, col, .7, 'sph', 'sph', caps=False)
        lm(key, R[0], a, ['sph'])
    ring('boyden', BD4, len(BD4) // 3, 3.6, '#ef476f')
    PDp = TB.pts['dPD']; ring('sphPanc', PDp, len(PDp) - 6, 2.8, '#f78c6b')
    ring('oddi', BD4, len(BD4) - 3, 4.4, '#d62828')
    # ---------------- artery: aorta → coeliac → CHA → proper hepatic → right hepatic → cystic (superficial + deep); GDA → posterior superior PD;
    #                  aorta → SMA → posterior inferior PD (ampulla-র কাছে মেশে)
    AC = dict(AO='#c62828', CT='#d00000', CHA='#e85d04', PH='#f48c06', RH='#e63946', CY='#ff006e', GD='#9d0208', PSPD='#7b2cbf', IPD='#3a0ca3', SMA='#9d0208')
    ao = nb['aorta'].vertices
    coel = nb['coel']; c0 = coel.vertices[np.argmin(cKDTree(ao).query(coel.vertices)[0])]
    sma = nb['sma']; s0 = sma.vertices[np.argmin(cKDTree(ao).query(sma.vertices)[0])]
    acl_, ar_ = aorta_tube(ao, (c0[2] + s0[2]) / 2, half=45)
    TB.raw('aorta', acl_, AC['AO'], ar_, 'art', 'art', .5, 'blood')
    aon = lambda q: acl_[np.argmin(np.abs(acl_[:, 2] - q[2]))]
    CT = TB.path('aCT', np.vstack([aon(c0), oriented(centreline(coel, c0, 2.0), c0)]), AC['CT'], 3.0, mk=.6)
    cha = nb['cha']; h0 = cha.vertices[np.argmin(np.linalg.norm(cha.vertices - CT[-1], axis=1))]
    CHA = TB.path('aCHA', np.vstack([CT[-1], oriented(centreline(cha, h0, 2.0), CT[-1])]), AC['CHA'], 2.4, mk=.5)
    split = CHA[-1]
    # proper hepatic: bile duct-এর বাঁয়ে, portal vein-এর সামনে
    PH = TB.path('aPH', np.vstack([split, (split + porta) / 2 + [8, -4, 0], porta + [6, -2, -4]]), AC['PH'], 1.9, mk=.5)
    RH = TB.path('aRH', np.vstack([PH[-1], PH[-1] + [-8, 2, -2], rhd0 + [0, 4, -4]]), AC['RH'], 1.5, mk=.5)
    # cystic artery: Calot's triangle-এর ভেতর দিয়ে neck-এ, সেখানে superficial আর deep শাখা
    oC = RH[len(RH) // 2]
    cy_div = neck_tip + np.array([2, -3, 3])
    TB.path('aCY', np.vstack([oC, (oC + cy_div) / 2 + [0, -3, 2], cy_div]), AC['CY'], 1.0, mk=.5, show=['blood', 'calot'])
    low = v[(peri == 1) & (p == 2)]; upv = v[(peri == 2)]
    sup_t = low[np.argmin(np.linalg.norm(low - (c + ax * np.ptp(proj) * .2), axis=1))] if len(low) else fund
    deep_t = upv[np.argmin(np.linalg.norm(upv - (c + ax * np.ptp(proj) * .2), axis=1))] if len(upv) else fund
    lowc = v[(peri == 1)]
    TB.path('aCYs', np.vstack([cy_div, lowc[np.argmin(np.linalg.norm(lowc - (cy_div * .6 + sup_t * .4), axis=1))] + vn[0] * 0 + [0, -1.5, -1.5], sup_t + [0, -1.5, -1.5]]), AC['CY'], .7, mk=.6, show=['blood'])
    TB.path('aCYd', np.vstack([cy_div, (cy_div + deep_t) / 2 + [0, 1, 2], deep_t + [0, 1, 1.5]]), AC['CY'], .7, mk=.6, show=['blood'])
    # GDA → posterior superior pancreatico-duodenal: bile duct-এর নিচের অংশ বরাবর ampulla-র কাছে
    GDA = TB.path('aGDA', np.vstack([split, d1p + [8, -2, 6], d1p + [8, -4, -12]]), AC['GD'], 1.6, mk=.5)
    ana = BD3[-1] + np.array([4, 4, -4])
    TB.path('aPSPD', np.vstack([GDA[-1], BD3[len(BD3) // 3] + [5, 4, 0], BD3[2 * len(BD3) // 3] + [5, 4, 0], ana]), AC['PSPD'], 1.0, mk=.5)
    SMA0 = oriented(centreline(sma, s0), s0)
    SM = TB.path('aSMA', np.vstack([aon(s0), SMA0]), AC['SMA'], 2.8, mk=.3)
    TB.path('aPIPD', np.vstack([SM[min(len(SM) - 1, 8)], SM[min(len(SM) - 1, 8)] + [-15, 8, -6], ana + [6, 4, -12], ana]), AC['IPD'], 1.0, mk=.5)
    lm('anaPD', ana, [0, 1, 0], ['blood'])
    # portal vein (SMV + splenic vein) free margin-এ bile duct ও artery-র পেছনে
    smv = nb['smv']; splv = nb['splV']
    s_top = smv.vertices[np.argmax(smv.vertices[:, 2])]; sv_r = splv.vertices[np.argmin(splv.vertices[:, 0])]
    pvj = (s_top + sv_r) / 2
    TB.path('vSMV', np.vstack([oriented(centreline(smv, smv.vertices[np.argmin(smv.vertices[:, 2])], 2.0), smv.vertices[np.argmin(smv.vertices[:, 2])]), pvj]), '#5a189a', 3.0, 'vein', 'vein', mk=.4, show='blood')
    TB.path('vSPL', np.vstack([oriented(centreline(splv, splv.vertices[np.argmax(splv.vertices[:, 0])], 3.0), splv.vertices[np.argmax(splv.vertices[:, 0])]), pvj]), '#5a189a', 3.0, 'vein', 'vein', mk=.4, show='blood')
    TB.path('vPV', np.vstack([pvj, (pvj + porta) / 2 + [2, 10, 0], porta + [0, 10, -2]]), '#5a189a', 4.2, 'vein', 'vein', mk=.5, show=['blood', 'calot'])
    chk = TB.check([('CT←aorta', 'aCT', 'start', 'aorta'), ('CHA←CT', 'aCHA', 'start', 'aCT'), ('PH←CHA', 'aPH', 'start', 'aCHA'), ('RH←PH', 'aRH', 'start', 'aPH'),
                    ('CY←RH', 'aCY', 'start', 'aRH'), ('CYs←CY', 'aCYs', 'start', 'aCY'), ('CYd←CY', 'aCYd', 'start', 'aCY'), ('GDA←CHA', 'aGDA', 'start', 'aCHA'),
                    ('PSPD←GDA', 'aPSPD', 'start', 'aGDA'), ('SMA←aorta', 'aSMA', 'start', 'aorta'), ('PIPD←SMA', 'aPIPD', 'start', 'aSMA'),
                    ('PIPD→PSPD', 'aPIPD', 'end', 'aPSPD'), ('CHD←RH duct', 'dCHD', 'start', 'dRH'), ('CY duct→CHD', 'dCY', 'end', 'dCHD'),
                    ('BD←CHD', 'dBD1', 'start', 'dCHD'), ('BD2←BD1', 'dBD2', 'start', 'dBD1'), ('BD3←BD2', 'dBD3', 'start', 'dBD2'), ('BD4←BD3', 'dBD4', 'start', 'dBD3'),
                    ('PD→ampulla', 'dPD', 'end', 'dBD4'), ('PV←SMV', 'vPV', 'start', 'vSMV')])
    print('vessel check (mm):', chk); meas['artMax'] = max(chk.values())
    # Calot's triangle: cystic duct, common hepatic duct, liver-এর segment V-এর নিচের পৃষ্ঠ
    lv_low = lvv[cKDTree(lvv).query((neck_tip + bd_o) / 2 + [0, 0, 12])[1]]
    A = np.array([CY[int(i)] for i in np.linspace(0, len(CY) - 1, 8)])
    Bc = np.array([CHD[int(i)] for i in np.linspace(len(CHD) - 1, 0, 8)])
    top = np.array([neck_tip * (1 - u) + bd_o * u for u in np.linspace(0, 1, 8)]) + np.array([0, 0, 8])
    V = np.vstack([A, Bc, top]); cen = V.mean(0)
    Ff = []
    ring_ = np.vstack([A, Bc, top[::-1]])
    Vt = np.vstack([ring_, cen]); ci = len(Vt) - 1
    for i in range(len(ring_)):
        Ff += [[i, (i + 1) % len(ring_), ci], [(i + 1) % len(ring_), i, ci]]
    e_c = pack(F, 'calot', 'fold', Vt, np.array(Ff), key='calot'); e_c['layer'] = 'calot'; lay['meshes'].append(e_c)
    lm('calot', cen, [0, -1, 0], ['calot'])
    lay['spheres'].append(dict(key='lnCys', p=F.tf(cen + [3, -3, 2]).round(2).tolist(), r=2.6, col='#70e000', layer='calot', group='lymph'))
    lm('lnCys', cen + [3, -3, 2], [0, -1, 0], ['calot', 'blood'])
    # surface marking: fundus = right 9th costal cartilage-এর tip, rectus-এর lateral border আর costal margin-এর ছেদে
    rr = nb['recR'].vertices
    band = rr[np.abs(rr[:, 2] - fund[2]) < 6]
    sm = band[np.argmin(band[:, 0])] if len(band) else fund + [0, -30, 0]
    lm('fundSM', sm, [0, -1, 0], ['parts', 'rel'])
    lay['spheres'].append(dict(key='fundSM', p=F.tf(sm).round(2).tolist(), r=3.2, col='#ff4d6d', layer='surface', group='mark'))
    TB.raw('fundLine', np.array([fund, sm]), '#ffb3c1', .6, 'surface', 'mark', caps=False)
    meas['fundSM'] = round(float(np.linalg.norm(sm - fund)) / 10, 1)
    # Hartmann's pouch (neck থেকে নিচে-পেছনে duodenum-এর দিকে): neck-এর সবচেয়ে নিচের বিন্দু
    nk = np.where(p == 3)[0]; hi = nk[np.argmin(v[nk, 2] - v[nk, 1] * .3)]
    lm('hartmann', v[hi], vn[hi], ['parts'])
    # ---------------- marker
    for pid in np.unique(p):
        sel = np.where((p == pid) & (vn[:, 1] < 0))[0]
        if len(sel) < 10:
            sel = np.where(p == pid)[0]
        cc = v[sel].mean(0); i = sel[np.argmin(np.linalg.norm(v[sel] - cc, axis=1))]
        lm(f'p~{int(pid)}', v[i], vn[i], ['parts'])
    for rid in np.unique(r):
        sel = np.where(r == rid)[0]
        if rid == 1 or len(sel) < 15:
            continue
        cc = v[sel].mean(0); i = sel[np.argmin(np.linalg.norm(v[sel] - cc, axis=1))]
        lm(f'r~{int(rid)}', v[i], vn[i], ['rel'])
    # ---------------- মেশ লেখা
    e = pack(F, 'gallbladder', 'bone', v, f, regions=r, key='gallbladder')
    e['p'] = b64(p, np.uint8); e['t'] = b64(t, np.uint8); e['ch'] = dict(peri=b64(peri, np.uint8))
    GRP = dict(liver=('liver', 'liver'), duo=('duo', 'gi'), colon=('colon', 'colon'), stomach=('stomach', 'gi'), panc=('panc', 'panc'),
               ivc=('vein', 'great'), kidR=('kidney', 'retro'), recR=('muscle', 'wall'))
    NF = dict(liver=7000, colon=3000, stomach=3000, duo=3000)
    for k, (g_, lyr) in GRP.items():
        crop = (lambda q: (q[:, 2] > C0[2] - 90) & (q[:, 2] < C0[2] + 90)) if k in ('colon', 'ivc', 'recR') else None
        add_ctx(lay, F, k, nb[k], g_, lyr, NF.get(k, 1800), crop=crop)
    meas['c'] = dict(amp=F.tf(amp).round(1).tolist(), calot=F.tf(cen).round(1).tolist(), gb=F.tf(c).round(1).tolist())
    meas['cut'] = dict(ax=F.tf_dir(ax).round(3).tolist())
    write_js(os.path.join(OUT, 'core.js'), 'window.DATA', dict(scale=0.02, meshes=[e], lm=LM, meas=meas))
    write_js(os.path.join(OUT, 'layers.js'), 'window.LAYERS', lay)
    print('মাপ:', json.dumps(meas, ensure_ascii=False))


if __name__ == '__main__':
    main()
