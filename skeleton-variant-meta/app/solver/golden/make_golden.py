#!/usr/bin/env python3
"""The golden hashes of the solver's output: `drvar metaannot` on every example scramble, with the arguments
annotate.py's `dump()` gives it, one line per scramble in golden.tsv:

    ID  SECTION  DR_SCRAMBLE  M  PMAX  CAP  GOAL  BYTES  SHA256

usage: make_golden.py DRVAR RULES [OUTDIR] > golden.tsv      run the native solver, write its outputs to OUTDIR
       make_golden.py --check golden.tsv OUTDIR              compare the outputs in OUTDIR (ID.jsonl) with golden.tsv

The arguments are the ones annotate.py gave when this was made (its SOLVE then, PMAX, CAP/OPEN); annotate.py itself
is not imported, because it imports fmccube from a fixed path at load time.  annotate.py now always passes the goal
(its GOALS), which with the default goals is the solver's own (`-` here), so the output is the same."""
import sys, os, json, hashlib, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
EXAMPLES = os.path.join(HERE, '../../../examples/data')
SOLVE = {'0c0': ('2', '-'), '4a1': ('-', '12')}     # annotate.SOLVE when golden.tsv was made
PMAX = '1'                                          # annotate.PMAX
CAP = '99'                                          # annotate.CAP is None, so annotate.OPEN


def scrambles():
    for f in ('scrambles.jsonl', 'generated.jsonl'):
        for line in open(os.path.join(EXAMPLES, f)):
            x = json.loads(line)
            m, g = SOLVE.get(x['section'], ('-', '-'))
            yield x['id'], x['section'], x['dr_scramble'], m, PMAX, CAP, g


def main():
    if sys.argv[1] == '--check':
        bad = 0
        rows = [l.rstrip('\n').split('\t') for l in open(sys.argv[2])]
        for r in rows:
            data = open(os.path.join(sys.argv[3], r[0] + '.jsonl'), 'rb').read()
            if (str(len(data)), hashlib.sha256(data).hexdigest()) != (r[7], r[8]):
                bad += 1
                print('DIFFERS', r[0], file=sys.stderr)
        print(f'{len(rows)} scrambles, {bad} differ', file=sys.stderr)
        sys.exit(1 if bad else 0)
    drvar, rules = sys.argv[1], sys.argv[2]
    outdir = sys.argv[3] if len(sys.argv) > 3 else None
    for i, sec, scr, m, pmax, cap, g in scrambles():
        r = subprocess.run([drvar, 'metaannot', rules, scr, m, pmax, cap, g], capture_output=True, check=True)
        if outdir:
            open(os.path.join(outdir, i + '.jsonl'), 'wb').write(r.stdout)
        print('\t'.join([i, sec, scr, m, pmax, cap, g, str(len(r.stdout)), hashlib.sha256(r.stdout).hexdigest()]), flush=True)


if __name__ == '__main__':
    main()
