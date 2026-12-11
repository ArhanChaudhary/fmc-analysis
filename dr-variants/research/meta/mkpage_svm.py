"""Writes the skeleton/variant meta page (skeleton-variant-meta/report/WRITEUP.md).

The page's text is written by hand and is kept here as it stands on the page (edited there on 10 Dec 2026): the strings
TOP, MISSES and BOUNDS.  A rebuild writes them out again, so a change made on the page has to be made here too, or it
is lost.  This script fills in the tables and the numbers the text quotes (the {...} of the strings).

The numbers are what the solver app (skeleton-variant-meta/examples/annotate.py) does on every DR of the sample with
its default options, on every skeleton of its list where it stops at 8: ../out/meta/trec{2,3,4}.json (trec.py and
tapp_agg.py, from the stored records).  They are checked here against the app's own run over the sample
(tapp{2,3,4}.json, and tcmp{2,3,4}.json, the two DR by DR) and against tfinal{2,3,4}.json (the sample, and what a
missed DR needs).
usage: mkpage_svm.py OUT.md"""
import sys, json
from tcommon import ORDER, BYQT, path

DOC = 'https://docs.google.com/document/d/13F8HonrKJyHjU9EwfiHDRyY4X77vPriYeaVSrh5guq0'
APP_LINK = 'app/'
GOAL = {2: 12, 3: 13, 4: 14}
ALL = [(m, k) for m in (2, 3, 4) for k in BYQT[m]]
J = {m: json.load(open(path(f'tfinal{m}.json'))) for m in (2, 3, 4)}
TA = {m: json.load(open(path(f'trec{m}.json'))) for m in (2, 3, 4)}       # the app's rules on the stored records
TC = {m: json.load(open(path(f'tcmp{m}.json'))) for m in (2, 3, 4)}       # the records against the app's run, DR by DR
TAPP = {m: json.load(open(path(f'tapp{m}.json'))) for m in (2, 3, 4)}     # the app's run
C = {k: J[m]['cases'][k] for m, k in ALL}
AP = {k: TA[m]['cases'][k] for m, k in ALL}
RUN = {k: TAPP[m]['cases'][k] for m, k in ALL}
# per limit, over every skeleton of the solver's list with 2 or more spare moves: app = the solver (the corner-case-aware
# bound, HTR <= G-1), b1..b4 = no bound and HTR <= G-1..G-4, simple / comp = the solver with the doc's other two bounds
LIM = {k: AP[k]['all'] for _, k in ALL}
SHOWN = ('b4', 'b3', 'b2', 'b1', 'app', 'simple', 'comp')
HPS = 'first_wg_med'            # HTRs on the first skeleton: median over the within-goal DRs

for m in (2, 3, 4):
    assert TA[m]['src'] == 'trec' and not TA[m]['errors'] and (TA[m]['k'], TA[m]['spare']) == (8, 2)
    # the records against the solver app's own run, DR by DR (tcmp.py): the whole sample, the same skeletons in the same
    # order, no HTR on another skeleton than in the app, and what the page counts is the same on every DR under every limit
    x = TC[m]
    assert x['both'] == TA[m]['drs'] == TAPP[m]['drs'], ('the solver was not run on the whole sample', m)
    assert x['list'] == x['order'] == x['moved'] == x['rec_more'] == x['elsewhere'] == x['other'] == 0, ('the records and the app', m, x)
    assert all(n in x['first'] and n in x['on1'] for n in SHOWN) and 'app, own quarter turns' in x['first'], 'tcmp.py: a limit of the page is not compared'
    assert not any(x['first'].values()) and not any(x['on1'].values()), ('the records and the app: what the page counts', m, x)
    # the app's run itself: its tally is what the solver prints (last line, HTR count) on every DR
    ck = TAPP[m]['check']
    assert not TAPP[m]['errors'] and ck['list'] == ck['found'] == ck['first'] == ck['htrs'] == ck['n'] == TAPP[m]['drs'], ('the tally of the run and the solver differ', ck)
for m, k in ALL:
    assert AP[k]['drs'] == C[k]['drs'] and AP[k]['wg'] == C[k]['wg'], ('the sample', k)
    # every number of the tables is the same from the app's run as from the records
    for name in SHOWN:
        a, b = LIM[k][name], RUN[k]['all'][name]
        assert all(a[f] == b[f] for f in ('any_p75', 'any_p90', HPS, 'miss', 'found', 'wg')) and a['within_any'] == b['within_any'], (k, name)
    assert AP[k]['opts_all']['no_ext']['found'] == RUN[k]['opts_all']['no_ext']['found'], k
    # the corner-case-aware bound is a lower bound: it takes no within-goal finish away, so what is found and where stay
    v = AP[k]['versus_all']['bound']
    assert v['lost'] == 0 and v['gained'] == 0 and LIM[k]['app']['within_any'] == LIM[k]['b1']['within_any'], k
    assert (LIM[k]['app']['any_p75'], LIM[k]['app']['any_p90']) == (LIM[k]['b1']['any_p75'], LIM[k]['b1']['any_p90']), k
    # what a missed DR needs.  From the records: a skeleton the solver skips (fewer than 2 spare moves; three quarter turns
    # in a row), a second move before 2qt (the records hold a within-goal solution, none with P <= 1), four more quarter
    # turns (the records hold none).  The run only knows the first two; tfinal.py filed the other two on its own.
    y, r, old = LIM[k]['app']['why'], RUN[k]['all']['app']['why'], C[k]['miss']['counts']
    assert set(y) <= {'spare', 'run3', 'p2', 'outside'} and sum(y.values()) == LIM[k]['app']['wg'] - LIM[k]['app']['found'], (k, y)
    assert y.get('p2', 0) + y.get('outside', 0) == r.get('none', 0) and all(y.get(f, 0) == r.get(f, 0) for f in ('spare', 'run3')), (k, y, r)
    assert y.get('p2', 0) == old.get('P', 0) and y.get('outside', 0) == old['outside'], (k, y, old)

def pct(x, dec=1): return '—' if x is None or x != x else f'{100 * x:.{dec}f}%'
def med(x):
    """A median or a count: a dash when there is none, and a half shown as it is."""
    if x is None: return '—'
    x = round(x, 1)
    return f'{x:,.0f}' if x == int(x) else f'{x:,.1f}'
def fac(v):
    """A factor: one decimal below 3 (2 for 2.0), none from there on."""
    return f'{v:.0f}' if v >= 2.95 or round(v, 1) == round(v) else f'{v:.1f}'
def span(vals, f=fac):
    """The range of the values there are, as "a-b" (or "a" when they are all the same)."""
    vals = [v for v in vals if v is not None]
    lo, hi = f(min(vals)), f(max(vals))
    return lo if lo == hi else f'{lo}-{hi}'
def over(a, b): return None if a is None or not b else a / b
def who(c): return f"{c['drs']:,} DRs, {c['wg']:,} within-goal" + (' (a small sample)' if c['wg'] < 100 else '')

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
# down to the per-case tables; only the rows of the within-goal table are read from the data
TOP = r'''# The skeleton/variant meta

9 Dec 2026

This study compares the suggested meta for finding DR finishes from [*Advanced DR Bounding*]({DOC}) to a 
standard approach based on absolute moves to HTR.

We start with a goal move count **G**, which is 12/13/14 for 2qt/3qt/4qt skeletons.

Both metas have the same basic structure:
- Check corner skeletons in order of their shortest HTR
  - Include skeletons with up to 2 extra qt
  - Skip skeletons of length ≥ G-1
- For each skeleton, check all HTRs with move counts within some threshold
- If a skeleton ends with a quarter turn, also try applying (U) as a pre-move
- Repeat on inverse

Both metas discard HTRs using > 1 extra move in the approach to 2qt. Because we are checking both directions,
this does not significantly raise the chance of missing a within-goal solution, but significantly
reduces the number of HTRs to check.

The difference between the metas is how the threshold is defined. The **Baseline** uses a fixed move-count threshold
between G-4 and G-1. Using G-4 implies an 8/9/10-move HTR for 2qt/3qt/4qt. Higher thresholds
decrease the chance of missing a within-goal solution, but increase the number of 
HTRs that must be checked. 
 
## The DR Bounding suggested meta

The meta suggested in [*Advanced DR Bounding*]({DOC}) is based on the extra moves used on top of a corner skeleton. 
It enforces moves to HTR ≤ G-1, but also requires that the lower bound on the total solution (given by DR Bounding)
is ≤ G, using the "corner-case-aware" estimate defined in the doc.

The DR Bounding suggested meta is implemented in the [Annotated DR Solver]({APP})

### Skeleton definition 

A skeleton is any algorithm that solves corners, modulo corner swaps and rotations. It will have

 - Before the first quarter turn:
   - nothing, X2, U2 X2, or X2 U2 Y2
  - Between each quarter turn:
    - nothing, X2, or X2 U2 Y2
  - After the final quarter turn:
    - nothing, X2, X2 U2, or X2 U2 Y2

Examples:
- `U R2 F2 U` is a 3-move skeleton (`U F2 U'`) with one extra move
- `U R2 U R2 F2 R2` is a 3-move skeleton (`U R2 U`), with three extra moves
- `L2 U B2 U' F2 D' F2 B2 U F2` is an 8-move skeleton (`L2 U B2 U' F2 D' D B2`) with two extra moves


### Prior chance of within-goal finish

These stats are based on a random sample of 2qt/3qt/4qt DRs, 2,000 of each. This table gives the chance that 
a corner case has a within-goal solution at all. Of course, it is easy to adjust the goal depending on the situation. 

| Corner case | Within-goal DRs | DRs in the sample |
|---|---|---|
{PRIOR_ROWS}

## Comparison stats

Below are stats on how many skeletons must be checked to find a within-goal solution, if possible.

- **Threshold.** The standard meta with different HTR move-count thresholds, or the DR Bounding meta
- **Within-goal on first skeleton.** For DRs with a within-goal solution, the chance that it can be found on the first skeleton (the one with the shortest HTR)
- **HTRs on first skeleton.** The median number of HTRs that the first skeleton has within the threshold
- **Misses a within-goal solution.** The chance that a within-goal solution does not pass the threshold
- **Skeletons checked for 75% and for 90%.** How many skeletons it takes, in order of their shortest HTR, to have a 75%/90% chance of finding a within-goal solution, assuming one exists
'''
MISSES = r'''### Where the misses come from

Here we show the reason why the suggested meta misses an existing within-bound solution. We include the effect
of not checking skeletons with two additional qt, even though the metas allow them
'''
BOUNDS = r'''### Varying the lower-bound rules

[*Advanced DR Bounding*]({DOC}) doc 
defines three estimates for the lower bound: simple, corner-case-aware, and comprehensive. We have chosen
the middle one. Simple prunes the HTRs by a factor of {SIMPLE}x over the baseline, corner-case-aware by {CCA}x over simple,
and comprehensive by {COMP}x over corner-case-aware, each at the cost of more complicated recognition.
'''

# ------------------------------------------------------------------------------------------------------- the top
assert [GOAL[m] for m in (2, 3, 4)] == [12, 13, 14]         # the goals the text names, and its thresholds from G-4 on
assert (TA[2]['k'], TA[2]['spare']) == (8, 2)               # "Skip skeletons of length >= G-1": the solver's 2 spare moves
text(TOP, DOC=DOC, APP=APP_LINK, PRIOR_ROWS='\n'.join(f"| {k} | {pct(C[k]['wg'] / C[k]['drs'])} | {C[k]['drs']:,} |" for k in ORDER))

# ------------------------------------------------------------------------------------------------------- comparison stats
for m in (2, 3, 4):
    g = GOAL[m]
    w(f'### {m}qt DRs (goal {g})')
    w()
    for k in BYQT[m]:
        c = C[k]; x = LIM[k]; b0, b1 = x['b1'], x['app']; ls = AP[k]['list']
        r = over(b0[HPS], b1[HPS])
        w(f"**{k}** · {who(c)} · {med(ls['spare_med'])} skeleton{'' if ls['spare_med'] == 1 else 's'} with 2 or more spare moves per DR (median). "
          + (f"The bound leaves {r:.0f}× fewer HTRs on skeleton #1 than the baseline with the same cap, and finds the same on the same skeletons." if r else
             'The bound finds the same on the same skeletons as the baseline with the same cap.'))
        w()
        w('| Threshold | Within-goal on first skeleton | HTRs on first skeleton | Misses within-goal solution | Skeletons checked for 75% | Skeletons checked for 90% |')
        w('|---|---|---|---|---|---|')
        for d in (4, 3, 2, 1):
            v = x[f'b{d}']
            w(f"| Baseline, HTR ≤ {g - d} | {pct(v['within_any']['1'])} | {med(v[HPS])} | {pct(v['miss'])} | {med(v['any_p75'])} | {med(v['any_p90'])} |")
        w(f"| **DR Bounding** | {pct(b1['within_any']['1'])} | {med(b1[HPS])} | {pct(b1['miss'])} | {med(b1['any_p75'])} | {med(b1['any_p90'])} |")
        w()

# ------------------------------------------------------------------------------------------------------- where the misses come from
# Shares of the within-goal DRs.  "Needs two extra qt": found, but on no skeleton with the DR's own quarter turns.
# The columns after "Missed": what a missed DR needs (checked above against the run and against tfinal.py).
text(MISSES)
w('| Corner case | Needs two extra qt | Missed | Needs a second pre-2qt move | Needs four extra qt | Needs a skeleton of length ≥ G-1 |')
w('|---|---|---|---|---|---|')
run3 = []
for k in ORDER:
    x = LIM[k]['app']; n = max(x['wg'], 1); y = x['why']
    two = x['found'] - AP[k]['opts_all']['no_ext']['found']
    assert two >= 0
    if y.get('run3'): run3.append((k, y['run3']))
    w(f"| {k} | {pct(two / n)} | {pct(x['miss'])} | {pct(y.get('p2', 0) / n)} | {pct(y.get('outside', 0) / n)} | {pct(y.get('spare', 0) / n)} |")
w()
w('Cells are shares of the within-goal DRs. The DRs of the first column are found, but only on a skeleton with two extra qt. '
  'The three columns after Missed add up to it, up to rounding'
  + (', except for ' + ', '.join(f"{'one' if n == 1 else n} {k} DR{'s' if n != 1 else ''}" for k, n in run3)
     + f" that need{'s' if sum(n for _, n in run3) == 1 else ''} a skeleton with three quarter turns in a row, which the solver skips as well." if run3 else '.'))
w()

# ------------------------------------------------------------------------------------------------------- varying the lower-bound rules
# the three bounds of the doc in the solver's place, HTR <= G-1 each: the HTRs they leave on the first skeleton
f1 = [over(LIM[k]['b1'][HPS], LIM[k]['simple'][HPS]) for _, k in ALL]
f2 = [over(LIM[k]['simple'][HPS], LIM[k]['app'][HPS]) for _, k in ALL]
f3 = [over(LIM[k]['app'][HPS], LIM[k]['comp'][HPS]) for _, k in ALL]
assert None not in f1 + f2 + f3
text(BOUNDS, DOC=DOC, SIMPLE=span(f1), CCA=span(f2), COMP=span(f3))
for m in (2, 3, 4):
    w(f'#### {m}qt DRs (goal {GOAL[m]})')
    w()
    for k in BYQT[m]:
        x = LIM[k]
        w(f"**{k}** · {who(C[k])}. Corner-case-aware leaves {fac(x['simple'][HPS] / x['app'][HPS])}× fewer HTRs on the first skeleton than simple, "
          f"and comprehensive {fac(x['app'][HPS] / x['comp'][HPS])}× fewer again.")
        w()
        w('| Bound | HTRs on first skeleton | Chance of missing a within-goal finish |')
        w('|---|---|---|')
        for name, label in (('simple', 'Simple'), ('app', '**Corner-case-aware**'), ('comp', 'Comprehensive')):
            w(f"| {label} | {med(x[name][HPS])} | {pct(x[name]['miss'])} |")
        w()

while out and out[-1] == '': out.pop()
open(sys.argv[1], 'w').write('\n'.join(out) + '\n')
print('written', sys.argv[1], len(out), 'lines')
