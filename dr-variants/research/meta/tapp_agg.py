"""The per-DR lines of tapp.py, per corner case and limit -> ../out/meta/tapp{M}.json (`tapp.py agg M`); with
`tapp_agg.py M trec`, the same from the lines trec.py makes out of the stored records -> ../out/meta/trec{M}.json.

A DR's skeletons are the ones of the solver app's list, in the app's order, that have 2 or more spare moves.  For a
DR and a limit (a rule for which variants are taken to HTR):
  first_any  the number of the first skeleton with a within-goal solution among those variants.  This is the
             skeleton the page counts: "within-goal on #1", "skeletons checked for 75% / 90%";
  HTRs on skeleton #1 the variants taken to HTR on the first skeleton (the page's measure of the work);
  HTRs per skeleton   the variants taken to HTR on skeletons 1..first_any, each skeleton in full, over first_any;
  missed     no within-goal solution on any skeleton (the DR itself being within goal: its optimal is);
  h_all      the variants taken to HTR on all the skeletons.
`cases[case]['all']` has these over all the skeletons (K=None), `cases[case]['lim']` over the app's own choice, the
first K = 8 of them.  There the app's own last line, "Found N on skeleton #K", is kept too: `found`, the shortest
within-goal solution on the 8, and `first`, the first skeleton with a solution of that length, which is first_any
or later.  `check` compares them with what the app itself printed, DR by DR.

A group of tapp.py's `groups` is [spare moves, two more quarter turns, L, variants listed, most quarter turns in a
row, premove pass, place in the other order]."""
import sys, os, json, collections
import numpy as np
from tcommon import BYQT

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../out/meta')
K_APP, SPARE_APP = 8, 2
NEVER = 10**9
MAIN = ('b5', 'b4', 'b3', 'b2', 'b1', 'b0', 'app', 'a0', 'a2', 'a3', 'a4', 'simple', 'comp', 'cap5', 'b1cap5', 'b2cap5', 'nopass', 'preonly')
GRID_K = (2, 4, 6, 8, 12, 16, None)
GRID_SPARE = (2, 1, 0)


def walk(rec, name, K=K_APP, spare=SPARE_APP, null_ext=True, by_length=False, ext=True):
    """The app's answer under a limit: K skeletons checked, among the ones with `spare` or more spare moves; without
    the extensions that have a cancelling pair (`null_ext` off); with the extensions among the other skeletons, by
    the length of their HTR (`by_length`), instead of after them; without any extension, on the skeletons with the
    DR's own quarter turns only (`ext` off)."""
    G = rec['groups']
    idx = [i for i, g in enumerate(G) if g[0] >= spare and (null_ext or not (g[1] and g[4] == 2)) and (ext or not g[1])]
    if by_length: idx.sort(key=lambda i: G[i][6])
    rest = idx[K:] if K else []
    if K: idx = idx[:K]
    n, best = rec['lim'][name]
    ns = [n[i] for i in idx]; bs = [best[i] for i in idx]
    hit = [b for b in bs if b]
    found = min(hit) if hit else 0
    first = bs.index(found) + 1 if found else NEVER
    first_any = next(j + 1 for j, b in enumerate(bs) if b) if found else NEVER
    return dict(found=found, first=first, first_any=first_any, h_to=sum(ns[:first]) if found else NEVER, h_all=sum(ns), nsk=len(idx), ns=ns,
                later=min([best[i] for i in rest if best[i]], default=0))


def quantile(v, share=0.5):
    """The value that `share` of them are at most (NEVER: never reached); None when fewer are reached."""
    v = sorted(v)
    if not v: return None
    x = v[int(np.ceil(share * len(v))) - 1]
    return None if x >= NEVER else float(x)

def med(v): return float(np.median(v)) if len(v) else None


def summary(recs, name, full=True, **how):
    """One limit on one corner case's DRs."""
    ws = [(r, walk(r, name, **how)) for r in recs]
    wg = [(r, w) for r, w in ws if r['opt'] <= r['goal']]
    fnd = [(r, w) for r, w in wg if w['found']]
    K = how.get('K', K_APP)
    out = dict(drs=len(recs), wg=len(wg), found=len(fnd), miss=1 - len(fnd) / len(wg) if wg else 0.0,
               optimal=sum(w['found'] == r['opt'] for r, w in fnd) / len(wg) if wg else 0.0,
               skel_p50=quantile([w['first'] for _, w in wg]), htr_p50=quantile([w['h_to'] for _, w in wg]),
               nsk_med=med([w['nsk'] for _, w in ws]), h_all_med=med([w['h_all'] for _, w in ws]))
    if not full: return out
    out.update(
        skel_p75=quantile([w['first'] for _, w in wg], 0.75), skel_p90=quantile([w['first'] for _, w in wg], 0.9),
        skel_mean_found=float(np.mean([w['first'] for _, w in fnd])) if fnd else None,
        # the first skeleton with any within-goal solution: the skeletons to check for half, 75% and 90% of the
        # within-goal DRs to have one (None: the limit never gets that far)
        any_p50=quantile([w['first_any'] for _, w in wg]), any_p75=quantile([w['first_any'] for _, w in wg], 0.75),
        any_p90=quantile([w['first_any'] for _, w in wg], 0.9),
        differ=sum(w['first_any'] != w['first'] for _, w in fnd),         # DRs where that is not the skeleton of the shortest solution
        dist=[sum(w['first'] == k for _, w in wg) for k in range(1, (K or 40) + 1)],
        within={str(k): sum(w['first'] <= k for _, w in wg) / len(wg) if wg else 0.0 for k in range(1, (K or 16) + 1)},
        within_any={str(k): sum(w['first_any'] <= k for _, w in wg) / len(wg) if wg else 0.0 for k in range(1, (K or 16) + 1)},
        # HTRs per skeleton: per DR, HTRs to finish / skeletons to finish; and over the skeletons themselves
        hps_dr_med=med([w['h_to'] / w['first'] for _, w in fnd]),
        hps_med=med([n for _, w in fnd for n in w['ns'][:w['first']]]),
        # the same up to the first skeleton with any within-goal solution (each skeleton in full, that one included)
        hps_any_dr_med=med([sum(w['ns'][:w['first_any']]) / w['first_any'] for _, w in fnd]),
        hps_any_med=med([n for _, w in fnd for n in w['ns'][:w['first_any']]]),
        # HTRs on skeleton #1: over all the DRs that have a skeleton, and over the within-goal ones
        hps_first_med=med([w['ns'][0] for _, w in ws if w['ns']]), first_wg_med=med([w['ns'][0] for _, w in wg if w['ns']]),
        first_none=float(np.mean([w['ns'][0] == 0 for _, w in ws if w['ns']])) if any(w['ns'] for _, w in ws) else None,
        no_skeleton=sum(not w['ns'] for _, w in ws),
        # everything the app checks on a DR, within goal or not: HTRs per skeleton, skeletons with none
        hps_all_med=med([n for _, w in ws for n in w['ns']]),
        empty_share=float(np.mean([n == 0 for _, w in ws for n in w['ns']])) if ws else None,
        # a missed DR: where its within-goal solution is (the first of these that holds)
        why=dict(collections.Counter(why(r, w, name) for r, w in wg if not w['found'])))
    return out


def why(rec, w, name):
    """Why the app's choice of skeletons misses a within-goal DR under this limit."""
    if w['later']: return 'later'                               # on a skeleton past the Kth
    n, best = rec['lim'][name]
    if any(b for g, b in zip(rec['groups'], best) if g[0] < SPARE_APP): return 'spare'      # on one with fewer spare moves
    if name == 'app' and rec['left_best']: return 'run3'        # on one with three quarter turns in a row
    # on no skeleton of the list among the variants with P <= 1.  The records (trec.py) say more: they hold a
    # within-goal solution with a second move before 2qt ('p2'), or none at all ('outside': the DR's within-goal
    # solutions are on skeletons with four or more quarter turns more than the DR)
    if 'rec_best' in rec: return 'p2' if rec['rec_best'] else 'outside'
    return 'none'


def versus(recs, a, b, **how):
    """Within-goal DRs with a solution found under limit a and none under b, and the other way round."""
    lost = gained = 0
    for r in recs:
        if r['opt'] > r['goal']: continue
        fa, fb = walk(r, a, **how)['found'], walk(r, b, **how)['found']
        lost += bool(fa) and not fb; gained += bool(fb) and not fa
    return dict(lost=lost, gained=gained)


def main(m, src='tapp'):
    """src: 'tapp' (the lines of the solver app's run) or 'trec' (the same lines from the stored records, trec.py)."""
    recs = [json.loads(l) for l in open(f'{OUT}/{src}{m}.jsonl')]
    errors = [r for r in recs if 'error' in r]
    skipped = [r for r in recs if 'skip' in r]
    recs = [r for r in recs if 'error' not in r and 'skip' not in r]
    assert len({r['dr'] for r in recs}) == len(recs)
    res = dict(m=m, src=src, k=K_APP, spare=SPARE_APP, drs=len(recs), skipped=len(skipped), errors=[dict(dr=r['dr'], error=r['error']) for r in errors], cases={})
    # the tally against the app's own answer, DR by DR
    chk = collections.Counter()
    for r in recs:
        if 'app' not in r: continue          # (lines from the records: no answer of the app to compare with)
        w = walk(r, 'app'); a = r['app']
        chk['n'] += 1
        chk['list'] += bool(a['same_list']) and a['skeletons'] == w['nsk']
        chk['found'] += a['found'] == w['found']
        chk['first'] += (a['first'] or NEVER) == w['first']
        chk['htrs'] += a['htrs'] == w['h_all']
    res['check'] = dict(chk)
    for case in BYQT[m]:
        rs = [r for r in recs if r['case'] == case]
        C = res['cases'][case] = dict(drs=len(rs), wg=sum(r['opt'] <= r['goal'] for r in rs), lim={}, grid={})
        for name in MAIN: C['lim'][name] = summary(rs, name)
        # the same with no cap on the number of skeletons: every skeleton of the list with 2 or more spare moves
        C['all'] = {name: summary(rs, name, K=None) for name in MAIN}
        # the app's other options: skeletons checked, minimum spare moves, null extensions, the order of the extensions
        for name in ('app', 'b1', 'b2'):
            C['grid'][name] = {f"{K or 'all'}/{sp}": summary(rs, name, full=False, K=K, spare=sp) for K in GRID_K for sp in GRID_SPARE}
        C['opts'] = dict(no_null=summary(rs, 'app', null_ext=False), by_length=summary(rs, 'app', by_length=True))
        C['opts_all'] = dict(no_null=summary(rs, 'app', null_ext=False, K=None), by_length=summary(rs, 'app', by_length=True, K=None),
                             no_ext=summary(rs, 'app', ext=False, K=None))
        C['versus_all'] = dict(pass_added=versus(rs, 'nopass', 'app', K=None), pass_instead=versus(rs, 'nopass', 'preonly', K=None),
                               hcap=versus(rs, 'a0', 'app', K=None), bound=versus(rs, 'b1', 'app', K=None), cap5=versus(rs, 'app', 'cap5', K=None))
        # DRs where the first skeleton with a within-goal solution is not the solver's #K (the skeleton of its shortest)
        C['differ'] = []
        for r in rs:
            w = walk(r, 'app')
            if w['found'] and w['first_any'] != w['first'] and len(C['differ']) < 20:
                bs = [b for g, b in zip(r['groups'], r['lim']['app'][1]) if g[0] >= SPARE_APP][:K_APP]
                C['differ'].append(dict(scramble=r['scramble'], first_any=w['first_any'], first=w['first'], len_any=bs[w['first_any'] - 1], found=w['found'], opt=r['opt']))
        # the premove pass and the cap on the moves to HTR: within-goal DRs lost and gained
        C['versus'] = dict(pass_added=versus(rs, 'nopass', 'app'), pass_instead=versus(rs, 'nopass', 'preonly'),
                           hcap=versus(rs, 'a0', 'app'), hcap2=versus(rs, 'app', 'a2'), bound=versus(rs, 'b1', 'app'), cap5=versus(rs, 'app', 'cap5'))
        # the list itself, per DR: skeletons listed, the ones with 2 or more spare moves by quarter turns and cancelling
        # pair, the ones left out for three quarter turns in a row; DRs with more than K to check
        sp = lambda r, f: sum(g[0] >= SPARE_APP and f(g) for g in r['groups'])
        C['list'] = dict(listed_med=med([len(r['groups']) for r in rs]), spare_med=med([sp(r, lambda g: True) for r in rs]),
                         own_med=med([sp(r, lambda g: not g[1]) for r in rs]), more_plain_med=med([sp(r, lambda g: g[1] and g[4] < 2) for r in rs]),
                         more_pair_med=med([sp(r, lambda g: g[1] and g[4] == 2) for r in rs]),
                         left_out_med=med([r['left_out'] for r in rs]),
                         over_k=float(np.mean([sp(r, lambda g: True) > K_APP for r in rs])) if rs else 0.0)
        x = C['lim']
        print(case, C['drs'], C['wg'], {n: (x[n]['skel_p50'], x[n]['hps_dr_med'], x[n]['htr_p50'], round(100 * x[n]['miss'], 1)) for n in ('b4', 'b3', 'b2', 'b1', 'app')}, flush=True)
    print('check', res['check'], 'errors', len(errors), 'skipped', len(skipped))
    json.dump(res, open(f'{OUT}/{src}{m}.json', 'w'), indent=1)


if __name__ == '__main__':
    main(int(sys.argv[1]), *sys.argv[2:3])
