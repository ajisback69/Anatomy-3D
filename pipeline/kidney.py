"""Kidney (দুটোই)। BodyParts3D right kidney FMA7204, left kidney FMA7205।
লেখা: Datta I, The Urinary System: Kidneys, বইয়ের পৃ. 247–260 (PDF = বই + 14)।

জ্যামিতি (প্রতিটা kidney আলাদা): long axis = PCA; hilum = renal artery/vein ও ureter-এর ছোঁয়া; medial দিক = hilum-এর দিক।
p: 1 anterior surface, 2 posterior surface, 3 upper end, 4 lower end, 5 lateral border, 6 medial border (hilum)
r: 1 সামনে মুক্ত, 2 পেছনে মুক্ত, 3 suprarenal, 4 liver, 5 duodenum, 6 colon (colic flexure), 7 jejunum, 9 spleen, 10 stomach, 11 pancreas,
   12 diaphragm, 13 psoas major, 14 quadratus lumborum, 15 transversus abdominis, 16 rib (11, 12), 17 hilum (renal vessels, pelvis)
t: segment 1 apical, 2 upper anterior, 3 middle anterior, 4 inferior, 5 posterior (স্কিম্যাটিক: অক্ষ আর সামনে/পেছন দিয়ে)
ch.peri: 1 peritoneum (greater sac), 2 peritoneum (lesser sac), 3 non-peritoneal
"""
import os, sys, json
import numpy as np
import trimesh
from scipy.spatial import cKDTree
sys.path.insert(0, os.path.dirname(__file__))
from common import load, Frame, pack, write_js, decimate
from lungs import b64
from vessels import unit, centreline, oriented, smooth_path, Tubes, aorta_tube
from organ import Levels, vote, ball_major, march, add_ctx

OUT = os.path.join(os.path.dirname(__file__), '..', 'bones', 'kidney', 'data')
NB = dict(adrR='FMA15629', adrL='FMA15630', liver='FMA7197', duo='FMA7206', colon='FMA14543nsn', jej='FMA7207', ile='FMA7208', spleen='FMA7196',
          stomach='FMA7148', panc='FMA7198nsn', dia='FMA13295', psoasR='FMA22342', psoasL='FMA22343', qlR='FMA22348', qlL='FMA22349',
          taR='FMA22344', taL='FMA22345', r11R='FMA8531', r11L='FMA8532', r12R='FMA8533', r12L='FMA8534', raR='FMA14752', raL='FMA14753',
          rvR='FMA14335', rvL='FMA14336', ureR='FMA15571', ureL='FMA15572', aorta='FMA3784', ivc='FMA10951', icR='FMA22740', icL='FMA22741',
          hipR='FMA16586', hipL='FMA16587', sma='FMA14749')


def main():
    nb = {k: load(x) for k, x in NB.items()}
    LV = Levels()
    kid = {}
    for s_, fma in (('R', 'FMA7204'), ('L', 'FMA7205')):
        m = load(fma).subdivide(); trimesh.smoothing.filter_taubin(m, iterations=5); kid[s_] = m
    allv = np.vstack([m.vertices for m in kid.values()])
    C0 = (allv.min(0) + allv.max(0)) / 2
    F = Frame(C0)
    LM, meas = [], {}
    lay = dict(meshes=[], tubes=[], spheres=[], anchors={})
    TB = Tubes(lay, F, LM); lm = TB.lm
    XM = LV.XM
    meshes = []
    AC = dict(AO='#c62828', RA='#e63946', AT='#f4a261', PT='#9d0208', SEG='#ff6b6b', RV='#4361ee', PEL='#e9c46a')
    ao = nb['aorta'].vertices; iv = nb['ivc'].vertices
    ra0 = {s_: nb['ra' + s_].vertices[np.argmin(cKDTree(ao).query(nb['ra' + s_].vertices)[0])] for s_ in 'RL'}
    acl_, ar_ = aorta_tube(ao, (ra0['R'][2] + ra0['L'][2]) / 2, half=45)
    TB.raw('aorta', acl_, AC['AO'], ar_, 'art', 'art', .5, 'blood')
    aon = lambda q: acl_[np.argmin(np.abs(acl_[:, 2] - q[2]))]
    chk_pairs = []
    rng = np.random.default_rng(1)
    for s_, sg in (('R', -1), ('L', 1)):
        m = kid[s_]; v, f = m.vertices, m.faces; vn = m.vertex_normals; nbrs = m.vertex_neighbors
        assert len(v) < 65535
        raw = load('FMA7204' if s_ == 'R' else 'FMA7205')
        c = v.mean(0); U, S, Vt = np.linalg.svd(v - c, full_matrices=False)
        ax = Vt[0] * (1 if Vt[0][2] > 0 else -1)                         # উপরের দিকে
        pr = (v - c) @ ax
        # hilum: renal artery + vein + ureter-এর ছোঁয়া
        hv = np.vstack([nb['ra' + s_].vertices, nb['rv' + s_].vertices, nb['ure' + s_].vertices])
        dh = cKDTree(hv).query(v)[0]
        hil = np.where(dh < 6)[0]
        hc = v[hil].mean(0) if len(hil) else c + np.array([-sg * 25, 0, 0]) * -1
        med = hc - c; med = unit(med - (med @ ax) * ax)                    # medial দিক (hilum-এর দিকে)
        ap = unit(np.cross(ax, med))
        if ap[1] > 0:
            ap = -ap                                                       # সামনে (−y)
        fr = (pr - pr.min()) / np.ptp(pr)
        nm_, na_ = vn @ med, vn @ ap
        p = np.where(fr > .88, 3, np.where(fr < .12, 4, np.where(nm_ > .55, 6, np.where(nm_ < -.6, 5, np.where(na_ > 0, 1, 2))))).astype(np.uint8)
        p = vote(p, nbrs, 3)
        # সম্পর্ক
        sideK = dict(R=[('adrR', 3), ('liver', 4), ('duo', 5), ('colon', 6), ('jej', 7), ('ile', 7), ('dia', 12), ('psoasR', 13), ('qlR', 14), ('taR', 15), ('r11R', 16), ('r12R', 16)],
                     L=[('adrL', 3), ('spleen', 9), ('stomach', 10), ('panc', 11), ('colon', 6), ('jej', 7), ('dia', 12), ('psoasL', 13), ('qlL', 14), ('taL', 15), ('r11L', 16), ('r12L', 16)])[s_]
        hit, hitd = march(v, vn, [(nb[k], i) for k, i in sideK], maxd=30)
        r = np.where(na_ > 0, 1, 2).astype(np.uint8)
        ok = (hit > 0) & (hitd < np.where(np.isin(hit, [12, 13, 14, 15]), 10, 26)); r[ok] = hit[ok]
        r[hil] = 17
        r = vote(ball_major(v, r, 5.0, keep=[17]), nbrs, 3)
        # peritoneum (Datta): right: hepatic + jejunal = peritoneum; left: gastric (lesser sac), splenic + jejunal (greater sac)
        peri = np.full(len(v), 3, np.uint8)
        peri[np.isin(r, [4, 7, 9])] = 1
        peri[r == 10] = 2
        peri = vote(peri, nbrs, 2)
        # segment
        post = na_ < -.1
        t = np.where(fr > .82, 1, np.where(fr < .25, 4, np.where(post, 5, np.where(fr > .52, 2, 3)))).astype(np.uint8)
        t = vote(t, nbrs, 3)
        # মাপ
        mm = dict(L=round(float(np.ptp(pr)) / 10, 1), B=round(float(np.ptp((v - c) @ med)) / 10, 1), T=round(float(np.ptp((v - c) @ ap)) / 10, 1),
                  vol=round(float(raw.volume) / 1000), up=LV(float(v[:, 2].max())), low=LV(float(v[:, 2].min())), hil=LV(float(hc[2])),
                  upDx=round(abs(float(v[np.argmax(v[:, 2]), 0] - XM)) / 10, 1), lowDx=round(abs(float(v[np.argmin(v[:, 2]), 0] - XM)) / 10, 1),
                  hilDx=round(abs(float(hc[0] - XM)) / 10, 1))
        crest = nb['hip' + s_].vertices[:, 2].max()
        mm['lowAboveCrest'] = round(float(v[:, 2].min() - crest) / 10, 1)
        mm['tilt'] = round(float(np.degrees(np.arccos(abs(ax[2])))))
        meas[s_] = mm
        # renal angle: 12th rib-এর নিচের কিনারা + erector spinae (iliocostalis lumborum)-এর lateral border
        ic = nb['ic' + s_].vertices; r12 = nb['r12' + s_].vertices
        z_a = r12[:, 2].min() + 5
        band = ic[np.abs(ic[:, 2] - z_a) < 8]
        if len(band):
            latb = band[np.argmax(band[:, 0] * sg)]
            lm(f'renAng{s_}', latb + [0, 6, 0], [0, 1, 0], ['relP'])
        # ---------------- vessel: aorta → renal artery (স্ক্যান) → hilum-এ anterior ও posterior trunk → segmental
        ra = nb['ra' + s_]; a0 = ra0[s_]
        RA = TB.path(f'aRA{s_}', np.vstack([aon(a0), oriented(centreline(ra, a0, 2.0), a0)]), AC['RA'], 2.6, mk=.5)
        hdiv = RA[-1]
        vox = raw.voxelized(3.0).fill().points
        vpr = ((vox - c) @ ax - pr.min()) / np.ptp(pr); vap = (vox - c) @ ap
        tv = np.where(vpr > .82, 1, np.where(vpr < .25, 4, np.where(vap < -2, 5, np.where(vpr > .52, 2, 3))))
        segc = {k: vox[tv == k].mean(0) for k in range(1, 6)}
        ATp = TB.path(f'aAT{s_}', np.vstack([hdiv, hdiv + ap * 6 + (c - hdiv) * .25]), AC['AT'], 1.6, mk=.6)
        PTp = TB.path(f'aPT{s_}', np.vstack([hdiv, hdiv - ap * 6 + (c - hdiv) * .25]), AC['PT'], 1.4, mk=.6)
        for k in (1, 2, 3, 4):
            TB.path(f'aS{k}{s_}', np.vstack([ATp[-1], (ATp[-1] + segc[k]) / 2 + ap * 3, segc[k]]), AC['SEG'], 1.0, mk=.8 if k == 2 else None)
        TB.path(f'aS5{s_}', np.vstack([PTp[-1], (PTp[-1] + segc[5]) / 2 - ap * 3, segc[5]]), AC['SEG'], 1.0, mk=.8)
        chk_pairs += [(f'RA{s_}←aorta', f'aRA{s_}', 'start', 'aorta'), (f'AT{s_}←RA', f'aAT{s_}', 'start', f'aRA{s_}'), (f'PT{s_}←RA', f'aPT{s_}', 'start', f'aRA{s_}')] + \
                     [(f'S{k}{s_}', f'aS{k}{s_}', 'start', f'aAT{s_}' if k < 5 else f'aPT{s_}') for k in range(1, 6)]
        # renal vein (স্ক্যান) → IVC
        rv = nb['rv' + s_]; rvv = rv.vertices; v0 = rvv[np.argmin(cKDTree(iv).query(rvv)[0])]
        TB.path(f'vRV{s_}', oriented(centreline(rv, v0, 2.0), hc)[::1], AC['RV'], 3.2, 'vein', 'vein', mk=.5, show='blood')
        # pelvis, calyx (স্কিম্যাটিক, renal sinus-এর ভেতরে): ureter-এর উপরের মাথা থেকে
        uv = nb['ure' + s_].vertices; utop = uv[np.argmax(uv[:, 2])]
        pel = c + (hc - c) * .45 - ap * 4
        TB.path(f'dPel{s_}', np.vstack([utop + [0, 0, -15], utop, pel]), AC['PEL'], 3.4, 'inside', 'duct', mk=.7, show='inside')
        for j, (k, fr_) in enumerate((('MjU', .72), ('MjL', .3))):
            tgt = c + ax * (fr_ - .5) * np.ptp(pr) * .9 - med * 6
            Mj = TB.path(f'd{k}{s_}', np.vstack([pel, (pel + tgt) / 2, tgt]), AC['PEL'], 2.0, 'inside', 'duct', mk=.7, show='inside')
            for i in range(4):
                ang = (i - 1.5) * .5
                dirn = unit(-med * .8 + ax * np.sin(ang) * 1.2 + ap * (.4 if i % 2 else -.4))
                mi_end = Mj[-1] + dirn * 14
                TB.path(f'dMi{j}{i}{s_}', np.vstack([Mj[-1], mi_end]), AC['PEL'], 1.2, 'inside', 'duct')
                lay['spheres'].append(dict(key='minorCalyx', p=F.tf(mi_end).round(2).tolist(), r=3.2, col='#f6bd60', layer='inside', group='duct'))
                # renal pyramid: calyx-এর দিক থেকে cortex-এর দিকে cone (স্কিম্যাটিক)
                steps = np.arange(2, 40, 1.0)
                inside_ = m.contains(mi_end[None] + steps[:, None] * dirn[None])
                depth = steps[np.argmin(inside_)] if (~inside_).any() else 20.0
                hgt = max(5.0, (depth - 2) * .75)
                base_c = mi_end + dirn * (1.5 + hgt)
                cone = trimesh.creation.cone(radius=min(7, hgt * .55), height=hgt, sections=14)
                T = trimesh.geometry.align_vectors([0, 0, 1], -dirn); cone.apply_transform(T); cone.apply_translation(base_c)
                pe = pack(F, 'pyramid', 'pyr', cone.vertices, cone.faces, key='pyramid'); pe['layer'] = 'inside'; lay['meshes'].append(pe)
        lm(f'minor{s_}', TB.pts[f'dMi00{s_}'][-1], -med, ['inside'])
        lm(f'pyr{s_}', TB.pts[f'dMi01{s_}'][-1] + unit(TB.pts[f'dMi01{s_}'][-1] - TB.pts[f'dMi01{s_}'][0]) * 10, -med, ['inside'])
        chk_pairs += [(f'MjU{s_}←pelvis', f'dMjU{s_}', 'start', f'dPel{s_}'), (f'MjL{s_}←pelvis', f'dMjL{s_}', 'start', f'dPel{s_}')]
        # hilum-এর structure (সামনে থেকে পেছনে): vein, artery, pelvis
        lm(f'hil{s_}', hc, med, ['parts', 'blood'])
        # coverings: perinephric fat আর renal fascia (স্কিম্যাটিক খোল)
        dv_, df_ = decimate(raw, 3000)
        sm = trimesh.Trimesh(dv_, df_, process=True); n_ = sm.vertex_normals
        for k, off, lyr in (('perinephric', 7.0, 'fat'), ('gerota', 13.0, 'fascia')):
            e2 = pack(F, k, k, sm.vertices + n_ * off, sm.faces, key=k); e2['layer'] = lyr; lay['meshes'].append(e2)
        lm(f'fat{s_}', sm.vertices[np.argmax(sm.vertices[:, 0] * sg)] + np.array([sg * 7, 0, 0]), [sg, 0, 0], ['cover'])
        lm(f'ger{s_}', sm.vertices[np.argmax(sm.vertices[:, 0] * sg)] + np.array([sg * 13, 0, 0]), [sg, 0, 0], ['cover'])
        # marker
        for pid in np.unique(p):
            sel = np.where(p == pid)[0]; cc = v[sel].mean(0); i = sel[np.argmin(np.linalg.norm(v[sel] - cc, axis=1))]
            lm(f'p~{int(pid)}~{s_}', v[i], vn[i], ['parts'])
        for rid in np.unique(r):
            sel = np.where(r == rid)[0]
            if rid in (1, 2) or len(sel) < 20:
                continue
            cc = v[sel].mean(0); i = sel[np.argmin(np.linalg.norm(v[sel] - cc, axis=1))]
            lm(f'r~{int(rid)}~{s_}', v[i], vn[i], ['rel', 'relP'])
        e = pack(F, 'kid' + s_, 'bone', v, f, regions=r, key='kid' + s_)
        e['p'] = b64(p, np.uint8); e['t'] = b64(t, np.uint8); e['ch'] = dict(peri=b64(peri, np.uint8))
        meshes.append(e)
        meas['c' + s_] = F.tf(c).round(1).tolist()
        meas['ax' + s_] = F.tf_dir(ap).round(3).tolist()
    meas['rLower'] = round(float(kid['L'].vertices[:, 2].max() - kid['R'].vertices[:, 2].max()) / 10, 1)
    chk = TB.check(chk_pairs)
    print('vessel check (mm):', chk); meas['artMax'] = max(chk.values())
    # lymph: lateral aortic (para-aortic) node
    for q in (ra0['R'] + [-12, -4, 0], ra0['L'] + [12, -4, 0]):
        lay['spheres'].append(dict(key='lnAo', p=F.tf(q).round(2).tolist(), r=3.0, col='#70e000', layer='art', group='lymph'))
    lm('lnAo', ra0['L'] + [12, -4, 0], [0, -1, 0], ['blood'])
    GRP = dict(adrR=('adrenal', 'retro'), adrL=('adrenal', 'retro'), liver=('liver', 'ant'), duo=('duo', 'ant'), colon=('colon', 'ant'), jej=('ileum', 'ant'),
               spleen=('spleen', 'ant'), stomach=('stomach', 'ant'), panc=('panc', 'ant'), dia=('muscle', 'post'), psoasR=('muscle', 'post'), psoasL=('muscle', 'post'),
               qlR=('muscle', 'post'), qlL=('muscle', 'post'), taR=('muscle', 'post'), taL=('muscle', 'post'), r11R=('bone2', 'ribs'), r11L=('bone2', 'ribs'),
               r12R=('bone2', 'ribs'), r12L=('bone2', 'ribs'), ureR=('ureter', 'ure'), ureL=('ureter', 'ure'), ivc=('vein', 'ure'), icR=('muscle', 'post'),
               icL=('muscle', 'post'), hipR=('bone2', 'ribs'), hipL=('bone2', 'ribs'))
    KEY = dict(adrR='adrenal', adrL='adrenal', psoasR='psoas', psoasL='psoas', qlR='ql', qlL='ql', taR='ta', taL='ta', r11R='rib11', r11L='rib11', r12R='rib12',
               r12L='rib12', ureR='ureter', ureL='ureter', icR='erector', icL='erector', hipR='hip', hipL='hip')
    NF = dict(dia=7000, liver=4000, colon=3000, jej=3000, stomach=2500, hipR=2500, hipL=2500)
    for k, (g_, lyr) in GRP.items():
        crop = (lambda q: (q[:, 2] > C0[2] - 120) & (q[:, 2] < C0[2] + 110)) if k in ('colon', 'jej', 'dia', 'ivc', 'icR', 'icL', 'ureR', 'ureL', 'psoasR', 'psoasL') else None
        add_ctx(lay, F, k, nb[k], g_, lyr, NF.get(k, 1800), key=KEY.get(k, k), crop=crop)
    write_js(os.path.join(OUT, 'core.js'), 'window.DATA', dict(scale=0.02, meshes=meshes, lm=LM, meas=meas))
    write_js(os.path.join(OUT, 'layers.js'), 'window.LAYERS', lay)
    print('মাপ:', json.dumps(meas, ensure_ascii=False))


if __name__ == '__main__':
    main()
