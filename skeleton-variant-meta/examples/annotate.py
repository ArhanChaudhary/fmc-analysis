#!/usr/bin/env python
"""Annotated example solves with the skeleton/variant meta, in the layout of the "Advanced DR Bounding Examples" doc.

usage: annotate.py [options] INPUT [INPUT ...]  INPUT: an id as in data/scrambles.jsonl and data/generated.jsonl
                                                (2c3-01, ...), `all` for all of them, a scramble (any face turns
                                                that leave a DR, quoted as one argument), or @FILE with one scramble
                                                per line (blank lines and lines starting with # left out).  A
                                                scramble's report is also printed; a DR on F/B or R/L is gone through
                                                turned onto U/D and written back on its own axis
       --skeletons K                            skeletons gone through (default 8; a skeleton and its mirror on the
                                                other side count as one; 0: all)
       --spare K                                ... taken from the ones with at least K spare moves (default 2)
       --hard K                                 hard-to-find solutions shown from the other skeletons (default 3)
       --cap K                                  drop the variants with P+S+T > K, as the write-up does with 5
                                                (default: no cap)
       --hcap K                                 skip a variant whose HTR is more than G - K moves away (default 1,
                                                the write-up's cap; 0: no cap)
       --slack K                                the bound P+S+T+N has to stay K under the spare moves (default 0)
       --out DIR                                where the solver's lines are cached and ID.md goes (default out/)
       --doc FILE                               also write the examples document: the corner cases from 2c4 to 4a1
                                                (ORDER), the scrambles of each as given
       --unsolved K                             ... with at most K scrambles with no within-goal solution per
                                                corner case, at the end of its section (default 1; -1: all)
       --keep-order                             ... with the corner cases in the order of the scramble list
       --reread                                 have the solver read every printed within-goal solution again

What is printed, per scramble, is what the solver (`drvar metaannot`, dr-variants/research/drvar/src/annot.rs) finds
with the meta of skeleton-variant-meta/report/WRITEUP.md:

  - the skeletons in order of their moves to HTR, then most pairs after each quarter turn, a skeleton and the
    skeleton the inverse reads its solutions on together (normal first);
  - per skeleton side, every variant with P <= 1, L+P+S+T+N <= G and its HTR at most G-1 moves away, taken to
    HTR; N is the corner-case-aware bound, reflected slices counted (RULES), or the mirror floor.  Shown are the
    solutions within goal and one variant that is no good, the one with the most pairs right after its last
    insertion;
  - a skeleton of 3 or more quarter turns that ends with its last one (HH corners) first with that quarter turn as
    a premove on the other side (`reduced`: the DR that is left, one move less to spend, no mirror floor), then
    linearly;
  - up to --hard solutions within goal from the skeletons that are not gone through.

A 0c0 DR is gone through as a 2qt one (goal 12).  A 4a1 DR has goal 12; its own skeleton has one quarter turn, no
approach and no setup to 2qt, so its variants read +T(+N) and have no mirror floor.

Each variant gets its line (setup, the NISS@1qt edges, +P+S+T(+N)) and its moves from 2qt on: the whole solution
with its length when it is within goal, the moves up to HTR and "no good" when it is not.  A slice of the edges is
good or bad; a good slice whose must-have edges lie on the opposite side of the corners is "good/reflected".

Moves are the solver's choice of U or D for each turn (annot.rs `human`), and a finish is leave-slice up to a turn
of both layers.  Every within-goal solution is replayed on a sticker model (judging-a-dr's fmccube) from the doc's
own scramble and read again as a whole by the solver; every "no good" line is checked to end on a state whose
U/D-layer stickers all sit on their own axis.  With --reread the solver's own command (`drvar metaread`) also reads
each within-goal solution with 2 or more quarter turns that ends with the centres in place and has no premove.

The scrambles: data/scrambles.jsonl (scrambles.py, from the Advanced DR Bounding Examples doc) and
data/generated.jsonl (add_generated.py, from the subset generator's page through subsets_page.mjs).

Not printed, because the solver does not have it: fixable / unfixable and locked slices, the name of an insertion
(corner swap, slice, floppy swap), cs-parity, and a NISS in the middle of a skeleton."""
import sys, os, re, json, subprocess, argparse, collections, random, hashlib, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, '/data/fmc/judging-a-dr/research/tool')
import fmccube as fc

DRVAR = '/data/fmc/dr-variants/research/drvar/target-annot/release/drvar'
# reads a pasted scramble for the solver (skeleton-variant-meta/app/solver, `cargo build --release --bin prepare`):
# its DR's axis, the faces renamed onto U/D, DR moves, subset
PREPARE = '/data/fmc/skeleton-variant-meta/app/solver/target/release/prepare'
# the bounds of Advanced DR Bounding as the doc has them on 9 Dec 2026, with the reflected slices
# (dr-variants/research/meta/rule_bounds_1209.py).  The corner-case-aware table is the doc's but for one cell, HH
# with no bad slice, fr=1 and exactly one reflected slice: +5 here, where the doc's +7 is over the shortest finish
RULES = '/data/fmc/dr-variants/research/out/meta/rules_1209.tsv'
REFLECTED = True          # ... which count reflected slices: the solver's lines must have been made with such rules
BOUND = 1                 # column of the corner-case-aware bound in the rules file (0 simple, 2 comprehensive)
PMAX = 1                  # approaches to 2qt with at most this many extra moves
# the write-up's meta also drops the variants with P+S+T > 5.  The examples keep them (None), to show every
# solution the bound lets through; 5 puts the cap back
CAP = None
OPEN = 99                 # what the solver is given for no cap
# a variant is checked when its lower bound P+S+T+N is at most the spare moves minus SLACK.  The write-up's meta has
# 0 (L+P+S+T+N <= G); 1 asks for a bound strictly under the spare moves
SLACK = 0
# the write-up's cap on the HTR itself: a variant is checked only when its HTR is at most G - HCAP moves away (after a
# premove: of the goal that is left, so the premove counts as a move to HTR).  The write-up has 1: at G moves there
# is no move left for a finish.  0: no cap
HCAP = 1
SKELETONS = 8             # skeletons gone through (a skeleton and its mirror on the other side count as one)
SPARE = 2                 # ... among the ones with at least this many spare moves
HARD = 3                  # finishes within goal shown from the skeletons that are not gone through
# of the variants that are no good, one is shown per approach to 2qt: the first of a skeleton's list in its place,
# the others together at the end of the list, under one line "N more near-miss HTRs" (NEAR_MISS) that the web app
# shows collapsed
NEAR_MISS = '{n} more near-miss HTR{s}'
# a skeleton of 3 or more quarter turns that ends with its last one (HH corners): 'premove' = the DR left after that
# quarter turn is made on the other side, in place of the skeleton; 'both' = that and then the skeleton in full;
# 'full' = the skeleton in full, no premove
HH = 'both'
# extensions to extra qt (skeletons with 2 more quarter turns than the DR): ordered among the other skeletons by the
# length of their shortest HTR ('length'), or only after all the skeletons with no extra quarter turns ('after')
EXT_ORDER = 'after'
# extensions with a null insertion (two quarter turns in a row, such as U U'): included or left out.  A null
# insertion directly before or after a quarter turn (three or more in a row) is always left out (`qt_run`)
NULL_EXT = True
# the document: the corner cases in this order (the ones not named here after them, as they come), and per corner
# case at most UNSOLVED examples whose DR has no within-goal solution (optimal over the goal), after the others
# (None: all of them, where they stand)
ORDER = ['2c4', '2c3', '0c0', '4b3', '4b2', '4a2', '4a1']
REVERSE = True            # False: the corner cases in the order of the scramble lists
UNSOLVED = 1
EASY_FIRST = True         # the examples of a corner case by the skeleton their shortest solution is first found on
# a section of the scramble lists under the name it has in the document: the "4b3" scrambles of the Advanced DR
# Bounding Examples doc are the subset generator's 4c3 (4a3 and 4b3 together)
NAME = {'4b3': '4c3'}
# the web app, from the examples page: the document's scrambles are links to it (APP#s=SCRAMBLE)
APP = 'app/'
# a section whose DRs are not gone through with their own quarter turns: the quarter turns the solver takes them
# with.  A 0c0 DR is gone through as a 2qt one
SOLVE_QT = {'0c0': '2'}
# the goal, in moves to leave-slice, for a DR of 0-2 / 3 / 4 or more quarter turns (the quarter turns are the last
# digit of the corner case: 4a1 has 1, 2c3 has 3).  A 0c0 DR has goal 12 with these, and so has a 4a1 DR
GOALS = (12, 13, 14)
QT = {'U', "U'", 'D', "D'"}
F_FIRST = {'F-D', 'F-V', 'D-D'}     # corner kinds whose F edges are named first, as in the doc


def scrambles():
    """The scrambles by id: the ones of the "Advanced DR Bounding Examples" doc (data/scrambles.jsonl, scrambles.py),
    then the ones generated since on the subset generator's page (data/generated.jsonl, add_generated.py)."""
    files = [f'{HERE}/data/scrambles.jsonl', f'{HERE}/data/generated.jsonl']
    return {x['id']: x for f in files if os.path.exists(f) for x in map(json.loads, open(f))}


def solver_args(x):
    """The quarter turns (`-`: the DR's own) and the goal the solver takes scramble x with."""
    qt = int(x['section'][-1])
    return SOLVE_QT.get(x['section'], '-'), str(GOALS[min(max(qt, 2), 4) - 2])


def rules_id():
    """The fingerprint the solver prints of its rules file's text (`rules` on the DR's line: FNV-1a, 64 bits, in
    hex), for RULES."""
    h = 0xcbf29ce484222325
    for b in open(RULES, 'rb').read():
        h = ((h ^ b) * 0x100000001b3) & 0xffffffffffffffff
    return f'{h:016x}'


def dump(x, outdir, fresh=False):
    """The solver's lines for one scramble (cached).  Cached lines that were made with other arguments or with
    another rules file (the doc's table has changed before) are refused."""
    path = f'{outdir}/{x["id"]}.jsonl'
    m, g = solver_args(x)
    if fresh or not os.path.exists(path):
        cmd = [DRVAR, 'metaannot', RULES, x['dr_scramble'], m, str(PMAX), str(CAP or OPEN), g]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode:
            sys.exit(f'drvar failed on {x["id"]}: {r.stderr[-400:]}')
        open(path, 'w').write(r.stdout)
    rows = [json.loads(l) for l in open(path)]
    if rows[0]['pmax'] < PMAX or rows[0]['cap'] < (CAP or OPEN) or (g != '-' and rows[0]['goal'] != int(g)):
        sys.exit(f"{path} was made with P <= {rows[0]['pmax']}, P+S+T <= {rows[0]['cap']}, goal {rows[0]['goal']}: run again with --fresh")
    if rows[0].get('refl', False) != REFLECTED or rows[0].get('rules') != rules_id():
        sys.exit(f"{path} was made with other rules than {os.path.basename(RULES)}: run again with --fresh")
    return rows


class Variant:
    """One HTR, read against its own skeleton, and what the meta does with it."""

    def __init__(self, c, goal, floor=True):
        q, e = c['q'], c['e']
        self.c, self.q, self.side = c, q, c['side']
        # a skeleton with one quarter turn (a 1qt DR's own) has no state with 2 quarter turns left: no approach and
        # no setup to a 2qt trigger, only the extra moves before its quarter turn, T
        self.P, self.S, self.T = (0, 0, e[0]) if q == 1 else (sum(e[:q - 2]), e[q - 2], e[q - 1])
        self.L, self.spare = c['L'], goal - c['L']
        self.N = c['nb'][BOUND]
        # the mirror floor (step 4): the smallest N this side has to cover
        mid = e[3] if q == 6 else 0
        self.floor = {1: 0, 2: self.S, 3: self.P, 4: self.P - self.T}.get(q, self.P - mid - self.S - self.T) if floor else 0
        pst = self.P + self.S + self.T
        fixed = self.P <= PMAX and (CAP is None or pst <= CAP)
        assert 'h' in c or not fixed, 'the solver wrote out every class the examples check'
        self.listed = fixed and pst + max(0, self.floor) <= self.spare          # before the bound
        self.bound_ok = fixed and pst + max(self.N, self.floor) <= self.spare - SLACK   # steps 3-5
        # ... and its HTR is near enough to leave a move for the finish
        self.finished = self.bound_ok and not (HCAP and c['wl'] > goal - HCAP)
        # the solver's `total` is the class's best finish with the centres in place, `htot` its best up to a turn of
        # both layers.  They differ when the best of the four HTR states a half turn of a layer apart is the one a
        # path with two quarter turns and no U2 does not end on; up to the turn it is one of the other three
        self.total = min(c['total'], c.get('htot', c['total']))
        self.within = self.total <= goal
        self.order = (pst, self.P, self.S, self.T, self.N)
        # true pairs in the U and D layers right after the last insertion: among the variants of one skeleton with
        # one (P, S, T, N), the ones with more pairs are taken first
        self.pairs, self.group, self.gsize = c['pairs'], self.order[1:], 1
        self.passno = 0           # 1, 2: the pass this variant is taken to HTR in; 0: it is not
        self.red = c.get('red')   # after a premove (a skeleton that ends with its last quarter turn): how it goes

    def reading(self):
        """(L, P, S, T, N, moves to HTR) as the variant's line reads them: its own, or after a premove the other
        way's when that is the way its printed moves go."""
        sh = (self.red or {}).get('show')
        if not sh:
            return self.L, self.P, self.S, self.T, self.N, self.c['wl']
        q, e = self.q, sh['e']
        P, S, T = (0, 0, e[0]) if q == 1 else (sum(e[:q - 2]), e[q - 2], e[q - 1])
        return sh['L'], P, S, T, sh['nb'][BOUND], sh['wl']

    def tuple(self):
        _, P, S, T, N, _ = self.reading()
        if self.q == 1:
            return f'+{T}(+{N})'
        head = f'+{P}' if self.q > 2 else ''
        return f'{head}+{S}+{T}(+{N})'

    def premove(self):
        """After a premove: that quarter turn, on the other side."""
        return self.red['pre'] if self.red else None

    def approach(self):
        return ' '.join(self.c['h'].split()[:self.c['ha2']])

    def member(self):
        """The moves to print, as the solver wrote them (`h` of drvar metaannot: a member that reads like its
        class, each U/D turn on the face a solver turns, the finish up to a turn of both layers): the best finish
        when it is within goal, else a shortest way to this HTR.  With the NISS@1qt case of the HTR it lands on."""
        c = self.c
        assert c['hrot'] in (0, 2), 'a printed path ends on HTR with the centres in place'
        assert c['ha2'] == c['a2']
        n = len(c['h'].split())
        if self.within:
            assert c['htot'] == self.total, 'the printed moves are the best of their class'
        elif not self.red:
            assert n == c['wl'] and c['hL'] == self.L and c['he'] == c['e'] and c['htot'] == self.total
        if 'members' in c:
            short = [m for m in c['members'] if m['len'] == c['wl']]
            assert short and all(m['L'] == self.L and m['e'] == c['e'] for m in short), 'members read like their class'
            case = lambda m: (m['fe'], m['re'], m['bf'], m['br'], m['rf'], m['rr'], m['fr'])
            assert min(m['n'][BOUND] for m in short) == self.N and len({case(m) for m in short}) == 1
            if not self.within:
                assert (c['hfe'], c['hre'], c['hbf'], c['hbr'], c['hrf'], c['hrr'], c['hfr']) == case(short[0])
        r = (self.red or {}).get('show') or c
        return dict(w=c['h'], finish=c['hfin'], len=n, kind=r['hkind'], fe=r['hfe'], re=r['hre'], bf=r['hbf'], br=r['hbr'],
                    rf=r['hrf'], rr=r['hrr'], fr=r['hfr'])


def group_sizes(vs):
    """How many of the variants the meta finishes on one skeleton side share each (P, S, T, N)."""
    size = collections.Counter(v.group for v in vs if v.finished)
    for v in vs:
        v.gsize = size[v.group]


def reduced(rows):
    """The premove route.  A skeleton of 3 or more quarter turns that ends with its last one (HH corners) is not gone
    through as it stands: that quarter turn is made first on the other side, and what is left on this side is a DR
    with one quarter turn fewer and one move less to spend (`rdr`, `rskel`, `rcls` of drvar metaannot).  The turn
    can go either way, so each HTR of what is left is listed twice (`dir`); here the two are put together: the
    reading is the one after the turn that leaves the shorter skeleton, the bound and the finish are the better of
    the two.  -> {(side, route of the HH skeleton): dict(classes, kind, q, pre)}; no classes when another HH skeleton
    with the same left-over came first."""
    rdr = {(r['side'], r['dir']): r for r in rows if r['t'] == 'rdr'}
    rsk = {(r['side'], r['dir'], r['route']): r for r in rows if r['t'] == 'rskel'}
    cls = collections.defaultdict(dict)
    for c in rows:
        if c['t'] == 'rcls':
            cls[(c['side'], c['key'])][c['dir']] = c
    r1to0 = {(side, ds[1]['route']): ds[0]['route'] for (side, _), ds in cls.items() if len(ds) == 2}

    def block(side, d, route):
        if d == 0:
            return (side, 0, route)
        return (side, 0, r1to0[(side, route)]) if (side, route) in r1to0 else (side, 1, route)

    blocks = collections.defaultdict(list)
    for (side, _), ds in cls.items():
        d = min(ds)
        blocks[block(side, d, ds[d]['route'])].append(ds)
    out, taken = {}, set()
    hh = sorted((r for r in rows if r['t'] == 'skel' and 'rroute' in r), key=lambda r: (r['L'], r['q'], r['shape'], r['route']))
    for sk in hh:
        side, k = sk['side'], (sk['side'], sk['route'])
        ids = [b for b in (block(side, d, sk['rroute'][d]) for d in (0, 1)) if b in blocks]
        out[k] = dict(classes=[], kind=None, q=sk['q'] - 1, pre=None, why='nothing in reach')
        if not ids:
            continue
        if ids[0] in taken:
            out[k]['why'] = 'same left-over as an earlier skeleton'
            continue
        taken.add(ids[0])
        items = blocks[ids[0]]
        L = {d: min(ds[d]['L'] for ds in items if d in ds) for d in (0, 1) if any(d in ds for ds in items)}
        # the premove is the skeleton's own last quarter turn (`rdir`), unless only the other way is in reach
        dstar = min(L, key=lambda d: (L[d], d != sk['rdir']))
        kinds = {ds[dstar]['kind'] for ds in items if dstar in ds}
        assert len(kinds) == 1 and all(ds[dstar]['L'] == L[dstar] and ds[dstar]['q'] == sk['q'] - 1 for ds in items if dstar in ds), 'one left-over skeleton'
        kind = kinds.pop()
        # the whole skeleton as it is turned after the premove: all but its last quarter turn, then that turn
        # the whole skeleton as it is gone through: what is left of it after the premove (one way to write that),
        # then the premove's quarter turn.  Quarter turns in a row are written on the two layers in turn.
        left = next(iter(ds[dstar]['route'] for ds in items if dstar in ds))
        body = rsk[(side, dstar, left)]['form'].split() if (side, dstar, left) in rsk else sk['rform'][dstar].split()
        full = body + [rdr[(side, dstar)]['last']]
        for i in range(len(full) - 2, -1, -1):
            if full[i] not in QT:
                break
            if full[i][0] == full[i + 1][0]:
                full[i] = 'UD'[full[i][0] == 'U'] + full[i][1:]
        full = ' '.join(full)
        out[k].update(kind=kind, pre=rdr[(side, dstar)]['pre'], L=L[dstar], why='', full=full)
        goal = rdr[(side, dstar)]['goal']
        best = lambda x: min(x['total'], x.get('htot', x['total']))
        for ds in items:
            if dstar not in ds:
                continue
            c = dict(ds[dstar])
            c['nb'] = [min(x['wl'] + x['lc'] + x['nb'][i] for x in ds.values()) - c['wl'] - c['lc'] for i in range(len(c['nb']))]
            c['total'] = min(best(x) for x in ds.values())
            df = dstar
            if 'h' in c and c['total'] <= goal:
                # within goal: the finish of the way that is shorter
                df = min((d for d in ds if 'h' in ds[d]), key=lambda d: (ds[d]['htot'], d != dstar))
                for f in ('h', 'hfin', 'htot', 'hrot', 'hcut', 'ha2', 'hL', 'he', 'hread'):
                    c[f] = ds[df][f]
                assert c['htot'] == c['total']
            # `pre`: the premove these moves are made after (the other way's when its finish is the one printed);
            # `show`: the reading after that premove (its corner case, edges and extra moves can differ from the
            # other way's), for the variant's line
            c['red'] = dict(pre=rdr[(side, df)]['pre'], last=rdr[(side, df)]['last'], lead=rdr[(side, dstar)]['last'], same=df == dstar)
            if df != dstar:
                c['red']['show'] = {f: ds[df][f] for f in ('L', 'e', 'nb', 'wl', 'hkind', 'hfe', 'hre', 'hbf', 'hbr', 'hrf', 'hrr', 'hfr', 'hcsp')}
            out[k]['classes'].append(c)
    return out


RING = ['F', 'R', 'B', 'L']


def image(moves):
    """A solution up to which of U and D is turned: every D turn written as the same U turn, the side moves after it
    renamed to match (U F2 and D R2 are the same two moves), and two side moves on one axis put in one order."""
    rot, out = 0, []
    for t in moves:
        f, suf = t[0], t[1:]
        if f in 'UD':
            if f == 'D':
                rot = (rot - {'': 1, '2': 2, "'": 3}[suf]) % 4
            out.append('U' + suf)
        else:
            out.append(RING[(RING.index(f) + rot) % 4] + suf)
    for i in range(len(out) - 1):
        a, b = out[i][0], out[i + 1][0]
        if a in RING and b in RING and RING.index(a) % 2 == RING.index(b) % 2 and a > b:
            out[i], out[i + 1] = out[i + 1], out[i]
    return tuple(out)


def dturns(w):
    return sum(t[0] == 'D' for t in w.split())


def split(m, a2):
    """approach, setup, the rest (from the first quarter turn of the trigger on)."""
    w = m['w'].split()
    rest = w[a2:]
    i = next(i for i, t in enumerate(rest) if t in QT)
    return w[:a2], rest[:i], rest[i:]


def edges(m):
    """The NISS@1qt edges of a variant: each slice good or bad, and a good slice reflected (its must-have edges
    have the right H/D/V arrangement on the opposite side of the corners), as the doc writes it."""
    assert not (m['bf'] and m['rf']) and not (m['br'] and m['rr']), 'only a good slice is reflected'
    f = f"F{m['fe']} ({'bad' if m['bf'] else 'good/reflected' if m['rf'] else 'good'})"
    r = f"R{m['re']} ({'bad' if m['br'] else 'good/reflected' if m['rr'] else 'good'})"
    a, b = (f, r) if m['kind'] in F_FIRST else (r, f)
    # for DD corners the direction of the last quarter turn flips fr, and the bound does not use it
    return f'{a} and {b}' + (', fr=1' if m['fr'] and m['kind'] != 'D-D' else '')


def par(moves, side):
    s = moves if isinstance(moves, str) else ' '.join(moves)
    return f'({s})' if side == 'I' else s


# --- checks on the printed moves, on the sticker model -----------------------------------------------------------
AXIS = {'F': 'FB', 'B': 'FB', 'R': 'RL', 'L': 'RL', 'U': 'UD', 'D': 'UD'}
FACE_AXIS = {(1, 0, 0): 'RL', (-1, 0, 0): 'RL', (0, 1, 0): 'UD', (0, -1, 0): 'UD', (0, 0, 1): 'FB', (0, 0, -1): 'FB'}


def state(scramble, side, moves):
    start = fc.parse(scramble) if side == 'N' else fc.invert(fc.parse(scramble))
    return fc.apply(fc.solved(), start + fc.parse(moves if isinstance(moves, str) else ' '.join(moves)))


def ls_solved(st):
    sol = fc.solved()
    return all(st[k] == sol[k] for k in st if k[0][1] != 0)


def ls_solved_turn(st):
    """Solved up to the E slice and up to a turn of both layers together: how many quarter turns off, or None."""
    for j in range(4):
        if ls_solved(st):
            return j
        st = fc.apply(st, fc.parse("U D'"))
    return None


def bad_edges(scramble):
    """U/D-layer edges whose side sticker is off its axis, counted on the sticker model (the doc's 8e, 6e, ...)."""
    st = fc.apply(fc.solved(), fc.parse(scramble))
    return sum(AXIS[st[k]] != FACE_AXIS[tuple(k[1])] for k in st
               if k[0][1] != 0 and k[1][1] == 0 and sum(v != 0 for v in k[0]) == 2)


def section_of(subset):
    """The section of a DR, as in the scramble files, from its subset as the solver names it ("4c3 4e" ...): its
    corner case, under the section name it is shown with (NAME: the 4b3 section is shown as 4c3)."""
    corners = subset.split()[0]
    return {shown: sec for sec, shown in NAME.items()}.get(corners, corners)


# a move in the text: a face letter with 2 or ' or nothing, standing alone (not in "L=7", "RD", "FH")
MOVE_RE = re.compile(r"(?<![\w=])([URFDLB])(2|')?(?![\w=/])")
# a corner or edge case name: F or R (the side axes), then the type: "FV corners", "RD (good)", "RV (good/reflected)"
CASE_RE = re.compile(r"(?<![\w=])([FR])([HVD])(?= corners| \((?:good|good/reflected|bad)\))")
AXIS_FACE = {'U': 'U', 'D': 'U', 'F': 'F', 'B': 'F', 'R': 'R', 'L': 'R'}


def unrotate(text, rename):
    """The text of a DR on F/B or R/L, which is gone through turned onto U/D by renaming faces (`rename`: what U R F
    D L B became), with every move renamed back, and the axis letter of each corner and edge case name (the text's F
    and R axes are other axes of the scramble as given: on F/B, the text's F axis is U/D)."""
    back = {to: face for face, to in zip('URFDLB', rename)}
    text = MOVE_RE.sub(lambda m: back[m.group(1)] + (m.group(2) or ''), text)
    return CASE_RE.sub(lambda m: AXIS_FACE[back[m.group(1)]] + m.group(2), text)


def from_scrambles(scrambles_):
    """Scramble records for pasted scrambles, read by PREPARE: {id, section, scramble (turned onto U/D), dr_scramble,
    rename}, the id from the scramble (so a cached solver output is always its own); or an error message."""
    r = subprocess.run([PREPARE], input='\n'.join(scrambles_) + '\n', capture_output=True, text=True)
    if r.returncode:
        sys.exit(f'prepare failed: {r.stderr[-400:]}')
    out = []
    for s, line in zip(scrambles_, r.stdout.splitlines()):
        p = json.loads(line)
        if not p['ok']:
            out.append((s, p['error']))
            continue
        out.append((s, dict(id='scramble-' + hashlib.sha1(p['scramble'].encode()).hexdigest()[:10], section=section_of(p['subset']),
                            scramble=p['scramble'], dr_scramble=p['dr'], rename=p['rename'])))
    return out


def label(x, dr):
    """The DR as the document names it: its section's corner case (4a3 and 4b3 together are 4c3, for the solver and
    for the document; the solver counts the bad edges of a DR with four bad corners up to a layer turn) and its bad
    edges."""
    corners = dr['subset'].split()[0]
    assert corners == x['section'] or (x['section'], corners) == ('4b3', '4c3'), (x['id'], dr['subset'])
    return f"{NAME.get(x['section'], x['section'])} {bad_edges(x['scramble'])}e"


def on_axis(st):
    """Every sticker of the U and D layers shows a colour of the axis of the face it is on (true of any HTR state)."""
    return all(AXIS[st[k]] == FACE_AXIS[tuple(k[1])] for k in st if k[0][1] != 0)


# rotations that keep the U/D axis: a corners-only solution solves the corners up to one of them (a slice, R2 L2 or
# F2 B2, is one of them on the corners)
ROTATIONS = ['', 'y', 'y2', "y'", 'x2', 'x2 y', 'x2 y2', "x2 y'"]


def corners_solved(st):
    """Every corner in place, up to a rotation that keeps the U/D axis (sticker model)."""
    sol = fc.solved()
    return any(all(v == sol[k] for k, v in fc.apply(st, fc.parse(r)).items() if all(k[0])) for r in ROTATIONS)


def simplify(moves):
    """Moves with turns of one face merged, also across turns of the opposite face."""
    out = []
    for f, q in moves:
        j = len(out) - 1
        while j >= 0 and out[j][0] != f and AXIS[out[j][0]] == AXIS[f]:
            j -= 1
        if j >= 0 and out[j][0] == f:
            q = (out[j][1] + q) % 4
            if q:
                out[j] = (f, q)
            else:
                del out[j]
        else:
            out.append((f, q))
    return out


def write(moves):
    return ' '.join(f + {1: '', 2: '2', 3: "'"}[q] for f, q in moves)


SWAPS = [[(x, 2), (y, 2), (x, 2)] for x in 'RLFB' for y in 'RLFB' if AXIS[x] != AXIS[y]]


def _renamings():
    """The faces renamed by each rotation that keeps the U/D axis (identity first); a rotation keeps turn directions."""
    y = {'U': 'U', 'D': 'D', 'F': 'R', 'R': 'B', 'B': 'L', 'L': 'F'}
    x2 = {'U': 'D', 'D': 'U', 'F': 'B', 'B': 'F', 'R': 'R', 'L': 'L'}
    out, m = [], {f: f for f in 'UDRLFB'}
    for _ in range(4):
        out.append(m)
        m = {f: y[m[f]] for f in m}
    return out + [{f: x2[m[f]] for f in m} for m in out]


RENAMINGS = _renamings()


class Corners:
    """The corners of a DR state as a permutation of the 8 corner positions (DR moves never twist a corner), read
    off the sticker model once, so that many candidate moves can be tried quickly."""

    def __init__(self):
        sol = fc.solved()
        self.pos = sorted({k[0] for k in sol if all(k[0])})
        self.of = {}             # colours of a corner -> its home position's number
        for i, p in enumerate(self.pos):
            self.of[frozenset(sol[k] for k in sol if k[0] == p)] = i
        self.move = {}
        for f in 'UDRLFB':
            for q in (1, 2, 3):
                self.move[(f, q)] = self.read(fc.apply(fc.solved(), [(f, q)]))
        self.rotations = {self.read(fc.apply(fc.solved(), fc.parse(r))) for r in ROTATIONS}

    def read(self, st):
        """state -> tuple: the home of the corner at each position"""
        return tuple(self.of[frozenset(st[k] for k in st if k[0] == p)] for p in self.pos)

    def apply(self, c, moves):
        for m in moves:
            p = self.move[m]
            c = tuple(c[p[i]] for i in range(8))
        return c


CORNERS = []


def corner_solution(scramble, side, form):
    """The corners-only solution of a skeleton, written for the normal scramble.  A skeleton solves the corners up to
    reflections (WRITEUP.md, Advanced DR Bounding): put back, the shortest way, the corner swap (X2 Y2 X2, wherever it
    cancels best) and the U2 or D2 next to a quarter turn (which turns it the other way) that it was read without, so
    that the corners are solved up to a rotation.  Of the shortest, the one with the fewest quarter turns turned, then
    with the swap latest.  On inverse the solution is turned around, and its faces renamed by that rotation."""
    if not CORNERS:
        CORNERS.append(Corners())
    cn = CORNERS[0]
    start = cn.read(state(scramble, side, ''))
    base = fc.parse(form)
    qts = [i for i, (f, q) in enumerate(base) if f in 'UD' and q != 2]
    best = None
    for mask in range(1 << len(qts)):
        flipped = [((f, 4 - q) if i in qts and mask >> qts.index(i) & 1 else (f, q)) for i, (f, q) in enumerate(base)]
        flips = bin(mask).count('1')
        cands = [(simplify(flipped), 0)] + [(simplify(flipped[:i] + sw + flipped[i:]), -i) for i in range(len(base), -1, -1) for sw in SWAPS]
        for cand, late in cands:
            rank = (len(cand), flips, late)
            if (best is None or rank < best[0]) and cn.apply(start, cand) in cn.rotations:
                best = (rank, cand)
    assert best is not None, ('no corner solution on the skeleton', scramble, side, form)
    sol = best[1]
    if side == 'I':
        # turned around, the inverse's solution solves the normal scramble with its faces renamed by the rotation
        # the inverse's corners end up in
        inv = simplify(fc.invert(sol))
        normal = cn.read(state(scramble, 'N', ''))
        sol = next(c for c in ([(m[f], q) for f, q in inv] for m in RENAMINGS) if cn.apply(normal, c) in cn.rotations)
    assert corners_solved(state(scramble, 'N', write(sol))), ('not a corner solution', scramble, sol)
    return write(sol)


def _last_turn(toks):
    """Where the last quarter turn is in the words of an approach line (None: it has none)."""
    return next((i for i in range(len(toks) - 1, -1, -1) if toks[i].strip('()') in ('U', "U'", 'D', "D'")), None)


def approach_up_to_last_turn(head):
    """An approach line with the direction of its last quarter turn left out: "D (D')" and "D (D)" -> "D (D)"."""
    toks = head.split()
    i = _last_turn(toks)
    if i is not None:
        toks[i] = toks[i].replace("'", '')
    return ' '.join(toks)


def last_turn_on_inverse(head):
    """The approach line's last quarter turn is made on inverse (it is in parentheses)."""
    toks = head.split()
    i = _last_turn(toks)
    if i is None:
        return toks[-1].endswith(')') if toks else False
    inside = False
    for t in toks[:i + 1]:
        inside = inside or t.startswith('(')
        if t is toks[i]:
            return inside
        inside = inside and not t.endswith(')')


def qt_run(sk):
    """The most quarter turns in a row in a skeleton (its sections between quarter turns that have no moves)."""
    run = best = 1
    for n in sk['shape'][1:sk['q']]:
        run = run + 1 if n == 0 else 1
        best = max(best, run)
    return best


# --- one scramble ----------------------------------------------------------------------------------------------
def skeleton_sides(rows):
    """Every skeleton side with the variants a solver goes through on it.  A skeleton of 3 or more quarter turns
    that ends with its last one (HH corners) is taken through the premove (`reduced`); every other one as it is.
    -> (skel lines by (side, route), variants by (side, route), the premove's info by (side, route), mirror)"""
    goal = rows[0]['goal']
    skel = {(r['side'], r['route']): r for r in rows if r['t'] == 'skel'}
    own = collections.defaultdict(list)
    for c in rows:
        if c['t'] == 'cls':
            own[(c['side'], c['route'])].append(Variant(c, goal))
    # a skeleton and its mirror: the skeleton the other side reads the same solutions on
    mirror = {}
    for k, vs in own.items():
        ms = {v.c['mirror'] for v in vs}
        assert len(ms) == 1, 'one skeleton, one mirror'
        mirror[k] = ('NI'[k[0] == 'N'], ms.pop())
    for k, mk in mirror.items():
        assert mk not in mirror or mirror[mk] == k, 'mirrors pair up'
    red = reduced(rows) if HH != 'full' else {}
    by = {}
    for k in set(own) | set(red):
        if k in red:
            assert skel[k]['shape'][-1] == 0 and skel[k]['q'] >= 3
            by[k] = [Variant(c, goal - 1, floor=False) for c in red[k]['classes']]
        else:
            assert HH == 'full' or k not in skel or skel[k]['shape'][-1] > 0 or skel[k]['q'] <= 2, 'an HH skeleton of 3 or more quarter turns goes through the premove'
            by[k] = own[k]
    return skel, by, red, mirror, own


def render(x, rows, max_skeletons=SKELETONS, min_spare=SPARE, hard=HARD, log=sys.stderr):
    dr = rows[0]
    goal = dr['goal']
    skel, by_skel, red, mirror, own = skeleton_sides(rows)
    # what is gone through on a skeleton side: the skeleton itself, or for an HH skeleton the DR left after the
    # premove (and, with HH = 'both', the skeleton itself after that)
    def parts(k):
        ps = [('premove' if k in red else None, by_skel[k])]
        if k in red and HH == 'both':
            ps.append(('full', own.get(k, [])))
        return [(mode, [v for v in vs if v.listed]) for mode, vs in ps if any(v.listed for v in vs)]
    # an extension has 2 more quarter turns than the DR; a null insertion is two quarter turns in a row.  None may
    # stand directly before or after another quarter turn (three in a row): those skeletons are left out, always;
    # the other extensions with a null insertion with NULL_EXT off
    extension = lambda k: skel[k]['q'] > dr['m']
    groups, left_out = {}, 0
    for k in by_skel:
        if not parts(k):
            continue
        if qt_run(skel[k]) >= 3 or (not NULL_EXT and extension(k) and qt_run(skel[k]) == 2):
            left_out += 1
            continue
        n = k if k[0] == 'N' else mirror.get(k, k)
        groups.setdefault(n, {})[k[0]] = k
    def gkey(item):
        # with EXT_ORDER 'after', the extensions after all the others; then fewest moves to HTR (on the side where
        # the skeleton has more moves after its last quarter turn), then most pairs after the first quarter turn,
        # after the second, ...
        sides = item[1]
        assert len({skel[k]['L'] for k in sides.values()}) == 1, 'a skeleton and its mirror have one length'
        return min((EXT_ORDER == 'after' and extension(k), skel[k]['L'] - skel[k]['shape'][-1], [-n for n in skel[k]['pq']], sd != 'N', k[1])
                   for sd, k in sides.items())
    ordered = sorted(groups.items(), key=gkey)
    spare_of = lambda item: goal - skel[next(iter(item[1].values()))]['L']
    tried = [g for g in ordered if spare_of(g) >= min_spare]
    if max_skeletons:
        tried = tried[:max_skeletons]
    rest = [g for g in ordered if not any(g is t for t in tried)]

    def blocks_of(group_list):
        out = []
        for gi, (_, sides) in enumerate(group_list):
            for si, side in enumerate(s for s in 'NI' if s in sides):
                k = sides[side]
                for pi, (mode, vs) in enumerate(parts(k)):
                    if mode == 'premove':
                        assert all(v.c['kind'] == red[k]['kind'] and v.L == red[k]['L'] for v in by_skel[k])
                    else:
                        assert all(v.c['kind'] == vs[0].c['kind'] and v.L == skel[k]['L'] for v in (own[k] if mode else by_skel[k]))
                    apps = collections.defaultdict(list)
                    for v in vs:
                        apps[v.c['pre2']].append(v)
                    for g in apps.values():
                        assert len({v.approach() for v in g}) == 1, 'one spelling per approach'
                        g.sort(key=lambda v: (v.order, -v.pairs, v.c['key']))
                    # no extra move first, and among those the approach whose variants keep the skeleton's own setup
                    apps = sorted(apps.values(), key=lambda g: (g[0].P, min(v.S for v in g) if g[0].P == 0 else 0, g[0].order, g[0].approach()))
                    run = sorted(((v.order, -v.pairs, ai, v.c['key'], v) for ai, g in enumerate(apps) for v in g if v.finished), key=lambda t: t[:4])
                    out.append(dict(gi=gi, si=si, side=side, k=k, mode=mode, again=pi > 0, apps=apps, run=[t[4] for t in run]))
        return out

    stats = collections.Counter(skeletons_listed=len(ordered), skeletons=len(tried), null_left_out=left_out)
    seen = set()
    start_of = fc.parse(x['scramble'])
    solved = []

    def ghead(bs, num):
        """The line over a skeleton's list: its corners-only solution, written for the normal scramble (the
        skeleton with the corner swap put back, so one line stands for both sides), L (the skeleton's, without the
        swap), and the corner case on each side that is gone through.  `num`: its place in the order the skeletons
        are gone through (hard to find: after them)."""
        first = {}
        for b in bs:
            first.setdefault(b['side'], b)
        b0 = first.get('N', bs[0])
        s = skel[b0['k']]
        spare = goal - s['L']
        sol = corner_solution(x['scramble'], b0['side'], s['form'])
        kind = lambda b: 'HH' if b['mode'] == 'premove' else b['apps'][0][0].c['kind'].replace('-', '')
        kinds = ', '.join(f"{kind(first[sd])} corners on {'normal' if sd == 'N' else 'inverse'}" for sd in 'NI' if sd in first)
        return (f"Skeleton{f' #{num}' if num else ''} based on corner solution {sol}. L={s['L']}, {spare} spare "
                f"move{'s' * (spare != 1)}. {kinds}.")

    def lines(b, show, note, num):
        """The approaches of a block with the variants in `show`: variant line, moves, and the checks of the moves.
        After a premove, the premove (the skeleton's last quarter turn, on the other side) starts the approach; an
        approach is bold when a within-goal solution is printed under it.  A finish that is already printed for this
        side (the same moves up to which of U and D is turned) is not printed again."""
        side, k = b['side'], b['k']
        pm = b['mode'] == 'premove'
        q = skel[k]['q'] - pm
        head_line = q > 2 or pm         # an approach line over the variants (after a premove: at least the premove)
        ind = '    ' if head_line else ''
        other = 'NI'[side == 'N']
        out = []
        for g in b['apps']:
            # the variants of one approach, by the premove their moves are made after (the skeleton's own first)
            pres = []
            for v in g:
                if v in show and v.premove() not in pres:
                    pres.append(v.premove())
            pres.sort(key=lambda p: p != (red[k]['pre'] if pm else None))
            for pre in pres:
                sub, last, bold = [], None, False
                for v in (v for v in g if v in show and v.premove() == pre):
                    m = v.member()
                    w = m['w'].split()
                    _, setup, rest_ = split(m, v.c['ha2'])
                    own_side = start_of if side == 'N' else fc.invert(start_of)
                    if v.within:
                        # after a premove the solution ends with that quarter turn
                        moves = w + m['finish'].split()
                        full = moves + ([v.red['last']] if v.red else [])
                        assert len(full) == v.total + bool(v.red) <= goal and ls_solved_turn(state(x['scramble'], side, full)) is not None, ('not a leave-slice solution', x['id'], full)
                        read_check(x, v, m, moves)
                        merged = ''
                        if v.red and not m['finish'] and full[-2] in QT:
                            # the premove follows a quarter turn directly: the two are one half turn, or nothing
                            two = full[-2][1:] == full[-1][1:]
                            full = full[:-2] + (['U2'] if two else [])
                            assert ls_solved_turn(state(x['scramble'], side, full)) is not None, ('not a leave-slice solution', x['id'], full)
                            merged = f" (the premove makes the last {w[-1]} a {w[-1][0]}2)" if two else f" (the premove cancels the last {w[-1]})"
                            stats['merged'] += 1
                        if (side, image(full)) in seen:
                            stats['repeats'] += 1
                            continue
                        seen.add((side, image(full)))
                        move_line = f"{ind}    - **{par(moves[v.c['ha2']:], side)} // {len(full)}**{merged}"
                        solved.append((side, full, v, m))
                        where.append(num)
                        bold = True
                    else:
                        # the state the moves reach: after a premove, the premove's turn comes before the scramble
                        lead = fc.parse(v.red['lead']) if v.red else []
                        assert on_axis(fc.apply(fc.solved(), lead + own_side + fc.parse(' '.join(w)))), ('not an HTR', x['id'], m['w'])
                        move_line = f"{ind}    - {par(setup + rest_, side)} // {note[id(v)]}"
                    if setup:
                        after = f'After {par(setup, side)}'
                    else:
                        after = 'With no setup' + (' on inverse' if side == 'I' and not head_line else '')
                    # with one quarter turn the setup ends on the state the edges are read on
                    line = f"{ind}- {after}, 1qt edges {'are' if v.q == 1 else 'will be'} {edges(m)}: {v.tuple()}"
                    if line != last:          # variants with one setup, one edge case and one tuple share a line
                        sub.append(line)
                    last = line
                    sub.append(move_line)
                if sub:
                    if head_line:
                        a = ' '.join(([par(pre, other)] if pre else []) + ([par(g[0].approach(), side)] if g[0].approach() else []))
                        out.append(f"- **{a}**" if bold else f"- {a}")
                    out += sub
        return out

    def empty(b, show):
        """What a block with nothing printed says."""
        if show:
            return 'Only solutions already found above.'
        if any(v.bound_ok for g in b['apps'] for v in g):
            # the bound lets some through, and every one of those reaches HTR with no move left for a finish
            stats['empty_cap'] += 1
            return 'No variants with lower bound small enough and a move left after HTR.'
        return 'No variants with lower bound small enough.'

    def part_name(b):
        """A block among the others of its skeleton: which side, and with the premove or linearly."""
        side = b['side']
        if b['mode'] == 'premove':
            pre = par(red[b['k']]['pre'], 'NI'[side == 'N'])
            return f'With the premove {pre}' if side == 'N' else f'On inverse, with the premove {pre}'
        lin = b['mode'] == 'full'
        return ('Linearly' if lin else 'On normal') if side == 'N' else ('On inverse, linearly' if lin else 'On inverse')

    def by_group(bs):
        gs = {}
        for b in bs:
            gs.setdefault(b['gi'], []).append(b)
        return list(gs.values())

    where = []        # per printed within-goal solution: the number of the skeleton it is on
    out = [x['scramble'] + f"  // {label(x, dr)}, goal {goal}", '']
    # the skeletons gone through, each with one list: every variant the meta lets through is taken to HTR.  Per
    # approach (approach lines that differ only in the direction of their last quarter turn are one approach) one line:
    # its shortest finish within goal, or when it has none its near miss with the most pairs right after its last
    # insertion.  The skeleton's first near miss is shown in its place, the others under "N more near-miss HTRs"
    length = lambda v: v.total + bool(v.red)
    nearness = lambda t: (-t[1].pairs, t[1].order, t[1].c['key'])

    def approach_key(b, v):
        """The approach line `lines` prints variant v under, up to the direction of its last quarter turn (a skeleton
        of 2 quarter turns has no approach line: all of a side's variants are one approach)."""
        pm = b['mode'] == 'premove'
        if not (skel[b['k']]['q'] - pm > 2 or pm):
            return ('no approach', b['side'], b['mode'])
        pre = v.premove()
        a = ' '.join(([par(pre, 'NI'[b['side'] == 'N'])] if pre else []) + ([par(v.approach(), b['side'])] if v.approach() else []))
        return approach_up_to_last_turn(a)

    for num, bs in enumerate(by_group(blocks_of(tried)), 1):
        groups = {}         # approach -> [(block, variant)], in the order the list goes through them
        taken_in = collections.Counter()
        for b in bs:
            for part in b['apps']:
                taken = [v for v in part if v.finished]
                for v in taken:
                    v.passno = 1
                    groups.setdefault(approach_key(b, v), []).append((b, v))
                stats['finished'] += len(taken)
                stats['premove'] += sum(bool(v.red) for v in taken)
                taken_in[id(b)] += len(taken)
        shows = {id(b): [] for b in bs}
        notes = {id(b): {} for b in bs}
        near = []           # the near miss of each approach with no finish within goal, in the list's order
        for items in groups.values():
            within = [t for t in items if t[1].within]
            if within:
                b, v = min(within, key=lambda t: length(t[1]))
                shows[id(b)].append(v)
            else:
                near.append(min(items, key=nearness))
        if near:
            b, v = near[0]
            shows[id(b)].append(v)
            notes[id(b)][id(v)] = 'no good'
        later = near[1:]
        parts_out = [(b, shows[id(b)], lines(b, shows[id(b)], notes[id(b)], num)) for b in bs]
        if later:
            # the other near misses, nested under one line (collapsed in the web app): the ones on normal first, then
            # the ones on inverse (whose last quarter turn is in parentheses), each in alphabetical order of the
            # approach line, parentheses included; a skeleton of 2 quarter turns goes by the setup line
            notes_later = {id(v): 'no good' for _, v in later}
            entries = [lines(bb, [v], notes_later, num) for bb, v in later]

            def order(e):
                head = e[0].lstrip('- ').replace('*', '')
                return (not head.startswith(('After', 'With no setup')) and last_turn_on_inverse(head), head)
            entries.sort(key=order)
            n = len(entries)
            more = [f"- {NEAR_MISS.format(n=n, s='s' * (n != 1))}"] + ['    ' + l for e in entries for l in e]
        else:
            more = []
        out.append(ghead(bs, num))
        out.append('')
        if not any(body for _, _, body in parts_out):
            # nothing passes the bound, or (rarely) everything that does is a solution already printed
            stats['empty_repeat'] += any(bool(show) for _, show, _ in parts_out)
            shows = [v for _, show, _ in parts_out for v in show]
            msg = empty(dict(apps=[[v for b, _, _ in parts_out for g in b['apps'] for v in g]]), shows)
            out.append(f'- {msg}')
        else:
            for b, show, body in parts_out:
                if body:
                    out += body
                elif taken_in[id(b)]:
                    continue            # what it took to HTR is shown under an approach of another part, or below
                else:
                    stats['empty_part'] += 1
                    msg = empty(b, show)
                    out.append(f'- {part_name(b)}: {msg[0].lower()}{msg[1:]}')
            out += more
        out.append('')
    found = len(solved)
    # hard to find: finishes within goal on the skeletons that are not gone through
    extra, hard_head = [], False
    # numbered on from the skeletons gone through, in the same order
    for bs in by_group(blocks_of(rest)):
        num = len(tried) + bs[0]['gi'] + 1
        chosen = []
        for b in bs:
            # one per approach, as above: its shortest finish within goal
            per = {}
            for v in b['run']:
                if v.within:
                    k = approach_key(b, v)
                    if k not in per or length(v) < length(per[k]):
                        per[k] = v
            vs = list(per.values())[:hard - len(extra)]
            extra += vs
            if vs:
                chosen.append((b, vs))
        body = [l for b, vs in chosen for l in lines(b, vs, {}, num)]
        if body:
            if not hard_head:
                out += ['Hard to find solutions:', '']
                hard_head = True
            out.append(ghead([b for b, _ in chosen], num))
            out.append('')
            out += body
            out.append('')
        if len(extra) >= hard:
            break
    lens, hlens = sorted(len(t[1]) for t in solved[:found]), sorted(len(t[1]) for t in solved[found:])
    n, k = stats['finished'], len(tried)
    # the skeleton the shortest solution found is first found on, and the one of the shortest hard-to-find one
    first = next((where[i] for i in range(found) if len(solved[i][1]) == min(lens)), None) if lens else None
    hfirst = next((where[i] for i in range(found, len(solved)) if len(solved[i][1]) == min(hlens)), None) if hlens else None

    # the DR's optimal, the shortest solution on the skeletons gone through, and the shortest hard-to-find one
    # when it is shorter than that
    opt = dr['lsopt_turn']
    end = f"Optimal is {opt}. Found {min(lens)} on skeleton #{first}." if lens else f"Optimal is {opt}. Found none."
    if hlens and (not lens or min(hlens) < min(lens)):
        end += f' Findable but hard {min(hlens)} on skeleton #{hfirst}.'
    out.append(end)
    info = dict(id=x['id'], section=x['section'], subset=label(x, dr), goal=goal, optimal=opt, htrs=n, lens=lens, hard=hlens,
                skeletons=k, listed=len(ordered), premove=stats['premove'], tried=[sorted(g[1].values()) for g in tried],
                half_turn=sum(v.c['hrot'] == 2 for _, _, v, _ in solved), first=first, hfirst=hfirst)
    print(x['id'], dict(stats), 'optimal', opt, 'found', lens, 'hard to find', hlens, file=log)
    return '\n'.join(out).rstrip() + '\n', info, solved


def read_check(x, v, m, full):
    """A printed within-goal solution as the solver reads it as a whole (`hread`: L, then the extra moves of every
    section): the skeleton's length and the extra moves must be the ones on its line, and add up to its length."""
    L, *ex = v.c['hread']
    q = len(ex) - 1
    got = (L, 0, 0, ex[0], ex[1]) if q == 1 else (L, sum(ex[:q - 2]), ex[q - 2], ex[q - 1], ex[q])
    assert L + sum(ex) == len(full), (x['id'], full, v.c['hread'])
    rL, rP, rS, rT, rN, rwl = v.reading()
    if m['len'] == rwl:
        # the line's N is the table's for the case the finish is read from, and the finish cannot beat it: the
        # corner-case-aware table of RULES is a floor.  (Until 9 Dec 2026 the doc asked +5 for RD or FD corners with
        # 1 bad slice and fr=1, a move over with cs=1, the write-up's "Error in DR Bound"; it is +4 now.)
        assert got[:4] == (rL, rP, rS, rT) and got[4] >= rN, (x['id'], full, got, v.tuple())
    return got


def reread(x, solved):
    """Each printed within-goal solution read again by the solver's own command (`drvar metaread`), which takes a
    solution with 2 or more quarter turns that ends with the centres in place: the same reading as on its line."""
    for side, full, v, m in solved:
        if v.c['hrot'] or v.red or v.q == 1:       # `metaread` reads solutions with 2 or more quarter turns
            continue
        cmd = [DRVAR, 'metaread', x['dr_scramble'], ' '.join(full)] + (['inverse'] if side == 'I' else [])
        f = subprocess.run(cmd, capture_output=True, text=True).stdout.strip().split('\t')
        d = dict(zip(f[::2], f[1::2]))
        got = tuple(int(d[k]) for k in ('L', 'P', 'S', 'T', 'N'))
        assert got == read_check(x, v, m, full) and int(d['moves']) == len(full), (x['id'], full, got)


DATE = '9 Dec 2026'

# the block shown under "How to read an example": one skeleton's list of one example, as it is printed (SAMPLE_ID)
SAMPLE_ID = '4b2-02'
SAMPLE = """Skeleton #8 based on corner solution D B2 D L2 U R2 B2 U. L=7, 5 spare moves. HH corners on normal, HH corners on inverse.

- (U') U
    - After L2 B2 L2 F2, 1qt edges will be RD (good) and FH (good): +0+3+2(+0)
        - L2 B2 L2 F2 U' F2 R2 L2 D // no good
- **D B2 D**
    - After R2, 1qt edges will be RH (good) and FH (good/reflected): +0+0+3(+2)
        - **R2 U L2 B2 L2 B2 U L2 R2 // 12**
- 2 more near-miss HTRs
    - (U' L2 U)
        - After (F2 R2 B2 R2), 1qt edges will be RH (good/reflected) and FH (good): +0+3+0(+2)
            - (F2 R2 B2 R2 U' B2 U) // no good
    - D (D')
        - After (B2 L2 B2 L2), 1qt edges will be FD (good) and RH (good): +0+3+2(+0)
            - (B2 L2 B2 L2 U' F2 R2 L2 D) // no good
"""

INTRO = """# The skeleton/variant meta: example solves

{date}

Example solves using the meta from [Advanced DR Bounding](https://docs.google.com/document/d/13F8HonrKJyHjU9EwfiHDRyY4X77vPriYeaVSrh5guq0), using a computer implementation of the meta. The goal is {goals} moves to leave-slice for a 0-2qt/3qt/4qt DR. Each scramble is a link that opens it in the [Annotated DR Solver]({app}).

Every scramble is a DR on U/D, generated using JTuu's [subset generator](https://jtuu.be/subsets.html). For each corner case, the scrambles are given from easiest to hardest: by the skeleton on which the solver first finds its shortest solution.

For each scramble:
 - Check up to {skeletons} skeletons, ordered by the length of their shortest HTR{ext_after}
 - Include extensions to extra qt{ext_top}
   - {null_ext} extensions using null insertions such as U U'
   - Never a null insertion directly before or after a quarter turn

Any solutions that use a different skeleton are listed as "hard to find"

For each skeleton:
 - Check all approaches to 2qt that use <= 1 extra move
 - Check all variants whose lower bound is {under} spare moves
 - Show any successes and some near-misses

## How to read an example

```
{sample}
```

**Skeleton #n based on corner solution ...** a corners-only solution, written for the normal scramble; L is the length of its skeleton, the solution with any corner swap taken out. Variants are searched in both directions, with a possible U/D pre-move.
  - **(U') ... U**: the approach to 2qt. Up to one extra move is allowed.
    - **After ...** setup to a 2qt trigger and the full penalty's lower bound
      - **X2 U Y2 D ...** the rest of the within-goal solution, or the near-miss approach to HTR

**N more near-miss HTRs** the near misses of the skeleton's other approaches, one per approach (collapsed in the app)"""


def document(done, max_skeletons=SKELETONS, min_spare=SPARE, hard=HARD):
    """The examples document: what is done per scramble, how to read an example, then the examples by corner case."""
    # the block of the reading guide is in the examples as it stands
    shown = [text for x, _, text in done if x['id'] == SAMPLE_ID]
    assert not shown or SAMPLE.strip('\n') in shown[0], 'the block under "How to read an example" is no longer in its example'
    after = EXT_ORDER == 'after'
    o = [INTRO.format(date=DATE, skeletons=max_skeletons, sample=SAMPLE.rstrip('\n'), under='<' if SLACK else '<=',
                      ext_after=', the extensions to extra qt after all the others.' if after else '.',
                      ext_top='' if after else f' (if they are among the top {max_skeletons})',
                      null_ext='Include' if NULL_EXT else 'Leave out', goals='/'.join(map(str, GOALS)), app=APP)]
    # the corner cases in the document's order (ORDER; as they come in with REVERSE off); in each, the examples with
    # a within-goal solution from easiest to hardest (EASY_FIRST: by the skeleton the shortest solution found is
    # first found on; with none found, the one of the shortest hard-to-find solution, numbered after the skeletons
    # gone through; with neither, last), then the first UNSOLVED of the ones without (the others
    # are left out)
    by = {}
    for item in done:
        by.setdefault(item[0]['section'], []).append(item)
    done = []
    ease = lambda t: t[1]['first'] or t[1]['hfirst'] or float('inf')
    for sec in ([s for s in ORDER if s in by] + [s for s in by if s not in ORDER] if REVERSE else by):
        none = [t for t in by[sec] if t[1]['optimal'] > t[1]['goal']]
        some = [t for t in by[sec] if t not in none]
        if EASY_FIRST:
            some.sort(key=ease)
        if UNSOLVED is None:
            done += some + none
        else:
            done += some + none[:UNSOLVED]
    num, counts = {}, collections.Counter()
    for x, info, _ in done:
        counts[x['section']] += 1
        num[x['id']] = counts[x['section']]
    section = None
    for x, info, text in done:
        if x['section'] != section:
            section = x['section']
            o += ['', f'## {NAME.get(section, section)}']
        head, body = text.split('\n', 1)
        scr, _ = head.split('  // ')
        assert scr == x['scramble']
        # the scramble as a link that opens it in the web app (skeleton-variant-meta/app, next to the examples page)
        link = f"[`{scr}`]({APP}#{urllib.parse.urlencode({'s': scr})})"
        o += ['', f"### {NAME.get(section, section)}, scramble {num[x['id']]}", '', link, '', f"{info['subset']}, goal {info['goal']}.", body.rstrip('\n')]
    return '\n'.join(o) + '\n'


def cut_form(form, nq, setup=False):
    """The written skeleton up to its nq-th quarter turn; with `setup`, its first section only."""
    w = form.split()
    if setup:
        i = next(i for i, t in enumerate(w) if t in QT)
        return w[:i]
    seen = 0
    for i, t in enumerate(w):
        seen += t in QT
        if seen == nq:
            return w[:i + 1]
    return w


def main():
    global HH, CAP, UNSOLVED, REVERSE, SLACK, HCAP, EXT_ORDER, NULL_EXT, GOALS
    ap = argparse.ArgumentParser()
    ap.add_argument('inputs', nargs='+', metavar='INPUT')
    ap.add_argument('--skeletons', type=int, default=SKELETONS, help='skeletons gone through (0: all)')
    ap.add_argument('--spare', type=int, default=SPARE, help='fewest spare moves of a skeleton that is gone through')
    ap.add_argument('--hard', type=int, default=HARD, help='hard-to-find finishes shown from the other skeletons')
    ap.add_argument('--hh', choices=['premove', 'both', 'full'], default=HH, help='HH skeletons of 3+ quarter turns: the premove in place of the skeleton, both, or the skeleton only')
    ap.add_argument('--cap', type=int, default=CAP or 0, help='drop the variants with P+S+T over this, as the write-up does with 5 (0: no cap)')
    ap.add_argument('--ext-order', choices=['length', 'after'], default=EXT_ORDER, help='extensions to extra qt ordered among the other skeletons by HTR length, or only after all of them')
    ap.add_argument('--goals', default=','.join(map(str, GOALS)), help='goals for DRs of 0-2, 3, and 4 or more quarter turns (default 12,13,14)')
    ap.add_argument('--no-null-ext', action='store_true', help='leave out the extensions with a null insertion (two quarter turns in a row)')
    ap.add_argument('--doc')
    ap.add_argument('--hcap', type=int, default=HCAP, help='check a variant only when its HTR is at most G minus this many moves away (the write-up has 1; 0: no cap)')
    ap.add_argument('--slack', type=int, default=SLACK, help='moves the lower bound P+S+T+N has to stay under the spare moves by (0: the write-up\'s L+P+S+T+N <= G)')
    ap.add_argument('--unsolved', type=int, default=UNSOLVED, help='examples with no within-goal solution kept per corner case in the document, at the end of its section (-1: all, where they stand)')
    ap.add_argument('--keep-order', action='store_true', help='the corner cases in the order of the scramble list, not last to first')
    ap.add_argument('--out', default=f'{HERE}/out')
    ap.add_argument('--fresh', action='store_true', help='rerun the solver even if its lines are cached')
    ap.add_argument('--reread', action='store_true', help='have the solver read every printed within-goal solution')
    a = ap.parse_args()
    HH, CAP, EXT_ORDER, NULL_EXT = a.hh, a.cap or None, a.ext_order, not a.no_null_ext
    GOALS = tuple(int(g) for g in a.goals.split(','))
    assert len(GOALS) == 3, '--goals: three goals, for 0-2, 3 and 4+ quarter turns'
    UNSOLVED, REVERSE, SLACK = (None if a.unsolved < 0 else a.unsolved), not a.keep_order, a.slack
    HCAP = a.hcap
    sc = scrambles()
    # the inputs in order: example ids as they are, scrambles (given or from @FILE) read by PREPARE all at once
    items, pasted = [], []
    for arg in a.inputs:
        if arg == 'all':
            items += [('id', i) for i in sc]
        elif arg in sc:
            items.append(('id', arg))
        elif arg.startswith('@'):
            for line in open(arg[1:]):
                if line.strip() and not line.lstrip().startswith('#'):
                    items.append(('scramble', len(pasted)))
                    pasted.append(line.strip())
        else:
            items.append(('scramble', len(pasted)))
            pasted.append(arg)
    read = from_scrambles(pasted) if pasted else []
    os.makedirs(a.out, exist_ok=True)
    done, failed = [], 0
    for kind, i in items:
        if kind == 'id':
            x = sc[i]
        else:
            s, x = read[i]
            if isinstance(x, str):
                print(f'{s}: {x}', file=sys.stderr)
                failed += 1
                continue
        text, info, solved = render(x, dump(x, a.out, a.fresh), a.skeletons, a.spare, a.hard)
        if a.reread:
            reread(x, solved)
        if x.get('rename', 'URFDLB') != 'URFDLB':
            text = unrotate(text, x['rename'])
        open(f"{a.out}/{x['id']}.md", 'w').write(text)
        if kind == 'scramble':
            print(text)
        done.append((x, info, text))
    if a.doc:
        open(a.doc, 'w').write(document(done, a.skeletons, a.spare, a.hard))
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
