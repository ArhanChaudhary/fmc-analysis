#!/usr/bin/env python3
"""Writes web/finish.js: the average optimal finish of every subset and bad-edge count the page groups cases by.

The average optimal finish of a group is the mean, over all its DR states each counted once, of the fewest DR moves
(U D R2 L2 F2 B2) from the DR to solved. It comes from the census of every DR state made for "Judging a DR by hand"
(../judging-a-dr/research/out/census.csv: one row per subset and optimal finish length, among other things), the same
numbers as that page's Appendix A. Its subset labels are the page's (checked case by case on every DR-move generator),
except that it keeps 4a3 and 4b3 (and 4a4 and 4b4) in one row each, 4c3 (4c4), with an `ab` column telling them
apart. Each is the other's inverse, so both halves have the same average (asserted below).

usage: ./finish_averages.py   (from htr-cases/)"""
import csv, collections, os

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
avg = {k: s[k] / n[k] for k in n}
for q in '34':
    for e in '024':
        assert avg[f'4a{q} {e}e'] == avg[f'4b{q} {e}e'], (q, e)

order = lambda k: (k[0], k[1], int(k[2]), int(k.split()[1][:-1]))
lines = ',\n'.join(f"  '{k}': {avg[k]:.2f}" for k in sorted(avg, key=order))
out = os.path.join(here, 'web', 'finish.js')
with open(out, 'w') as f:
    f.write(
        '// The average optimal finish of each subset and bad-edge count: the mean, over all its DR states each counted\n'
        '// once, of the fewest DR moves (U D R2 L2 F2 B2) from the DR to solved. Written by ../finish_averages.py from the\n'
        '// census of every DR state made for "Judging a DR by hand" (its Appendix A). Do not edit by hand.\n'
        f'export const FINISH = {{\n{lines},\n}};\n')
print(f'wrote {out}: {len(avg)} groups')
