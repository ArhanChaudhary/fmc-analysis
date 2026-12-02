#!/usr/bin/env python3
"""Check patools' linear and premoved DR distances against nissy 2.0.8 (`solve drC-eoB`), on random rows.
A premoved state is written as the scramble inverse(P) S E: (P) on the inverse side is P^-1 in front of the scramble.
usage: check_nissy.py N  -> out/checks_nissy.tsv"""
import subprocess, sys, random, re
import numpy as np
from load import *

n = int(sys.argv[1]) if len(sys.argv) > 1 else 300
R = rows()
D = dtable()
rng = random.Random(2026)
out = ['kind\tscramble_index\teo\tdr_axis\tpremove\tpatools\tnissy\tsolution']
bad = 0
for t in range(n):
    r = R[rng.randrange(len(R))]
    b = int(r['b']); j = rng.randrange(2); c = others(b)[j]; a = 3 - b - c
    E = eo_moves(r); S = parse(scramble(int(r['scr'])))
    if t % 2 == 0:
        seq, kind, pre, d = S + E, 'linear', '', int(D[r['lin'][j]])
    else:
        k = rng.randrange(4); P = quarters(a)[k]
        seq, kind, pre, d = [inv_move(P)] + S + E, 'premoved', NAMES[P], int(D[r['pre'][j][k]])
    step = f'dr{AXIS[c].lower()}-eo{AXIS[b].lower()}'
    res = subprocess.run(['nissy', 'solve', step, text(seq)], capture_output=True, text=True).stdout.strip()
    m = re.search(r'\((\d+)\)\s*$', res)
    got = int(m.group(1)) if m else (0 if res == '' or 'already' in res.lower() else -1)
    bad += got != d
    out.append(f'{kind}\t{int(r["scr"])}\t{text(E)}\t{AXIS[c]}\t{pre}\t{d}\t{got}\t{res}')
open(os.path.join(OUT, 'checks_nissy.tsv'), 'w').write('\n'.join(out) + '\n')
print(f'{n} checks, {bad} disagree')
