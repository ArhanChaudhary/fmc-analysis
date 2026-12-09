"""annotate.py in the browser (Pyodide): the few lines that stand in for its command line and its `dump()`.

annotate.py and fmccube.py are copied, as they are, into Pyodide's file system next to this file (the directory is put
on sys.path), so every change to annotate.py reaches the app with no second copy.  This file holds only what
annotate.py does around `render` and `document`, in `main()` and `dump()`:

  defaults()             the options `main()` takes, with annotate.py's defaults (its argparse names)
  configure(opts)        set annotate.py's globals from the options, as `main()` does
  section_of(subset)     the section (the scrambles' corner case) of a DR from the solver's subset name
  solver_args(x)         the arguments `dump()` gives the solver for scramble x: dr moves, m, pmax, cap, goal
  render(x, rows_path)   annotate.render on the solver's lines (a JSONL file) -> {"text": markdown, "info": ...}
  document()             annotate.document on everything rendered since the last configure()
  unrotate(text, rename) the text with every move renamed back: for a DR on another axis than U/D, which the app
                         solves turned onto U/D by renaming faces (`rename`: what U R F D L B became)

x is a scramble record as in examples/data/*.jsonl: id, section, scramble (any moves), dr_scramble (DR moves).
Values go in and out as JSON strings, so the caller needs nothing of Pyodide's type conversion.

If annotate.py changes `main()`'s options or `dump()`'s solver arguments, change them here too."""
import io
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import annotate as A  # noqa: E402

_done = []
_opts = {}


def defaults():
    return json.dumps(dict(goal_2=A.GOALS[0], goal_3=A.GOALS[1], goal_4=A.GOALS[2],
                           skeletons=A.SKELETONS, spare=A.SPARE, hard=A.HARD, hh=A.HH, cap=A.CAP or 0,
                           hcap=A.HCAP, slack=A.SLACK, ext_order=A.EXT_ORDER, null_ext=A.NULL_EXT,
                           unsolved=A.UNSOLVED, keep_order=not A.REVERSE))


def configure(opts_json='{}'):
    """`main()`'s globals from its options (argparse names; missing ones keep their defaults)."""
    global _opts
    a = dict(json.loads(defaults()), **json.loads(opts_json))
    # as main(): HH, CAP, EXT_ORDER, NULL_EXT = ...; UNSOLVED, REVERSE, SLACK = ...; HCAP = ...
    A.HH, A.CAP, A.EXT_ORDER, A.NULL_EXT = a['hh'], a['cap'] or None, a['ext_order'], bool(a['null_ext'])
    A.UNSOLVED, A.REVERSE, A.SLACK = (None if a['unsolved'] is None or a['unsolved'] < 0 else a['unsolved']), not a['keep_order'], a['slack']
    A.HCAP = int(a['hcap'])          # a number on the command line, a checkbox in the app (on: 1)
    A.GOALS = (int(a['goal_2']), int(a['goal_3']), int(a['goal_4']))
    _opts = a
    _done.clear()


def section_of(subset):
    return A.section_of(subset)


def solver_args(x_json):
    """As `dump()`: [dr moves, m, pmax, cap, goal], '-' for no override."""
    x = json.loads(x_json)
    m, g = A.solver_args(x)
    return json.dumps([x['dr_scramble'], m, A.PMAX, A.CAP or A.OPEN, g])


def render(x_json, rows_path):
    x = json.loads(x_json)
    rows = [json.loads(line) for line in open(rows_path)]
    # dump()'s check that the lines were made with what this run asks for
    _, _, pmax, cap, g = json.loads(solver_args(x_json))
    assert rows[0]['pmax'] >= pmax and rows[0]['cap'] >= cap and (g == '-' or rows[0]['goal'] == int(g)), 'solver lines made with other arguments'
    assert rows[0].get('refl', False) == A.REFLECTED, 'solver lines made with rules that count reflected slices differently'
    log = io.StringIO()
    text, info, _ = A.render(x, rows, _opts['skeletons'], _opts['spare'], _opts['hard'], log=log)
    _done.append((x, info, text))
    return json.dumps(dict(text=text, info=info, log=log.getvalue()))


def unrotate(text, rename):
    return A.unrotate(text, rename)


def document():
    return A.document(_done, _opts['skeletons'], _opts['spare'], _opts['hard'])


configure()
