#!/usr/bin/env python3
"""Writes web/finish.js: the average optimal finish of every subset and bad-edge count the page groups cases by.

The average optimal finish of a group is the mean, over all its DR states each counted once, of the fewest DR moves
(U D R2 L2 F2 B2) from the DR to solved. It comes from the census of every DR state made for "Judging a DR by hand"
(../judging-a-dr/research/out/census.csv: one row per subset and optimal finish length, among other things), the same
numbers as that page's Appendix A. Its subset labels are the page's (checked case by case on every DR-move generator),
except that it keeps 4a3 and 4b3 (and 4a4 and 4b4) in one row each, 4c3 (4c4), with an `ab` column telling them
apart. Each is the other's inverse, so both halves have the same average (asserted below).

Each group also gets its rank, lowest average first, by the exact average (so two averages that print the same to two
decimals can rank apart). The 4a/4b twins (4a3 0e and 4b3 0e, ...) count as one case for this: they share a rank and
the next rank does not skip, so the ranks run from 1 to 48, one per subset of that study. They are the only groups with
the same exact average (asserted below).

usage: ./finish_averages.py   (from htr-cases/)"""
import csv, collections, os
from fractions import Fraction

here = os.path.dirname(os.path.abspath(__file__))
census = os.path.join(here, '..', 'judging-a-dr', 'research', 'out', 'census.csv')
n = collections.Counter()
s = collections.Counter()
for r in csv.DictReader(open(census)):
    corners, edges = r['subset'].split()
    if corners.startswith('4c'):
        corners = '4' + r['ab'] + corners[2:]
    key = f'{corners} {edges}'
    n[key] += int(r['count'])
    s[key] += int(r['depth']) * int(r['count'])
assert sum(n.values()) == 19_508_428_800 and len(n) == 54
avg = {k: Fraction(s[k], n[k]) for k in n}
for q in '34':
    for e in '024':
        assert avg[f'4a{q} {e}e'] == avg[f'4b{q} {e}e'], (q, e)

values = sorted(set(avg.values()))
assert len(values) == 48   # only the 4a/4b twins share an exact average
rank = {k: 1 + values.index(avg[k]) for k in avg}   # 1 = lowest average; twins share a rank, none skipped
order = lambda k: (k[0], k[1], int(k[2]), int(k.split()[1][:-1]))
lines = ',\n'.join(f"  '{k}': {{ avg: {float(avg[k]):.2f}, rank: {rank[k]} }}" for k in sorted(avg, key=order))
out = os.path.join(here, 'web', 'finish.js')
with open(out, 'w') as f:
    f.write(
        '// The average optimal finish of each subset and bad-edge count: the mean, over all its DR states each counted\n'
        '// once, of the fewest DR moves (U D R2 L2 F2 B2) from the DR to solved. Written by ../finish_averages.py from the\n'
        '// census of every DR state made for "Judging a DR by hand" (its Appendix A). rank: its place, lowest average\n'
        '// first, by the exact average; the 4a/4b twins count as one case and share a rank, so the ranks run from 1 to\n'
        '// RANKS, one per subset of that study. Do not edit by hand.\n'
        f'export const RANKS = {len(values)};\n'
        f'export const FINISH = {{\n{lines},\n}};\n')
print(f'wrote {out}: {len(avg)} groups')
