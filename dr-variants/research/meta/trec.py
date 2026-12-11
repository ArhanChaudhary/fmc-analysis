"""The per-DR lines of tapp.py from the stored records, with no solver run: ../out/meta/trec{M}.jsonl, in the format
of tapp{M}.jsonl (`tapp_agg.py M trec` turns them into trec{M}.json, as it does for tapp).

tapp.py puts every DR through the solver app (seconds per DR).  The same HTRs are already on disk, one record each:
tup{M}.t50 (`drvar metatuple`, every HTR in reach on both sides), rest{M}.t50 (`drvar metarest`, the premove pass),
rest{M}.w8 (the whole skeleton each record of the pass is on) and skel{M}.s40 (`drvar metaskels`, the skeletons with
their mirrors).  This script reads the app's rules (skeleton-variant-meta/examples/annotate.py, `render` and
`Variant`) off those records:

  * a variant is listed when P <= 1 and P+S+T, plus step 4's N when that is more than 0, fits the spare moves;
  * a skeleton side is on the list when it has a listed variant, of its own or of its premove pass; one with three
    quarter turns in a row is left out;
  * a skeleton side and its mirror are one skeleton.  The app knows a side's mirror from the side's own HTRs, so an
    inverse side that has only HTRs of its premove pass stands alone, and so it does here;
  * the order: skeletons with two more quarter turns than the DR last; then the fewest moves to the skeleton's own
    HTR, over the sides it is listed on; then the most pairs after its quarter turns; then normal before inverse;
    then the route as the app compares it, a hex string;
  * the premove pass (a skeleton of 3 or more quarter turns that ends with its last one): the records of rest{M}
    count the premove in L, wl and total, which gives the app's reading with its goal one lower: the same spare
    moves, the same cap on the moves to HTR, no step 4.

Each line also has, per skeleton and limit, where the skeleton's first within-goal HTR stands when its HTRs are
checked shortest first (`first`, see ORDER_DOC below): tpass.py reads the two-pass searches off it.

What the records cannot follow: the app hands the HTRs of a left-over DR to the first skeleton that leaves it (by L,
quarter turns, shape, route) and to no other; a record of rest{M} is on the skeleton its own shortest path spells.
`tcmp.py` counts where that, or anything else, makes the two differ.

usage: trec.py M"""
import sys, os, json
import numpy as np
from tcommon import T, path

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../out/meta')
DTS = np.dtype([('dr', '<u4'), ('side', 'u1'), ('q', 'u1'), ('L', 'u1'), ('last', 'u1'), ('pad', 'u1', (4,)), ('route', '<u8'), ('mirror', '<u8'),
                ('pq', 'u1', (6,)), ('run', 'u1'), ('pad2', 'u1', (5,))])
assert DTS.itemsize == 40
PMAX, CCA = 1, 1          # the app's defaults: P <= 1, the corner-case-aware bound (column 1 of `nb`)
# The order of the HTRs on one skeleton, for a search that takes only some of them before it moves on (tpass.py; the
# app itself takes them all): fewest moves to HTR first, a premove counted; among those, the ones after a premove before
# the linear ones; then the most pairs after the last insertion.  HTRs alike in all three share a place.
ORDER_DOC = 'moves to HTR, premove before linear, most pairs'
FIRST_FOR = ('b4', 'b3', 'b2', 'b1', 'app', 'simple', 'comp', 'nopass')


def limits(t, hh_of_rec):
    """The limits of tapp.py (`LIMS`), as masks on the records."""
    g = t.g
    pst = t.P + t.S + t.T
    fl = np.maximum(t.floor, 0)                 # (no step 4 on the premove pass: its floor is -99)
    spare = g - t.L
    p1 = t.P <= PMAX
    listed = p1 & (pst + fl <= spare)
    bound = lambda col: p1 & (pst + np.maximum(t.nb[:, col], fl) <= spare)
    near = lambda d: t.wl <= g - d
    full = ~t.pre & hh_of_rec                   # the linear check of a skeleton that also gets the premove pass
    M = dict(app=bound(CCA) & near(1), a0=bound(CCA))
    for d in (2, 3, 4): M[f'a{d}'] = bound(CCA) & near(d)
    M['b0'] = listed
    for d in (1, 2, 3, 4, 5): M[f'b{d}'] = listed & near(d)
    M.update(simple=bound(0) & near(1), comp=bound(2) & near(1), cap5=M['app'] & (pst <= 5),
             b1cap5=M['b1'] & (pst <= 5), b2cap5=M['b2'] & (pst <= 5), nopass=M['app'] & ~t.pre, preonly=M['app'] & ~full)
    return listed, M


def main(m):
    t = T(m, hcap=False)                        # every HTR in reach, the premove pass on top of the full search
    assert t.uniss == 'add' and t.rest_both and not t.rest_floor and t.whole is not None, 'the meta\'s premove pass, with rest{M}.w8'
    g = t.g
    s = np.fromfile(path(f'skel{m}.s40'), dtype=DTS)
    s = s[np.isin(s['dr'], t.d.index.values)]
    routes = np.unique(np.concatenate([s['route'], s['mirror'], np.unique(t.whole)]))
    rk = lambda a: np.searchsorted(routes, a).astype(np.int64)
    key = ((s['dr'].astype(np.int64) * 2 + s['side']) << 32) | rk(s['route'])
    o = np.argsort(key, kind='stable'); s = s[o]; key = key[o]
    assert (key[1:] != key[:-1]).all(), 'a skeleton is listed twice'
    mkey = ((s['dr'].astype(np.int64) * 2 + (1 - s['side'].astype(np.int64))) << 32) | rk(s['mirror'])
    j = np.searchsorted(key, mkey)
    assert (j < len(key)).all() and (key[j] == mkey).all() and (j[j] == np.arange(len(s))).all(), 'mirrors pair up'
    rkey = ((t.dr * 2 + t.side) << 32) | rk(t.whole)
    i = np.searchsorted(key, rkey)
    assert (i < len(key)).all() and (key[i] == rkey).all(), 'an HTR on a skeleton that is not on the list'
    nrow = len(s)
    hh = (s['q'] >= 3) & (s['last'] == 0)       # gets the premove pass
    assert hh[i][t.pre].all() and (s['L'][i] == t.L).all()
    listed, M = limits(t, hh[i])
    names = list(M)
    count = lambda mask: np.bincount(i[mask], minlength=nrow)
    has_own = count(~t.pre) > 0                 # the app reads a side's mirror off its own HTRs
    nlisted = count(listed)
    pre_listed = count(listed & t.pre) > 0
    live = (nlisted > 0) & (s['run'] < 3)       # on the list
    left = (nlisted > 0) & (s['run'] >= 3)      # left out: three quarter turns in a row
    rows = np.arange(nrow)
    gid = np.where(s['side'] == 0, rows, np.where(has_own, j, rows))      # the skeleton a side belongs to
    rg = gid[i]
    on = live[i]
    N, B = {}, {}
    for name in names:
        sel = M[name] & on
        N[name] = np.bincount(rg[sel], minlength=nrow)
        b = np.full(nrow, 99, np.int64)
        sel &= t.ok
        np.minimum.at(b, rg[sel], t.total[sel].astype(np.int64))
        B[name] = np.where(b == 99, 0, b)
    # where a skeleton's first within-goal HTR stands when its HTRs are checked shortest first (`ORDER_DOC`): the HTRs
    # before its place, the HTRs that share the place, and how many of those are within goal (0, 0, 0: none is)
    assert t.pairs is not None and t.pairs.max() < 64 and t.wl.max() < 64
    code = t.wl.astype(np.int64) * 128 + np.where(t.pre, 0, 64) + (63 - t.pairs.astype(np.int64))
    F = {}
    for name in FIRST_FOR:
        sel = M[name] & on
        good = sel & t.ok
        c0 = np.full(nrow, 1 << 30, np.int64)
        np.minimum.at(c0, rg[good], code[good])
        at = c0[rg]
        has = c0 < (1 << 30)
        F[name] = (np.where(has, np.bincount(rg[sel & (code < at)], minlength=nrow), 0), np.bincount(rg[sel & (code == at)], minlength=nrow),
                   np.bincount(rg[good & (code == at)], minlength=nrow))
        assert ((F[name][2] > 0) == (B[name] > 0)).all() and (F[name][0] + F[name][1] <= N[name]).all()
    # ... checked on a sample of skeletons by going through their HTRs one at a time
    rng = np.random.default_rng(1)
    for name in ('b1', 'app'):
        have = np.nonzero(N[name] > 0)[0]
        pick = rng.choice(have, size=min(400, len(have)), replace=False)
        rows_of = {int(k): [] for k in pick}
        for r in np.nonzero(M[name] & on & np.isin(rg, pick))[0]: rows_of[int(rg[r])].append(int(r))
        for k, rows in rows_of.items():
            place = lambda r: (int(t.wl[r]), not t.pre[r], -int(t.pairs[r]))
            goods = [place(r) for r in rows if t.ok[r]]
            want = (0, 0, 0) if not goods else (sum(place(r) < min(goods) for r in rows), sum(place(r) == min(goods) for r in rows), goods.count(min(goods)))
            assert len(rows) == N[name][k] and want == tuple(int(a[k]) for a in F[name]), (name, k, want, len(rows), int(N[name][k]), [int(a[k]) for a in F[name]], int(B[name][k]))
    gl = np.bincount(rg[listed & on], minlength=nrow)                      # variants listed on the skeleton
    # the left-out skeletons: the shortest within-goal solution the app's limits would find on them
    lb = np.full(nrow, 99, np.int64)
    sel = M['app'] & left[i] & t.ok
    np.minimum.at(lb, rg[sel], t.total[sel].astype(np.int64))
    # the shortest within-goal solution among all of a DR's records, whatever its P and its skeleton (0: none, so the
    # DR's within-goal solutions are on skeletons with four or more quarter turns more than the DR)
    rb = np.full(t.ndr + 1, 99, np.int64)
    np.minimum.at(rb, t.dr[t.ok], t.total[t.ok].astype(np.int64))
    hexr = [format(int(r), 'x') for r in s['route']]
    start = np.searchsorted(s['dr'], np.arange(t.ndr + 1))
    sub = t.d.subset if 'subset' in t.d else None
    with open(f'{OUT}/trec{m}.jsonl', 'w') as out:
        for dr in t.d.index.values:
            lo, hi = int(start[dr]), int(start[dr + 1])
            members = {}
            for r in range(lo, hi):
                if live[r]: members.setdefault(int(gid[r]), []).append(r)
            def gkey(rs, after=True):
                return min((after and bool(s['q'][r] > m), int(s['L'][r]) - int(s['last'][r]), [-int(x) for x in s['pq'][r][:s['q'][r]]], bool(s['side'][r] != 0), hexr[r]) for r in rs)
            order = sorted(members, key=lambda k: gkey(members[k]))
            by_len = sorted(order, key=lambda k: gkey(members[k], after=False))
            place = {k: n for n, k in enumerate(by_len)}
            gs = []
            for k in order:
                rs = members[k]; r0 = rs[0]
                assert len({int(s['L'][r]) for r in rs}) == 1
                gs.append([g - int(s['L'][r0]), int(s['q'][r0] > m), int(s['L'][r0]), int(gl[k]), max(int(s['run'][r]) for r in rs),
                           int(any(pre_listed[r] for r in rs)), place[k]])
            lim = {name: [[int(N[name][k]) for k in order], [int(B[name][k]) for k in order]] for name in names}
            lgroups = {int(gid[r]) for r in range(lo, hi) if left[r]}
            lbest = [int(lb[k]) for k in lgroups if lb[k] < 99]
            first = {name: [[int(a[k]) for a in F[name]] for k in order] for name in FIRST_FOR}
            rec = dict(dr=int(dr), m=m, case=t.case[dr], subset=t.d.subset[dr], goal=g, opt=int(t.d.ls[dr]), scramble=t.d.scramble[dr],
                       groups=gs, lim=lim, first=first, left_out=len(lgroups), left_best=min(lbest) if lbest else 0,
                       rec_best=int(rb[dr]) if rb[dr] < 99 else 0)
            out.write(json.dumps(rec, separators=(',', ':')) + '\n')
    print(f'{m}qt: {len(t.d)} DRs, {t.n:,} records, {int(live.sum()):,} skeleton sides on the list -> trec{m}.jsonl')


if __name__ == '__main__':
    main(int(sys.argv[1]))
