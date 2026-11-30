"""Ureter (দুটোই)। BodyParts3D right ureter FMA15571, left FMA15572। লেখা: Datta I, The Urinary System: Ureters, বইয়ের পৃ. 262–265 (PDF = বই + 14)।

জ্যামিতি (প্রতিটা আলাদা): উপরের মাথা = kidney-র ভেতরে সবচেয়ে উঁচু বিন্দু, নিচের মাথা = bladder-এর ছোঁয়া; tube_axis দিয়ে কেন্দ্ররেখা।
pelvis = kidney-র lower end-এর লেভেল পর্যন্ত; pelvic brim = common/external iliac artery পার হওয়ার বিন্দু; ischial spine-এর লেভেলে vertical → oblique;
intra-vesical = শেষ ২ সেমি।
p: 1 pelvis of ureter, 2 abdominal part, 3 pelvic part (vertical), 4 pelvic part (oblique), 5 intra-vesical part
r: 1 সামনে মুক্ত (peritoneum), 2 পেছনে মুক্ত, 3 psoas major, 4 vertebra (transverse process), 5 duodenum, 6 colon, 7 ileum, 9 common / external iliac artery,
   10 internal iliac vessel, 11 vas deferens, 12 seminal vesicle, 13 bladder, 14 rectum, 15 sacrum / sacro-iliac joint, 16 levator ani, 17 kidney, 18 IVC
t: 1 renal, 2 gonadal, 3 aorta/common iliac, 4 internal iliac / inferior vesical (artery-র এলাকা, স্কিম্যাটিক)
ch.cons: 1 সাধারণ, 2 constriction (pelvi-ureteric, pelvic brim, bladder wall)
"""
import os, sys, json
import numpy as np
import trimesh
from scipy.spatial import cKDTree
sys.path.insert(0, os.path.dirname(__file__))
from common import load, Frame, pack, write_js
from lungs import b64
from vessels import unit, centreline, oriented, smooth_path, Tubes, aorta_tube
from organ import Levels, vote, ball_major, march, tube_axis, wall, add_ctx

OUT = os.path.join(os.path.dirname(__file__), '..', 'bones', 'ureter', 'data')
NB = dict(kidR='FMA7204', kidL='FMA7205', bladder='FMA15900', psoasR='FMA22342', psoasL='FMA22343', duo='FMA7206', colon='FMA14543nsn', ile='FMA7208',
          ciaR='FMA14765', ciaL='FMA14766', eiaR='FMA18806', eiaL='FMA18807', iiaR='FMA18809', iiaL='FMA18810', iivR='FMA18887', iivL='FMA18888',
          vdR='FMA19235', vdL='FMA19236', svR='FMA19387', svL='FMA19388', rectum='FMA14544', sacrum='FMA16202', hipR='FMA16586', hipL='FMA16587',
          pcR='FMA45854', pcL='FMA45855', icR='FMA45858', icL='FMA45859', aorta='FMA3784', ivc='FMA10951', raR='FMA14752', raL='FMA14753',
          L1='FMA13072', L2='FMA13073', L3='FMA13074', L4='FMA13075', L5='FMA13076', prostate='FMA9600')


def main():
    nb = {k: load(x) for k, x in NB.items()}
    LV = Levels()
    U = {}
    for s_, fma in (('R', 'FMA15571'), ('L', 'FMA15572')):
        m = load(fma).subdivide().subdivide(); trimesh.smoothing.filter_taubin(m, iterations=4); U[s_] = m
    allv = np.vstack([m.vertices for m in U.values()] + [nb['kidR'].vertices, nb['kidL'].vertices, nb['bladder'].vertices])
    C0 = (allv.min(0) + allv.max(0)) / 2
    F = Frame(C0)
    LM, meas = [], {}
    lay = dict(meshes=[], tubes=[], spheres=[], anchors={})
    TB = Tubes(lay, F, LM); lm = TB.lm
    XM = LV.XM
    meshes = []
    AC = dict(AO='#c62828', RA='#e63946', GON='#f4a261', CIA='#d00000', IIA='#9d0208', IV='#7209b7', UB='#ff8fab')
    ao = nb['aorta'].vertices
    bif = ao[np.argmin(ao[:, 2])]
    ra0 = {s_: nb['ra' + s_].vertices[np.argmin(cKDTree(ao).query(nb['ra' + s_].vertices)[0])] for s_ in 'RL'}
    acl_, ar_ = aorta_tube(ao, (ra0['R'][2] + bif[2]) / 2, half=(ra0['R'][2] - bif[2]) / 2 + 15)
    TB.raw('aorta', acl_, AC['AO'], ar_, 'art', 'art', .5, 'blood')
    aon = lambda q: acl_[np.argmin(np.abs(acl_[:, 2] - q[2]))]
    lowp = acl_[np.argmin(acl_[:, 2])]
    chk_pairs = []
    sv = nb['sacrum'].vertices
    for s_, sg in (('R', -1), ('L', 1)):
        m = U[s_]; v, f = m.vertices, m.faces; vn = m.vertex_normals; nbrs = m.vertex_neighbors
        assert len(v) < 65535, len(v)
        dB = cKDTree(nb['bladder'].vertices).query(v)[0]
        bot = np.where(dB < 3)[0]
        if len(bot) < 5:
            bot = np.argsort(dB)[:30]
        top_i = int(np.argmax(v[:, 2]))
        NBIN = 150
        s__, bins, cl, arc, tg, rb = tube_axis(m, top_i, bot, NBIN)
        H = arc[-1]
        kv = nb['kid' + s_].vertices
        b_pel = int(np.argmin(np.abs(cl[:, 2] - kv[:, 2].min())))                       # kidney-র lower end-এর লেভেল
        art = np.vstack([nb['cia' + s_].vertices, nb['eia' + s_].vertices])
        da = cKDTree(art).query(cl)[0]
        b_brim = int(np.argmin(da + np.where(np.arange(NBIN) < b_pel, 1e3, 0)))
        # ischial spine: hip bone-এর সবচেয়ে পেছনে-ভেতরে বেরোনো অংশ (sacrum-এর নিচের দিকের লেভেলে)
        hp = nb['hip' + s_].vertices
        cand = hp[(hp[:, 2] < cl[b_brim][2] - 30) & (hp[:, 2] > cl[-1][2] - 20)]
        spine = cand[np.argmax(cand[:, 1] - np.abs(cand[:, 0] - XM) * .8)] if len(cand) else cl[int(NBIN * .8)]
        b_isch = int(np.argmin(np.abs(cl[:, 2] - spine[2]) + np.where(np.arange(NBIN) < b_brim, 1e3, 0)))
        b_ves = int(np.argmin(np.abs(arc - (H - 20))))
        p = np.where(bins < b_pel, 1, np.where(bins < b_brim, 2, np.where(bins < b_isch, 3, np.where(bins < b_ves, 4, 5)))).astype(np.uint8)
        p = vote(p, nbrs, 2)
        L_ = lambda a, b: round(float(arc[b] - arc[a]) / 10, 1)
        mm = dict(total=round(float(H) / 10, 1), pel=L_(0, b_pel), abd=L_(b_pel, b_brim), vert=L_(b_brim, b_isch), obl=L_(b_isch, b_ves), ves=L_(b_ves, NBIN - 1),
                  diam=round(float(2 * np.median(rb[b_pel:b_ves])), 1), brim=LV(float(cl[b_brim][2])) if cl[b_brim][2] > LV.BZ['L5'][0] - 10 else 'pelvic brim (sacrum-এর উপরের লেভেল)',
                  brimArt='common iliac' if cKDTree(nb['cia' + s_].vertices).query(cl[b_brim])[0] < cKDTree(nb['eia' + s_].vertices).query(cl[b_brim])[0] else 'external iliac')
        meas[s_] = mm
        # constriction channel
        cons = np.ones(len(v), np.uint8)
        for b in (b_pel, b_brim, b_ves):
            cons[np.abs(arc[bins] - arc[b]) < 6] = 2
        mm['rb'] = [round(float(2 * np.median(rb[max(0, b - 3):b + 3])), 1) for b in (b_pel, b_brim, b_ves)]
        # relations
        ray = [(nb['psoas' + s_], 3), (nb['L3'], 4), (nb['L4'], 4), (nb['L2'], 4), (nb['L5'], 4), (nb['duo'], 5), (nb['colon'], 6), (nb['ile'], 7),
               (nb['cia' + s_], 9), (nb['eia' + s_], 9), (nb['iia' + s_], 10), (nb['iiv' + s_], 10), (nb['vd' + s_], 11), (nb['sv' + s_], 12), (nb['bladder'], 13),
               (nb['rectum'], 14), (nb['sacrum'], 15), (nb['pc' + s_], 16), (nb['ic' + s_], 16), (nb['kid' + s_], 17), (nb['ivc'], 18)]
        hit, hitd = march(v, vn, ray, maxd=24)
        r = np.where(vn[:, 1] < 0, 1, 2).astype(np.uint8)
        ok = (hit > 0) & (hitd < 16); r[ok] = hit[ok]
        r = vote(ball_major(v, r, 4.0), nbrs, 2)
        # artery territory
        t = np.where(bins < b_pel, 1, np.where(bins < (b_pel + b_brim) // 2, 2, np.where(bins < b_brim + 6, 3, 4))).astype(np.uint8)
        # ---------------- artery: longitudinal anastomosis বরাবর ureter-এর গায়ে; পাঁচ উৎস থেকে শাখা এসে মেশে
        side = unit(np.array([sg, 0, 0], float))
        chain = np.array([wall(v, vn, bins, cl, b, side * 1.0 + np.array([0, -.6, 0]), -1.2) for b in range(2, NBIN - 2, 4)])
        CH = TB.path(f'aLong{s_}', chain, AC['UB'], .55, mk=.5, step=6)
        at = lambda b: CH[int(np.clip(b / NBIN * (len(CH) - 1), 0, len(CH) - 1))]
        # renal → ureteric
        RA = TB.path(f'aRA{s_}', np.vstack([aon(ra0[s_]), oriented(centreline(nb['ra' + s_], ra0[s_], 2.0), ra0[s_])]), AC['RA'], 2.4, mk=.5)
        TB.path(f'aUR{s_}', np.vstack([RA[-1], (RA[-1] + at(6)) / 2 + [0, -4, -4], at(6)]), AC['RA'], .8, mk=.5)
        # gonadal: aorta থেকে renal-এর নিচে, ureter-এর সামনে দিয়ে নামে; শাখা ureter-এ
        g0 = aon(ra0[s_] + [0, 0, -25])
        gpath = np.vstack([g0, cl[b_pel] + [sg * -6, -14, 0], cl[(b_pel + b_brim) // 2] + [sg * 8, -12, 0], cl[b_brim] + [sg * 22, -10, -20]])
        GON = TB.path(f'aGON{s_}', gpath, AC['GON'], .9, mk=.3, step=8)
        o = GON[int(len(GON) * .45)]
        TB.path(f'aUG{s_}', np.vstack([o, at((b_pel + b_brim) // 2)]), AC['GON'], .6, mk=.5)
        # common iliac (aorta-র ভাগ থেকে) → ureteric; internal iliac → inferior vesical → ureteric
        cia = nb['cia' + s_]; c0 = cia.vertices[np.argmax(cia.vertices[:, 2])]
        CIA = TB.path(f'aCIA{s_}', np.vstack([lowp, oriented(centreline(cia, c0), c0)]), AC['CIA'], 3.0, mk=.5)
        TB.path(f'aUC{s_}', np.vstack([CIA[len(CIA) * 2 // 3], at(b_brim)]), AC['CIA'], .7, mk=.5)
        iia = nb['iia' + s_]; i0 = iia.vertices[np.argmax(iia.vertices[:, 2])]
        IIA = TB.path(f'aIIA{s_}', np.vstack([CIA[-1], oriented(centreline(iia, i0), i0)]), AC['IIA'], 2.4, mk=.5)
        bl = nb['bladder'].vertices; ivt = bl[cKDTree(bl).query(cl[b_ves] + [sg * -6, 0, -12])[1]]
        IV = TB.path(f'aIVs{s_}', np.vstack([IIA[-1], (IIA[-1] + ivt) / 2 + [0, -4, 0], ivt]), AC['IV'], 1.2, mk=.5)
        TB.path(f'aUV{s_}', np.vstack([IV[len(IV) // 2], at(b_ves - 6)]), AC['IV'], .6, mk=.5)
        chk_pairs += [(f'RA{s_}', f'aRA{s_}', 'start', 'aorta'), (f'UR{s_}←RA', f'aUR{s_}', 'start', f'aRA{s_}'), (f'UR{s_}→chain', f'aUR{s_}', 'end', f'aLong{s_}'),
                      (f'GON{s_}←aorta', f'aGON{s_}', 'start', 'aorta'), (f'UG{s_}←GON', f'aUG{s_}', 'start', f'aGON{s_}'), (f'UG{s_}→chain', f'aUG{s_}', 'end', f'aLong{s_}'),
                      (f'CIA{s_}←aorta', f'aCIA{s_}', 'start', 'aorta'), (f'UC{s_}←CIA', f'aUC{s_}', 'start', f'aCIA{s_}'), (f'UC{s_}→chain', f'aUC{s_}', 'end', f'aLong{s_}'),
                      (f'IIA{s_}←CIA', f'aIIA{s_}', 'start', f'aCIA{s_}'), (f'IVs{s_}←IIA', f'aIVs{s_}', 'start', f'aIIA{s_}'), (f'UV{s_}←IVs', f'aUV{s_}', 'start', f'aIVs{s_}'),
                      (f'UV{s_}→chain', f'aUV{s_}', 'end', f'aLong{s_}')]
        # marker
        for k, b in (('cons1', b_pel), ('cons2', b_brim), ('cons3', b_ves)):
            lm(f'{k}{s_}', wall(v, vn, bins, cl, b, [0, -1, 0]), [0, -1, 0], ['cons', 'parts'])
        lm(f'isch{s_}', spine, [-sg, 0, 0], ['parts'])
        lm(f'orifice{s_}', cl[-1], [0, -1, 0], ['parts', 'cons'])
        for pid in np.unique(p):
            sel = np.where((p == pid) & (vn[:, 1] < 0))[0]
            if len(sel) < 10:
                sel = np.where(p == pid)[0]
            cc = v[sel].mean(0); i = sel[np.argmin(np.linalg.norm(v[sel] - cc, axis=1))]
            lm(f'p~{int(pid)}~{s_}', v[i], vn[i], ['parts'])
        for rid in np.unique(r):
            sel = np.where(r == rid)[0]
            if rid in (1, 2) or len(sel) < 25:
                continue
            cc = v[sel].mean(0); i = sel[np.argmin(np.linalg.norm(v[sel] - cc, axis=1))]
            lm(f'r~{int(rid)}~{s_}', v[i], vn[i], ['rel'])
        e = pack(F, 'ure' + s_, 'bone', v, f, regions=r, key='ure' + s_)
        e['p'] = b64(p, np.uint8); e['t'] = b64(t, np.uint8); e['ch'] = dict(cons=b64(cons, np.uint8))
        meshes.append(e)
        meas['end' + s_] = cl[-1].tolist()
        meas['c' + s_] = dict(brim=F.tf(cl[b_brim]).round(1).tolist(), ves=F.tf(cl[b_ves]).round(1).tolist())
    meas['orificeGap'] = round(float(np.linalg.norm(np.array(meas.pop('endR')) - np.array(meas.pop('endL')))) / 10, 1)
    chk = TB.check(chk_pairs)
    print('artery check (mm):', chk); meas['artMax'] = max(chk.values())
    GRP = dict(kidR=('kidney', 'kid'), kidL=('kidney', 'kid'), bladder=('bladder', 'pel'), psoasR=('muscle', 'post'), psoasL=('muscle', 'post'), duo=('duo', 'gi'),
               colon=('colon', 'gi'), ile=('ileum', 'gi'), eiaR=('artery', 'vmesh'), eiaL=('artery', 'vmesh'), iivR=('vein', 'vmesh'), iivL=('vein', 'vmesh'),
               vdR=('vd', 'pel'), vdL=('vd', 'pel'), svR=('sv', 'pel'), svL=('sv', 'pel'), rectum=('rectum', 'pel'), sacrum=('bone2', 'bone'), hipR=('bone2', 'bone'),
               hipL=('bone2', 'bone'), pcR=('muscle', 'pel'), pcL=('muscle', 'pel'), icR=('muscle', 'pel'), icL=('muscle', 'pel'), ivc=('vein', 'vmesh'),
               L1=('bone2', 'bone'), L2=('bone2', 'bone'), L3=('bone2', 'bone'), L4=('bone2', 'bone'), L5=('bone2', 'bone'), prostate=('prostate', 'pel'))
    KEY = dict(kidR='kidney', kidL='kidney', psoasR='psoas', psoasL='psoas', eiaR='eia', eiaL='eia', iivR='iiv', iivL='iiv', vdR='vd', vdL='vd', svR='sv', svL='sv',
               hipR='hip', hipL='hip', pcR='levator', pcL='levator', icR='levator', icL='levator')
    NF = dict(colon=3000, ile=3000, sacrum=3000, hipR=2500, hipL=2500, kidR=2500, kidL=2500)
    for k, (g_, lyr) in GRP.items():
        add_ctx(lay, F, k, nb[k], g_, lyr, NF.get(k, 1500), key=KEY.get(k, k))
    write_js(os.path.join(OUT, 'core.js'), 'window.DATA', dict(scale=0.02, meshes=meshes, lm=LM, meas=meas))
    write_js(os.path.join(OUT, 'layers.js'), 'window.LAYERS', lay)
    print('মাপ:', json.dumps(meas, ensure_ascii=False))


if __name__ == '__main__':
    main()
