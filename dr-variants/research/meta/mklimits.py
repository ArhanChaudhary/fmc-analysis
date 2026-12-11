"""Writes "HTR search order and limits" (skeleton-variant-meta/report/ORDER-AND-LIMITS.md): breadth against depth on
the skeletons, thresholds and stats of the DR Meta Comparison page (mkpage_svm.py).

The page's text is the strings TOP and NISS; this script fills in the tables and the numbers the text quotes (the
{...} of the strings).

The numbers: ../out/meta/tpass{2,3,4}.json (tpass.py: depth first and two passes, from the per-DR lines trec.py makes
out of the stored records) and, for the premove, ../out/meta/trec{2,3,4}.json (tapp_agg.py).  Depth first is the DR
Meta Comparison page's own count, which is checked here: every number of that page's rows is the same in both files.
usage: mklimits.py OUT.md"""
import sys, json
from tcommon import ORDER, BYQT, path

PAGE = './'                       # the DR Meta Comparison page, from this one
GOAL = {2: 12, 3: 13, 4: 14}
ALL = [(m, k) for m in (2, 3, 4) for k in BYQT[m]]
TP = {m: json.load(open(path(f'tpass{m}.json'))) for m in (2, 3, 4)}       # depth first and two passes
TA = {m: json.load(open(path(f'trec{m}.json'))) for m in (2, 3, 4)}        # the comparison page's numbers
P = {k: TP[m]['cases'][k]['lim'] for m, k in ALL}
A = {k: TA[m]['cases'][k]['all'] for m, k in ALL}
KS = (3, 5, 10, 20)               # HTRs per skeleton in the first pass
ROWS = [('0', 'Depth first')] + [(str(k), f'Two pass, {k} per skeleton') for k in KS]

for m in (2, 3, 4):
    assert TP[m]['spare'] == TA[m]['spare'] == 2 and TA[m]['src'] == 'trec'
    assert TP[m]['order'] == 'moves to HTR, premove before linear, most pairs'      # the order the text gives
for m, k in ALL:
    assert TP[m]['cases'][k]['wg'] == TA[m]['cases'][k]['wg'] and TP[m]['cases'][k]['drs'] == TA[m]['cases'][k]['drs'], k
    # depth first here is the comparison page's count, limit by limit
    for name in P[k]:
        a, b = P[k][name]['0'], A[k][name]
        assert abs(a['within1'] - b['within_any']['1']) < 1e-12 and a['first_med'] == b['first_wg_med'] and abs(a['miss'] - b['miss']) < 1e-12, (k, name)
        assert (a['p75'], a['p90']) == (b['any_p75'], b['any_p90']), (k, name)
    # the order changes nothing about what is found, and the two thresholds find the same
    for name in ('b1', 'app'):
        assert all(abs(P[k][name][kk]['miss'] - P[k][name]['0']['miss']) < 1e-12 for kk, _ in ROWS), (k, name)
    assert abs(P[k]['b1']['0']['miss'] - P[k]['app']['0']['miss']) < 1e-12, k

def pct(x, dec=1): return '—' if x is None or x != x else f'{100 * x:.{dec}f}%'
def med(x):
    """A median or a count: a dash when there is none, and a half shown as it is."""
    if x is None: return '—'
    x = round(x, 1)
    return f'{x:,.0f}' if x == int(x) else f'{x:,.1f}'
def span(vs):
    """Lowest to highest of the values there are, as the text writes a range."""
    vs = [v for v in vs if v is not None]
    return med(min(vs)) if min(vs) == max(vs) else f'{med(min(vs))}-{med(max(vs))}'

out = []
def w(s=''): out.append(s)
def text(block, **fill):
    """A piece of the page's own text, with its {...} filled in."""
    for a, b in fill.items():
        assert '{' + a + '}' in block, a
        block = block.replace('{' + a + '}', b)
    assert '{' not in block, block
    for line in block.split('\n'): w(line)

# ------------------------------------------------------------------------------------------------------- the page's text
TOP = r'''# HTR search order and limits

11 Dec 2026

## Overview

This study looks at how many HTRs to check on a skeleton before moving to another skeleton.
It uses the sample, the skeletons and the two metas of [DR Meta Comparison]({PAGE}): a random sample of 2qt/3qt/4qt DRs, 2,000 of each, a goal move count **G** of
12/13/14, and corner skeletons checked in order of their shortest HTR.

Two orders are compared:
- **Depth first** Check all of a skeleton's HTRs within the threshold, then move to the next skeleton. This is the order used in DR Meta Comparison
- **Two pass** Check up to k HTRs on each skeleton, then go through the skeletons a second time for the HTRs that are left

On a skeleton, HTRs are checked shortest first. Among HTRs of the same length, those after a (U) pre-move come before the others, then those with more pairs.

Each order is shown for two thresholds:
- **Baseline** HTR in ≤ G-1
- **DR Bounding** HTR in ≤ G-1, and the corner-case-aware lower bound on the total solution is ≤ G

The order does not change which solutions can be found, and these two thresholds find the same ones. The chance of missing a within-goal solution
is the one given in DR Meta Comparison for each corner case.

## Conclusions

- **Depth first checks the fewest skeletons.** With DR Bounding it finds 75% of the within-goal solutions within {D75} skeletons and 90% within {D90}, with {DN1} HTRs on the first skeleton
- **A shallow first pass takes more skeletons.** With DR Bounding and 10 HTRs per skeleton, 75% takes {T75} skeletons and 90% takes {T90}
- **DR Bounding helps the first pass.** With 5 HTRs per skeleton, 75% takes {A75} skeletons with DR Bounding and {B75} with the Baseline
- **The (U) pre-move finds solutions that are otherwise missed.** Without it, the chance of missing a within-goal solution is {NOPRE}, with it {PRE}

## Breadth vs depth

The tables show:

- **Threshold.** The Baseline with HTR ≤ G-1, or the DR Bounding meta
- **Order.** Depth first, or two pass with up to k HTRs per skeleton in the first pass
- **Within-goal on first skeleton.** The chance that an existing within-goal solution is found on the first skeleton, among the HTRs checked there in the first pass
- **HTRs on first skeleton.** The median number of HTRs checked on the first skeleton in the first pass
- **Skeletons checked for 75% or 90%.** How many skeletons it takes to have a 75% or 90% chance of finding a within-goal solution. Each skeleton returned to in the second pass counts as one more skeleton. A skeleton with no HTRs left is not returned to
'''
NISS = r'''## NISS

Both metas apply (U) as a pre-move when a skeleton ends with a quarter turn. This table shows the DR Bounding meta, depth first, with and without the pre-move.
'''

# ------------------------------------------------------------------------------------------------------- the top
assert [GOAL[m] for m in (2, 3, 4)] == [12, 13, 14]
dr = lambda k, kk: P[k]['app'][kk]
text(TOP, PAGE=PAGE,
     D75=span([dr(k, '0')['p75'] for k in ORDER]), D90=span([dr(k, '0')['p90'] for k in ORDER]), DN1=span([dr(k, '0')['first_med'] for k in ORDER]),
     T75=span([dr(k, '10')['p75'] for k in ORDER]), T90=span([dr(k, '10')['p90'] for k in ORDER]),
     A75=span([dr(k, '5')['p75'] for k in ORDER]), B75=span([P[k]['b1']['5']['p75'] for k in ORDER]),
     NOPRE=f"{pct(min(A[k]['nopass']['miss'] for k in ORDER))} to {pct(max(A[k]['nopass']['miss'] for k in ORDER))}",
     PRE=f"{pct(min(A[k]['app']['miss'] for k in ORDER))} to {pct(max(A[k]['app']['miss'] for k in ORDER))}")
# "90% within ...": the corner cases where 90% of the within-goal solutions are never found have no number
assert all((dr(k, '0')['p90'] is None) == (dr(k, '10')['p90'] is None) == (dr(k, '0')['miss'] > 0.1) for k in ORDER)

# ------------------------------------------------------------------------------------------------------- breadth vs depth
for m in (2, 3, 4):
    g = GOAL[m]
    w(f'### {m}qt DRs (goal {g})')
    w()
    for k in BYQT[m]:
        w(f'#### {k}')
        w()
        w('| Threshold | Order | Within-goal on first skeleton | HTRs on first skeleton | Skeletons checked for 75% | Skeletons checked for 90% |')
        w('|---|---|---|---|---|---|')
        for name, label in (('b1', f'Baseline, HTR ≤ {g - 1}'), ('app', '**DR Bounding**')):
            for kk, order in ROWS:
                v = P[k][name][kk]
                w(f"| {label} | {order} | {pct(v['within1'])} | {med(v['first_med'])} | {med(v['p75'])} | {med(v['p90'])} |")
        w()

# ------------------------------------------------------------------------------------------------------- the premove
# the solver with and without its premove pass (the same skeletons, the same order), every skeleton in full
text(NISS)
w('| Corner case | Pre-move | Within-goal on first skeleton | HTRs on first skeleton | Misses within-goal solution | Skeletons checked for 75% | Skeletons checked for 90% |')
w('|---|---|---|---|---|---|---|')
for k in ORDER:
    for name, label in (('nopass', 'None'), ('app', '(U)')):
        v = A[k][name]
        w(f"| {k} | {label} | {pct(v['within_any']['1'])} | {med(v['first_wg_med'])} | {pct(v['miss'])} | {med(v['any_p75'])} | {med(v['any_p90'])} |")

while out and out[-1] == '': out.pop()
open(sys.argv[1], 'w').write('\n'.join(out) + '\n')
print('written', sys.argv[1], len(out), 'lines')
