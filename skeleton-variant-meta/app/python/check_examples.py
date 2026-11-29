#!/usr/bin/env python3
"""annotate.py's examples document from given solver outputs, optionally compared with a reference.

usage: check_examples.py OUTDIR [DOC] [--against REF]

OUTDIR holds one ID.jsonl per example scramble (the solver's lines: native `drvar metaannot`, or the wasm module's
through ../solver/golden/run_node.mjs, full or lean).  annotate.py reads them as its cache (it runs the solver only
for a scramble with no file) and writes the document to DOC (default OUTDIR/EXAMPLES.md) and each ID.md to OUTDIR.
annotate.py is run as it is, with fmccube found through PYTHONPATH, since its own sys.path entry is the build
machine's /data/fmc path.

--against REF: the document must be REF byte for byte (where not, it says whether the examples, from the first
corner-case heading on, or the intro before them differ).  report/EXAMPLES.md is no longer annotate.py's document
(since 28 Nov 2026 it is a list of links to the web app), so REF is a document written earlier, for instance by this
script before a change that should not change it."""
import os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '../../..'))
ANNOTATE = os.path.join(ROOT, 'skeleton-variant-meta/examples/annotate.py')

args = [a for a in sys.argv[1:]]
ref = None
if '--against' in args:
    k = args.index('--against')
    ref = args[k + 1]
    del args[k:k + 2]
outdir = os.path.abspath(args[0])
doc = os.path.abspath(args[1]) if len(args) > 1 else os.path.join(outdir, 'EXAMPLES.md')
env = dict(os.environ, PYTHONPATH=os.path.join(ROOT, 'judging-a-dr/research/tool'))
r = subprocess.run([sys.executable, ANNOTATE, 'all', '--out', outdir, '--doc', doc], env=env, capture_output=True, text=True)
if r.returncode:
    sys.exit(f'annotate.py failed:\n{r.stderr[-2000:]}')
if ref is None:
    print(f'{doc}: written')
    sys.exit(0)


def split(text):
    """(intro, examples): the examples start at the first corner-case heading (## 2c4, ...)."""
    m = re.search(r'^## [0-9]', text, re.M)
    return text[:m.start()], text[m.start():]


got, want = split(open(doc, encoding='utf-8').read()), split(open(ref, encoding='utf-8').read())
if got == want:
    print(f'{doc}: identical to {ref}')
    sys.exit(0)
print(f'{doc}: DIFFERS from {ref} (examples {"identical" if got[1] == want[1] else "differ"}, intro '
      f'{"identical" if got[0] == want[0] else "differs"})')
sys.exit(1)
