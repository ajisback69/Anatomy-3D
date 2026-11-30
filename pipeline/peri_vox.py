"""Peritoneum ধাপ ১: voxel জগৎ। ২ মিমি grid-এ প্রতিটা organ, দেয়াল (muscle, হাড়, diaphragm) বসিয়ে
abdominal cavity (দেয়ালের ভেতরের বন্ধ জায়গা) বের করা। ফল .cache/peri_vox.npz-এ।
ব্যবহার: python pipeline/peri_vox.py"""
import os, sys
import numpy as np
from scipy import ndimage as ndi
sys.path.insert(0, os.path.dirname(__file__))
from common import load

CACHE = os.path.join(os.path.dirname(__file__), '..', '.cache')
PIT = 2.0
# organ: key, fma
ORGANS = [('liver', 'FMA7197'), ('gb', 'FMA7202'), ('stomach', 'FMA7148'), ('eso', 'FMA7131'), ('spleen', 'FMA7196'), ('duo', 'FMA7206'), ('panc', 'FMA7198nsn'),
          ('jej', 'FMA7207'), ('ile', 'FMA7208'), ('colon', 'FMA14543nsn'), ('app', 'FMA14542'), ('rectum', 'FMA14544'), ('kidR', 'FMA7204'), ('kidL', 'FMA7205'),
          ('adrR', 'FMA15629'), ('adrL', 'FMA15630'), ('bladder', 'FMA15900'), ('aorta', 'FMA3784'), ('ivc', 'FMA10951'), ('ureR', 'FMA15571'), ('ureL', 'FMA15572'),
          ('svR', 'FMA19387'), ('svL', 'FMA19388'), ('prostate', 'FMA9600')]
WALLS = ['FMA13295', 'FMA13377', 'FMA13378', 'FMA13336', 'FMA13337', 'FMA13892', 'FMA13893', 'FMA22344', 'FMA22345', 'FMA22348', 'FMA22349', 'FMA22342', 'FMA22343',
         'FMA22322', 'FMA22323', 'FMA16586', 'FMA16587', 'FMA16202', 'FMA10059', 'FMA10081', 'FMA13072', 'FMA13073', 'FMA13074', 'FMA13075', 'FMA13076',
         'FMA16033', 'FMA16034', 'FMA16035', 'FMA16036', 'FMA16037', 'FMA13508', 'FMA13509', 'FMA8229', 'FMA8256', 'FMA8283', 'FMA8310', 'FMA8364', 'FMA8391',
         'FMA8445', 'FMA8472', 'FMA8531', 'FMA8532', 'FMA8533', 'FMA8534', 'BP24', 'BP28', 'FMA8248', 'FMA8275', 'FMA45854', 'FMA45855', 'FMA45858', 'FMA45859',
         'FMA45856', 'FMA45857', 'FMA22324', 'FMA22325', 'FMA21930', 'FMA46443', 'FMA46444', 'FMA22340', 'FMA22341']


def vox_points(m, fill=True):
    v = m.voxelized(PIT)
    if fill:
        v = v.fill()
    return v.points


def main():
    os.makedirs(CACHE, exist_ok=True)
    om = {k: load(f) for k, f in ORGANS}
    allv = np.vstack([om[k].vertices for k in ('liver', 'spleen', 'bladder', 'colon', 'kidR', 'kidL', 'rectum')])
    lo = allv.min(0) - [40, 50, 40]; hi = allv.max(0) + [40, 40, 30]
    lo[2] = om['rectum'].vertices[:, 2].min() - 20
    shape = np.ceil((hi - lo) / PIT).astype(int) + 1
    print('grid', shape, shape.prod() / 1e6, 'M')

    def ijk(P):
        I = np.floor((P - lo) / PIT + .5).astype(int)
        ok = (I >= 0).all(1) & (I < shape).all(1)
        return I[ok]
    ORG = np.zeros(shape, np.uint8)
    for n_, (k, f) in enumerate(ORGANS, start=1):
        I = ijk(vox_points(om[k]))
        free = ORG[I[:, 0], I[:, 1], I[:, 2]] == 0
        ORG[I[free, 0], I[free, 1], I[free, 2]] = n_
        print(k, len(I))
    W = np.zeros(shape, bool)
    for f in WALLS:
        try:
            m = load(f)
        except Exception as e:
            print('missing wall', f); continue
        I = ijk(vox_points(m, fill=True))
        W[I[:, 0], I[:, 1], I[:, 2]] = True
    W &= ORG == 0
    # linea alba-র মতো ফাঁক বন্ধ: দেয়ালের voxel-এর মাঝে x-এ ৪০ মিমি, y/z-এ ২০ মিমি পর্যন্ত ফাঁক জোড়া
    def close_line(M, axis, L):
        s_ = [1, 1, 1]; s_[axis] = L; st_ = np.ones(s_, bool)
        return ndi.binary_closing(np.pad(M, L), structure=st_)[L:-L, L:-L, L:-L]
    W = (W | close_line(W, 0, 20) | close_line(W, 2, 10) | close_line(W, 1, 10)) & (ORG == 0)
    st = ndi.generate_binary_structure(3, 1)
    for r in (2, 3, 4, 5):
        Wd = ndi.binary_dilation(W, st, iterations=r) & (ORG == 0)
        free = ~Wd & (ORG == 0)
        lab, n = ndi.label(free)
        border = np.unique(np.r_[lab[0].ravel(), lab[-1].ravel(), lab[:, 0].ravel(), lab[:, -1].ravel(), lab[:, :, 0].ravel(), lab[:, :, -1].ravel()])
        inner = free & ~np.isin(lab, border[border > 0])
        l2, n2 = ndi.label(inner); sz = np.bincount(l2.ravel()); sz[0] = 0
        big = l2 == np.argmax(sz)
        print('dilate', r, 'inner L', round(inner.sum() * 8 / 1e6, 2), 'largest L', round(big.sum() * 8 / 1e6, 2))
        if big.sum() * 8 / 1e6 > .6:
            break
    # দেয়াল পর্যন্ত ফেরত বাড়ানো, organ যোগ
    free_c = big
    for _ in range(r):
        free_c = free_c | (ndi.binary_dilation(free_c, st) & ~W & (ORG == 0))
    org_in = np.zeros(ORG.max() + 1, bool)
    touch = ndi.binary_dilation(free_c, st, iterations=2)
    for k in range(1, ORG.max() + 1):
        org_in[k] = (touch & (ORG == k)).any()
    cav = free_c | ((ORG > 0) & org_in[ORG])
    print('cavity L', round(cav.sum() * 8 / 1e6, 2), 'free L', round(free_c.sum() * 8 / 1e6, 2))
    np.savez_compressed(os.path.join(CACHE, 'peri_vox.npz'), ORG=ORG, W=W, cav=cav, lo=lo, shape=shape, names=np.array([k for k, _ in ORGANS]), r=r)
    print('saved')


if __name__ == '__main__':
    main()
