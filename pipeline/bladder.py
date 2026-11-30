"""Urinary bladder (male)। BodyParts3D urinary bladder FMA15900। লেখা: Datta I, The Urinary System: Urinary bladder, বইয়ের পৃ. 266–273 (PDF = বই + 14)।

জ্যামিতি: neck = urethra-র উপরের মাথার কাছের বিন্দু; apex = সবচেয়ে সামনে-উপরের বিন্দু (symphysis-এর দিকে); ureteric orifice = দুই ureter-এর ছোঁয়া;
surface = normal-এর দিক (উপরে = superior, পেছনে-নিচে = base, নিচে-পাশে = infero-lateral)।
p: 1 apex, 2 superior surface, 3 base (fundus), 4 right infero-lateral, 5 left infero-lateral, 6 neck
r: 1 মুক্ত (peritoneal cavity), 2 মুক্ত (fat), 3 pubis / symphysis, 4 levator ani, 5 obturator internus, 6 rectum, 7 seminal vesicle, 9 vas deferens,
   10 prostate, 11 sigmoid colon, 12 ileum, 13 ureter
t: 1 superior vesical, 2 inferior vesical (স্কিম্যাটিক এলাকা)
ch.peri: 1 peritoneum, 2 non-peritoneal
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

OUT = os.path.join(os.path.dirname(__file__), '..', 'bones', 'bladder', 'data')
NB = dict(urethra='FMA19667', prostate='FMA9600', hipR='FMA16586', hipL='FMA16587', pcR='FMA45854', pcL='FMA45855', icR='FMA45858', icL='FMA45859',
          oiR='FMA22324', oiL='FMA22325', rectum='FMA14544', svR='FMA19387', svL='FMA19388', vdR='FMA19235', vdL='FMA19236', colon='FMA14543nsn',
          ile='FMA7208', ureR='FMA15571', ureL='FMA15572', aorta='FMA3784', ciaR='FMA14765', ciaL='FMA14766', iiaR='FMA18809', iiaL='FMA18810',
          iivR='FMA18887', iivL='FMA18888', eiaR='FMA18806', eiaL='FMA18807', sacrum='FMA16202', recR='FMA13377', recL='FMA13378')


def main():
    raw = load('FMA15900')
    bl = raw.subdivide().subdivide()
    trimesh.smoothing.filter_taubin(bl, iterations=5)
    v, f = bl.vertices, bl.faces
    assert len(v) < 65535, len(v)
    vn = bl.vertex_normals; nbrs = bl.vertex_neighbors
    nb = {k: load(x) for k, x in NB.items()}
    LV = Levels()
    C0 = v.mean(0) + np.array([0, 15, 10])
    F = Frame(C0)
    LM, meas = [], {}
    lay = dict(meshes=[], tubes=[], spheres=[], anchors={})
    TB = Tubes(lay, F, LM); lm = TB.lm
    XM = LV.XM
    meas['vol'] = round(float(raw.volume) / 1000)
    c = v.mean(0)
    ut = nb['urethra'].vertices; utop = ut[np.argmax(ut[:, 2])]
    neck_i = int(np.argmin(np.linalg.norm(v - utop, axis=1))); neck = v[neck_i]
    apex_i = int(np.argmax(-v[:, 1] + v[:, 2] * .6)); apex = v[apex_i]
    ori = {}
    for s_ in 'RL':
        uv = nb['ure' + s_].vertices; d = cKDTree(uv).query(v)[0]
        sel = np.where(d < 3)[0]
        ori[s_] = v[sel].mean(0) if len(sel) else v[np.argmin(d)]
    meas['oriGap'] = round(float(np.linalg.norm(ori['R'] - ori['L'])) / 10, 1)
    # symphysis-এর নিচের কিনারা: দুই hip bone মধ্যরেখায় যেখানে কাছাকাছি, তার সবচেয়ে নিচের বিন্দু
    hr, hl = nb['hipR'].vertices, nb['hipL'].vertices
    dRL = cKDTree(hl).query(hr)[0]
    sym = hr[dRL < 8]
    symLow = sym[np.argmin(sym[:, 2])] if len(sym) else hr[np.argmin(np.abs(hr[:, 0] - XM) + hr[:, 2] * .01)]
    symTop = sym[np.argmax(sym[:, 2])] if len(sym) else symLow
    meas['neckBehind'] = round(float(np.linalg.norm((neck - symLow)[[1, 2]])) / 10, 1)
    meas['neckAbove'] = round(float(neck[2] - symLow[2]) / 10, 1)
    meas['apexVsSym'] = round(float(apex[2] - symTop[2]) / 10, 1)

    # ---------------- surface (p)
    up = vn[:, 2]; back = vn[:, 1]
    p = np.where(up > .45, 2, np.where((back > .35) & (up > -.7), 3, np.where(v[:, 0] < XM, 4, 5))).astype(np.uint8)
    p[np.linalg.norm(v - apex, axis=1) < 12] = 1
    p[np.linalg.norm(v - neck, axis=1) < 10] = 6
    p = vote(p, nbrs, 4)
    # relation
    ray = [(nb['hipR'], 3), (nb['hipL'], 3), (nb['pcR'], 4), (nb['pcL'], 4), (nb['icR'], 4), (nb['icL'], 4), (nb['oiR'], 5), (nb['oiL'], 5), (nb['rectum'], 6),
           (nb['svR'], 7), (nb['svL'], 7), (nb['vdR'], 9), (nb['vdL'], 9), (nb['prostate'], 10), (nb['colon'], 11), (nb['ile'], 12), (nb['ureR'], 13), (nb['ureL'], 13)]
    hit, hitd = march(v, vn, ray, maxd=30)
    r = np.where(up > .2, 1, 2).astype(np.uint8)
    ok = (hit > 0) & (hitd < 24); r[ok] = hit[ok]
    r = vote(ball_major(v, r, 5.0), nbrs, 3)
    meas['regN'] = {int(a): int(b) for a, b in zip(*np.unique(r, return_counts=True))}
    # peritoneum: superior surface আর base-এর উপরের অংশ (seminal vesicle-এর উপরের মাথা পর্যন্ত)
    sv_top = max(nb['svR'].vertices[:, 2].max(), nb['svL'].vertices[:, 2].max())
    peri = np.where((p == 2) | (p == 1) & (up > .2) | (p == 3) & (v[:, 2] > sv_top), 1, 2).astype(np.uint8)
    peri = vote(peri, nbrs, 3)
    t = np.where(v[:, 2] > (neck[2] + c[2]) / 2 + 5, 1, 2).astype(np.uint8)
    t = vote(t, nbrs, 3)

    # ---------------- ভেতর: trigone (দুই ureteric orifice + internal urethral orifice), inter-ureteric ridge, uvula, rugae
    inw = lambda q, d=2.0: q - vn[int(np.argmin(np.linalg.norm(v - q, axis=1)))] * d
    oR, oL, iu = inw(ori['R']), inw(ori['L']), inw(neck, 1.5)
    tri = np.array([oR, oL, iu])
    T = trimesh.Trimesh(tri, [[0, 1, 2], [0, 2, 1]], process=False)
    T = T.subdivide().subdivide().subdivide()
    # দেয়ালের গায়ে বসাও
    tv = T.vertices.copy()
    tq = cKDTree(v).query(tv)[1]; tv = v[tq] - vn[tq] * 1.2
    et = pack(F, 'trigone', 'trigone', tv, T.faces, key='trigone'); et['layer'] = 'inside'; lay['meshes'].append(et)
    lm('trigone', tv.mean(0), -vn[tq].mean(0), ['inside'])
    ridge = np.array([v[cKDTree(v).query(oR + (oL - oR) * u)[1]] - vn[cKDTree(v).query(oR + (oL - oR) * u)[1]] * 1.8 for u in np.linspace(0, 1, 9)])
    TB.raw('ridge', smooth_path(ridge, 5), '#ffafcc', 1.4, 'inside', 'trigone', .5, ['inside'])
    for s_, q in (('R', oR), ('L', oL)):
        lay['spheres'].append(dict(key='oriU', p=F.tf(q).round(2).tolist(), r=2.2, col='#3a86ff', layer='inside', group='trigone'))
        lm(f'ori{s_}', q, -vn[cKDTree(v).query(q)[1]], ['inside', 'parts'])
        # ureteric fold: orifice থেকে উপরে-বাইরে
        fold = [q]
        for u in np.linspace(.2, 1, 5):
            tgt = q + np.array([(-1 if s_ == 'R' else 1) * 8 * u, 4 * u, 12 * u])
            k = cKDTree(v).query(tgt)[1]; fold.append(v[k] - vn[k] * 1.4)
        TB.raw(f'ufold{s_}', smooth_path(np.array(fold), 4), '#f4acb7', .9, 'inside', 'trigone', caps=True)
    lay['spheres'].append(dict(key='iuo', p=F.tf(iu).round(2).tolist(), r=2.6, col='#ffd166', layer='inside', group='trigone'))
    lm('iuo', iu, -vn[neck_i], ['inside', 'parts'])
    uv_ = iu + (tv.mean(0) - iu) * .3
    lay['spheres'].append(dict(key='uvula', p=F.tf(uv_).round(2).tolist(), r=2.4, col='#e5989b', layer='inside', group='trigone'))
    lm('uvula', uv_, [0, -1, 0], ['inside'])
    # rugae (trigone ছাড়া): এলোমেলো ঢেউ
    rng = np.random.default_rng(5)
    far = np.where(np.linalg.norm(v - tv.mean(0), axis=1) > 22)[0]
    for j in range(16):
        s0 = far[rng.integers(len(far))]
        d = unit(np.cross(vn[s0], rng.normal(0, 1, 3)))
        pts = []
        for u in np.linspace(0, 1, 6):
            q = v[s0] + d * 20 * u + np.cross(vn[s0], d) * 3 * np.sin(u * 6)
            k = cKDTree(v).query(q)[1]; pts.append(v[k] - vn[k] * 1.0)
        TB.raw(f'ruga{j}', smooth_path(np.array(pts), 4), '#e9a0a0', .8, 'inside', 'ruga', caps=True)
    lm('ruga0', TB.pts['ruga0'][2], [0, -1, 0], ['inside'])

    # ---------------- artery: aorta → CIA → IIA → superior vesical (umbilical-এর খোলা অংশ) ও inferior vesical; obliterated umbilical → medial umbilical lig.
    AC = dict(AO='#c62828', CIA='#d00000', IIA='#9d0208', SV='#e63946', IV='#7209b7', OB='#f48c06', UMB='#cdb4db')
    ao = nb['aorta'].vertices; lowp = None
    acl_, ar_ = aorta_tube(ao, ao[:, 2].min() + 30, half=35)
    TB.raw('aorta', acl_, AC['AO'], ar_, 'art', 'art', .5, 'blood'); lowp = acl_[np.argmin(acl_[:, 2])]
    rr = np.vstack([nb['recR'].vertices, nb['recL'].vertices]); zu = np.mean(LV.DZ['L3/L4']) if 'L3/L4' in LV.DZ else apex[2] + 150
    band = rr[np.abs(rr[:, 2] - zu) < 8]; umb = np.array([XM, band[:, 1].max() if len(band) else apex[1], zu])     # rectus-এর পেছনে
    chk = []
    sup_t = v[(p == 2)]; base_t = v[(p == 3)]
    for s_, sg in (('R', -1), ('L', 1)):
        cia = nb['cia' + s_]; c0 = cia.vertices[np.argmax(cia.vertices[:, 2])]
        CIA = TB.path(f'aCIA{s_}', np.vstack([lowp, oriented(centreline(cia, c0), c0)]), AC['CIA'], 3.0, mk=.5)
        iia = nb['iia' + s_]; i0 = iia.vertices[np.argmax(iia.vertices[:, 2])]
        IIA = TB.path(f'aIIA{s_}', np.vstack([CIA[-1], oriented(centreline(iia, i0), i0)]), AC['IIA'], 2.4, mk=.5)
        # umbilical artery: সামনে-নিচে bladder-এর পাশে; খোলা অংশ থেকে superior vesical; বাকিটা obliterated → umbilicus
        side_pt = v[np.argmax(v[:, 0] * sg - np.abs(v[:, 2] - c[2]) * .3)] + np.array([sg * 8, 0, 6])
        UM = TB.path(f'aUMB{s_}', np.vstack([IIA[-1], (IIA[-1] + side_pt) / 2 + [0, -6, 4], side_pt]), AC['SV'], 1.4, mk=.5)
        st_ = sup_t[np.argmin(np.linalg.norm(sup_t - (c + [sg * 18, -5, 20]), axis=1))]
        TB.path(f'aSV{s_}', np.vstack([UM[-1], (UM[-1] + st_) / 2 + [0, 0, 6], st_ + [0, 0, 1.5]]), AC['SV'], 1.0, mk=.6)
        TB.path(f'ligMU{s_}', np.vstack([UM[-1], apex + [sg * 20, -8, 30], umb + [sg * 10, 0, 0]]), AC['UMB'], 1.2, 'lig', 'lig', mk=.5, show=['lig'])
        bt_ = base_t[np.argmin(np.linalg.norm(base_t - (neck + [sg * 15, 15, 12]), axis=1))]
        TB.path(f'aIV{s_}', np.vstack([IIA[-1], IIA[-1] + [0, -6, -25], (IIA[-1] + bt_) / 2 + [sg * 6, 4, -10], bt_ + [0, 1.5, 0]]), AC['IV'], 1.1, mk=.6)
        # vesical venous plexus → internal iliac vein
        iiv = nb['iiv' + s_].vertices; ivp = iiv[np.argmin(iiv[:, 2])]
        ring = [v[cKDTree(v).query(neck + np.array([sg * 14 * np.cos(a), 10 * np.sin(a) + 6, 8]))[1]] + np.array([sg * 3, 0, 0]) for a in np.linspace(-1.2, 1.2, 7)]
        TB.raw(f'vPlex{s_}', smooth_path(np.array(ring), 4), '#4361ee', 1.0, 'vein', 'vein', .5, ['blood'])
        TB.path(f'vVES{s_}', np.vstack([ring[3], (ring[3] + ivp) / 2 + [sg * 6, 0, 0], ivp]), '#4361ee', 1.4, 'vein', 'vein', mk=.5, show='blood')
        # pubo-prostatic (medial ও lateral) ligament
        for nm, off in (('ppM', 6), ('ppL', 22)):
            tgt = symLow + np.array([sg * off, -2, 8])
            TB.path(f'{nm}{s_}', np.vstack([neck + [sg * 6, -4, 2], (neck + tgt) / 2, tgt]), '#b8c0ff', .9, 'lig', 'lig', mk=.5 if s_ == 'R' else None, show='lig')
        # lateral ligament sheet: infero-lateral surface → tendinous arch (obturator internus-এর দিকে)
        il = v[(p == (4 if s_ == 'R' else 5))]
        if len(il) > 20:
            A = il[np.argsort(il[:, 1])][::max(1, len(il) // 8)][:8]
            oi = nb['oi' + s_].vertices; Bq = np.array([oi[cKDTree(oi).query(q + [sg * 25, 0, 0])[1]] for q in A])
            sheet(lay, F, 'latLig', 'fold', 'lig', A, Bq, n=3)
        chk += [(f'CIA{s_}', f'aCIA{s_}', 'start', 'aorta'), (f'IIA{s_}', f'aIIA{s_}', 'start', f'aCIA{s_}'), (f'UMB{s_}', f'aUMB{s_}', 'start', f'aIIA{s_}'),
                (f'SV{s_}', f'aSV{s_}', 'start', f'aUMB{s_}'), (f'IV{s_}', f'aIV{s_}', 'start', f'aIIA{s_}'), (f'MU{s_}', f'ligMU{s_}', 'start', f'aUMB{s_}')]
    lm('latLig', v[(p == 4)].mean(0) + np.array([-20, 0, 0]), [-1, 0, 0], ['lig'])
    TB.path('ligMed', np.vstack([apex, apex + [0, -6, 30], umb]), '#cdb4db', 1.6, 'lig', 'lig', mk=.5, show='lig')
    chk += [('ligMed←apex', 'ligMed', 'start', 'ligMed')]
    ck = TB.check(chk)
    print('vessel check (mm):', ck); meas['artMax'] = max(ck.values())
    # Retzius space marker: symphysis আর bladder-এর infero-lateral surface-এর মাঝে
    lm('retzius', (symTop + v[(p == 4) | (p == 5)].mean(0)) / 2 + np.array([0, -5, 0]), [0, -1, 0], ['rel', 'lig'])

    # ---------------- marker
    for pid in np.unique(p):
        sel = np.where(p == pid)[0]; cc = v[sel].mean(0); i = sel[np.argmin(np.linalg.norm(v[sel] - cc, axis=1))]
        lm(f'p~{int(pid)}', v[i], vn[i], ['parts'])
    for rid in np.unique(r):
        sel = np.where(r == rid)[0]
        if rid in (1, 2) or len(sel) < 25:
            continue
        cc = v[sel].mean(0); i = sel[np.argmin(np.linalg.norm(v[sel] - cc, axis=1))]
        lm(f'r~{int(rid)}', v[i], vn[i], ['rel'])
    e = pack(F, 'bladder', 'bone', v, f, regions=r, key='bladder')
    e['p'] = b64(p, np.uint8); e['t'] = b64(t, np.uint8); e['ch'] = dict(peri=b64(peri, np.uint8))
    GRP = dict(urethra=('urethra', 'uro'), prostate=('prostate', 'uro'), hipR=('bone2', 'bone'), hipL=('bone2', 'bone'), sacrum=('bone2', 'bone'),
               pcR=('muscle', 'mus'), pcL=('muscle', 'mus'), icR=('muscle', 'mus'), icL=('muscle', 'mus'), oiR=('muscle', 'mus'), oiL=('muscle', 'mus'),
               rectum=('rectum', 'gi'), colon=('colon', 'gi'), ile=('ileum', 'gi'), svR=('sv', 'uro'), svL=('sv', 'uro'), vdR=('vd', 'uro'), vdL=('vd', 'uro'),
               ureR=('ureter', 'uro'), ureL=('ureter', 'uro'), eiaR=('artery', 'vmesh'), eiaL=('artery', 'vmesh'), iivR=('vein', 'vmesh'), iivL=('vein', 'vmesh'))
    KEY = dict(hipR='hip', hipL='hip', pcR='levator', pcL='levator', icR='levator', icL='levator', oiR='oi', oiL='oi', svR='sv', svL='sv', vdR='vd', vdL='vd',
               ureR='ureter', ureL='ureter', eiaR='eia', eiaL='eia', iivR='iiv', iivL='iiv')
    NF = dict(hipR=3000, hipL=3000, sacrum=2500, colon=2500, ile=3000)
    for k, (g_, lyr) in GRP.items():
        crop = (lambda q: q[:, 2] < C0[2] + 110) if k in ('colon', 'ile', 'ureR', 'ureL') else None
        add_ctx(lay, F, k, nb[k], g_, lyr, NF.get(k, 1500), key=KEY.get(k, k), crop=crop)
    meas['cut'] = dict(x=round(float(F.tf(c)[0]), 1))
    meas['c'] = dict(tri=F.tf(tv.mean(0)).round(1).tolist())
    write_js(os.path.join(OUT, 'core.js'), 'window.DATA', dict(scale=0.02, meshes=[e], lm=LM, meas=meas))
    write_js(os.path.join(OUT, 'layers.js'), 'window.LAYERS', lay)
    print('মাপ:', json.dumps(meas, ensure_ascii=False))


if __name__ == '__main__':
    main()
