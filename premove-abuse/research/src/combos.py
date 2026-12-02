#!/usr/bin/env python3
"""The long table of the real-attempt sample: one line per (scramble, linear EO E of at most 5 turns on axis b,
premove P = a quarter turn of a third axis a), i.e. every place where premove abuse can look.  The DR it targets is
on the axis c that is neither b nor a.  Built once from out/big/scr50k.rows and .tsv into out/big/combos.npz.

Columns (all small ints):
  scr       scramble index (line of eo-to-dr's out/scrambles.txt)
  b, c, a   EO axis, DR axis the premove changes (the target axis), premove axis (0 R/L, 1 U/D, 2 F/B)
  P         the inverse-side turn (P), a quarter turn of axis a (0..17); the premove in front of the scramble is P^-1
  L         |E|
  dC        EO-kept DR distance on c after S E (what the normal search found on the target axis)
  dP        EO-kept DR distance on c after P^-1 S E (what premove abuse finds)
  drmC, drmP   DRM as 10 * corners + edges (linear on c, premoved on c)
  nA        quarter turns of axis a inside E
  badP      edges bad for axis a after the premove alone (P^-1 S): the NISS EO's bad edges
  nd        fewest turns N with (P) N an EO on a (so the NISS EO has 1 + nd turns)
"""
import numpy as np
import pandas as pd
from load import *


def build():
    R = np.fromfile(os.path.join(BIG, 'scr50k.rows'), dtype=ROW)
    T = pd.read_csv(os.path.join(BIG, 'scr50k.tsv'), sep='\t')
    D = dtable()
    F = np.load(FEAT)
    drm = (F['drm_c'].astype(np.int16) * 10 + F['drm_e']).astype(np.uint8)
    ns = len(T)
    nissd = np.full((ns, 18), 99, np.uint8)
    badp = np.full((ns, 18), 99, np.uint8)
    for m in range(18):
        if m % 3 != 1:
            nissd[:, m] = T[f'{NAMES[m]}_d'].values
            badp[:, m] = T[f'{NAMES[m]}_bad'].values
    mv = R['mv'].astype(np.int16)
    q = (mv != 255) & (mv % 3 != 1)
    fax = np.array(FACE_AXIS + [9] * 50)[np.where(mv == 255, 6, mv // 3)]
    nq = np.stack([((fax == x) & q).sum(1) for x in range(3)], 1).astype(np.uint8)
    cols = {k: [] for k in ['scr', 'b', 'c', 'a', 'P', 'L', 'dC', 'dP', 'drmC', 'drmP', 'nA', 'badP', 'nd']}
    n = len(R)
    b = R['b'].astype(np.int64)
    for j in range(2):
        c = np.array([others(x)[j] for x in range(3)])[b]
        a = 3 - b - c
        lc = R['lin'][:, j]
        for k in range(4):
            P = np.array([quarters(x)[k] for x in range(3)])[a]
            pc = R['pre'][:, j, k]
            cols['scr'].append(R['scr']); cols['b'].append(b.astype(np.uint8)); cols['c'].append(c.astype(np.uint8))
            cols['a'].append(a.astype(np.uint8)); cols['P'].append(P.astype(np.uint8)); cols['L'].append(R['len'])
            cols['dC'].append(D[lc]); cols['dP'].append(D[pc])
            cols['drmC'].append(drm[lc]); cols['drmP'].append(drm[pc])
            cols['nA'].append(nq[np.arange(n), a]); cols['badP'].append(badp[R['scr'], P]); cols['nd'].append(nissd[R['scr'], P])
    out = {k: np.concatenate(v) for k, v in cols.items()}
    np.savez(os.path.join(BIG, 'combos.npz'), **out)
    print('combos', len(out['scr']))


def load(switched=None, maxL=5, nscr=None):
    """The combos as a DataFrame.  switched=True keeps the premoves of a NISS EO of at most 5 turns ((P) N, |N| <= 4)."""
    z = np.load(os.path.join(BIG, 'combos.npz'))
    m = z['L'] <= maxL
    if switched is True:
        m &= z['nd'] <= 4
    if nscr is not None:
        m &= z['scr'] < nscr
    return pd.DataFrame({k: z[k][m] for k in z.files})


if __name__ == '__main__':
    build()
