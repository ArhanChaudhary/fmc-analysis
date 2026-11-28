#!/usr/bin/env python3
"""Does annotate.py print the committed examples document from these solver outputs?

usage: check_examples.py OUTDIR [DOC]

OUTDIR holds one ID.jsonl per example scramble (the solver's lines: native `drvar metaannot`, or the wasm module's
through ../solver/golden/run_node.mjs, full or lean).  annotate.py reads them as its cache (it runs the solver only
for a scramble with no file) and writes the document to DOC (default OUTDIR/EXAMPLES.md).  Its examples (from the
first corner-case heading on) must be those of skeleton-variant-meta/report/EXAMPLES.md byte for byte; the intro
before them is compared too, but only reported, since the committed intro has been edited by hand since annotate.py
last wrote it (28 Nov 2026).  annotate.py is run as it is, with fmccube found
through PYTHONPATH, since its own sys.path entry is the build machine's /data/fmc path."""
import os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '../../..'))
ANNOTATE = os.path.join(ROOT, 'skeleton-variant-meta/examples/annotate.py')
REPORT = os.path.join(ROOT, 'skeleton-variant-meta/report/EXAMPLES.md')

outdir = os.path.abspath(sys.argv[1])
doc = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else os.path.join(outdir, 'EXAMPLES.md')
env = dict(os.environ, PYTHONPATH=os.path.join(ROOT, 'judging-a-dr/research/tool'))
r = subprocess.run([sys.executable, ANNOTATE, 'all', '--out', outdir, '--doc', doc], env=env, capture_output=True, text=True)
if r.returncode:
    sys.exit(f'annotate.py failed:\n{r.stderr[-2000:]}')


def split(text):
    """(intro, examples): the examples start at the first corner-case heading (## 2c4, ...)."""
    m = re.search(r'^## [0-9]', text, re.M)
    return text[:m.start()], text[m.start():]


got, want = split(open(doc, encoding='utf-8').read()), split(open(REPORT, encoding='utf-8').read())
print(f'{doc}: examples {"identical to" if got[1] == want[1] else "DIFFER from"} report/EXAMPLES.md; intro '
      f'{"identical" if got[0] == want[0] else "differs (hand-edited in the report)"}')
sys.exit(0 if got[1] == want[1] else 1)
