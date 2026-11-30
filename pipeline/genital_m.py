"""Male genital organs। BodyParts3D: testis FMA7211/7212, epididymis FMA18256/18257, vas deferens FMA19235/19236, seminal vesicle FMA19387/19388,
prostate FMA9600, corpus cavernosum FMA19618, corpus spongiosum FMA19617nsn, glans penis FMA18247, urethra FMA19667।
লেখা: Datta I, The Genital System: Male, বইয়ের পৃ. 284–299 (PDF = বই + 14)।

জ্যামিতি: testis-এর অক্ষ PCA; vas-এর কেন্দ্ররেখা tube_axis (epididymis-এর tail → seminal vesicle-এর ছোঁয়া); deep inguinal ring = vas-এর সবচেয়ে উঁচু বিন্দু,
superficial ring = pubic tubercle-এর সবচেয়ে কাছের বিন্দু; ampulla = শেষ ৪ সেমি। Prostate: urethra (স্ক্যান) আর ejaculatory duct (স্কিম্যাটিক) থেকে lobe ও zone।
p ids: testis 1–6, epididymis 11–13, vas 21–25, seminal vesicle 31–33, prostate 41–46, penis 51–56
r: 1 মুক্ত, 3 bladder, 4 rectum, 5 levator ani, 6 pubis, 7 urethra, 9 prostate, 10 seminal vesicle, 11 vas, 12 ureter, 13 testis, 14 epididymis,
   15 external iliac vessels, 16 corpus cavernosum, 17 corpus spongiosum
t: 1 testicular artery, 2 artery to vas, 3 inferior vesical / middle rectal, 4 deep artery of penis, 5 artery to bulb, 6 dorsal artery of penis
ch.lobe (prostate): 0 prostate নয়, 1 median, 2 right lateral, 3 left lateral, 4 anterior (isthmus), 5 posterior
ch.zone (prostate): 0 prostate নয়, 1 peripheral, 2 central, 3 transition, 4 anterior fibro-muscular stroma
"""
import os, sys, json
import numpy as np
import trimesh
from scipy.spatial import cKDTree
sys.path.insert(0, os.path.dirname(__file__))
from common import load, Frame, pack, write_js
from lungs import b64
from vessels import unit, centreline, oriented, smooth_path, Tubes, aorta_tube
from organ import Levels, vote, ball_major, march, tube_axis, add_ctx, sheet

OUT = os.path.join(os.path.dirname(__file__), '..', 'bones', 'genital-m', 'data')
NB = dict(bladder='FMA15900', rectum='FMA14544', pcR='FMA45854', pcL='FMA45855', icR='FMA45858', icL='FMA45859', hipR='FMA16586', hipL='FMA16587',
          urethra='FMA19667', ureR='FMA15571', ureL='FMA15572', eiaR='FMA18806', eiaL='FMA18807', aorta='FMA3784', ivc='FMA10951', lrv='FMA14336',
          raR='FMA14752', raL='FMA14753', ciaR='FMA14765', ciaL='FMA14766', iiaR='FMA18809', iiaL='FMA18810', iivR='FMA18887', iivL='FMA18888',
          sacrum='FMA16202', eas='FMA21930', prR='FMA45856', prL='FMA45857', psoasR='FMA22342', psoasL='FMA22343', recR='FMA13377', recL='FMA13378')


def biggest(m):
    parts = m.split(only_watertight=False)
    return max(parts, key=lambda q: len(q.vertices)) if len(parts) > 1 else m


def prep(fma, sub=2, it=5):
    m = biggest(load(fma))
    for _ in range(sub):
        m = m.subdivide()
    trimesh.smoothing.filter_taubin(m, iterations=it)
    assert len(m.vertices) < 65535, (fma, len(m.vertices))
    return m


def main():
    nb = {k: load(x) for k, x in NB.items()}
    LV = Levels()
    M = dict(testR=prep('FMA7211', 3), testL=prep('FMA7212', 3), epiR=prep('FMA18256', 3), epiL=prep('FMA18257', 3), vasR=prep('FMA19235', 2),
             vasL=prep('FMA19236', 2), svR=prep('FMA19387', 2), svL=prep('FMA19388', 2), prostate=prep('FMA9600', 2), cc=prep('FMA19618', 1),
             cs=prep('FMA19617nsn', 2), glans=prep('FMA18247', 1))
    allv = np.vstack([m.vertices for m in M.values()])
    C0 = (allv.min(0) + allv.max(0)) / 2
    F = Frame(C0)
    LM, meas = [], {}
    lay = dict(meshes=[], tubes=[], spheres=[], anchors={})
    TB = Tubes(lay, F, LM); lm = TB.lm
    XM = LV.XM
    meshes = []
    RAY = [(nb['bladder'], 3), (nb['rectum'], 4), (nb['pcR'], 5), (nb['pcL'], 5), (nb['icR'], 5), (nb['icL'], 5), (nb['hipR'], 6), (nb['hipL'], 6),
           (nb['urethra'], 7), (M['prostate'], 9), (M['svR'], 10), (M['svL'], 10), (M['vasR'], 11), (M['vasL'], 11), (nb['ureR'], 12), (nb['ureL'], 12),
           (nb['eiaR'], 15), (nb['eiaL'], 15), (M['cc'], 16), (M['cs'], 17)]

    def rel(key, m, skip):
        v, vn = m.vertices, m.vertex_normals
        hit, hitd = march(v, vn, [x for x in RAY if x[1] not in skip], maxd=16)
        r = np.ones(len(v), np.uint8); ok = (hit > 0) & (hitd < 10); r[ok] = hit[ok]
        return vote(ball_major(v, r, 3.0), m.vertex_neighbors, 2)

    def add(key, m, p, r, t, lobe=None, zone=None):
        e = pack(F, key, 'bone', m.vertices, m.faces, regions=r, key=key)
        n = len(m.vertices)
        e['p'] = b64(p, np.uint8); e['t'] = b64(t, np.uint8)
        e['ch'] = dict(lobe=b64(lobe if lobe is not None else np.zeros(n), np.uint8), zone=b64(zone if zone is not None else np.zeros(n), np.uint8))
        meshes.append(e)

    def mk_parts(m, p, show):
        v, vn = m.vertices, m.vertex_normals
        for pid in np.unique(p):
            sel = np.where(p == pid)[0]
            if len(sel) < 6:
                continue
            c = v[sel].mean(0); i = sel[np.argmin(np.linalg.norm(v[sel] - c, axis=1))]
            lm(f'p~{int(pid)}~{len(LM)}', v[i], vn[i], show)

    # ---------------- testis ও epididymis
    for s_, sg in (('R', -1), ('L', 1)):
        m = M['test' + s_]; v, vn = m.vertices, m.vertex_normals
        c = v.mean(0); _, S_, Vt = np.linalg.svd(v - c, full_matrices=False); ax = Vt[0] * (1 if Vt[0][2] > 0 else -1)
        fr = ((v - c) @ ax - ((v - c) @ ax).min()) / np.ptp((v - c) @ ax)
        p = np.where(fr > .85, 1, np.where(fr < .15, 2, np.where(vn[:, 1] < -.5, 3, np.where(vn[:, 1] > .5, 4, np.where(vn[:, 0] * sg < 0, 5, 6))))).astype(np.uint8)
        p = vote(p, m.vertex_neighbors, 2)
        meas['test' + s_] = dict(L=round(float(np.ptp((v - c) @ Vt[0])) / 10, 1), B=round(float(np.ptp((v - c) @ Vt[1])) / 10, 1),
                                 T=round(float(np.ptp((v - c) @ Vt[2])) / 10, 1), vol=round(float(m.volume) / 1000, 1),
                                 tilt=round(float(np.degrees(np.arccos(abs(ax[2]))))), low=round(float(v[:, 2].min()), 1))
        add('test' + s_, m, p, rel('test' + s_, m, [13]), np.ones(len(v), np.uint8))
        mk_parts(m, p, ['parts', 'testis'])
        e = M['epi' + s_]; ev = e.vertices
        efr = (ev[:, 2] - ev[:, 2].min()) / np.ptp(ev[:, 2])
        pe = np.where(efr > .66, 11, np.where(efr > .25, 12, 13)).astype(np.uint8)
        add('epi' + s_, e, pe, rel('epi' + s_, e, [14]), np.where(efr > .4, 1, 2).astype(np.uint8))
        mk_parts(e, pe, ['parts', 'testis'])
        meas['test' + s_]['c'] = F.tf(c).round(1).tolist()
    meas['leftLower'] = round(float(meas['testR']['low'] - meas['testL']['low']) / 10, 1)

    # ---------------- vas deferens
    hp = np.vstack([nb['hipR'].vertices, nb['hipL'].vertices])
    VAS = {}
    for s_, sg in (('R', -1), ('L', 1)):
        m = M['vas' + s_]; v, vn = m.vertices, m.vertex_normals
        sv = M['sv' + s_].vertices
        dS = cKDTree(sv).query(v)[0]
        end = np.where(dS < 3)[0]
        if len(end) < 5:
            end = np.argsort(dS)[:30]
        st_i = int(np.argmin(v[:, 2] + np.abs(v[:, 0] - M['epi' + s_].vertices[:, 0].mean()) * .1))
        NBIN = 160
        s__, bins, cl, arc, tg, rb = tube_axis(m, st_i, end, NBIN)
        b_deep = int(np.argmax(cl[:, 2]))
        tub = hp[np.argmin(hp[:, 1] + (np.abs(hp[:, 0] - (XM + sg * 25)) > 10) * 1e3)]
        b_sup = int(np.argmin(np.linalg.norm(cl[:b_deep] - tub, axis=1)))
        b_tt = int(np.argmin(np.abs(cl[:b_sup + 1, 2] - M['test' + s_].vertices[:, 2].max())))            # testis-এর উপরের মাথার লেভেল
        b_amp = int(np.argmin(np.abs(arc - (arc[-1] - 40))))
        p = np.where(bins < b_tt, 21, np.where(bins < b_sup, 22, np.where(bins < b_deep, 23, np.where(bins < b_amp, 24, 25)))).astype(np.uint8)
        p = vote(p, m.vertex_neighbors, 2)
        L_ = lambda a, b: round(float(arc[b] - arc[a]) / 10, 1)
        meas['vas' + s_] = dict(total=round(float(arc[-1]) / 10, 1), scr=L_(0, b_tt), cord=L_(b_tt, b_sup), ing=L_(b_sup, b_deep), pel=L_(b_deep, b_amp), amp=L_(b_amp, NBIN - 1))
        add('vas' + s_, m, p, rel('vas' + s_, m, [11]), np.full(len(v), 2, np.uint8))
        mk_parts(m, p, ['parts', 'vas'])
        VAS[s_] = dict(cl=cl, deep=cl[b_deep], sup=cl[b_sup], tt=cl[b_tt], end=cl[-1], b_deep=b_deep, b_sup=b_sup, b_tt=b_tt)
        lm(f'deepRing{s_}', cl[b_deep], [0, -1, 0], ['vas', 'cord'])
        lm(f'supRing{s_}', cl[b_sup], [0, -1, 0], ['vas', 'cord'])
        # ureter-এর ওপর দিয়ে পার হওয়া
        uv = nb['ure' + s_].vertices; du = cKDTree(uv).query(cl)[0]
        lm(f'xUre{s_}', cl[int(np.argmin(du + (np.arange(NBIN) < b_deep) * 1e3))], [0, 1, 0], ['vas'])
    meas['cordLen'] = round(float(np.linalg.norm(VAS['R']['deep'] - VAS['R']['tt'])) / 10, 1)

    # ---------------- seminal vesicle
    for s_ in 'RL':
        m = M['sv' + s_]; v = m.vertices
        fr = (v[:, 2] - v[:, 2].min()) / np.ptp(v[:, 2])
        p = np.where(fr > .66, 31, np.where(fr > .25, 32, 33)).astype(np.uint8)
        _, S_, Vt = np.linalg.svd(v - v.mean(0), full_matrices=False)
        meas['sv' + s_] = dict(L=round(float(np.ptp((v - v.mean(0)) @ Vt[0])) / 10, 1), W=round(float(np.ptp((v - v.mean(0)) @ Vt[1])) / 10, 1))
        add('sv' + s_, m, p, rel('sv' + s_, m, [10]), np.full(len(v), 3, np.uint8))
        mk_parts(m, p, ['parts', 'vas'])

    # ---------------- prostate: urethra-র অক্ষ, ejaculatory duct, lobe, zone
    pm = M['prostate']; v, vn = pm.vertices, pm.vertex_normals
    ut = nb['urethra'].vertices
    z0, z1 = v[:, 2].min(), v[:, 2].max()
    ucl = np.array([ut[np.abs(ut[:, 2] - z) < 2.5].mean(0) for z in np.linspace(z0 + 2, z1 - 1, 12) if (np.abs(ut[:, 2] - z) < 2.5).any()])
    uat = lambda z: ucl[np.argmin(np.abs(ucl[:, 2] - z))]
    coll = uat(z0 + (z1 - z0) * .45) + np.array([0, 3, 0])                   # colliculus seminalis: urethra-র পেছনের দেয়ালে মাঝামাঝি
    meas['pros'] = dict(tr=round(float(np.ptp(v[:, 0])) / 10, 1), vt=round(float(z1 - z0) / 10, 1), ap=round(float(np.ptp(v[:, 1])) / 10, 1), vol=round(float(pm.volume) / 1000, 1))
    rec = v - np.array([uat(z) for z in v[:, 2]])
    post_ = rec[:, 1] > 2; ant_ = rec[:, 1] < -4
    fr = (v[:, 2] - z0) / (z1 - z0)
    p = np.where(fr > .9, 41, np.where(fr < .1, 42, np.where(vn[:, 1] > .45, 43, np.where(vn[:, 1] < -.45, 44, np.where(v[:, 0] < XM, 45, 46))))).astype(np.uint8)
    p = vote(p, pm.vertex_neighbors, 3)
    # ejaculatory duct: vas-এর শেষ আর seminal vesicle-এর apex মিলে → colliculus
    EJ = {}
    for s_, sg in (('R', -1), ('L', 1)):
        sva = M['sv' + s_].vertices; apex = sva[np.argmin(sva[:, 2])]
        j = (VAS[s_]['end'] + apex) / 2
        ej_in = v[np.argmin(np.linalg.norm(v - (j + [0, -3, -3]), axis=1))]
        EJ[s_] = TB.path(f'dEJ{s_}', np.vstack([j, ej_in + [0, -2, 0], (ej_in + coll) / 2 + [sg * 2, 1, 0], coll + [sg * 1.5, 0, 0]]), '#2a9d8f', 1.1, 'inside', 'duct', mk=.5, show=['zone', 'prostate'])
        TB.path(f'dVA{s_}', np.vstack([VAS[s_]['end'], j]), '#90be6d', 1.4, 'inside', 'duct')
        TB.path(f'dSV{s_}', np.vstack([apex, j]), '#e9c46a', 1.3, 'inside', 'duct')
    groove_z = float(np.mean([P[np.argmin(np.linalg.norm(P - (P.mean(0)), axis=1))][2] for P in EJ.values()]))
    lobe = np.where(ant_, 4, np.where(post_ & (v[:, 2] > groove_z), 1, np.where(post_ & (np.abs(v[:, 0] - XM) < 5), 5, np.where(v[:, 0] < XM, 2, 3)))).astype(np.uint8)
    lobe = vote(lobe, pm.vertex_neighbors, 3)
    ejl = np.vstack(list(EJ.values())); dej = cKDTree(ejl).query(v)[0]
    def zone_of(Q):
        R_ = Q - np.array([uat(z) for z in Q[:, 2]]); rad = np.linalg.norm(R_[:, :2], axis=1)
        dE = cKDTree(ejl).query(Q)[0]
        h = np.clip((Q[:, 2] - coll[2]) / (z1 - coll[2]), 0, 1)
        out = np.ones(len(Q), np.uint8)
        out[(R_[:, 1] < -3) & (np.abs(R_[:, 0]) < 4 + .5 * (-R_[:, 1])) & (Q[:, 2] > coll[2] - 6)] = 4
        out[(rad < 9) & (Q[:, 2] > coll[2] - 3) & (Q[:, 2] < coll[2] + 14) & (R_[:, 1] < 3) & (out != 4)] = 3
        out[(dE < 4 + 7 * h) & (Q[:, 2] > coll[2] - 2) & (R_[:, 1] > -1)] = 2
        out[rad < 2.2] = 0
        return out
    zone = zone_of(v); zone[zone == 0] = 3
    zone = vote(zone, pm.vertex_neighbors, 3)
    add('prostate', pm, p, rel('prostate', pm, [9]), np.full(len(v), 3, np.uint8), lobe, zone)
    mk_parts(pm, p, ['parts', 'prostate'])
    for lid in np.unique(lobe):
        sel = np.where(lobe == lid)[0]; c = v[sel].mean(0); i = sel[np.argmin(np.linalg.norm(v[sel] - c, axis=1))]
        lm(f'lobe~{int(lid)}', v[i], vn[i], ['prostate'])
    for zid in np.unique(zone):
        sel = np.where(zone == zid)[0]; c = v[sel].mean(0); i = sel[np.argmin(np.linalg.norm(v[sel] - c, axis=1))]
        lm(f'zone~{int(zid)}', v[i], vn[i], ['zone'])
    lm('coll', coll, [0, 1, 0], ['zone', 'prostate'])
    lay['spheres'].append(dict(key='coll', p=F.tf(coll).round(2).tolist(), r=2.2, col='#ffd166', layer='inside', group='duct'))
    # zone-এর নিরেট খণ্ড (স্কিম্যাটিক): prostate-কে voxel করে প্রতিটা voxel-এ zone নিয়ম, তারপর marching cubes; zone mode-এ কাটলে section-এ রঙ দেখা যায়
    from skimage.measure import marching_cubes
    vox = pm.voxelized(0.6).fill()
    idx = vox.sparse_indices; Q = vox.points
    zl = zone_of(Q)
    ZK = {1: 'zP', 2: 'zC', 3: 'zT', 4: 'zA'}
    for zid, zk in ZK.items():
        G = np.zeros(np.array(vox.matrix.shape) + 4, np.float32)
        sel = idx[zl == zid] + 2
        G[sel[:, 0], sel[:, 1], sel[:, 2]] = 1
        from scipy.ndimage import gaussian_filter
        G = gaussian_filter(G, .7)
        vv, ff, _, _ = marching_cubes(G, .5)
        vv = trimesh.transform_points(vv - 2, vox.transform)
        zm = trimesh.Trimesh(vv, ff[:, ::-1], process=True)
        if zm.volume < 0:
            zm.invert()
        trimesh.smoothing.filter_taubin(zm, iterations=6)
        meas.setdefault('zoneVol', {})[zk] = round(float(abs(zm.volume)) / 1000, 1)
        te = pack(F, zk, zk, zm.vertices, zm.faces, key=zk); te['layer'] = 'zone'; lay['meshes'].append(te)
    # prostatic utricle
    ut_ = coll + np.array([0, 4, 6])
    TB.path('utricle', np.vstack([coll, ut_]), '#ffafcc', 1.2, 'inside', 'duct', mk=.8, show=['zone', 'prostate'])
    # prostatic urethra
    TB.raw('pUrethra', smooth_path(ucl, 3), '#f2e8cf', 2.2, 'inside', 'duct', .5, ['zone', 'prostate'])

    # ---------------- penis
    for key, pid_a, pid_b in (('cc', 51, 52), ('cs', 53, 54)):
        m = M[key]; v = m.vertices
        root = v[:, 1] > -110                                                   # perineum-এর দিকে (root), সামনের অংশ body
        p = np.where(root, pid_a, pid_b).astype(np.uint8)
        t = np.full(len(v), 4 if key == 'cc' else 5, np.uint8)
        add(key, m, vote(p, m.vertex_neighbors, 2), rel(key, m, [16 if key == 'cc' else 17]), t)
        mk_parts(m, p, ['parts', 'penis'])
    g = M['glans']; gv = g.vertices
    gb = gv[:, 1] > np.percentile(gv[:, 1], 82)                                # পেছনের কিনারা = corona
    pg = np.where(gb, 56, 55).astype(np.uint8)
    add('glans', g, pg, np.ones(len(gv), np.uint8), np.full(len(gv), 6, np.uint8))
    mk_parts(g, pg, ['parts', 'penis'])
    ccv = M['cc'].vertices
    meas['penis'] = dict(len=round(float(np.linalg.norm(gv[np.argmin(gv[:, 1])] - ccv[np.argmin(np.abs(ccv[:, 1] + 110))])) / 10, 1))
    eo = gv[np.argmin(gv[:, 1] + gv[:, 2] * .2)]
    lm('extOr', eo, [0, -1, 0], ['penis'])

    # ---------------- artery
    AC = dict(AO='#c62828', TA='#e63946', IIA='#9d0208', AV='#ff8fab', CR='#f48c06', IP='#7209b7', BU='#f4a261', DP='#e85d04', DO='#d00000', IV='#b5179e')
    ao = nb['aorta'].vertices
    ra0 = nb['raR'].vertices[np.argmin(cKDTree(ao).query(nb['raR'].vertices)[0])]
    acl_, ar_ = aorta_tube(ao, ao[:, 2].min() + 60, half=70)
    TB.raw('aorta', acl_, AC['AO'], ar_, 'art', 'art', .5, 'blood')
    aon = lambda q: acl_[np.argmin(np.abs(acl_[:, 2] - q[2]))]
    lowp = acl_[np.argmin(acl_[:, 2])]
    chk = []
    vsm = {}
    for s_, sg in (('R', -1), ('L', 1)):
        V = VAS[s_]; cl = V['cl']
        tm = M['test' + s_].vertices; tpost = tm[np.argmax(tm[:, 1] + tm[:, 2] * .4)]
        # testicular artery: aorta (renal-এর নিচে) → psoas-এর সামনে নেমে → deep ring → cord-এ vas-এর পাশে → testis-এর পেছনের উপরের অংশ
        ps = nb['psoas' + s_].vertices
        o = aon(ra0 + [0, 0, -30])
        mid = ps[np.argmin(np.abs(ps[:, 2] - (o[2] + V['deep'][2]) / 2) + np.abs(ps[:, 1] - ps[:, 1].min()) * .0)]
        mid = np.array([mid[0], ps[np.abs(ps[:, 2] - mid[2]) < 5][:, 1].min() - 4, mid[2]])
        cordpts = [cl[b] + np.array([sg * 3, -3, 0]) for b in np.linspace(V['b_deep'], V['b_tt'], 6).astype(int)]
        TA = TB.path(f'aTA{s_}', np.vstack([o, (o + mid) / 2 + [sg * 6, -6, 0], mid, V['deep'] + [sg * 4, -4, 8], cordpts, tpost + [0, 2, 0]]), AC['TA'], 1.1, mk=.25, step=10)
        # common → internal iliac (স্ক্যান) → (superior vesical) artery to vas; inferior vesical → prostate, seminal vesicle
        cia = nb['cia' + s_]; c0 = cia.vertices[np.argmax(cia.vertices[:, 2])]
        CIA = TB.path(f'aCIA{s_}', np.vstack([lowp, oriented(centreline(cia, c0), c0)]), AC['IIA'], 3.0, mk=.5)
        iia = nb['iia' + s_]; i0 = iia.vertices[np.argmax(iia.vertices[:, 2])]
        IIA = TB.path(f'aIIA{s_}', np.vstack([CIA[-1], oriented(centreline(iia, i0), i0)]), AC['IIA'], 2.4, mk=.5)
        bpel = int((V['b_deep'] + len(cl) - 1) / 2)
        AV = TB.path(f'aAV{s_}', np.vstack([IIA[-1], (IIA[-1] + cl[bpel]) / 2 + [0, -4, 0], cl[bpel] + [0, 2, 2]]), AC['AV'], .9, mk=.5)
        # artery to vas: vas বরাবর দুই দিকে (testis পর্যন্ত আর ampulla পর্যন্ত)
        upv = [cl[b] + np.array([-sg * 2, 2, 0]) for b in np.linspace(bpel, V['b_tt'], 8).astype(int)]
        TB.path(f'aAVu{s_}', np.vstack([AV[-1], upv, M['epi' + s_].vertices[np.argmin(M['epi' + s_].vertices[:, 2])]]), AC['AV'], .6, step=8)
        pr_ = v_pros = M['prostate'].vertices
        ptgt = pr_[np.argmin(np.linalg.norm(pr_ - (pr_.mean(0) + [sg * 12, 6, 6]), axis=1))]
        IV = TB.path(f'aIV{s_}', np.vstack([IIA[-1], IIA[-1] + [0, -4, -22], (IIA[-1] + ptgt) / 2 + [sg * 8, 6, -6], ptgt]), AC['IV'], 1.0, mk=.5)
        sva = M['sv' + s_].vertices; stgt = sva[np.argmax(sva[:, 0] * sg)]
        TB.path(f'aSVb{s_}', np.vstack([IV[len(IV) // 2], stgt]), AC['IV'], .6)
        # cremasteric: external iliac → inferior epigastric → cremasteric (deep ring থেকে cord-এ)
        ea = nb['eia' + s_].vertices; ea0 = ea[np.argmin(ea[:, 2])]
        CIAe = TB.path(f'aEIA{s_}', np.vstack([CIA[-1], oriented(centreline(nb['eia' + s_], ea[np.argmax(ea[:, 2])]), CIA[-1])]), AC['IIA'], 2.6, mk=.5)
        IE = TB.path(f'aIE{s_}', np.vstack([CIAe[-1], CIAe[-1] + [-sg * 6, -8, 20], CIAe[-1] + [-sg * 14, -14, 60]]), AC['CR'], 1.2, mk=.6)
        TB.path(f'aCR{s_}', np.vstack([IE[3], V['deep'] + [sg * 6, -6, 0], cl[int((V['b_deep'] + V['b_sup']) / 2)] + [sg * 5, -4, 0], cl[V['b_tt']] + [sg * 6, -2, 0]]), AC['CR'], .6, mk=.5)
        # internal pudendal → artery to bulb, deep artery, dorsal artery
        sacr = nb['sacrum'].vertices
        hpp = nb['hip' + s_].vertices
        spine = hpp[np.argmin(np.linalg.norm(hpp - (M['prostate'].vertices.mean(0) + [sg * 45, 30, -5]), axis=1))]
        csv = M['cs'].vertices; bulb = csv[np.argmax(csv[:, 1])]
        ccr = M['cc'].vertices; crus = ccr[np.argmax(ccr[:, 1] * 1.0 + ccr[:, 0] * sg * .8)]
        deep_pouch = (bulb + crus) / 2 + np.array([sg * 10, 6, 6])
        IP = TB.path(f'aIP{s_}', np.vstack([IIA[-1], IIA[-1] + [sg * 10, 14, -18], spine + [sg * 6, 6, 0], spine + [-sg * 3, -12, -6], deep_pouch]), AC['IP'], 1.3, mk=.4, step=8)
        TB.path(f'aBU{s_}', np.vstack([IP[-1], (IP[-1] + bulb) / 2, bulb + [sg * 4, -2, 2]]), AC['BU'], .8, mk=.6)
        # deep artery: crus-এ ঢুকে corpus cavernosum-এর ভেতর দিয়ে সামনে
        cc_in = ccr[np.abs(ccr[:, 0] - (XM + sg * 6)) < 3]
        cc_path = cc_in[np.argsort(-cc_in[:, 1])][::max(1, len(cc_in) // 10)]
        cc_path = np.array([q + np.array([0, 0, -2]) for q in cc_path])
        cc_mid = np.array([cc_path[k][[0, 1]].tolist() + [ccr[np.abs(ccr[:, 1] - cc_path[k][1]) < 3][:, 2].mean() if (np.abs(ccr[:, 1] - cc_path[k][1]) < 3).any() else cc_path[k][2]] for k in range(len(cc_path))])
        TB.path(f'aDP{s_}', np.vstack([IP[-1], crus + [-sg * 4, -4, 0], cc_mid[2:]]), AC['DP'], .8, mk=.5, step=6)
        # dorsal artery: penis-এর পিঠে, deep dorsal vein-এর পাশে, glans পর্যন্ত
        top = [ccr[np.abs(ccr[:, 1] - yy) < 3] for yy in np.linspace(-80, ccr[:, 1].min() + 2, 7)]
        dor = np.array([t_[np.argmax(t_[:, 2] - np.abs(t_[:, 0] - (XM + sg * 5)) * .5)] + [0, 0, 1.5] for t_ in top if len(t_)])
        TB.path(f'aDO{s_}', np.vstack([IP[-1], IP[-1] + [-sg * 6, -10, 8], dor, gv[np.argmin(np.linalg.norm(gv - (dor[-1] + [0, -8, -2]), axis=1))]]), AC['DO'], .7, mk=.5, step=6)
        chk += [(f'TA{s_}←aorta', f'aTA{s_}', 'start', 'aorta'), (f'CIA{s_}', f'aCIA{s_}', 'start', 'aorta'), (f'IIA{s_}', f'aIIA{s_}', 'start', f'aCIA{s_}'),
                (f'AV{s_}←IIA', f'aAV{s_}', 'start', f'aIIA{s_}'), (f'AVu{s_}←AV', f'aAVu{s_}', 'start', f'aAV{s_}'), (f'IV{s_}←IIA', f'aIV{s_}', 'start', f'aIIA{s_}'),
                (f'EIA{s_}←CIA', f'aEIA{s_}', 'start', f'aCIA{s_}'), (f'IE{s_}←EIA', f'aIE{s_}', 'start', f'aEIA{s_}'), (f'CR{s_}←IE', f'aCR{s_}', 'start', f'aIE{s_}'),
                (f'IP{s_}←IIA', f'aIP{s_}', 'start', f'aIIA{s_}'), (f'BU{s_}←IP', f'aBU{s_}', 'start', f'aIP{s_}'), (f'DP{s_}←IP', f'aDP{s_}', 'start', f'aIP{s_}'),
                (f'DO{s_}←IP', f'aDO{s_}', 'start', f'aIP{s_}')]
        # ---------------- vein: pampiniform plexus (cord-এ ৬টা পেঁচানো) → superficial ring-এ ৪ → deep ring-এ ২ → ১টা testicular vein
        tp = tm[np.argmax(tm[:, 1])]
        rng = np.random.default_rng(3 if s_ == 'R' else 4)
        sup, deep = V['sup'], V['deep']
        for j in range(6):
            ph = j * np.pi / 3
            pts = [tp + np.array([np.cos(ph) * 4, np.sin(ph) * 4, 0])]
            for u in np.linspace(.15, 1, 8):
                b = int(V['b_tt'] + (V['b_sup'] - V['b_tt']) * u)
                pts.append(cl[b] + np.array([sg * 5 + np.cos(ph + u * 9) * 4, -3 + np.sin(ph + u * 9) * 4, 0]))
            pts.append(sup + [sg * 5, -3, 4])
            TB.path(f'vPP{j}{s_}', np.array(pts), '#4361ee', .7, 'vein', 'vein', mk=.5 if j == 0 else None, show=['vein', 'cord'], step=5)
        mid_c = [cl[int(V['b_sup'] + (V['b_deep'] - V['b_sup']) * u)] + np.array([sg * 5, -3, 0]) for u in (.33, .66)]
        TB.path(f'vTV2{s_}', np.vstack([sup + [sg * 5, -3, 4], mid_c, deep + [sg * 5, -3, 4]]), '#4361ee', 1.2, 'vein', 'vein', mk=.5, show=['vein', 'cord'])
        dst = (nb['ivc'].vertices if s_ == 'R' else nb['lrv'].vertices)
        dpt = dst[np.argmin(np.linalg.norm(dst - (ra0 + [sg * 10, 0, -15 if s_ == 'R' else 0]), axis=1))]
        TB.path(f'vTV{s_}', np.vstack([deep + [sg * 5, -3, 4], mid + [sg * 4, 0, 4], dpt]), '#4361ee', 1.6, 'vein', 'vein', mk=.6, show='vein')
    ck = TB.check(chk)
    print('artery check (mm):', ck); meas['artMax'] = max(ck.values())
    # deep dorsal vein: glans-এর গোড়া থেকে মধ্যরেখায় পিঠ বরাবর → symphysis-এর নিচ দিয়ে → prostatic plexus
    ccr = M['cc'].vertices
    top = [ccr[np.abs(ccr[:, 1] - yy) < 3] for yy in np.linspace(ccr[:, 1].min() + 4, -80, 7)]
    ddv = np.array([t_[np.argmax(t_[:, 2] - np.abs(t_[:, 0] - XM) * .6)] + [0, 0, 2] for t_ in top if len(t_)])
    prv = M['prostate'].vertices; pc_ = prv.mean(0)
    TB.path('vDDV', np.vstack([ddv, ddv[-1] + [0, 15, 12], pc_ + [0, -16, 6]]), '#3a0ca3', 1.3, 'vein', 'vein', mk=.4, show=['vein', 'penis'])
    ring = [pc_ + np.array([18 * np.cos(a), -16 * np.sin(a) * (-1), 6]) for a in np.linspace(0, 2 * np.pi, 13)]
    ring = [prv[np.argmin(np.linalg.norm(prv - q, axis=1))] + unit(prv[np.argmin(np.linalg.norm(prv - q, axis=1))] - pc_) * 3 for q in ring]
    TB.raw('vPPlex', smooth_path(np.array(ring), 4), '#4361ee', .9, 'vein', 'vein', .3, ['vein', 'prostate'])
    # lymph
    for k, pts in (('lnPA', [ra0 + [-20, -8, -15], ra0 + [30, -8, -15]]), ('lnII', [nb['iiaR'].vertices.mean(0), nb['iiaL'].vertices.mean(0)]),
                   ('lnIng', [VAS['R']['sup'] + [-25, -8, -10], VAS['L']['sup'] + [25, -8, -10]])):
        for q in pts:
            lay['spheres'].append(dict(key=k, p=F.tf(q).round(2).tolist(), r=3.0, col='#70e000', layer='lymph', group='lymph'))
        lm(k, pts[0], [0, -1, 0], ['blood'])

    # ---------------- scrotum ও spermatic cord-এর আবরণ: কাটা-খোলা (cutaway) স্তর, অস্বচ্ছ
    LAY = [('scrSkin', 15, '#d9a38a'), ('dartos', 13, '#b5523a'), ('extSp', 11, '#e9d8a6'), ('crem', 9, '#9b2226'), ('intSp', 7, '#cdb4db'), ('tvPar', 5, '#bde0fe')]
    for s_, sg in (('R', -1), ('L', 1)):
        tm = np.vstack([M['test' + s_].vertices, M['epi' + s_].vertices]); c = tm.mean(0)
        _, S_, Vt = np.linalg.svd(tm - c, full_matrices=False); half = np.ptp((tm - c) @ Vt.T, axis=0) / 2
        for li, (k, off, col) in enumerate(LAY):
            el = trimesh.creation.icosphere(4, 1.0)
            el.vertices = (el.vertices * (half + off)) @ Vt + c
            ev = el.vertices
            # সামনে-বাইরের দিকে একটা কোয়ার্টার কেটে বাদ: বাইরের স্তরে বড় কাটা, ভেতরের দিকে ছোট (সিঁড়ির মতো সব স্তর দেখা যায়)
            cut_deg = 70 - li * 8
            d = (ev - c) / np.linalg.norm(ev - c, axis=1)[:, None]; front = unit(np.array([sg * .7, -1, 0]))
            keep = np.degrees(np.arccos(np.clip(d @ front, -1, 1))) > cut_deg
            fk = keep[el.faces].all(1)
            sh = trimesh.Trimesh(ev, el.faces[fk], process=False); sh.remove_unreferenced_vertices()
            ff = np.vstack([sh.faces, sh.faces[:, ::-1] + len(sh.vertices)])
            e = pack(F, k, k, np.vstack([sh.vertices, sh.vertices - (sh.vertices - c) / np.linalg.norm(sh.vertices - c, axis=1)[:, None] * .4]), ff, key=k); e['layer'] = 'scr'; lay['meshes'].append(e)
            if s_ == 'R':
                ang = np.degrees(np.arccos(np.clip(d @ front, -1, 1)))
                e1 = unit(np.cross(front, [0, 0, 1])); e2 = np.cross(front, e1)
                phi = np.radians(200 + li * 28)
                want = np.cos(phi) * e1 + np.sin(phi) * e2
                score = np.abs(ang - (cut_deg + 3)) + np.degrees(np.arccos(np.clip((d - (d @ front)[:, None] * front) @ want / (np.linalg.norm(d - (d @ front)[:, None] * front, axis=1) + 1e-9), -1, 1))) * .3
                i = int(np.argmin(score + ~keep * 1e3))
                lm(k, ev[i], front, ['cover'])
    # cord-এর আবরণ: deep ring → superficial ring → testis; তিনটা আস্তিন, টেলিস্কোপের মতো (বাইরেরটা ছোট)
    for s_, sg in (('R', -1), ('L', 1)):
        V = VAS[s_]; cl = V['cl']
        axis_pts = np.array([cl[b] + np.array([sg * 3, -2, 0]) for b in np.linspace(V['b_deep'], V['b_tt'], 14).astype(int)])
        for k, rad, a0, a1, col in (('cIntSp', 7.5, 0, 1, '#cdb4db'), ('cCrem', 8.5, .28, 1, '#9b2226'), ('cExtSp', 9.5, .55, 1, '#e9d8a6')):
            P = smooth_path(axis_pts, 4); n0 = int(len(P) * a0); P = P[n0:]
            ring_v, ring_f = [], []
            nS = 20
            for i_, q in enumerate(P):
                t_ = unit(P[min(i_ + 1, len(P) - 1)] - P[max(i_ - 1, 0)]); a = unit(np.cross(t_, [0, 1, 0])); b = np.cross(t_, a)
                for j in range(nS):
                    th = 2 * np.pi * j / nS
                    ring_v.append(q + rad * (np.cos(th) * a + np.sin(th) * b))
            for i_ in range(len(P) - 1):
                for j in range(nS):
                    a_ = i_ * nS + j; b_ = i_ * nS + (j + 1) % nS
                    ring_f += [[a_, b_, a_ + nS], [b_, b_ + nS, a_ + nS]]
            RV = np.array(ring_v); RF = np.array(ring_f); RF = np.vstack([RF, RF[:, ::-1] + len(RV)])
            e = pack(F, k, k, np.vstack([RV, RV]), RF, key=k); e['layer'] = 'cordcov'; lay['meshes'].append(e)
            if s_ == 'R':
                lm(k, P[0] + np.array([0, -rad, 0]), [0, -1, 0], ['cord'])

    # ---------------- ভেতর: testis-এর mediastinum, septa (lobule), rete testis, efferent ductules
    for s_, sg in (('R', -1), ('L', 1)):
        tm = M['test' + s_]; tv = tm.vertices; c = tv.mean(0)
        _, S_, Vt = np.linalg.svd(tv - c, full_matrices=False); ax = Vt[0] * (1 if Vt[0][2] > 0 else -1)
        post = unit(np.array([0, 1, 0]) - (np.array([0, 1, 0]) @ ax) * ax)
        L2 = np.ptp((tv - c) @ ax) / 2
        med_line = np.array([c + post * 6 + ax * u * L2 * .7 for u in np.linspace(-1, 1, 8)])
        TB.raw(f'mediast{s_}', med_line, '#f2e8cf', 2.0, 'testin', 'testin', .5 if s_ == 'R' else None, ['testis'])
        side = unit(np.cross(ax, post))
        for A in med_line[1:-1:2]:
            for j in range(7):
                ang = np.radians(-75 + j * 25)
                d = unit(-post * np.cos(ang) + side * np.sin(ang))
                w = tv - A; cosang = (w @ d) / np.linalg.norm(w, axis=1)
                Bq = tv[np.argmax(cosang)] - d * .8
                TB.raw('septum', np.array([A, (A + Bq) / 2, Bq]), '#f2e8cf', .25, 'testin', 'testin', caps=False)
        lm(f'septum{s_}', med_line[3] - post * 6, -post, ['testis'])
        epi = M['epi' + s_].vertices; head = epi[epi[:, 2] > np.percentile(epi[:, 2], 75)].mean(0)
        top = c + ax * L2 * .7 + post * 6
        for j in range(5):
            q = head + np.array([0, 0, -j * 1.5])
            TB.raw(f'eff{j}{s_}', smooth_path(np.array([top, (top + q) / 2 + np.array([sg * j, 2, 3]), q]), 2), '#ffd166', .5, 'testin', 'testin', caps=False)
        lm(f'eff{s_}', (top + head) / 2, post, ['testis'])

    # ---------------- context
    GRP = dict(bladder=('bladder', 'pel'), rectum=('rectum', 'pel'), urethra=('urethra', 'pel'), pcR=('muscle', 'mus'), pcL=('muscle', 'mus'), icR=('muscle', 'mus'),
               icL=('muscle', 'mus'), prR=('muscle', 'mus'), prL=('muscle', 'mus'), eas=('muscle', 'mus'), hipR=('bone2', 'bone'), hipL=('bone2', 'bone'),
               sacrum=('bone2', 'bone'), ureR=('ureter', 'pel'), ureL=('ureter', 'pel'), eiaR=('artery', 'vmesh'), eiaL=('artery', 'vmesh'),
               iivR=('vein', 'vmesh'), iivL=('vein', 'vmesh'), ivc=('vein', 'vmesh'), lrv=('vein', 'vmesh'), psoasR=('muscle', 'post'), psoasL=('muscle', 'post'),
               recR=('muscle', 'wall'), recL=('muscle', 'wall'))
    KEY = dict(pcR='levator', pcL='levator', icR='levator', icL='levator', prR='puborectalis', prL='puborectalis', hipR='hip', hipL='hip', ureR='ureter', ureL='ureter',
               eiaR='eia', eiaL='eia', iivR='iiv', iivL='iiv', psoasR='psoas', psoasL='psoas', recR='rectus', recL='rectus')
    NF = dict(hipR=3000, hipL=3000, sacrum=2500)
    for k, (g_, lyr) in GRP.items():
        crop = (lambda q: q[:, 2] > nb['raR'].vertices[:, 2].min() - 20 - 200) if k in ('ivc', 'psoasR', 'psoasL', 'recR', 'recL') else None
        add_ctx(lay, F, k, nb[k], g_, lyr, NF.get(k, 1500), key=KEY.get(k, k), crop=crop)
    meas['c'] = dict(pros=F.tf(M['prostate'].vertices.mean(0)).round(1).tolist(), testR=meas['testR']['c'], pen=F.tf(M['cc'].vertices.mean(0)).round(1).tolist())
    meas['cut'] = dict(x=round(float(F.tf(np.array([XM, 0, 0]) + 0 * C0)[0]), 1))
    write_js(os.path.join(OUT, 'core.js'), 'window.DATA', dict(scale=0.02, meshes=meshes, lm=LM, meas=meas))
    write_js(os.path.join(OUT, 'layers.js'), 'window.LAYERS', lay)
    print('মাপ:', json.dumps(meas, ensure_ascii=False))


if __name__ == '__main__':
    main()
