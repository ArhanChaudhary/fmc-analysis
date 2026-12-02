#!/usr/bin/env python3
"""Every number of the write-up: out/results.json.

Populations
  exact     every EO-solved state with each premove (R), (R'), (L), (L') (EO on F/B, DR on U/D): 918,540 corner pairs
            x 83,160 edge placements, all equally likely (patools pairs / joint), and the 1,082,565 cases of eo-to-dr's
            table.  This is the state after a random scramble and any fixed EO.
  real      eo-to-dr's 50,000 uniformly random scrambles: every linear EO of at most 5 turns on every axis, every quarter
            turn as the premove (combos.py).  A *switch* is a scramble and an inverse-side quarter turn (P) that starts a
            NISS EO (P) N with |N| <= 4.  Premove abuse on it checks the linear EOs on the two other axes, each for DR on
            its target axis (the axis that is neither the EO's nor P's).
A DR's length is counted from the scramble: 1 (the premove) + |E| + the EO-kept DR after it.  Sub-12 = at most 11.
Error bars are 1.96 standard errors with the scrambles as clusters (the EOs and switches of one scramble are not
independent).  The count rule is fitted on the even-numbered scrambles and graded on the odd ones.
"""
import json
import subprocess
from math import comb
import numpy as np
import pandas as pd
from load import *
import combos

PATOOLS = os.path.join(HERE, '..', 'patools', 'target', 'release', 'patools')
RES = {}
F = np.load(FEAT)
D = dtable()
EDGES = F['drm_e'].astype(np.uint8)


def rate(y, cl):
    """Mean of a 0/1 array and its 95% half-width, clustered by cl."""
    y = np.asarray(y, dtype=np.float64)
    if len(y) == 0:
        return [None, None, 0]
    p = y.mean()
    s = pd.DataFrame({'y': y, 'c': np.asarray(cl)}).groupby('c').y.agg(['sum', 'size'])
    r = s['sum'].values - p * s['size'].values
    C = len(s)
    var = (r ** 2).sum() / len(y) ** 2 * C / max(C - 1, 1)
    return [float(p), float(1.96 * np.sqrt(var)), int(len(y))]


def mean_ci(v, cl):
    """Mean of a number per row and its 95% half-width, clustered by cl."""
    v = np.asarray(v, dtype=np.float64)
    m = v.mean()
    s = pd.DataFrame({'v': v - m, 'c': np.asarray(cl)}).groupby('c').v.sum()
    C = len(s)
    return [float(m), float(1.96 * np.sqrt((s.values ** 2).sum() * C / max(C - 1, 1)) / len(v)), int(len(v))]


def joint(name, lin, nc, pre, nd, k=0):
    """Exact joint histogram of (linear category, premoved category) through patools joint, premove k of (R) (R') (L) (L')."""
    d = os.path.join(BIG, 'jt')
    os.makedirs(d, exist_ok=True)
    spec = [f'premove {k}', 'fc - 1', 'fe - 1']
    pl = os.path.join(d, f'{name}_lin.u8'); lin.astype(np.uint8).tofile(pl); spec.append(f'lin {pl} {nc}')
    pp = os.path.join(d, f'{name}_pre.u8'); pre.astype(np.uint8).tofile(pp); spec.append(f'pre {pp} {nd}')
    sp = os.path.join(d, f'{name}.spec')
    open(sp, 'w').write('\n'.join(spec) + '\n')
    out = os.path.join(d, f'{name}.u64')
    subprocess.run([PATOOLS, 'joint', BIG, sp, out], check=True)
    return np.fromfile(out, dtype='<u8').reshape(nc, nd).astype(np.float64)


# ------------------------------------------------------------------ exact
def b_law(e):
    """Exact law of b (the premove layer's edges among the e misplaced ones) for a uniform EO state with e misplaced
    edges: e = 2k means k slice pieces outside the slice (2 of the 4 slice pieces are in the layer) and k other pieces
    inside it (2 of the 8 are in the layer); both sets are uniform."""
    k = e // 2
    out = {}
    for x in range(3):
        for y in range(3):
            p = comb(2, x) * comb(2, k - x) / comb(4, k) * comb(2, y) * comb(6, k - y) / comb(8, k) if k - x >= 0 and k - y >= 0 else 0
            if p > 0:
                out[x + y] = out.get(x + y, 0) + p
    return out


def exact_part():
    E = {}
    h = joint('d', D, 11, D, 11)
    tot = h.sum()
    E['total_combos'] = int(tot)
    E['p_pre_le'] = (np.cumsum(h.sum(0)) / tot).tolist()
    # the linear DR on the target axis against the premoved one: a 4-mover's linear sub-12 (DR <= 7) or not
    E['pre6_given_lin7'] = float(h[:8, :7].sum() / h[:8].sum())
    E['pre6_given_not_lin7'] = float(h[8:, :7].sum() / h[8:].sum())
    E['share_lin7'] = float(h[:8].sum() / tot)
    # edges before and after, every premove, and the same from b_law: the rule e + 4 - 2b
    tr = None
    for k in range(4):
        t = joint(f'e_tr{k}', EDGES, 9, EDGES, 9, k)
        assert tr is None or np.array_equal(t, tr), 'the four premoves differ'
        tr = t
    E['edge_transition'] = (tr / tot).tolist()
    for e in range(0, 9, 2):
        law = b_law(e)
        row = tr[e] / tr[e].sum()
        for b, p in law.items():
            assert abs(row[e + 4 - 2 * b] - p) < 1e-12, (e, b, p, row)
    E['b_law'] = {e: {b: float(p) for b, p in b_law(e).items()} for e in range(0, 9, 2)}
    # the premoved state is uniform, so P(DR <= k | edges after) is P(DR <= k | edges) over the 1,082,565 cases
    E['edges_share'] = {int(e): float((EDGES == e).mean()) for e in range(0, 9, 2)}
    E['p_le_given_edges'] = {int(e): [float((D[EDGES == e] <= k).mean()) for k in range(11)] for e in range(0, 9, 2)}
    RES['exact'] = E
    print('exact done')


# ------------------------------------------------------------------ real attempts, per EO
def per_eo(X):
    out = {}
    for L in range(0, 5):
        Z = X[X.L == L]
        o = {'n': int(len(Z))}
        for N in (10, 11, 12):
            o[f'base_{N}'] = rate((Z.pre <= N).values, Z.scr)
        if L >= 3:
            y = (Z.pre <= 11).values
            lin = (Z.L.astype(np.int16) + Z.dC <= 11).values
            o['linC_share'] = float(lin.mean())
            o['linC_yes'] = rate(y[lin], Z.scr[lin])
            o['linC_no'] = rate(y[~lin], Z.scr[~lin])
            o['by_edges'] = [{'e': int(e), 'share': len(g) / len(Z), 'rate': rate((g.pre <= 11).values, g.scr)}
                             for e, g in Z.groupby(Z.drmP % 10)]
            o['edge_rule'] = [{'badP': int(b), 'qtA': int(q), 'share': len(g) / len(Z), 'rate': rate((g.pre <= 11).values, g.scr)}
                              for (b, q), g in Z.groupby([Z.badP, np.minimum(Z.nA, 1)])]
            o['share_nA0'] = float((Z.nA == 0).mean())
        out[L] = o
    RES['per_eo'] = out
    print('per_eo')


def edge_checks():
    """The edge count at a glance, on every row of all 50,000 scrambles: after (P) S E it is the bad edges on P's axis
    after (P) S when E has no quarter turn of that axis; without the premove, the bad edges of S on that axis."""
    z = np.load(os.path.join(BIG, 'combos.npz'))
    nA, badP, drmP, drmC, scr, a, P = z['nA'], z['badP'], z['drmP'], z['drmC'], z['scr'], z['a'], z['P']
    m = nA == 0
    T = pd.read_csv(os.path.join(BIG, 'scr50k.tsv'), sep='\t')
    sbad = T[['bad_rl', 'bad_ud', 'bad_fb']].values
    first = np.array([quarters(x)[0] for x in range(3)])[a] == P       # each (EO, target axis) once
    ml = m & first
    RES['edge_checks'] = {'n_combos': int(len(scr)), 'pre': [int((drmP[m] % 10 == badP[m]).sum()), int(m.sum())],
                          'lin': [int((drmC[ml] % 10 == sbad[scr[ml], a[ml]]).sum()), int(ml.sum())]}
    print('edge checks', RES['edge_checks'])


# ------------------------------------------------------------------ per switch
NB = [(0, 0), (2, 4), (6, 8), (10, 12), (14, 16), (18, 24), (26, 999)]
WB = [(0, 0), (2, 4), (6, 8), (10, 12), (14, 16), (18, 24), (26, 32), (34, 40), (42, 999)]
HALF = 16          # the rule: chance of a sub-12 = 1 - 2^(-w / HALF), w = 4-movers + 3 x 3-movers
W3 = 3


def lab(lo, hi):
    return str(lo) if lo == hi else (f'{lo}+' if hi == 999 else f'{lo}–{hi}')


def switches(X, T):
    rows = []
    for m in range(18):
        if m % 3 == 1:
            continue
        d = T[f'{NAMES[m]}_d'].values
        k = d <= 4
        rows.append(pd.DataFrame({'scr': T.i.values[k], 'P': m, 'nd': d[k], 'badP': T[f'{NAMES[m]}_bad'].values[k]}))
    S = pd.concat(rows, ignore_index=True)
    G = X.groupby(['scr', 'P'])
    for L in range(0, 5):
        S = S.join(X[X.L == L].groupby(['scr', 'P']).size().rename(f'n{L}'), on=['scr', 'P'])
    S = S.join(G.y.sum().rename('k'), on=['scr', 'P']).join(G.pre.min().rename('best'), on=['scr', 'P'])
    S[[f'n{L}' for L in range(5)] + ['k']] = S[[f'n{L}' for L in range(5)] + ['k']].fillna(0).astype(int)
    S['best'] = S.best.fillna(99).astype(int)
    S['w'] = S.n4 + W3 * S.n3
    return S


def fit_hazards(S):
    """1 - P(sub-12) = exp(-(l3 n3 + l4 n4)), by maximum likelihood on a grid, then refined."""
    y = (S.best <= 11).values
    n3, n4 = S.n3.values, S.n4.values

    def nll(a, b):
        p = np.clip(1 - np.exp(-(np.exp(a) * n3 + np.exp(b) * n4)), 1e-12, 1 - 1e-12)
        return -(y * np.log(p) + (1 - y) * np.log(1 - p)).sum()

    best = min((nll(a, b), a, b) for a in np.linspace(np.log(0.03), np.log(1.0), 80) for b in np.linspace(np.log(0.005), np.log(0.2), 80))
    for step in (0.02, 0.002):
        a0, b0 = best[1], best[2]
        best = min((nll(a, b), a, b) for a in np.linspace(a0 - 30 * step, a0 + 30 * step, 61) for b in np.linspace(b0 - 30 * step, b0 + 30 * step, 61))
    return float(np.exp(best[1])), float(np.exp(best[2]))


def per_switch(X, T):
    out = {}
    S = switches(X, T)
    out['n_switches'] = int(len(S))
    out['n_scrambles'] = int(S.scr.nunique())
    out['per_scramble'] = len(S) / 50000
    short = (S.n0 + S.n1 + S.n2) > 0
    out['short_share'] = float(short.mean())
    out['short_reach'] = {N: rate((S.best[short] <= N).values, S.scr[short]) for N in (10, 11)}
    Q = S[~short]
    out['n_main'] = int(len(Q))
    out['share_none'] = float((Q.w == 0).mean())
    out['min_n4_with_n3'] = int(Q.n4[Q.n3 > 0].min())
    out['share_with_n3'] = float((Q.n3 > 0).mean())
    out['reach_all'] = {N: rate((Q.best <= N).values, Q.scr) for N in (10, 11, 12)}
    # the grid: 3-movers x 4-movers
    n3c = np.minimum(Q.n3, 6)
    grid = []
    for t in (0, 2, 4, 6):
        for lo, hi in NB:
            m = ((n3c == t) & (Q.n4 >= lo) & (Q.n4 <= hi)).values
            grid.append({'n3': t, 'n4': lab(lo, hi), 'share': float(m.mean()), 'reach': rate((Q.best[m] <= 11).values, Q.scr[m])})
    out['grid'] = grid
    out['by_n3'] = [{'n3': t, 'share': float((n3c == t).mean()), 'reach': rate((Q.best[n3c == t] <= 11).values, Q.scr[n3c == t])} for t in (0, 2, 4, 6)]
    # the rule, fitted on even scrambles, graded on odd ones
    fit = (Q.scr % 2 == 0).values
    l3, l4 = fit_hazards(Q[fit])
    out['hazard'] = {'l3': l3, 'l4': l4, 'ratio': l3 / l4, 'half_n4': float(np.log(2) / l4)}
    lw = fit_hazards(Q[fit].assign(n3=0, n4=Q.w[fit]))[1]
    out['hazard']['half_w'] = float(np.log(2) / lw)
    ev = Q[~fit]
    rows = []
    for lo, hi in WB:
        m = ((Q.w >= lo) & (Q.w <= hi)).values
        g = Q[m]
        me = ((ev.w >= lo) & (ev.w <= hi)).values
        rows.append({'w': lab(lo, hi), 'share': float(m.mean()), 'reach10': rate((g.best <= 10).values, g.scr),
                     'reach11': rate((g.best <= 11).values, g.scr), 'reach12': rate((g.best <= 12).values, g.scr),
                     'k': mean_ci(g.k.values, g.scr), 'rule': float((1 - 2.0 ** (-g.w / HALF)).mean()),
                     'reach11_odd': rate((ev.best[me] <= 11).values, ev.scr[me]),
                     'rule_odd': float((1 - 2.0 ** (-ev.w[me] / HALF)).mean())})
    out['by_w'] = rows
    out['rule_maxdiff_odd'] = float(max(abs(r['reach11_odd'][0] - r['rule_odd']) for r in rows if r['w'] != '0'))
    # the mean number of sub-12 DRs is additive: n3 p3 + n4 p4 with the per-EO rates
    p3, p4 = RES['per_eo'][3]['base_11'][0], RES['per_eo'][4]['base_11'][0]
    out['k_mean'] = mean_ci(Q.k.values, Q.scr)
    out['k_additive'] = float((Q.n3 * p3 + Q.n4 * p4).mean())
    # the NISS EO's bad edges after the premove, at the same count
    out['by_badP'] = []
    for b in (2, 4, 6, 8):
        g = Q[(Q.badP == b) & (Q.w > 0)]
        out['by_badP'].append({'badP': b, 'share': float((Q.badP == b).mean()), 'half': float(np.log(2) / fit_hazards(g.assign(n3=0, n4=g.w))[1]),
                               'cells': [{'w': lab(lo, hi), 'reach': rate((g.best[(g.w >= lo) & (g.w <= hi)] <= 11).values, g.scr[(g.w >= lo) & (g.w <= hi)])}
                                         for lo, hi in WB[1:]]})
    # Yura: "over 10 eos"; one axis's group of EOs (Tom Nelson)
    n = Q.n3 + Q.n4
    out['over10'] = {'share': float((n > 10).mean()), 'yes': rate((Q.best[n > 10] <= 11).values, Q.scr[n > 10]),
                     'no': rate((Q.best[(n <= 10) & (n > 0)] <= 11).values, Q.scr[(n <= 10) & (n > 0)])}
    Z = X[X.L.isin([3, 4])].assign(is3=lambda d: d.L == 3)
    Gb = Z.groupby(['scr', 'P', 'b'], sort=False)
    B = pd.DataFrame({'n': Gb.size(), 'n3': Gb.is3.sum(), 'hit': Gb.y.any()}).reset_index()
    B = B[B.set_index(['scr', 'P']).index.isin(Q.set_index(['scr', 'P']).index)]
    B4 = B[B.n3 == 0]
    out['group4'] = [{'n': int(v), 'share': float((B4.n.clip(upper=12) == v).mean()), 'reach': rate(B4.hit[B4.n.clip(upper=12) == v].values, B4.scr[B4.n.clip(upper=12) == v])}
                     for v in sorted(B4.n.clip(upper=12).unique())]
    RES['per_switch'] = out
    S.to_pickle(os.path.join(BIG, 'switches.pkl'))
    print('per_switch', out['hazard'])


def main():
    exact_part()
    X = combos.load(switched=True, maxL=4)
    X['pre'] = 1 + X.L.astype(np.int16) + X.dP
    X['y'] = X.pre <= 11
    per_eo(X)
    edge_checks()
    T = pd.read_csv(os.path.join(BIG, 'scr50k.tsv'), sep='\t')
    per_switch(X, T)
    json.dump(RES, open(os.path.join(OUT, 'results.json'), 'w'), indent=1, default=float)
    print('wrote results.json')


if __name__ == '__main__':
    main()
