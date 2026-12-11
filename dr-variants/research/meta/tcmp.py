"""The stored records against the solver app, DR by DR: trec{M}.jsonl (trec.py) and tapp{M}.jsonl (tapp.py)
-> ../out/meta/tcmp{M}.json, which the page quotes and checks.

For every DR the two hold the same thing: the skeletons in order, and per limit the variants taken to HTR on each
and the shortest within-goal solution there.  Over the DRs both have, this counts
  identical     DRs with the same lines throughout;
  list, order   DRs whose skeletons differ (how many, their spare moves, quarter turns, length), or only their order;
  opt           DRs whose optimal differs;
  pass          DRs where the app lists more variants than the records, all of them on skeletons with a premove
                pass (`app_more` variants in all): the pass's solutions that are solved on reaching HTR, which
                `drvar metarest` leaves out; `elsewhere`: such DRs with a difference on a skeleton without a pass;
                `moved`: DRs where a skeleton has more in the records (an HTR on another skeleton there);
  best          DRs where, with no premove pass (`nopass`), a skeleton's shortest within-goal solution differs: the
                records' `total` is the finish with the centres in place, the app's is up to a turn of both layers;
  left          DRs where the skeletons left out for three quarter turns in a row differ (count, or best on them);
  page          per limit, the DRs where what section 2 counts differs: the first skeleton with a within-goal
                solution (or whether there is one), and the variants taken to HTR on skeleton #1.

usage: tcmp.py M [N]      N: print the first N DRs that differ (default 3)"""
import sys, json, collections
import tapp_agg as G

PAGE = ('b5', 'b4', 'b3', 'b2', 'b1', 'app', 'simple', 'comp', 'a0', 'a2', 'nopass', 'preonly')


def load(name, m):
    out = {}
    for l in open(f'{G.OUT}/{name}{m}.jsonl'):
        r = json.loads(l)
        if 'error' not in r and 'skip' not in r: out[r['dr']] = r
    return out


def shape(r): return [[g[0], g[1], g[2], g[4]] for g in r['groups']]


def main(m, show=3):
    A, R = load('tapp', m), load('trec', m)
    both = sorted(set(A) & set(R))
    c = collections.Counter(app_drs=len(A), rec_drs=len(R), both=len(both))
    for k in ('identical', 'list', 'order', 'opt', 'pass', 'elsewhere', 'moved', 'app_more', 'rec_more', 'best', 'left', 'other'): c[k] += 0
    first = collections.Counter({n: 0 for n in PAGE + ('app, own quarter turns',)}); on1 = collections.Counter({n: 0 for n in PAGE})
    shown = 0
    for d in both:
        a, r = A[d], R[d]
        diff = []
        if a['opt'] != r['opt']: diff.append('opt')
        if shape(a) != shape(r):
            diff.append('list' if sorted(shape(a)) != sorted(shape(r)) else 'order')
        else:
            da = [x - y for x, y in zip(a['lim']['b0'][0], r['lim']['b0'][0])]          # every listed variant, per skeleton
            if any(da):
                c['app_more'] += sum(x for x in da if x > 0); c['rec_more'] -= sum(x for x in da if x < 0)
                if any(x < 0 for x in da): diff.append('moved')
                else: diff.append('pass')
                if any(x and not a['groups'][i][5] for i, x in enumerate(da)): diff.append('elsewhere')
            if a['lim']['nopass'][1] != r['lim']['nopass'][1]: diff.append('best')
            if not diff and (a['lim'] != r['lim'] or [g[3:] for g in a['groups']] != [g[3:] for g in r['groups']]): diff.append('other')
            for n in PAGE:
                wa, wr = G.walk(a, n, K=None), G.walk(r, n, K=None)
                first[n] += (wa['first_any'], bool(wa['found'])) != (wr['first_any'], bool(wr['found']))
                on1[n] += wa['ns'][:1] != wr['ns'][:1]
            # the solver on the skeletons with the DR's own quarter turns only
            wa, wr = G.walk(a, 'app', K=None, ext=False), G.walk(r, 'app', K=None, ext=False)
            first['app, own quarter turns'] += (wa['first_any'], bool(wa['found'])) != (wr['first_any'], bool(wr['found']))
        if (a['left_out'], a['left_best']) != (r['left_out'], r['left_best']): diff.append('left')
        if not diff: c['identical'] += 1
        for x in diff: c[x] += 1
        if diff and shown < show:
            shown += 1
            print(f"  DR {d} {a['case']} `{a['scramble']}`: {', '.join(diff)}")
    res = dict(m=m, **c, first=dict(first), on1=dict(on1))
    print(f'{m}qt:', {k: v for k, v in res.items() if k not in ('first', 'on1')})
    print('  DRs where the first within-goal skeleton differs, per limit:', dict(first))
    print('  DRs where the HTRs on skeleton #1 differ, per limit:', dict(on1))
    json.dump(res, open(f'{G.OUT}/tcmp{m}.json', 'w'), indent=1)


if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 3)
