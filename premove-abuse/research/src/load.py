#!/usr/bin/env python3
"""Loaders for patools' outputs and the shared tables.

Rows (out/big/scr50k.rows, see patools/src/scr.rs): one per (scramble, linear EO of at most 5 turns on axis b).
For each of the two other axes c (in increasing order) the linear coset and, for the four quarter turns of the third
axis a = 3 - b - c, the premoved coset.  A coset is co * 495 + sl in the view with c on U/D and b on F/B, so eo-to-dr's
EO-kept DR table and eo-switch's per-case features read it directly.

Axes 0 R/L, 1 U/D, 2 F/B; faces U D R L F B; turn = 3 * face + (quarter turns - 1)."""
import os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'out')
BIG = os.path.join(OUT, 'big')
ROOT = os.path.join(HERE, '..', '..', '..')          # the repository: the other studies' outputs used here
SCRAMBLES = os.path.join(ROOT, 'eo-to-dr', 'research', 'out', 'scrambles.txt')
EO0 = os.path.join(ROOT, 'eo-to-dr', 'research', 'out', 'big', 'eo-fb_dr_eo0.u8')
FEAT = os.path.join(ROOT, 'eo-switch', 'research', 'out', 'big', 'feat.npz')
AXIS = ['RL', 'UD', 'FB']
NAMES = ["U", "U2", "U'", "D", "D2", "D'", "R", "R2", "R'", "L", "L2", "L'", "F", "F2", "F'", "B", "B2", "B'"]
FACE_AXIS = [1, 1, 0, 0, 2, 2]
ROW = np.dtype([('scr', '<u4'), ('b', 'u1'), ('len', 'u1'), ('mv', 'u1', 5), ('pad', 'u1'),
                ('lin', '<u4', 2), ('pre', '<u4', (2, 4))])
assert ROW.itemsize == 52


def quarters(a):
    f = [x for x in range(6) if FACE_AXIS[x] == a]
    return [3 * f[0], 3 * f[0] + 2, 3 * f[1], 3 * f[1] + 2]


def inv_move(m):
    return 3 * (m // 3) + 2 - m % 3


def text(seq):
    return ' '.join(NAMES[m] for m in seq)


def parse(s):
    return [NAMES.index(t) for t in s.split()]


def others(b):
    return [c for c in range(3) if c != b]


def rows(path=os.path.join(BIG, 'scr50k.rows')):
    return np.memmap(path, dtype=ROW, mode='r')


def eo_moves(r):
    return [int(m) for m in r['mv'][:int(r['len'])]]


def dtable():
    return np.fromfile(EO0, dtype=np.uint8)


_scr = None


def scramble(i):
    global _scr
    if _scr is None:
        _scr = open(SCRAMBLES).read().split('\n')
    return _scr[i]
