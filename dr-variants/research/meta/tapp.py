"""Skeletons to finish as the solver app counts them: every sample DR through the app's own pipeline with its default
options (`drvar metaannot`, then skeleton-variant-meta/examples/annotate.py, which the web app runs as it is).

Per DR, the app goes through skeletons in order (annotate.render: a skeleton and its mirror on the other side as one;
none with three quarter turns in a row; the ones with two more quarter turns after all the others; then the fewest
moves to the skeleton's own HTR, then the most pairs after each quarter turn).  It checks the first SKELETONS (8) of
the ones with SPARE (2) or more spare moves, takes every variant its limits let through to HTR, and ends with
"Optimal is X. Found N on skeleton #K": N is the shortest solution on those skeletons and K the first skeleton that
has one of that length.  K is the DR's skeletons to finish.

A skeleton is on the app's list when it has a variant with P <= PMAX that fits its spare moves before any bound
(`Variant.listed`), so a skeleton the bound leaves nothing on has its number all the same.

This script keeps, for every skeleton on the list and for each limit below, the number of variants taken to HTR and
the shortest within-goal solution among them.  The limits change only which variants are taken to HTR; the list of
skeletons and its order are the app's:

  app        the app's defaults: P <= 1, L+P+S+T+N <= G with the corner-case-aware N or the mirror floor, HTR at
             most G-1 moves away (after a premove: of the goal that is left); no cap on P+S+T
  a0, a2..a4 the same with the HTR at any distance, at most G-2 .. G-4 moves away
  b0..b5     no bound (the only N is the mirror floor's), HTR at any distance, at most G-1 .. G-5 moves away
  simple, comp   the app's defaults with the doc's simple and comprehensive bounds
  cap5, b1cap5, b2cap5   app, b1, b2 with P+S+T <= 5 (the cap of the write-up's meta)
  nopass, preonly        app without the premove pass; app with the pass in place of the linear check

The app's own answer (annotate.render) is computed too, and kept next to this script's for the same limit (`chk`).

usage: tapp.py M [NPROC]   -> ../out/meta/tapp{M}.jsonl, one line per DR (DRs already there are not run again)
       tapp.py agg M       -> ../out/meta/tapp{M}.json"""
import sys, os, io, json, subprocess, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../skeleton-variant-meta/examples'))
import annotate as A  # noqa: E402

OUT = os.path.join(HERE, '../out/meta')
assert (A.SKELETONS, A.SPARE, A.CAP, A.HCAP, A.SLACK, A.HH, A.EXT_ORDER, A.NULL_EXT, A.PMAX, A.BOUND) == (8, 2, None, 1, 0, 'both', 'after', True, 1, 1), \
    'annotate.py\'s defaults have changed: read them again before trusting what this script calls the app'


def pst(v): return v.P + v.S + v.T
def near(v, d): return v.c['wl'] <= v.L + v.spare - d          # (L + spare: the goal the variant was read with)
def bound(v, col):
    """Steps 3-5 with another column of the rules file (0 simple, 1 corner-case-aware, 2 comprehensive)."""
    return v.listed and pst(v) + max(v.c['nb'][col], v.floor) <= v.spare - A.SLACK

LIMS = dict(app=lambda v, mode: v.finished, a0=lambda v, mode: v.bound_ok)
for _d in (2, 3, 4): LIMS[f'a{_d}'] = lambda v, mode, d=_d: v.bound_ok and near(v, d)
LIMS['b0'] = lambda v, mode: v.listed
for _d in (1, 2, 3, 4, 5): LIMS[f'b{_d}'] = lambda v, mode, d=_d: v.listed and near(v, d)
LIMS.update(simple=lambda v, mode: bound(v, 0) and near(v, 1), comp=lambda v, mode: bound(v, 2) and near(v, 1),
            cap5=lambda v, mode: v.finished and pst(v) <= 5,
            b1cap5=lambda v, mode: v.listed and near(v, 1) and pst(v) <= 5, b2cap5=lambda v, mode: v.listed and near(v, 2) and pst(v) <= 5,
            nopass=lambda v, mode: v.finished and mode != 'premove', preonly=lambda v, mode: v.finished and mode != 'full')


def skeleton_list(rows):
    """The skeletons of annotate.render, in its order, line for line: -> (skel, parts, ordered, left out)."""
    dr = rows[0]
    skel, by_skel, red, mirror, own = A.skeleton_sides(rows)
    def parts(k):
        ps = [('premove' if k in red else None, by_skel[k])]
        if k in red and A.HH == 'both':
            ps.append(('full', own.get(k, [])))
        return [(mode, [v for v in vs if v.listed]) for mode, vs in ps if any(v.listed for v in vs)]
    extension = lambda k: skel[k]['q'] > dr['m']
    groups, left = {}, {}
    for k in by_skel:
        if not parts(k):
            continue
        n = k if k[0] == 'N' else mirror.get(k, k)
        if A.qt_run(skel[k]) >= 3 or (not A.NULL_EXT and extension(k) and A.qt_run(skel[k]) == 2):
            left.setdefault(n, {})[k[0]] = k
            continue
        groups.setdefault(n, {})[k[0]] = k
    def gkey(item, after=A.EXT_ORDER == 'after'):
        sides = item[1]
        return min((after and extension(k), skel[k]['L'] - skel[k]['shape'][-1], [-n for n in skel[k]['pq']], sd != 'N', k[1])
                   for sd, k in sides.items())
    ordered = sorted(groups.items(), key=gkey)
    return skel, parts, ordered, list(left.items()), extension, gkey


def tally(sides, parts):
    """Per limit, on one skeleton: variants taken to HTR, and the shortest within-goal solution among them (0: none).
    A solution after a premove is one move longer than its left-over's."""
    n = collections.Counter(); best = {}
    listed = 0
    for side in 'NI':
        if side not in sides: continue
        for mode, vs in parts(sides[side]):
            listed += len(vs)
            for v in vs:
                ln = v.total + bool(v.red) if v.within else 0
                for name, f in LIMS.items():
                    if f(v, mode):
                        n[name] += 1
                        if ln and (name not in best or ln < best[name]): best[name] = ln
    return listed, n, best


def one(job):
    m, dr, scr = job
    try:
        g = str(A.GOALS[min(max(m, 2), 4) - 2])
        r = subprocess.run([A.DRVAR, 'metaannot', A.RULES, scr, '-', str(A.PMAX), str(A.CAP or A.OPEN), g], capture_output=True, text=True)
        if r.returncode: return dict(dr=dr, error='solver: ' + r.stderr[-300:])
        rows = [json.loads(l) for l in r.stdout.splitlines()]
        d0 = rows[0]; goal = d0['goal']
        sec = d0['subset'].split()[0]
        rec = dict(dr=dr, m=m, case=sec, subset=d0['subset'], goal=goal, opt=d0['lsopt_turn'], scramble=scr)
        if sec == '0c0': return dict(rec, skip='0c0')
        skel, parts, ordered, left, extension, gkey = skeleton_list(rows)
        # the place each skeleton has in the app's other order: the extensions among the others, by the length of their HTR
        by_len = sorted(range(len(ordered)), key=lambda i: gkey(ordered[i], after=False))
        place = {i: j for j, i in enumerate(by_len)}
        gs, lim = [], {name: [[], []] for name in LIMS}
        for i, (_, sides) in enumerate(ordered):
            k = next(iter(sides.values()))
            listed, n, best = tally(sides, parts)
            # spare moves, two more quarter turns than the DR, L, variants listed before any bound, most quarter turns in a
            # row (2: a cancelling pair, a "null insertion"), a premove pass on one side or the other, place in the other order
            hh = int(any(mode == 'premove' for sk in sides.values() for mode, _ in parts(sk)))
            gs.append([goal - skel[k]['L'], int(extension(k)), skel[k]['L'], listed, max(A.qt_run(skel[sk]) for sk in sides.values()), hh, place[i]])
            for name in LIMS:
                lim[name][0].append(n[name]); lim[name][1].append(best.get(name, 0))
        # the skeletons the app leaves out for their three quarter turns in a row: the shortest within-goal solution on them
        lo = [b for b in (tally(sides, parts)[2].get('app', 0) for _, sides in left) if b]
        rec.update(groups=gs, lim=lim, left_out=len(left), left_best=min(lo) if lo else 0)
        # the app's own answer, and the list of skeletons it went through
        x = dict(id=f'{m}-{dr}', section=sec, scramble=scr, dr_scramble=scr)
        _, info, _ = A.render(x, rows, log=io.StringIO())
        cand = [sides for _, sides in ordered if goal - skel[next(iter(sides.values()))]['L'] >= A.SPARE][:A.SKELETONS]
        rec['app'] = dict(first=info['first'], found=min(info['lens']) if info['lens'] else 0, htrs=info['htrs'], skeletons=info['skeletons'],
                          listed=info['listed'], hfirst=info['hfirst'], hard=min(info['hard']) if info['hard'] else 0,
                          same_list=info['tried'] == [sorted(s.values()) for s in cand] and info['listed'] == len(ordered))
        return rec
    except Exception as e:      # an assert of annotate.py: keep the DR's line, with what went wrong
        return dict(dr=dr, m=m, scramble=scr, error=f'{type(e).__name__}: {e}'[:400])


def run(m, nproc):
    import multiprocessing
    path = f'{OUT}/tapp{m}.jsonl'
    done = {json.loads(l)['dr'] for l in open(path)} if os.path.exists(path) else set()
    jobs = []
    for l in open(f'{OUT}/run{m}.tsv'):
        f = l.rstrip('\n').split('\t')
        if f[0] == 'D' and int(f[1]) not in done: jobs.append((m, int(f[1]), f[-1]))
    print(f'{m}qt: {len(done)} done, {len(jobs)} to run on {nproc} processes', flush=True)
    with open(path, 'a') as out, multiprocessing.Pool(nproc) as pool:
        for i, rec in enumerate(pool.imap_unordered(one, jobs, chunksize=1), 1):
            out.write(json.dumps(rec, separators=(',', ':')) + '\n'); out.flush()
            if i % 100 == 0: print(f'{m}qt {i} / {len(jobs)}', flush=True)
    print(f'{m}qt finished', flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'agg':
        import tapp_agg
        tapp_agg.main(int(sys.argv[2]))
    else:
        run(int(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 6)
