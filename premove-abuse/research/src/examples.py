#!/usr/bin/env python3
"""The examples page's data: out/examples.json.

Switches are drawn from the graded half of the study's 50,000 uniform scrambles (odd indices), with seed 2026:
a NISS EO (P) N of 4 or 5 turns (the solver found it and switches), and between 3 and 10 linear EOs of at most
4 turns on the two other axes (a list a solver can work through).  For each: the NISS EO (nissy), its bad edges after
the premove, and for every linear EO of at most 4 turns on another axis what the normal search already showed on the
target axis (linear DR and case), the edge count after the premove by the rule e + 4 - 2b (b counted off the stickers),
the case premove abuse leaves, and the premove-abuse DR (nissy).

Every number is read twice: from the study's tables and off the stickers of is-dr-xs-worth-it's cube model (exlib.py),
and every move sequence printed is replayed there.  Part 3 draws NHIT more switches the same way among those with at least one premove-abuse DR of at most 11.
usage: examples.py [N [NHIT]]"""
import json
import random
import sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import pandas as pd
from load import *
import exlib

NSW = int(sys.argv[1]) if len(sys.argv) > 1 else 100
NHIT = int(sys.argv[2]) if len(sys.argv) > 2 else 40
D = dtable()
_F = np.load(FEAT)
F = {k: _F[k] for k in ('drm_c', 'drm_e')}  # read once: an npz is not thread-safe
R = np.fromfile(os.path.join(BIG, 'scr50k.rows'), dtype=ROW)
T = pd.read_csv(os.path.join(BIG, 'scr50k.tsv'), sep='\t')
CHECKS = {'n': 0}
# the switches of part 1 (scramble index, inverse-side turn): the Lean witness, then two from part 3
WALK = [(625, 'R'), (5033, 'L'), (9205, "B'")]


def check(cond, what):
    CHECKS['n'] += 1
    assert cond, what


def drm_code(co):
    return f"{int(F['drm_c'][co])}c{int(F['drm_e'][co])}e"


def pick(need_hit=False, skip=()):
    cand = []
    for i in range(1, 50000, 2):
        for P in range(18):
            if P % 3 == 1:
                continue
            nd = int(T.at[i, f'{NAMES[P]}_d'])
            if nd in (3, 4):
                cand.append((i, P, nd))
    rng = random.Random(2026)
    rng.shuffle(cand)
    starts = np.searchsorted(R['scr'], np.arange(50001))
    out = []
    for i, P, nd in cand:
        a = FACE_AXIS[P // 3]
        rr = R[starts[i]:starts[i + 1]]
        rr = rr[(rr['b'] != a) & (rr['len'] <= 4)]
        if (i, P) in skip:
            continue
        if need_hit:
            k = quarters(a).index(P)
            js = np.array([others(int(b)).index(3 - a - int(b)) for b in rr['b']], dtype=np.int64)
            pre = rr['pre'][np.arange(len(rr)), js, k] if len(rr) else np.zeros(0, np.int64)
            if not (1 + rr['len'].astype(np.int64) + D[pre] <= 11).any():
                continue
        if 3 <= len(rr) <= 10:
            out.append((i, P, nd, rr))
        if len(out) == NSW:
            break
    return out


def one(item):
    i, P, nd, rr = item
    a = FACE_AXIS[P // 3]
    S = scramble(i)
    Pi = NAMES[inv_move(P)]
    niss = exlib.nissy('eo' + exlib.AXN[a], f'{Pi} {S}')[0]
    check(niss[1] == nd, ('niss length', i, P, niss, nd))
    check(exlib.is_eo(exlib.state(Pi, S, niss[0]), a), 'niss eo')
    badP = exlib.bad_edges(exlib.state(Pi, S), a)
    check(badP == int(T.at[i, f'{NAMES[P]}_bad']), 'badP')
    k = quarters(a).index(P)
    eos = []
    for r in rr:
        b = int(r['b'])
        c = 3 - a - b
        j = others(b).index(c)
        E = text(eo_moves(r))
        L = int(r['len'])
        lc, pc = int(r['lin'][j]), int(r['pre'][j][k])
        s_lin = exlib.state(S, E)
        check(exlib.is_eo(s_lin, b), 'linear eo')
        s_pre = exlib.state(Pi, S, E)
        check(exlib.is_eo(s_pre, b), 'premoved eo')
        check(exlib.drm(s_lin, c) == (int(F['drm_c'][lc]), int(F['drm_e'][lc])), 'drm lin C')
        check(exlib.drm(s_pre, c) == (int(F['drm_c'][pc]), int(F['drm_e'][pc])), 'drm pre C')
        nA = sum(1 for m in eo_moves(r) if FACE_AXIS[m // 3] == a and m % 3 != 1)
        if nA == 0:
            check(exlib.drm(s_pre, c)[1] == badP, 'edge rule at a glance')
        lay = exlib.layer_bad(s_lin, c, NAMES[P][0])
        eC, eP = exlib.drm(s_lin, c)[1], exlib.drm(s_pre, c)[1]
        check(eP == eC + 4 - 2 * len(lay), ('e + 4 - 2b', i, P, E))
        e = {'eo': E, 'len': L, 'b': AXIS[b], 'c': AXIS[c], 'nA': nA,
             'linC': L + int(D[lc]), 'drmC': drm_code(lc), 'eC': eC, 'lay': lay, 'eP': eP,
             'drmP': drm_code(pc), 'pre': 1 + L + int(D[pc])}
        if e['pre'] <= 12:
            # the optimal DR that merges least into the EO (a first turn on the axis of the EO's last turn cancels)
            sols = exlib.nissy(f'dr{exlib.AXN[c]}-eo{exlib.AXN[b]}', f'{Pi} {S} {E}', 40)
            sols = [x for x in sols if x[1] == sols[0][1]]          # nissy -n lists longer ones too
            dr = max(sols, key=lambda x: len(exlib.cube.cancel(E + ' ' + x[0])))
            check(dr[1] == int(D[pc]), ('dr length', i, P, E, dr, int(D[pc])))
            check(exlib.is_dr(exlib.state(Pi, S, E, dr[0]), c), 'dr replay')
            e['dr'] = dr[0]
            line = exlib.cube.cancel(E + ' ' + dr[0])
            check(exlib.is_dr(exlib.state(Pi, S, ' '.join(line)), c), 'cancelled replay')
            e['line'] = ' '.join(line)
            e['line_len'] = 1 + len(line)
        eos.append(e)
    eos.sort(key=lambda e: (e['len'], e['b'], e['eo']))
    n = {L: sum(e['len'] == L for e in eos) for L in range(5)}
    return {'i': i, 'scramble': S, 'P': NAMES[P], 'axis': AXIS[a], 'niss': niss[0], 'nd': nd, 'badP': badP, 'eos': eos,
            'n3': n[3], 'n4': n[4], 'short': n[0] + n[1] + n[2]}


def server():
    """Daichi's line on Greek Nationals 2023 A3 (the write-up's claims table and the examples' part 4): the normal B'
    is a B in front of the inverse scramble.  The inverse EO (B U R) (D2 B') leaves 7c6e on U/D without it and 4c4e with
    it; the rule e + 4 - 2b with the blue edges; the DR after U R2 D2 B' and the whole line solves."""
    S = "R' U' F U' B' R' D' F R2 F2 D R2 D2 L2 U' L' D2 L' D L F2 R' U' F"
    Si = ' '.join(exlib.inv(m) for m in reversed(S.split()))
    inv_eo, nrm, fin = "B U R D2 B'", "B' U R2 D2 B'", "R2 U F2 L2 D"
    s_lin, s_pre = exlib.state(Si, inv_eo), exlib.state('B', Si, inv_eo)
    check(exlib.is_eo(s_lin, 0) and exlib.is_eo(s_pre, 0), 'server: R/L EO')
    lin, pre = exlib.drm(s_lin, 1), exlib.drm(s_pre, 1)
    check(lin == (7, 6) and pre == (4, 4), ('server cases', lin, pre))
    lay = exlib.layer_bad(s_lin, 1, 'B')
    check(pre[1] == lin[1] + 4 - 2 * len(lay), 'server: e + 4 - 2b')
    inv = ' '.join(exlib.inv(m) for m in reversed(inv_eo.split()))
    check(exlib.is_dr(exlib.state(inv, S, nrm), 1), 'server: DR')
    check(exlib.state(S, nrm, fin, inv) == exlib.state(''), 'server: solves')
    return {'scramble': S, 'lin': f'{lin[0]}c{lin[1]}e', 'pre': f'{pre[0]}c{pre[1]}e', 'e': lin[1], 'lay': lay, 'eP': pre[1]}


def main():
    sv = server()
    items = pick()
    hits = pick(need_hit=True, skip={(i, P) for i, P, _, _ in items})[:NHIT]
    starts = np.searchsorted(R['scr'], np.arange(50001))
    walk = []
    for i, Pn in WALK:
        P = NAMES.index(Pn)
        a = FACE_AXIS[P // 3]
        rr = R[starts[i]:starts[i + 1]]
        walk.append((i, P, int(T.at[i, f'{Pn}_d']), rr[(rr['b'] != a) & (rr['len'] <= 4)]))
    with ThreadPoolExecutor(6) as ex:
        sw = list(ex.map(one, items))
        hw = list(ex.map(one, hits))
        wk = list(ex.map(one, walk))
    out = {'switches': sw, 'hits': hw, 'walk': wk, 'server': sv, 'checks': CHECKS['n']}
    json.dump(out, open(os.path.join(OUT, 'examples.json'), 'w'), indent=1)
    print('switches', len(sw), 'checks', CHECKS['n'], 'eos', sum(len(s['eos']) for s in sw),
          'sub12', sum(e['pre'] <= 11 for s in sw for e in s['eos']))


if __name__ == '__main__':
    main()
