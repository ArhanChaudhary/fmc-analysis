"""Writes "HTR search order and limits" (breadth vs depth, length restrictions, NISS strategy) from
../out/meta/tlimits.json (tlimits.py).  The report's notation: E = P+S+T, the extra moves added to the corner skeleton
to reach HTR; H = the moves at which HTR is reached (the moves made before a NISS counted, a skeleton's moves after its
last quarter turn not).
The page's text is kept here as it stands on the page (it was edited there by hand).  The page prints the misses (100% less the reach of the json), the median
place and, in sections 2 and 3, the HTR count as a multiple of the count within H <= G-4.  The json has more: HTRs per
DR (their median decides the rows in bold: of each kind of restriction, the one with the fewest that still reaches 95%),
the HTRs to finish for 95%, the other first passes (4, 6 and 8 per skeleton), H <= G-5, the caps on E under a tighter
H than G-1, and section 3 under H <= G-2 (`niss`; the page's is `niss_g1`, under H <= G-1).
usage: mklimits.py OUT.md"""
import sys, json
from tcommon import ORDER, BYQT, path as tpath

Lm = json.load(open(tpath('tlimits.json')))
ORDER = [k for k in ORDER if k in Lm]
MS = [m for m in (2, 3, 4) if any(k in Lm for k in BYQT[m])]
GOAL = {2: 12, 3: 13, 4: 14}
DOC = 'https://docs.google.com/document/d/13F8HonrKJyHjU9EwfiHDRyY4X77vPriYeaVSrh5guq0/edit?usp=sharing'
KS = (1, 2, 3, 5, 10)             # HTRs per skeleton in the first pass, the ones shown (the json has 1 to 6, 8 and 10)
FIRSTK = Lm[ORDER[0]]['first']
ROWS = [('len', 'Breadth first'), ('skel', 'Depth first')] + [(f'two{k}', f'Two pass, {k} per skeleton') for k in KS]
HK = ['3', '4', '5', '6']          # caps on H shown (the row with no cap on H is H+L <= G-1)
BIG = [k for k in ORDER if Lm[k]['wg'] >= 100]

def pct(x, dec=1): return f'{100 * x:.{dec}f}%'
def num(x): return '—' if x is None else (f'{x:,.0f}' if abs(x - round(x)) < 1e-9 else f'{x:,.1f}')
def who(c): return f"{c['drs']:,} DRs, {c['wg']:,} within-goal" + (' (a small sample)' if c['wg'] < 100 else '')
def span(vs, f): return f(min(vs)) if f(min(vs)) == f(max(vs)) else f'{f(min(vs))} to {f(max(vs))}'
def names(ks): return ', '.join(ks[:-1]) + (' and ' if len(ks) > 1 else '') + ks[-1]
def byqt(ks):
    """Corner cases by quarter turns, then by name, as a list with a comma before the last 'and'."""
    ks = sorted(ks, key=lambda k: (k[2], k))
    return ks[0] if len(ks) == 1 else (' and '.join(ks) if len(ks) == 2 else ', '.join(ks[:-1]) + ', and ' + ks[-1])
def p50(k, o): return Lm[k]['order'][o]['p50']
def count(e): return e['n']                                  # the HTRs of a restriction, over the corner case's DRs
def mult(k, e):
    """The HTRs of a restriction as a multiple of those within H <= G-4 (NISS after one move, any E), from the totals
    over the corner case's DRs: the median per DR is 0 at G-4 for 0c3."""
    base = count(G(k, 'none', Lm[k]['goal'] - 4))
    assert base > 0
    v = count(e) / base
    return '1x' if e is G(k, 'none', Lm[k]['goal'] - 4) else (f'{v:.1f}x' if v < 9.95 else f'{v:,.0f}x')
def G(k, h, c): return Lm[k]['grid'][f'{h}_{c}']            # H <= h ('none': no cap on H) and H+L <= c
def reaches(e): return round(100 * e['reach'], 1) >= 95.0     # misses 5% or less, as the tables print it
def missv(e):
    """The share of within-goal DRs a restriction misses, in percent: 100 less its reach, the reach rounded as it was printed."""
    return round(100 - round(100 * e['reach'], 1), 1)
def miss(e): return f'{missv(e):.1f}%'

out = []
def w(s=''): out.append(s)

# ---------------------------------------------------------------------------------------------------------------- intro
w('# HTR search order and limits')
w()
w('24 Nov 2026')
w()
w('This is an analysis of different metas for prioritizing HTRs when searching for a DR finish.')
w('The key decisions that the meta needs to make are:')
w(' - **Breadth vs depth**: how many HTRs to check on a skeleton before moving to another skeleton')
w(' - **Length restriction**: limits on the HTRs to check')
w(' - **NISS strategy**: when to use NISS')
w()
w('The analysis is based on a sample of 2,000 random DRs for each 2qt/3qt/4qt corner case. The goal is')
w('to find leave-slice in 12/13/14 for 2qt/3qt/4qt.')
w()
w('The analysis uses the following definitions:')
w(' - **G** goal total move count to leave-slice: 12, 13, or 14')
w(' - **L** length of the corner skeleton')
w(' - **E** extra moves that must be added to the corner skeleton to reach HTR')
w(' - **H** total moves to reach HTR')
w()
w(f'See [Advanced DR Bounding]({DOC}) for definition of a corner skeleton, its length, and extra moves. In that doc\'s notation, E=P+S+T')
w()
w('## Conclusions')
w()
CONC = len(out)
w()

# ---------------------------------------------------------------------------------------------------------------- section 1
w('## 1. Breadth vs Depth')
w()
w('Finishing the shortest HTR first should find a solution soonest. But that order mixes the skeletons, and by hand it is easier to go through one skeleton at a time.')
w('This section measures what that costs by comparing three strategies:')
w()
w('- **Breadth first** Strict ordering by H, mixing together all skeletons on both sides. The a-priori optimal ordering')
w('- **Depth first** Order skeletons by L, then check all of a skeleton\'s HTRs before moving to the next')
w('- **Two pass** Order skeletons by L, then check up to k HTRs per skeleton. Finish with a depth-first second pass through the skeletons')
w()
w('The HTRs found include linear in both directions, plus NISS after an initial U move.')
w()
w('For all DRs that have a within-goal solution, we compute')
w()
w('- **Median place.** How many HTRs must be checked to find the first within-goal finish, median over all DRs')
w()
r50 = {j: [p50(k, f'two{j}') / p50(k, 'len') for k in BIG] for j in KS}
# "roughly doubling the median place compared to the optimal": two passes against breadth first, in the corner cases with at least 100
# within-goal DRs.  Depth first is never ahead of the recommended first pass there (4a2 is a tie at 3 per skeleton), and behind
# the best of the two-pass orders shown in every one.
assert 1.5 < min(r50[FIRSTK]) and max(r50[FIRSTK]) < 2.5, r50[FIRSTK]
assert all(p50(k, 'skel') >= p50(k, f'two{FIRSTK}') for k in BIG), 'depth first alone is ahead of the two passes somewhere'
assert all(p50(k, 'skel') > min(p50(k, f'two{j}') for j in KS) for k in BIG), 'depth first alone matches the best two passes somewhere'
w('Across all corner cases, a two-pass strategy works best, but the depth matters. Too deep is wasteful,')
w(f'while too shallow falls back to overall depth-first. Trying {FIRSTK} HTRs per skeleton gives the best trade-off, roughly doubling the median place compared to the optimal.')
w()
for m in MS:
    w(f'### {m}qt DRs (goal {GOAL[m]})')
    w()
    for k in BYQT[m]:
        c = Lm[k]; x = c['order']
        lead = (f"**{k}** · {who(c)} · E ≤ 5, H ≤ {c['cap']} · {num(x['skel_med'])} skeletons per DR (median) · misses {miss(x)}. "
                f"Depth first puts the first solution at place {num(p50(k, 'skel'))} instead of {num(p50(k, 'len'))}. ")
        m50 = min(KS, key=lambda j: (p50(k, f'two{j}'), j))
        lead += f"Of the two-pass orders, {m50} per skeleton has the best median place ({num(p50(k, f'two{m50}'))})"
        lead += '.'
        w(lead)
        w()
        if not reaches(x):
            # the DRs out of reach have their within-goal solutions on skeletons with four more quarter turns
            lost = c['wg'] - round(x['reach'] * c['wg'])
            w(f"The analysis only extends skeletons to 2 extra qt, and {lost} of the {c['wg']} within-goal DRs "
              + ('needs' if lost == 1 else 'need') + f" more, so {miss(x)} is always missed.")
            w()
        w('| Order | Median place |')
        w('|---|---|')
        for key, name in ROWS:
            w(f"| {name} | {num(p50(k, key))} |")
        w()

# ---------------------------------------------------------------------------------------------------------------- section 2
def best(k, kind):
    """The restriction of this kind with the fewest HTRs per DR that still reaches 95% of within-goal DRs, or None."""
    g = Lm[k]['goal']
    if kind == 'H': cand = [(c, G(k, 'none', c)) for c in range(g - 4, g)]
    else: cand = [(h, G(k, h, g - 1)) for h in HK]
    cand = [x for x in cand if reaches(x[1])]
    return min(cand, key=lambda x: (x[1]['htr_med'], x[1]['n'])) if cand else None
def cap_rows(k):
    """The rows of a corner case's table: (kind, key, name, numbers); kind: 'H' (a cap on H alone), 'EH' (a cap on E, with
    H <= G-1 as everywhere)."""
    g = Lm[k]['goal']
    rows = [('H', c, f'H ≤ {c}', G(k, 'none', c)) for c in range(g - 4, g)]
    rows += [('EH', h, f'E ≤ {h}, H ≤ {g - 1}', G(k, h, g - 1)) for h in HK]
    return rows
def best_name(k, kind):
    b = best(k, kind)
    return f'H ≤ {b[0]}' if kind == 'H' else f"E ≤ {b[0]} with H ≤ {Lm[k]['goal'] - 1}"
KINDS = ('H', 'EH')
BEST = {k: {kind: best(k, kind) for kind in KINDS} for k in ORDER}

w('## 2. Length Restrictions')
w()
anyr = [Lm[k]['anyp']['htr_med'] / G(k, 'none', Lm[k]['goal'] - 1)['htr_med'] - 1 for k in BIG]
anyd = [Lm[k]['anyp']['reach'] - G(k, 'none', Lm[k]['goal'] - 1)['reach'] for k in BIG]
w('An HTR too close to the goal has a very small chance of hitting the goal. We enforce these limits always, including for the analysis in Section 1:')
w(' - **H < G** Must reach HTR with at least one move to spare')
assert max(anyd) <= 0.0101, 'more extra moves before 2qt add more than a point of reach somewhere'
w(' - **≤ 1 extra move before 2qt** Usually unnecessary because we are checking both directions')
w()
w(f'We use the k={FIRSTK}, two-pass strategy from section 1 and consider two kinds of additional restrictions')
w()
w('- **H** Cap on the total moves to reach HTR')
w('- **E, H** Cap on the extra moves to reach HTR, with H ≤ G−1')
w()
w('For each corner case, the tables below show')
w()
w('- **HTR count multiplier.** How many times as many HTRs satisfy the restriction as satisfy H ≤ G−4, which is 1x')
w('- **Misses within-goal solution.** The chance that a within-goal solution cannot be found under the restriction')
w('- **Median place.** How many HTRs must be checked to find the first within-goal finish. A dash means more than half of the within-goal solutions are missed')
w()
w('The rows in bold are, the loosest restriction that still misses 5% or less.')
w()
# the recommended pair: E <= 5 with H <= G-1
REC = {k: G(k, '5', Lm[k]['goal'] - 1) for k in ORDER}
ALLH = {k: G(k, 'none', Lm[k]['goal'] - 1) for k in ORDER}
# "trims the HTR count by up to 2x": against H <= G-1 alone
trim = [count(ALLH[k]) / count(REC[k]) for k in ORDER]
assert 1 <= min(trim) and 1.8 <= max(trim) < 2.05, trim
# "keeping misses below 5%": as printed; the corner cases over it are over it with H <= G-1 alone as well
lowr = [k for k in ORDER if missv(REC[k]) >= 5]
assert all(not reaches(ALLH[k]) for k in lowr) and not set(lowr) & set(BIG), lowr
w('Across corner cases, a combined restriction gives the best tradeoff: E ≤ 5, H ≤ G−1, which trims the HTR count')
w('by up to 2x while keeping misses below 5%' + (f' in every corner case but {byqt(lowr)}.' if lowr else '.'))
w()
w('Note that this is not the DR Bounding meta of [*DR Meta Comparison*](https://fmc.arhan.sh/skeleton-variant-meta/), because it ignores the post-HTR lower bound:')
w('that meta also requires that the lower bound on the total solution is ≤ G.')
w()
for m in MS:
    w(f'### {m}qt DRs (goal {GOAL[m]})')
    w()
    for k in BYQT[m]:
        R = Lm[k]
        bold = {(kind, BEST[k][kind][0]) for kind in BEST[k] if BEST[k][kind]}
        lead = f"**{k}** · {who(R)}. "
        parts = [f"{best_name(k, kind)} ({mult(k, BEST[k][kind][1])}" + (' the HTRs)' if i == 0 else ')') for i, kind in enumerate(kd for kd in KINDS if BEST[k][kd])]
        if parts:
            lead += 'The tightest restrictions that miss 5% or less: ' + ' and '.join(parts) + '.'
        else:
            lead += 'Every restriction misses more than 5% of the within-goal solutions here, so no row is in bold.'
        w(lead)
        w()
        w('| Restriction | HTR count multiplier | Misses within-goal solution | Median place |')
        w('|---|---|---|---|')
        for kind, key, name, e in cap_rows(k):
            cells = [name, mult(k, e), miss(e), num(e['p50'])]
            if (kind, key) in bold: cells = [f'**{x}**' for x in cells]
            w('| ' + ' | '.join(cells) + ' |')
        w()

# ---------------------------------------------------------------------------------------------------------------- section 3
NOPT = [('none', 'None'), ('n1', 'After 1 move'), ('n2', 'After 1-2 moves'), ('n3', 'After 1-3 moves')]
def N(k, o): return Lm[k]['niss_g1'][o]                     # under E <= 5 and H <= G-1, the restriction of section 2
assert all(count(N(k, 'n1')) == count(REC[k]) for k in ORDER)
w('## 3. NISS Strategy')
w()
w('The search strategy used above always uses linear search on both normal and inverse, and also checks NISS for skeletons that begin or end with a qt.')
w('This section shows the effect of different NISS strategies:')
w()
w('- **None** No NISS on any skeleton')
w('- **After 1 move** NISS only after a single qt (as in Sections 1 and 2)')
w('- **After 1-2 moves** Also NISS after `X2 U`')
w('- **After 1-3 moves** Also NISS after `U X2 U`')
w()
w('The statistics use the ordering of Section 1 and the restrictions of Section 2. ')
w('Within each skeleton, the order is: 1) after-1 NISS 2) linear 3) after-2 NISS 4) after-3 NISS ')
w()
# a NISS after 1 move against none: fewer misses and an earlier median place in every corner case
assert all(missv(N(k, 'n1')) < missv(N(k, 'none')) and N(k, 'n1')['p50'] < N(k, 'none')['p50'] for k in ORDER)
# the longer ones against it: the most the misses drop, and no change of the median place
gain = {k: round(missv(N(k, 'n1')) - missv(N(k, 'n3')), 1) for k in ORDER}
top = max(ORDER, key=lambda k: gain[k])
assert 0 < gain[top] < 1 and sorted(gain.values())[-2] < gain[top], gain
assert all(N(k, 'n1')['p50'] == N(k, 'n2')['p50'] == N(k, 'n3')['p50'] for k in ORDER)
# the corner cases still over 5% with a NISS after 1 move, and those of them a longer NISS helps
low1 = [k for k in ORDER if missv(N(k, 'n1')) >= 5]
more = [k for k in low1 if gain[k] > 0]
assert low1 == lowr and not more, (low1, lowr, more)
w('A NISS after 1 move is important: it lowers both the misses and the median place in every corner case.')
w(f'NISS after more moves adds little: the misses drop by at most {gain[top]:.1f} points ({top}) and the median place stays the same.'
  + ''.join(f" {k} misses {miss(N(k, 'n1'))} with any NISS (see Section 1)." for k in low1))
w()
w('| Corner case | NISS | HTR count multiplier | Misses within-goal solution | Median place |')
w('|---|---|---|---|---|')
for k in ORDER:
    for key, nm_ in NOPT:
        e = N(k, key)
        w(f"| {k} | {nm_} | {mult(k, e)} | {miss(e)} | {num(e['p50'])} |")

# ---------------------------------------------------------------------------------------------------------------- conclusions
conc = [f'- **Shallow first pass** Check up to {FIRSTK} HTRs on each skeleton before moving to the next one. Then make a second depth-first pass',
        '- **Both relative and absolute cap on HTR length** Restrict to E ≤ 5 and H ≤ G−1, with ≤ 1 extra move before 2qt. '
        'This is not the DR Bounding meta: it ignores the post-HTR lower bound',
        '- **NISS after a single QT is enough' + (f' for all but {byqt(more)}**' if more else '**')]
out[CONC:CONC] = conc
open(sys.argv[1], 'w').write('\n'.join(out) + '\n')
print('written', sys.argv[1], len(out), 'lines')
