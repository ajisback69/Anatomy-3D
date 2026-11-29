"""Liver। BodyParts3D liver FMA7197। লেখা: Datta I, The Alimentary System: Liver, বইয়ের পৃ. 202–214 (PDF = বই + 14)।

জ্যামিতি (সব স্ক্যান থেকে, plane-গুলো মাপা landmark থেকে):
  IVC groove = IVC-র ছোঁয়া; gall bladder fossa = gall bladder-এর ছোঁয়া; impression = normal বরাবর march করে প্রথম organ।
  Cantlie / cholecysto-vena caval plane = IVC-র অক্ষ (উপর-নিচ দুই বিন্দু) + gall bladder fossa-র কেন্দ্র → physiological right/left lobe।
  Falciform plane = IVC-র অক্ষ ঘিরে Cantlie plane ঘুরিয়ে যেখানে বাঁ দিকে liver-এর আয়তন ১/৬ (Datta: anatomical left lobe = ১/৬)।
  Right hepatic vein plane = right lobe-কে সমান আয়তনে anterior আর posterior sector-এ ভাগ করা plane (IVC অক্ষ ঘিরে)।
  Portal plane = porta hepatis-এর লেভেলে আনুভূমিক → উপরের (II, IVa, VII, VIII) আর নিচের (III, IVb, V, VI) segment।
p: 1 right lobe, 2 left lobe, 3 caudate lobe, 4 quadrate lobe (anatomical)
r: 1 diaphragmatic surface (peritoneum), 2 visceral surface (peritoneum), 3 bare area, 4 IVC groove, 5 gastric impression, 6 oesophageal groove,
   7 duodenal impression, 9 colic impression, 10 renal impression, 11 suprarenal impression, 12 gall bladder fossa, 13 anterior abdominal wall,
   14 porta hepatis, 15 fissure for ligamentum teres, 16 fissure for ligamentum venosum, 17 tuber omentale
t: Couinaud segment 1–8
ch.surf: 1 superior, 2 anterior, 3 right lateral, 4 posterior, 5 inferior (visceral)
ch.func: 1 physiological right lobe (right hepatic artery, right portal, right hepatic duct), 2 physiological left lobe
ch.lymph: 1 supra-diaphragmatic node (IVC বরাবর), 2 hepatic node (porta), 3 coeliac node, 4 paracardiac node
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

OUT = os.path.join(os.path.dirname(__file__), '..', 'bones', 'liver', 'data')
NB = dict(gb='FMA7202', ivc='FMA10951', cha='FMA14771', coel='FMA50737', smv='FMA14332', splV='FMA14331', dia='FMA13295', stomach='FMA7148',
          duo='FMA7206', adrR='FMA15629', kidR='FMA7204', eso='FMA7131', lga='FMA14768', splA='FMA14773', aorta='FMA3784', colon='FMA14543nsn',
          panc='FMA7198nsn', recR='FMA13377', recL='FMA13378', spleen='FMA7196', heart='FMA7274')


def plane_side(P, o, n):
    return (P - o) @ n


def rot_z(vec, ang):
    c, s = np.cos(ang), np.sin(ang)
    return np.array([c * vec[0] - s * vec[1], s * vec[0] + c * vec[1], vec[2]])


def main():
    raw = load('FMA7197')
    lv = raw.subdivide()
    trimesh.smoothing.filter_taubin(lv, iterations=6)
    v, f = lv.vertices, lv.faces
    assert len(v) < 65535, len(v)
    vn = lv.vertex_normals; nbrs = lv.vertex_neighbors
    nb = {k: load(x) for k, x in NB.items()}
    nbt = {k: cKDTree(m.vertices) for k, m in nb.items()}
    LV = Levels()
    C0 = (v.min(0) + v.max(0)) / 2
    F = Frame(C0)
    LM, meas = [], {}
    lay = dict(meshes=[], tubes=[], spheres=[], anchors={})
    TB = Tubes(lay, F, LM); lm = TB.lm
    XM = LV.XM
    # voxel (আয়তনের হিসাব)
    vox = raw.voxelized(3.0).fill(); VP = vox.points
    meas['vol'] = round(float(raw.volume) / 1000)
    meas['size'] = dict(tr=round(float(np.ptp(v[:, 0])) / 10, 1), ap=round(float(np.ptp(v[:, 1])) / 10, 1), h=round(float(np.ptp(v[:, 2])) / 10, 1))
    meas['top'] = LV(float(v[:, 2].max())); meas['low'] = LV(float(v[:, 2].min()))

    # ---------------- IVC অক্ষ, gall bladder fossa
    iv = nb['ivc'].vertices
    dI = nbt['ivc'].query(v)[0]
    grv = np.where(dI < 4)[0]
    zlo, zhi = v[grv, 2].min(), v[grv, 2].max()
    meas['ivcGroove'] = round(float(zhi - zlo) / 10, 1)
    def ivc_at(z):
        sl = iv[np.abs(iv[:, 2] - z) < 4]
        return sl.mean(0) if len(sl) else iv[np.argmin(np.abs(iv[:, 2] - z))]
    I_hi, I_lo = ivc_at(zhi - 8), ivc_at(zlo + 8)
    up = unit(I_hi - I_lo)
    gbv = nb['gb'].vertices
    dG = nbt['gb'].query(v)[0]
    fos = np.where(dG < 4)[0]
    gbf = v[fos].mean(0)
    # Cantlie plane: IVC অক্ষ আর gall bladder fossa; normal বাঁ দিকে (+x) মুখ করা
    nC = unit(np.cross(up, gbf - I_lo))
    if nC[0] < 0:
        nC = -nC
    def frac_left(n_, o_):
        return float((plane_side(VP, o_, n_) > 0).mean())
    meas['physL'] = round(100 * frac_left(nC, I_lo))
    # falciform plane: IVC অক্ষ ঘিরে ঘুরিয়ে বাঁয়ে ১/৬
    angs = np.radians(np.linspace(-60, 60, 241))
    best = min(angs, key=lambda a: abs(frac_left(unit(rot_z(nC, a)), I_lo) - 1 / 6))
    nFa = unit(rot_z(nC, best)); oFa = I_lo
    meas['anatL'] = round(100 * frac_left(nFa, oFa))
    # right hepatic vein plane: right lobe সমান দুই ভাগ
    rightvox = VP[plane_side(VP, I_lo, nC) < 0]
    def frac_ant(n_):
        return float((plane_side(rightvox, I_lo, n_) > 0).mean())
    best2 = min(np.radians(np.linspace(-170, -10, 321)), key=lambda a: abs(frac_ant(unit(rot_z(nC, a))) - .5))
    nRH = unit(rot_z(nC, best2))
    # nRH-এর ধনাত্মক দিক = anterior sector (gall bladder-এর দিক) কি না যাচাই
    if plane_side(gbf[None], I_lo, nRH)[0] < 0:
        nRH = -nRH
    # porta hepatis: gall bladder-এর neck থেকে মধ্যরেখার দিকে, IVC-র সামনে, visceral surface-এ
    neck = gbv[np.argmax(-gbv[:, 1] * 0 + gbv[:, 2] + (gbv[:, 0] - gbv[:, 0].min()) * .6)]
    vis = vn[:, 2] < -.25
    tgt = np.array([(neck[0] + I_lo[0]) / 2 + 12, I_lo[1] - 28, neck[2] + 8])
    cand = np.where(vis)[0]
    porta_i = cand[np.argmin(np.linalg.norm(v[cand] - tgt, axis=1))]; porta = v[porta_i]
    zP = porta[2] + 6
    meas['porta'] = LV(float(porta[2]))

    # ---------------- segment (t) আর lobe (p)
    sC = plane_side(v, I_lo, nC); sF = plane_side(v, oFa, nFa); sR = plane_side(v, I_lo, nRH)
    above = v[:, 2] > zP
    ivx = np.array([ivc_at(z) for z in np.linspace(zlo, zhi, 12)])
    ivxz = lambda z: ivx[np.argmin(np.abs(ivx[:, 2] - z))]
    rel_iv = v - np.array([ivxz(z) for z in v[:, 2]])
    caud = (rel_iv[:, 1] > -30) & (rel_iv[:, 0] > -6) & (sF < 4) & (v[:, 2] > porta[2] - 4) & (v[:, 2] < zhi - 8) & (rel_iv[:, 0] < 50)
    sc23 = lambda P: P[:, 2] + .8 * P[:, 1]                               # II = পেছনে-উপরে, III = সামনে-নিচে
    m23 = np.median(sc23(VP[plane_side(VP, oFa, nFa) >= 0]))
    t = np.zeros(len(v), np.uint8)
    t[sF >= 0] = np.where(sc23(v[sF >= 0]) > m23, 2, 3)
    m4 = (sF < 0) & (sC >= 0); t[m4] = 4
    mR = sC < 0
    t[mR & (sR >= 0)] = np.where(above[mR & (sR >= 0)], 8, 5)
    t[mR & (sR < 0)] = np.where(above[mR & (sR < 0)], 7, 6)
    t[caud] = 1
    t = vote(t, nbrs, 3)
    # আয়তন % (voxel)
    sCv = plane_side(VP, I_lo, nC); sFv = plane_side(VP, oFa, nFa); sRv = plane_side(VP, I_lo, nRH); abv = VP[:, 2] > zP
    tv = np.where(sFv >= 0, np.where(sc23(VP) > m23, 2, 3), np.where(sCv >= 0, 4, np.where(sRv >= 0, np.where(abv, 8, 5), np.where(abv, 7, 6))))
    riv = VP - np.array([ivxz(z) for z in VP[:, 2]])
    tv[(riv[:, 1] > -30) & (riv[:, 0] > -6) & (sFv < 4) & (VP[:, 2] > porta[2] - 4) & (VP[:, 2] < zhi - 8) & (riv[:, 0] < 50)] = 1
    meas['segPct'] = {int(k): round(100 * float((tv == k).mean()), 1) for k in range(1, 9)}
    # surface (ch.surf)
    D5 = np.array([[0, 0, 1], [0, -1, 0], [-1, 0, 0], [0, 1, 0], unit([.25, .25, -1])])
    surf = (np.argmax(vn @ D5.T, axis=1) + 1).astype(np.uint8)
    surf = vote(surf, nbrs, 4)
    # anatomical lobe
    p = np.where(sF >= 0, 2, 1).astype(np.uint8)
    p[caud & (surf == 4)] = 3
    quad = (sF < 0) & (sC > 0) & (surf == 5) & (v[:, 2] < porta[2] + 2) & (v[:, 1] < porta[1] + 4)
    p[quad] = 4
    p = vote(p, nbrs, 3)
    meas['lobePct'] = dict(R=round(100 * float((sFv < 0).mean())), L=round(100 * float((sFv >= 0).mean())))

    # ---------------- impression / feature (r)
    ray = [(nb['stomach'], 5), (nb['eso'], 6), (nb['duo'], 7), (nb['colon'], 9), (nb['kidR'], 10), (nb['adrR'], 11), (nb['gb'], 12),
           (nb['recR'], 13), (nb['recL'], 13), (nb['ivc'], 4), (nb['panc'], 17)]
    hit, hitd = march(v, vn, ray, maxd=26)
    r = np.where(surf == 5, 2, 1).astype(np.uint8)
    lim = np.where(np.isin(hit, [4, 12]), 7, np.where(hit == 17, 26, 16))
    ok = (hit > 0) & (hitd < lim); r[ok] = hit[ok]
    r[(hit == 17) & ~((surf == 5) | (surf == 4))] = r[(hit == 17) & ~((surf == 5) | (surf == 4))]
    # bare area: posterior surface, IVC-র ডানে, diaphragm-এর গায়ে, renal impression-এর উপরে
    dD = nbt['dia'].query(v)[0]
    kid_top = nb['kidR'].vertices[:, 2].max()
    bare = (surf == 4) & (v[:, 0] < I_hi[0] + 2) & (dD < 8) & (v[:, 2] > kid_top - 5) & (r != 4)
    bare |= (vn[:, 1] > .2) & (v[:, 0] < I_hi[0]) & (v[:, 2] > zP + 15) & (dD < 6) & (r != 4) & (vn[:, 2] < .5)
    r[bare & np.isin(r, [1, 2, 11])] = 3
    # porta hepatis, fissure (স্কিম্যাটিক ফিতা): porta = porta-র চারপাশে আনুভূমিক ফালি; ligamentum teres fissure = falciform plane-এর
    # visceral অংশ porta-র নিচে; ligamentum venosum = falciform plane-এর posterior অংশ porta-র উপরে
    dpor = np.linalg.norm((v - porta)[:, :2] * [1, 1.6], axis=1)
    porta_band = (surf == 5) & (np.abs(v[:, 2] - porta[2]) < 8) & (np.abs(plane_side(v, porta, unit(np.cross(up, nC)))) < 12) & (v[:, 0] > neck[0] + 5) & (sF < 10)
    r[porta_band] = 14
    teres = (np.abs(sF) < 4) & (surf == 5) & (v[:, 2] < porta[2] + 4)
    r[teres] = 15
    venos = (np.abs(sF) < 4) & np.isin(surf, [4, 5]) & (v[:, 2] >= porta[2]) & (rel_iv[:, 1] > -30)
    r[venos] = 16
    r = vote(ball_major(v, r, 4.0, keep=[14, 15, 16, 4]), nbrs, 2)
    meas['regN'] = {int(a): int(b) for a, b in zip(*np.unique(r, return_counts=True))}
    func = np.where(sC >= 0, 2, 1).astype(np.uint8)
    lymph = np.where(np.isin(surf, [4]) & (sF < 0), 1, np.where(surf == 5, 2, np.where((surf == 3) | ((surf == 1) & (sC < 0) & (v[:, 0] < I_lo[0] - 50)), 3, 2))).astype(np.uint8)
    lymph[(surf == 1) & (np.abs(v[:, 1] - I_hi[1]) < 25)] = 1
    lymph[(sF >= 0) & (surf == 4)] = 4
    lymph = vote(lymph, nbrs, 3)

    # ---------------- vessel
    AC = dict(AO='#c62828', CT='#d00000', CHA='#e85d04', PH='#f48c06', RH='#e63946', LH='#ff6b6b', CY='#52b788', GD='#9d0208', RG='#f4a261',
              PV='#5a189a', HV='#1d4ed8', BD='#2a9d8f', LT='#cdb4db')
    ao = nb['aorta'].vertices
    coel = nb['coel']; c0 = coel.vertices[np.argmin(cKDTree(ao).query(coel.vertices)[0])]
    acl_, ar_ = aorta_tube(ao, c0[2], half=40)
    TB.raw('aorta', acl_, AC['AO'], ar_, 'art', 'art', .5, 'blood')
    aon = lambda q: acl_[np.argmin(np.abs(acl_[:, 2] - q[2]))]
    CT0 = oriented(centreline(coel, c0, 2.0), c0)
    CT = TB.path('aCT', np.vstack([aon(c0), CT0]), AC['CT'], 3.0, mk=.6)
    cha = nb['cha']; h0 = cha.vertices[np.argmin(np.linalg.norm(cha.vertices - CT[-1], axis=1))]
    CHA0 = oriented(centreline(cha, h0, 2.0), CT[-1])
    CHA = TB.path('aCHA', np.vstack([CT[-1], CHA0]), AC['CHA'], 2.4, mk=.5)
    # proper hepatic: CHA-র শেষে GDA আলাদা হয়, তারপর lesser omentum-এর free margin-এ উঠে porta
    split = CHA[-1]
    duo = nb['duo'].vertices
    gda_end = duo[np.argmin(np.linalg.norm(duo - (split + [0, 0, -30]), axis=1))] + [0, 6, 0]
    TB.path('aGDA', np.vstack([split, split + [-2, 3, -12], gda_end]), AC['GD'], 1.6, mk=.5)
    ph_mid = split + (porta - split) * .55 + np.array([-6, -6, 0])
    PH = TB.path('aPH', np.vstack([split, ph_mid, porta + (split - porta) * .12]), AC['PH'], 1.9, mk=.5)
    # right gastric: proper hepatic থেকে stomach-এর lesser curvature-এর দিকে
    st = nb['stomach'].vertices
    rg_end = st[np.argmin(np.linalg.norm(st - (PH[len(PH) // 3] + [25, -10, -5]), axis=1))]
    TB.path('aRG', np.vstack([PH[len(PH) // 4], PH[len(PH) // 4] + [10, -8, -2], rg_end]), AC['RG'], 1.1, mk=.6)
    hdiv = PH[-1]
    # segment-এর কেন্দ্র (ভেতরের বিন্দু, voxel থেকে)
    segc = {k: VP[tv == k].mean(0) for k in range(1, 9)}
    RHA = TB.path('aRH', np.vstack([hdiv, hdiv + (segc[5] + segc[8]) / 2 * 0 + unit((segc[5] + segc[6]) / 2 - hdiv) * 25]), AC['RH'], 1.5, mk=.5)
    LHA = TB.path('aLH', np.vstack([hdiv, hdiv + unit((segc[2] + segc[3]) / 2 - hdiv) * 25]), AC['LH'], 1.4, mk=.5)
    for k in (5, 6, 7, 8):
        TB.path(f'aS{k}', np.vstack([RHA[-1], (RHA[-1] + segc[k]) / 2, segc[k]]), AC['RH'], .9)
    for k in (2, 3, 4):
        TB.path(f'aS{k}', np.vstack([LHA[-1], (LHA[-1] + segc[k]) / 2, segc[k]]), AC['LH'], .9)
    TB.path('aS1', np.vstack([hdiv, (hdiv + segc[1]) / 2, segc[1]]), AC['LH'], .8)
    # cystic artery: right hepatic থেকে Calot's triangle দিয়ে gall bladder-এর neck
    TB.path('aCY', np.vstack([RHA[len(RHA) // 3], (RHA[len(RHA) // 3] + neck) / 2 + [0, -4, -4], neck + [0, -2, 0]]), AC['CY'], .9, mk=.6)
    # portal vein: SMV + splenic vein (স্ক্যান) pancreas-এর neck-এর পেছনে মিলে → porta → right/left branch
    smv = nb['smv']; splv = nb['splV']
    s_top = smv.vertices[np.argmax(smv.vertices[:, 2])]
    sv_r = splv.vertices[np.argmin(splv.vertices[:, 0])]
    pvj = (s_top + sv_r) / 2
    SMVc = oriented(centreline(smv, smv.vertices[np.argmin(smv.vertices[:, 2])], 2.0), smv.vertices[np.argmin(smv.vertices[:, 2])])
    TB.path('vSMV', np.vstack([SMVc, pvj]), AC['PV'], 3.0, 'vein', 'vein', mk=.4, show='blood')
    SPc = oriented(centreline(splv, splv.vertices[np.argmax(splv.vertices[:, 0])], 3.0), splv.vertices[np.argmax(splv.vertices[:, 0])])
    TB.path('vSPL', np.vstack([SPc, pvj]), AC['PV'], 3.0, 'vein', 'vein', mk=.4, show='blood')
    pv_div = porta + np.array([0, 6, 2])
    PV = TB.path('vPV', np.vstack([pvj, pvj + (pv_div - pvj) * .5 + [-4, 4, 0], pv_div]), AC['PV'], 4.0, 'vein', 'vein', mk=.5, show='blood')
    RPV = TB.path('vRPV', np.vstack([pv_div, pv_div + unit((segc[5] + segc[7]) / 2 - pv_div) * 30]), AC['PV'], 3.0, 'vein', 'vein', mk=.5, show='blood')
    # left branch: transverse part → umbilical part (ligamentum teres-এর দিকে)
    teres_pts = v[r == 15]
    umb_pt = teres_pts[np.argmax(teres_pts[:, 2])] if len(teres_pts) else pv_div + [30, -10, 0]
    LPV = TB.path('vLPV', np.vstack([pv_div, (pv_div + umb_pt) / 2 + [0, 6, 4], umb_pt + [0, 8, 4]]), AC['PV'], 2.6, 'vein', 'vein', mk=.5, show='blood')
    for k in (5, 6, 7, 8):
        TB.path(f'vP{k}', np.vstack([RPV[-1], (RPV[-1] + segc[k]) / 2 + [0, 3, 0], segc[k] + [0, 4, 0]]), AC['PV'], 1.4, 'vein', 'vein')
    for k in (2, 3, 4):
        TB.path(f'vP{k}', np.vstack([LPV[-1], (LPV[-1] + segc[k]) / 2 + [0, 3, 0], segc[k] + [0, 4, 0]]), AC['PV'], 1.3, 'vein', 'vein')
    # hepatic veins: IVC-র উপরের অংশ থেকে plane বরাবর (right = RH plane, middle = Cantlie, left = falciform)
    hv_o = ivc_at(zhi - 12)
    for k, n_, sg in (('vRHV', nRH, -1), ('vMHV', nC, -1), ('vLHV', nFa, 1)):
        dirn = unit(np.cross(n_, [0, 0, 1])); dirn = dirn if dirn[1] < 0 else -dirn          # সামনে-নিচে
        inside = VP[np.abs(plane_side(VP, I_lo, n_)) < 4]
        far = inside[np.argmax((inside - hv_o) @ unit(dirn + [0, 0, -.5]))]
        TB.path(k, np.vstack([hv_o, hv_o + (far - hv_o) * .4 + [0, 0, 6], hv_o + (far - hv_o) * .8]), AC['HV'], 3.2 if k != 'vLHV' else 2.6, 'vein', 'vein', mk=.6, show='blood')
    lm('hvOpen', hv_o + [0, -8, 0], [0, -1, 0], ['blood'])
    # ligamentum teres ও venosum
    rr = np.vstack([nb['recR'].vertices, nb['recL'].vertices]); zu = np.mean(LV.DZ['L3/L4']) if 'L3/L4' in LV.DZ else v[:, 2].min() - 60
    band = rr[np.abs(rr[:, 2] - zu) < 8]; umb = np.array([XM, band[:, 1].min() + 4 if len(band) else v[:, 1].min(), zu])
    fal = np.where((np.abs(sF) < 3) & np.isin(surf, [1, 2]))[0]
    notch = v[fal[np.argmin(v[fal, 2])]] if len(fal) else v[np.argmin(v[:, 2])]
    TB.path('ligTeres', np.vstack([umb, (umb + notch) / 2 + [0, -6, 0], notch, (notch + umb_pt) / 2 + [0, 3, 0], umb_pt + [0, 8, 4]]), AC['LT'], 1.6, 'lig', 'lig', mk=.3, show='peri')
    TB.path('ligVen', np.vstack([LPV[-1] * .5 + pv_div * .5, (pv_div + hv_o) / 2 + [8, 4, 0], hv_o + [4, -2, -4]]), AC['LT'], 1.2, 'lig', 'lig', mk=.5, show='peri')
    # falciform ligament: anterior/superior surface-এ falciform রেখা → anterior abdominal wall / diaphragm
    cc = v.mean(0)
    ang = np.arctan2(v[fal, 2] - cc[2], -(v[fal, 1] - cc[1]))                # সামনে = 0, উপরে = 90°
    keep = (ang > np.radians(-35)) & (ang < np.radians(115))
    if keep.sum() > 12:
        fi = fal[keep]; order = np.argsort(ang[keep]); fi = fi[order]
        bins_ = np.array_split(fi, 14)
        A = np.array([v[bb].mean(0) for bb in bins_ if len(bb)])
        nA = np.array([unit(vn[bb].mean(0)) for bb in bins_ if len(bb)])
        A = smooth_path(A, 12)[::max(1, len(smooth_path(A, 12)) // 14)]
        nA = np.array([unit(vn[fal[np.argmin(np.linalg.norm(v[fal] - q, axis=1))]]) for q in A])
        Bp = A + nA * 24
        sheet(lay, F, 'falciform', 'fold', 'peri', A, Bp, n=3)
        lm('falciform', (A[len(A) // 2] + Bp[len(A) // 2]) / 2, nA[len(A) // 2], ['peri'])
    # coronary ligament (bare area-র উপর-নিচ সীমা) ও triangular ligament
    bi = np.where(r == 3)[0]
    if len(bi) > 20:
        bv = v[bi]; xs = np.linspace(bv[:, 0].min(), bv[:, 0].max(), 12)
        upL, loL = [], []
        for x0 in xs:
            sl = bv[np.abs(bv[:, 0] - x0) < 5]
            if len(sl):
                upL.append(sl[np.argmax(sl[:, 2])]); loL.append(sl[np.argmin(sl[:, 2])])
        TB.raw('corUp', smooth_path(np.array(upL) + [0, 2, 0], 8), '#b388eb', 1.2, 'lig', 'lig', .5, 'peri')
        TB.raw('corLo', smooth_path(np.array(loL) + [0, 2, 0], 8), '#b388eb', 1.2, 'lig', 'lig', .5, 'peri')
        apex = bv[np.argmin(bv[:, 0])]
        lm('triR', apex, [-1, 0, 0], ['peri'])
        lm('bare', bv[np.argmin(np.linalg.norm(bv - bv.mean(0), axis=1))], [0, 1, 0], ['feat', 'peri'])
    lt = v[(sF > 0)]; ltp = lt[np.argmax(lt[:, 0] + lt[:, 2] * .5)]
    lm('triL', ltp, [1, 0, .3], ['peri'])
    # lesser omentum: fissure for ligamentum venosum + porta → stomach-এর lesser curvature (স্কিম্যাটিক পর্দা)
    vv_ = v[r == 16]; pp_ = v[r == 14]
    if len(vv_) > 5 and len(pp_) > 5:
        Lline = np.vstack([vv_[np.argsort(-vv_[:, 2])][::max(1, len(vv_) // 6)][:6], pp_[np.argsort(pp_[:, 0])][::-1][::max(1, len(pp_) // 6)][:6]])
        Lline = Lline[np.argsort(-Lline[:, 2] + Lline[:, 0] * 0)]
        sc = cKDTree(st)
        Sline = np.array([st[sc.query(q + [25, -10, -25])[1]] for q in Lline])
        sheet(lay, F, 'lesserOm', 'fold', 'peri', Lline, Sline, n=4)
        lm('lesserOm', (Lline[3] + Sline[3]) / 2, [0, -1, 0], ['peri'])
        # epiploic foramen: lesser omentum-এর free margin-এর পেছনে, IVC-র সামনে, caudate process-এর নিচে
        ef = (porta + ivc_at(porta[2] - 10)) / 2 + [-8, 0, -10]
        lm('epiFor', ef, [-1, 0, 0], ['peri', 'blood'])
    # bile duct: right ও left hepatic duct → common hepatic → cystic duct-এর সাথে → bile duct → duodenum (second part)
    bd_o = porta + np.array([0, -6, -2])
    TB.path('dRH', np.vstack([segc[5] * .4 + bd_o * .6, bd_o]), AC['BD'], 1.2, 'duct', 'duct', mk=.4, show='duct')
    TB.path('dLH', np.vstack([segc[3] * .4 + bd_o * .6, bd_o]), AC['BD'], 1.2, 'duct', 'duct', mk=.4, show='duct')
    cj = bd_o + np.array([-4, -4, -18])
    TB.path('dCHD', np.vstack([bd_o, cj]), AC['BD'], 1.6, 'duct', 'duct', mk=.5, show='duct')
    TB.path('dCY', np.vstack([neck, (neck + cj) / 2 + [0, -4, 4], cj]), AC['BD'], 1.1, 'duct', 'duct', mk=.5, show='duct')
    pc = nb['panc'].vertices; dv = duo
    pap = dv[np.argmin(np.linalg.norm(dv - (cj + [-6, 10, -45]), axis=1))]
    TB.path('dBD', np.vstack([cj, cj + [0, 8, -15], (cj + pap) / 2 + [2, 8, 0], pap]), AC['BD'], 1.8, 'duct', 'duct', mk=.5, show='duct')
    chk = TB.check([('CT←aorta', 'aCT', 'start', 'aorta'), ('CHA←CT', 'aCHA', 'start', 'aCT'), ('GDA←CHA', 'aGDA', 'start', 'aCHA'), ('PH←CHA', 'aPH', 'start', 'aCHA'),
                    ('RG←PH', 'aRG', 'start', 'aPH'), ('RH←PH', 'aRH', 'start', 'aPH'), ('LH←PH', 'aLH', 'start', 'aPH'), ('CY←RH', 'aCY', 'start', 'aRH'),
                    ('S5←RH', 'aS5', 'start', 'aRH'), ('S2←LH', 'aS2', 'start', 'aLH'), ('S1←PH', 'aS1', 'start', 'aPH'),
                    ('PV←SMV', 'vPV', 'start', 'vSMV'), ('PV←SPL', 'vPV', 'start', 'vSPL'), ('RPV←PV', 'vRPV', 'start', 'vPV'), ('LPV←PV', 'vLPV', 'start', 'vPV'),
                    ('teres→LPV', 'ligTeres', 'end', 'vLPV'), ('CHD←RH', 'dCHD', 'start', 'dRH'), ('CY→CHD', 'dCY', 'end', 'dCHD'), ('BD←CHD', 'dBD', 'start', 'dCHD')])
    print('vessel check (mm):', chk); meas['artMax'] = max(chk.values())
    # lymph node
    for k, q in (('lnHep', porta + [-6, -10, -10]), ('lnCoel', CT[0] + [0, -10, -6]), ('lnSupra', ivc_at(zhi) + [0, -10, 20]), ('lnPara', nb['eso'].vertices[np.argmin(nb['eso'].vertices[:, 2])] + [10, -8, 4])):
        for j in range(3):
            lay['spheres'].append(dict(key=k, p=F.tf(q + np.random.default_rng(j).normal(0, 3, 3)).round(2).tolist(), r=2.8, col='#70e000', layer='lymph', group='lymph'))
        lm(k, q, [0, -1, 0], ['lymph'])

    # ---------------- marker
    def mk_region(lab, prefix, show, prefer=None):
        for rid in np.unique(lab):
            sel = np.where(lab == rid)[0]
            if len(sel) < 20:
                continue
            c = v[sel].mean(0); i = sel[np.argmin(np.linalg.norm(v[sel] - c, axis=1))]
            lm(f'{prefix}~{int(rid)}', v[i], vn[i], show)
    mk_region(p, 'p', ['lobes'])
    for rid in np.unique(r):
        if rid in (1, 2):
            continue
        sel = np.where(r == rid)[0]
        if len(sel) < 15:
            continue
        c = v[sel].mean(0); i = sel[np.argmin(np.linalg.norm(v[sel] - c, axis=1))]
        lm(f'r~{int(rid)}', v[i], vn[i], ['feat', 'featP'])
    mk_region(t, 's', ['seg'])
    lm('porta', porta, [0, 0, -1], ['lobes', 'feat', 'blood'])
    lm('infBorder', notch + [0, 0, 0], [0, -1, -.3], ['lobes'])

    # ---------------- মেশ লেখা
    e = pack(F, 'liver', 'bone', v, f, regions=r, key='liver')
    e['p'] = b64(p, np.uint8); e['t'] = b64(t, np.uint8)
    e['ch'] = {k: b64(x, np.uint8) for k, x in dict(surf=surf, func=func, lymph=lymph).items()}
    GRP = dict(gb=('gb', 'gb'), ivc=('vein', 'ivc'), stomach=('stomach', 'gi'), duo=('duo', 'gi'), colon=('colon', 'gi'), eso=('eso', 'gi'),
               adrR=('adrenal', 'retro'), kidR=('kidney', 'retro'), panc=('panc', 'retro'), spleen=('spleen', 'gi'), dia=('muscle', 'dia'),
               heart=('heart', 'heart'), splA=('artery', 'vmesh'), lga=('artery', 'vmesh'))
    NF = dict(dia=8000, colon=3000, stomach=3000, heart=3000, gb=2000)
    for k, (g_, lyr) in GRP.items():
        crop = (lambda q: q[:, 2] > v[:, 2].min() - 60) if k in ('colon', 'ivc') else ((lambda q: q[:, 2] < v[:, 2].max() + 40) if k == 'eso' else None)
        add_ctx(lay, F, k, nb[k], g_, lyr, NF.get(k, 1500), crop=crop)
    meas['c'] = dict(porta=F.tf(porta).round(1).tolist(), gb=F.tf(gbf).round(1).tolist())
    meas['cut'] = dict(z=round(float(F.tf(porta)[1]), 1), y=round(float(F.tf(porta)[2]), 1))
    write_js(os.path.join(OUT, 'core.js'), 'window.DATA', dict(scale=0.02, meshes=[e], lm=LM, meas=meas))
    write_js(os.path.join(OUT, 'layers.js'), 'window.LAYERS', lay)
    print('মাপ:', json.dumps(meas, ensure_ascii=False))


if __name__ == '__main__':
    main()
