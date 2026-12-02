#!/usr/bin/env python3
"""Helpers for the examples: nissy 2.0.8 finds the move sequences, and every line printed is replayed on the sticker
model of is-dr-xs-worth-it (research/src/cube.py: 54 stickers, built from geometry) and checked by its stickers.

A switch (P) on axis A: the solver's cube is P^-1 S after switching (the inverse-side turn (P) is P^-1 in front of the
scramble).  A premove-abuse DR is written (P) E D: on normal, E then D, after the premove; P^-1 S E D is in DR."""
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'is-dr-xs-worth-it', 'research', 'src'))
import cube  # noqa: E402

AXF = ['RL', 'UD', 'FB']
AXN = ['rl', 'ud', 'fb']


def axis_of(colour):
    return next(a for a in range(3) if colour in AXF[a])


def colour_axis(s, i):
    return axis_of(cube.FACE_OF[s[i]])


# the 12 edge places and 8 corner places as lists of sticker places
_cub = {}
for i, (p, n) in enumerate(cube.ST):
    _cub.setdefault(p, []).append(i)
EDGES = [v for p, v in sorted(_cub.items()) if len(v) == 2]
CORNERS = [v for p, v in sorted(_cub.items()) if len(v) == 3]
FACE_AX = [axis_of(cube.FACE_OF[i]) for i in range(54)]


def good_edge(s, e, y):
    """Edge place e (two sticker places) is good for EO on axis y (the eo-to-dr / EODR rule: reference sticker on a
    face of axis PRI = U/D, or F/B when y is U/D, else on a y face)."""
    pri = 2 if y == 1 else 1
    r = next((i for i in e if FACE_AX[i] == pri), None)
    if r is None:
        r = next(i for i in e if FACE_AX[i] == y)
    o = next(i for i in e if i != r)
    cr, co = colour_axis(s, r), colour_axis(s, o)
    if pri in (cr, co):
        return cr == pri
    return cr == y


def bad_edges(s, y):
    return sum(not good_edge(s, e, y) for e in EDGES)


def is_eo(s, y):
    return bad_edges(s, y) == 0


def is_dr(s, c):
    """DR on axis c by stickers: every facelet of a c face shows a c colour, and the edges of the c slice show the
    colour of their face on the faces of the lower-numbered other axis (no flipped slice edge).  This is the coset of
    the DR group: 2187 x 2048 x 495 conditions' worth, see the write-up's appendix."""
    if any(FACE_AX[i] == c and colour_axis(s, i) != c for i in range(54)):
        return False
    b = min(x for x in range(3) if x != c)
    for e in EDGES:
        if all(FACE_AX[i] != c for i in e):
            i = next(i for i in e if FACE_AX[i] == b)
            if colour_axis(s, i) != b:
                return False
    return True


def drm(s, c):
    """(bad corners, bad edges) for DR on c of an EO-solved state: corners whose c facelet shows no c colour, and the
    c-slice pieces outside the c slice plus the other pieces inside it."""
    bc = sum(colour_axis(s, next(i for i in v if FACE_AX[i] == c)) != c for v in CORNERS)
    be = 0
    for e in EDGES:
        in_slice = all(FACE_AX[i] != c for i in e)
        piece_slice = all(colour_axis(s, i) != c for i in e)
        be += in_slice != piece_slice
    return bc, be


def layer_bad(s, c, face):
    """The edges of the premove's layer (the pieces with the colour of `face`) that are misplaced for DR on c in s: the
    b of the rule e + 4 - 2b.  Piece names U/D first, then F/B, then R/L."""
    out = []
    for e in EDGES:
        in_slice = all(FACE_AX[i] != c for i in e)
        piece_slice = all(colour_axis(s, i) != c for i in e)
        cols = [cube.FACE_OF[s[i]] for i in e]
        if in_slice != piece_slice and face in cols:
            out.append(''.join(sorted(cols, key=lambda f: [2, 0, 1][axis_of(f)])))
    return sorted(out)


def state(*seqs):
    s = cube.SOLVED
    for q in seqs:
        s = cube.do(s, q)
    return s


def inv(m):
    return m[:-1] if m.endswith("'") else (m if m.endswith('2') else m + "'")


def nissy(step, scr, n=1):
    """nissy solve STEP -n N SCRAMBLE -> list of (moves text, length)."""
    r = subprocess.run(['nissy', 'solve', step, '-n', str(n), scr], capture_output=True, text=True, check=True).stdout
    out = []
    for line in r.strip().split('\n'):
        m = re.match(r'^\s*(.*?)\s*\((\d+)\)\s*$', line)
        if m:
            out.append((m.group(1), int(m.group(2))))
    return out


if __name__ == '__main__':
    # the checks agree with nissy on random states: EO on every axis, DR on every axis after an EO
    import random
    rng = random.Random(7)
    names = [f + x for f in 'UDRLFB' for x in ('', '2', "'")]
    for t in range(60):
        scr = ' '.join(rng.choice(names) for _ in range(25))
        s = state(scr)
        for y in range(3):
            eo = nissy('eo' + AXN[y], scr)[0]
            assert bad_edges(s, y) > 0 or eo[1] == 0
            assert is_eo(state(scr, eo[0]), y), (scr, y, eo)
            for c in range(3):
                if c == y:
                    continue
                dr = nissy(f'dr{AXN[c]}-eo{AXN[y]}', scr + ' ' + eo[0])[0]
                s2 = state(scr, eo[0], dr[0])
                assert is_dr(s2, c) and drm(s2, c) == (0, 0), (scr, eo, dr)
                assert dr[1] == 0 or not is_dr(state(scr, eo[0]), c)
    print('exlib checks ok')
