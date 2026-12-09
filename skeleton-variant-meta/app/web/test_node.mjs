// The built app (build.sh) in Node: its own pipeline.mjs, solver, Pyodide and Python files, as the page's worker
// uses them.
//
//   node web/test_node.mjs BUILD_DIR [IDS...]       IDS: example scrambles to solve (default: four of them)
//
// For each example: the text from its full scramble alone must be annotate.py's for it (the ID.md that
// pyodide/run_node.mjs --out or python/check_examples.py writes, from the data file's DR moves; MD_DIR below), and
// the same scramble as a DR on F/B and on R/L must give that text with every move turned onto that axis, starting
// with the scramble as it was pasted.  A scramble that is no DR must be refused as an input error.  Exits 1 on
// any failure.
import { readFile } from 'node:fs/promises';
import { argv, exit, env } from 'node:process';
import { pathToFileURL } from 'node:url';

const build = pathToFileURL(`${argv[2]}/`);
const ids = argv.length > 3 ? argv.slice(3) : ['4b2-01', '2c4-03', '0c0-02', '4a1-01'];
const mdDir = env.MD_DIR ?? '/tmp/svm/pyo';
const { Pipeline, installPython } = await import(new URL('pipeline.mjs', build));
const { loadPyodide } = await import(new URL('pyodide/pyodide.mjs', build));

const root = new URL('../../../', import.meta.url);
const examples = new Map();
for (const f of ['scrambles.jsonl', 'generated.jsonl']) {
  for (const l of (await readFile(new URL(`skeleton-variant-meta/examples/data/${f}`, root), 'utf8')).trim().split('\n')) {
    const x = JSON.parse(l);
    examples.set(x.id, x);
  }
}

let t = performance.now();
const module = await WebAssembly.compile(await readFile(new URL('svm_solver.wasm', build)));
const py = await loadPyodide({ indexURL: new URL('pyodide/', build).pathname });
await installPython(py, (name) => readFile(new URL(`py/${name}`, build), 'utf8'));
const pipeline = await Pipeline.create(module, py);
const defaults = pipeline.defaults();
console.log(`started in ${((performance.now() - t) / 1000).toFixed(1)} s; defaults ${JSON.stringify(defaults)}`);

// the scramble as a DR on F/B (R/L): renamed by the inverse of the app's turn onto U/D (x; z')
const rename = (s, map) => s.replace(/[URFDLB]/g, (c) => map[c]);
const ON = {
  'F/B': { U: 'F', B: 'U', D: 'B', F: 'D', R: 'R', L: 'L' },
  'R/L': { U: 'R', L: 'U', D: 'L', R: 'D', F: 'F', B: 'B' },
};

let failed = 0;
const check = (ok, what) => {
  if (!ok) failed++;
  console.log(`${ok ? 'ok  ' : 'FAIL'} ${what}`);
};
for (const id of ids) {
  const x = examples.get(id);
  t = performance.now();
  const r = await pipeline.solve(x.scramble, defaults);
  const want = await readFile(`${mdDir}/${id}.md`, 'utf8');
  check(r.text === want && r.prepared.axis === 'U/D' && r.x.section === x.section,
    `${id}: text as annotate.py's (${((performance.now() - t) / 1000).toFixed(1)} s)`);
  for (const [axis, map] of Object.entries(ON)) {
    const pasted = rename(x.scramble, map);
    const s = await pipeline.solve(pasted, defaults);
    // moves renamed; the axis letter of case names too (the text's F and R axes are other axes on F/B or R/L)
    const axisOf = { U: 'U', D: 'U', F: 'F', B: 'F', R: 'R', L: 'R' };
    const turned = r.text
      .replace(/(?<![\w=])([URFDLB])(2|')?(?![\w=/])/g, (_, f, suf) => map[f] + (suf ?? ''))
      .replace(/(?<![\w=])([FR])([HVD])(?= corners| \((?:good|good\/reflected|bad)\))/g, (_, a, t) => axisOf[map[a]] + t);
    check(s.prepared.axis === axis && s.text === turned && s.text.split('  // ')[0] === pasted.trim().split(/\s+/).join(' '),
      `${id} as a DR on ${axis}: read as ${s.prepared.axis}, the text with its moves turned onto ${axis}`);
  }
}
for (const bad of ["R U R' U'", 'R U F2 x']) {
  try {
    await pipeline.solve(bad, defaults);
    check(false, `"${bad}" refused`);
  } catch (e) {
    check(e.name === 'InputError', `"${bad}" refused as input: ${e.message}`);
  }
}
// the goal option reaches the solver: a 2qt DR (4b2) with goals 11/13/14 is solved with goal 11
const g = await pipeline.solve(examples.get('4b2-01').scramble, { ...defaults, goal_2: 11 });
check(/, goal 11$/m.test(g.text.split('\n')[0]), `goal option: "${g.text.split('\n')[0].split('  // ')[1]}"`);
// options reach annotate.py: fewer skeletons gone through means fewer skeleton lines before "Hard to find"
const few = await pipeline.solve(examples.get(ids[0]).scramble, { ...defaults, skeletons: 2 });
const listed = (text) => (text.split('Hard to find')[0].match(/^Skeleton #/gm) ?? []).length;
check(listed(few.text) <= 2, `skeletons: 2 lists ${listed(few.text)} skeleton(s) before the hard-to-find ones`);
console.log(failed ? `${failed} failed` : 'all passed');
exit(failed ? 1 : 0);
