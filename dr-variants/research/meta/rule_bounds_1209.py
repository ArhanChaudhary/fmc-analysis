"""The bounds of Advanced DR Bounding as the doc states them on 9 Dec 2026, with the reflected slices
-> ../out/meta/rules_1209.tsv: three lines per NISS@1qt case (in the order of cases.tsv), its N with 0, 1 and 2
reflected slices (a number of them the case cannot have repeats the line before); columns simple,
corner-case-aware, comprehensive, and the shortest leave-slice finish of the case's states with that many reflected
slices minus the corner moves (the best a bound that sees the case and the reflected slices can do).  `drvar` reads
the file as it reads rules_1123.tsv (`Ctx::set_rules`); the example generator and the web app use it.

A reflected slice is a must-have pair of edges with the right H/D/V arrangement on the opposite side of the corners
(drvar's `model::slice_touch`); `drvar metarefl` (-> ../out/meta/refl_cases.tsv) gives the shortest leave-slice
finish of each case's states by which slices are reflected, with a state that has it.

Against the text of 23 Nov (rule_bounds_1123.py, rules_1123.tsv, which leaves the reflected slices out) only the
corner-case-aware table has changed.  As the doc has it now (RD stands for FD, RV for FV):

  bad slices  HH                            RD                         RV                         DD
  0           fr=0: +0                      fr=0: +0 (DD edges: +1)    fr=0: +0 (VV edges: +1)    DV: +0
              fr=1: +5                      fr=1: +3                   fr=1: +1                   VV: +1
              add +2 per reflected slice    add +2 if reflected        add +2 if reflected        DD: +2
              max +7
  1           fr=0: +3, fr=1: +5            fr=0: +3, fr=1: +4         fr=0: +3, fr=1: +2         +3
  2           +6                            +5                         +5                         +5

That table is at most the shortest finish in every cell but one: HH, no bad slice, fr=1, exactly one reflected
slice, where it gives +7 and the shortest finish is +5 (R2 U2 R2 U2 L2 U' is solved by U L2 U2 R2 U2 R2: HH corners,
RH good, FH good/reflected, fr=1).  The file has +5 there, the only value that is a floor and not under the line
"fr=1: +5"; with both slices reflected the +7 is the shortest finish.  Everything else is the table as it stands.

The simple and the comprehensive table are as on 23 Nov (taken from rules_1123.tsv).  The comprehensive table's
"add +2 per reflected slice" is over the shortest finish as written (in 14 of the 80 (case, reflected) rows with no
bad slice); here it is added only when the cs-parity is the good one for the edges (cs = 0 for H-H, D-H and V-H;
cs = 1 for D-D and V-V), and for H-H with fr=1 only for the second slice, which is a floor everywhere.

Checked here: the corner-case-aware and the comprehensive column are at most the shortest finish in every (case,
reflected slices) row, so on every HTR state."""
import pandas as pd
c = pd.read_csv('../out/meta/cases.tsv', sep='\t'); c.columns = list(c.columns[:-1]) + ['hs']
old = pd.read_csv('../out/meta/rules_1123.tsv', sep='\t', header=None, names=['simple', 'cca', 'comp', 'case_min'])
assert len(c) == len(old) == 216
c['simple'], c['cca_1123'], c['comp'], c['case_min'] = old.simple, old.cca, old.comp, old.case_min


def other_edges(kind, F, R):
    """The edges of the slice that has no must-have pair (R-D, R-V: the F slice; F-D, F-V: the R slice)."""
    return F if kind[0] == 'R' else R


def cca_doc(kind, F, R, fr, bad, n):
    """The corner-case-aware table as the doc has it on 9 Dec 2026, with n reflected slices."""
    if kind == 'H-H':
        return [min((5 if fr else 0) + 2 * n, 7), 5 if fr else 3, 6][bad]
    if kind == 'D-D':
        return {'DV': 0, 'VV': 1, 'DD': 2}[''.join(sorted(F + R))] if bad == 0 else [None, 3, 5][bad]
    cor = kind[2]
    if bad == 0:
        assert other_edges(kind, F, R) in ('H', cor)
        fr1, edge = (3, 'D') if cor == 'D' else (1, 'V')
        return (fr1 if fr else int(other_edges(kind, F, R) == edge)) + 2 * n
    if bad == 1:
        return (4 if fr else 3) if cor == 'D' else (2 if fr else 3)
    return 5


def cca(kind, F, R, fr, bad, n):
    """... as the rules file has it: the one cell where the doc's table is over the shortest finish, at +5."""
    if (kind, bad, fr, n) == ('H-H', 0, 1, 1):
        return 5
    return cca_doc(kind, F, R, fr, bad, n)


def comp(kind, F, R, cs, fr, bad, n, base):
    """The comprehensive N with n reflected slices: +2 each when the cs-parity is the good one for the edges."""
    if bad or kind == 'D-D' or n == 0:
        return base
    other = 'H' if kind == 'H-H' else other_edges(kind, F, R)
    if cs != (0 if other == 'H' else 1):
        return base
    return base + 2 * (n - 1 if kind == 'H-H' and fr else n)


r = pd.read_csv('../out/meta/refl_cases.tsv', sep='\t')
r['n'] = r.refl_F + r.refl_R
assert r.states.sum() == 663552 and r.case.nunique() == 216
# H-H corners have two must-have pairs; which of the two is the reflected one makes no difference
assert (r.groupby(['case', 'n']).min_penalty.nunique() == 1).all()
case_n = r.groupby(['case', 'n']).min_penalty.min().to_dict()       # (case, reflected) -> shortest finish - corner moves
assert all(min(case_n.get((k, n), 99) for n in range(3)) == m for k, m in zip(c.case, c.case_min))

rows, stat, over_doc, changed = [], dict(cca=[0, 0], comp=[0, 0]), set(), set()
for _, x in c.iterrows():
    last = None
    for n in range(3):
        if (x.case, n) not in case_n:
            rows.append(last)
            continue
        assert n == 0 or x.kind != 'D-D', 'D-D corners have no must-have edges'
        floor = case_n[(x.case, n)]
        v = {'cca': cca(x.kind, x.F, x.R, x.fr, x.bad, n), 'comp': comp(x.kind, x.F, x.R, x.cs, x.fr, x.bad, n, int(x.comp))}
        for name in ('cca', 'comp'):
            assert v[name] <= floor, (name, x.case, n, v[name], floor)
            stat[name][0] += 1; stat[name][1] += v[name] == floor
        if cca_doc(x.kind, x.F, x.R, x.fr, x.bad, n) > floor:
            over_doc.add((x.kind, x.bad, x.fr, n))
        if n == 0 and v['cca'] != x.cca_1123:
            kind = {'F-D': 'R-D', 'F-V': 'R-V'}.get(x.kind, x.kind)
            edges = '' if x.bad else other_edges(x.kind, x.F, x.R)
            changed.add((kind, x.bad, edges, x.fr, int(x.cca_1123), v['cca']))
        last = [int(x.simple), v['cca'], v['comp'], int(floor)]
        rows.append(last)
assert over_doc == {('H-H', 0, 1, 1)}, over_doc
assert len(rows) == 648
for name, (k, e) in stat.items():
    print(f'{name:5s} floor in {k} of {k} (case, reflected slices) rows; equal to the shortest finish in {e}')
print('the doc\'s corner-case-aware table is over the shortest finish only for', sorted(over_doc), '(kind, bad slices, fr, reflected slices): +7 against +5; the file has +5')
print('corner-case-aware, nothing reflected, against the text of 23 Nov (corners, bad slices, other edges, fr, then, now):')
for ch in sorted(changed):
    print('   ', ch)
pd.DataFrame(rows).to_csv('../out/meta/rules_1209.tsv', sep='\t', index=False, header=False)
