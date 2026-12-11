"""Breadth against depth on the solver app's skeletons -> ../out/meta/tpass{M}.json, from the per-DR lines of trec.py
(the stored records, no solver run).

The skeletons are the ones of the solver app's list with 2 or more spare moves, in the app's order, as on the DR Meta
Comparison page (tapp_agg.py).  A limit says which of a skeleton's HTRs are checked at all (b1..b4: at most G-1..G-4
moves to HTR; app: the corner-case-aware bound and at most G-1 moves).  What this script adds is the order:

  depth first (k = None)  every HTR of a skeleton before the next skeleton.  The page above counts this.
  two passes, k           at most k HTRs of each skeleton, then the skeletons again, each for the HTRs it has left.

On a skeleton the HTRs go shortest first (trec.ORDER_DOC); HTRs that share a place come in random order, and the
chances are exact: with `same` HTRs at the place of the first within-goal one, `good` of them within goal, after
`before` others, the first k hold a within-goal one with chance 1 - C(same-good, k-before) / C(same, k-before).

Skeletons checked: in the first pass every skeleton of the list counts, with or without an HTR inside the limit.  A
skeleton gone back to in the second pass counts once more; only a skeleton with more than k HTRs inside the limit is
gone back to.  A DR whose skeletons hold no within-goal HTR inside the limit is missed (never found), whatever k.

Per corner case, limit and k, over the within-goal DRs: within1 (found on the first skeleton, in its first k HTRs),
first_med (HTRs checked on the first skeleton: median), p50 / p75 / p90 (skeletons checked for that share of the
within-goal DRs to be found; None: never), second (found in the second pass only), miss, and h50 / h75 / h90 (the
same shares in HTRs checked, every skeleton's share of the pass counted in full).

usage: tpass.py M"""
import sys, os, json, math, collections
import numpy as np
from tcommon import BYQT
from tapp_agg import SPARE_APP, NEVER, med
from trec import FIRST_FOR, ORDER_DOC

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../out/meta')
KS = (None, 1, 2, 3, 4, 5, 6, 8, 10, 15, 20, 30, 50)


def p_first(k, before, same, good):
    """Chance that the first k HTRs of a skeleton hold a within-goal one."""
    if not good or k <= before: return 0.0
    j = k - before
    if j > same - good: return 1.0
    return 1.0 - math.comb(same - good, j) / math.comb(same, j)


def walk(rec, name, k):
    """One DR: {(skeletons checked, HTRs checked): chance}, and the HTRs checked on its first skeleton (None: no
    skeleton).  Skeletons checked is NEVER for a missed DR."""
    idx = [i for i, g in enumerate(rec['groups']) if g[0] >= SPARE_APP]
    n = [rec['lim'][name][0][i] for i in idx]
    best = [rec['lim'][name][1][i] for i in idx]
    first = [rec['first'][name][i] for i in idx]
    on1 = None if not idx else (n[0] if k is None else min(k, n[0]))
    star = next((j for j, b in enumerate(best) if b), None)         # the first skeleton with a within-goal HTR
    if star is None: return {(NEVER, NEVER): 1.0}, on1
    if k is None: return {(star + 1, sum(n[:star + 1])): 1.0}, on1
    out = collections.defaultdict(float)
    alive, h = 1.0, 0
    for j in range(len(idx)):
        h += min(k, n[j])
        if best[j]:
            p = p_first(k, *first[j])
            assert p == 1.0 or n[j] > k
            out[(j + 1, h)] += alive * p
            alive *= 1 - p
            if alive <= 0: break
    if alive > 0:
        # the second pass finds it on that first skeleton, after going back to every skeleton before it that has HTRs left
        assert n[star] > k
        back = sum(x > k for x in n[:star + 1])
        out[(len(idx) + back, h + sum(max(x - k, 0) for x in n[:star + 1]))] += alive
    return out, on1


def share_at(d, n, share):
    """The smallest value that `share` of the n DRs are at most ({value: weight}); None when that is never."""
    need = share * n - 1e-9
    acc = 0.0
    for x in sorted(d):
        acc += d[x]
        if acc >= need: return None if x >= NEVER else x
    return None


def summary(recs, name, k):
    wg = [r for r in recs if r['opt'] <= r['goal']]
    sk, ht = collections.defaultdict(float), collections.defaultdict(float)
    on1, second = [], 0.0
    for r in wg:
        d, f = walk(r, name, k)
        nsk = sum(g[0] >= SPARE_APP for g in r['groups'])
        for (x, h), p in d.items():
            sk[x] += p; ht[h] += p
            if x < NEVER and x > nsk: second += p
        if f is not None: on1.append(f)
    n = len(wg)
    found = sum(p for x, p in sk.items() if x < NEVER)
    return dict(wg=n, within1=sk.get(1, 0.0) / n if n else 0.0, first_med=med(on1), miss=1 - found / n if n else 0.0, second=second / n if n else 0.0,
                p50=share_at(sk, n, 0.5), p75=share_at(sk, n, 0.75), p90=share_at(sk, n, 0.9),
                h50=share_at(ht, n, 0.5), h75=share_at(ht, n, 0.75), h90=share_at(ht, n, 0.9),
                mean_found=sum(x * p for x, p in sk.items() if x < NEVER) / found if found else None)


def main(m):
    recs = [json.loads(l) for l in open(f'{OUT}/trec{m}.jsonl')]
    assert all('first' in r for r in recs), 'trec.py: lines without the place of the first within-goal HTR'
    res = dict(m=m, spare=SPARE_APP, order=ORDER_DOC, ks=[k or 0 for k in KS], cases={})
    for case in BYQT[m]:
        rs = [r for r in recs if r['case'] == case]
        C = res['cases'][case] = dict(drs=len(rs), wg=sum(r['opt'] <= r['goal'] for r in rs), lim={})
        for name in FIRST_FOR:
            C['lim'][name] = {str(k or 0): summary(rs, name, k) for k in KS}
            d = C['lim'][name]
            # more HTRs per skeleton in the first pass: never fewer found on the first skeleton, never more skeletons
            ks = [k for k in KS if k]
            assert all(d[str(a)]['within1'] <= d[str(b)]['within1'] + 1e-12 for a, b in zip(ks, ks[1:])), (case, name)
            assert all(d[str(k)]['within1'] <= d['0']['within1'] + 1e-12 and abs(d[str(k)]['miss'] - d['0']['miss']) < 1e-12 for k in ks), (case, name)
            assert all((d[str(k)][q] or NEVER) >= (d['0'][q] or NEVER) for k in ks for q in ('p50', 'p75', 'p90')), (case, name)
        x = C['lim']
        show = lambda e: (round(100 * e['within1'], 1), e['first_med'], e['p75'], e['p90'], e['h75'], e['h90'])
        for name in ('b1', 'app'):
            print(case, name, {k: show(x[name][str(k)]) for k in (0, 2, 3, 5, 10, 20)}, flush=True)
    json.dump(res, open(f'{OUT}/tpass{m}.json', 'w'), indent=1)


if __name__ == '__main__':
    main(int(sys.argv[1]))
