// One scramble through the app: the wasm solver reads it (prepare) and goes through it (annotate, lean output), then
// annotate.py under Pyodide writes the text (shim.py).  Used by the page's worker (worker.js) and by the Node test
// (test_node.mjs), so what the page does is what the test checks.
import { createSolver } from './solver.mjs';

/** The Python files the shim needs, by the name they get in Pyodide's file system. */
export const PY_FILES = ['annotate.py', 'fmccube.py', 'shim.py'];

/** A wasm solver instance that has grown past this is replaced before the next solve (its memory never shrinks). */
const MEMORY_LIMIT = 256 * 2 ** 20;

/** A scramble the app cannot read (not face turns, no DR): shown to the user as it is. */
export class InputError extends Error {
  constructor(message) {
    super(message);
    this.name = 'InputError';
  }
}

/** Put the Python files into Pyodide (`read(name)`: their text) and import the shim. */
export async function installPython(py, read) {
  py.FS.mkdirTree('/svm');
  for (const name of PY_FILES) py.FS.writeFile(`/svm/${name}`, await read(name));
  py.runPython("import sys; sys.path.insert(0, '/svm'); import shim");
  return py.pyimport('shim');
}

export class Pipeline {
  /** `module`: the compiled solver; `py`: Pyodide with installPython done. */
  static async create(module, py) {
    const p = new Pipeline();
    p.module = module;
    p.py = py;
    p.shim = py.pyimport('shim');
    p.solver = await createSolver(module);
    p.stale = false;
    return p;
  }

  /** annotate.py's options (its argparse names) with its defaults. */
  defaults() {
    return JSON.parse(this.shim.defaults());
  }

  /**
   * One scramble -> {prepared, x, text, info}.  `status(stage)`: 'solving', 'rendering'.  Throws InputError for a
   * scramble that is no DR, Error for a failure inside the solver or annotate.py (a bug: its message says where).
   */
  async solve(scramble, options, status = () => {}) {
    if (this.stale) {
      this.solver = await createSolver(this.module);
      this.stale = false;
    }
    const prepared = this.solver.prepare(scramble);
    if (!prepared.ok) throw new InputError(prepared.error);
    this.shim.configure(JSON.stringify(options));
    const x = { id: 'app', section: this.shim.section_of(prepared.subset), scramble: prepared.scramble, dr_scramble: prepared.dr };
    const xj = JSON.stringify(x);
    const [dr, m, pmax, cap, goal] = JSON.parse(this.shim.solver_args(xj));
    status('solving');
    let rows;
    try {
      rows = this.solver.annotate(dr, { m, pmax, cap, goal, lean: true });
    } catch (e) {
      this.stale = true; // the instance is spent after a failure
      throw e;
    }
    if (this.solver.memoryBytes() > MEMORY_LIMIT) this.stale = true;
    status('rendering');
    this.py.FS.writeFile('/tmp/rows.jsonl', rows);
    const res = JSON.parse(this.shim.render(xj, '/tmp/rows.jsonl'));
    // a DR on F/B or R/L was solved turned onto U/D: every move of the text renamed back
    const text = prepared.axis === 'U/D' ? res.text : this.shim.unrotate(res.text, prepared.rename);
    return { prepared, x, text, info: res.info };
  }
}

/** How the page shows a result: the text as the examples document shows an example (scramble, then subset and
 *  goal, then the skeletons), as Markdown. */
export function asMarkdown(text) {
  const [head, ...body] = text.split('\n');
  const [scr, tail] = head.split('  // ');
  return `\`${scr}\`\n\n${tail}.\n${body.join('\n')}`;
}
