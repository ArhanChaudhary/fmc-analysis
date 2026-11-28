// The web app's pipeline end to end in Node, on every example scramble: the wasm solver (lean output), then
// annotate.py under Pyodide (shim.py), then annotate.document.
//
//   (npm install in ..) node run_node.mjs [--out DIR] [--native DOC] [--prepare]
//
// --prepare: take each scramble as the app does, from its full scramble alone (the solver's `prepare`: DR moves,
// subset -> section), not from the data file's dr_scramble and section, which it must agree with.
//
// The document's examples (from the first corner-case heading on) must be report/EXAMPLES.md's byte for byte (its
// intro is hand-edited, so it is only reported; ../python/check_examples.py does the same).  --native DOC: the whole
// document must also be DOC byte for byte, the document CPython's annotate.py writes from the same solver lines
// (check_examples.py on the lean outputs of ../solver/golden/run_node.mjs).  --out DIR: also write the document and
// each ID.md there.  Exits 1 if anything differs.  Needs the solver built (../solver: cargo build --release --target
// wasm32-unknown-unknown).
import { readFile, writeFile } from 'node:fs/promises';
import { argv, exit } from 'node:process';
import { loadPyodide } from 'pyodide';
import { createSolver } from '../solver/solver.mjs';

const at = (p) => new URL(p, import.meta.url);
const root = at('../../../');
const flag = (name) => (argv.includes(name) ? argv[argv.indexOf(name) + 1] : undefined);
const outdir = flag('--out');
const native = flag('--native');
const fromScratch = argv.includes('--prepare');
const secs = (t) => ((performance.now() - t) / 1000).toFixed(2);

let t = performance.now();
const wasm = await WebAssembly.compile(await readFile(at('../solver/target/wasm32-unknown-unknown/release/svm_solver.wasm')));
let solver = await createSolver(wasm);
console.log(`solver init ${secs(t)} s`);

t = performance.now();
const py = await loadPyodide();
py.FS.mkdirTree('/svm');
for (const [name, path] of [
  ['annotate.py', 'skeleton-variant-meta/examples/annotate.py'],
  ['fmccube.py', 'judging-a-dr/research/tool/fmccube.py'],
]) {
  py.FS.writeFile(`/svm/${name}`, await readFile(new URL(path, root)));
}
py.FS.writeFile('/svm/shim.py', await readFile(at('shim.py')));
py.runPython("import sys; sys.path.insert(0, '/svm'); import shim");
const shim = py.pyimport('shim');
console.log(`pyodide + annotate.py ${secs(t)} s`);

// the scrambles in annotate.scrambles()'s order: the doc's, then the generated ones
const scrambles = [];
for (const f of ['scrambles.jsonl', 'generated.jsonl']) {
  const text = await readFile(new URL(`skeleton-variant-meta/examples/data/${f}`, root), 'utf8');
  scrambles.push(...text.trim().split('\n').map((l) => JSON.parse(l)));
}

let tSolve = 0, tRender = 0, maxMem = 0, maxOut = 0;
for (const x0 of scrambles) {
  let x = x0;
  if (fromScratch) {
    const p = solver.prepare(x0.scramble);
    if (!p.ok) throw new Error(`${x0.id}: ${p.error}`);
    x = { ...x0, scramble: p.scramble, dr_scramble: p.dr, section: shim.section_of(p.subset) };
    if (p.axis !== 'U/D' || x.section !== x0.section) throw new Error(`${x0.id}: read as ${p.axis} ${x.section}`);
  }
  const xj = JSON.stringify(x);
  const [dr, m, pmax, cap, goal] = JSON.parse(shim.solver_args(xj));
  t = performance.now();
  const rows = solver.annotate(dr, { m, pmax, cap, goal, lean: true });
  const ts = (performance.now() - t) / 1000;
  maxMem = Math.max(maxMem, solver.memoryBytes());
  maxOut = Math.max(maxOut, rows.length);
  // a solver instance keeps its largest memory; start a fresh one after a large output
  if (solver.memoryBytes() > 256 * 2 ** 20) solver = await createSolver(wasm);
  t = performance.now();
  py.FS.writeFile('/tmp/rows.jsonl', rows);
  const res = JSON.parse(shim.render(xj, '/tmp/rows.jsonl'));
  const tr = (performance.now() - t) / 1000;
  tSolve += ts;
  tRender += tr;
  console.log(`${x.id}  solver ${ts.toFixed(2)} s  ${(rows.length / 1e6).toFixed(1)} MB  render ${tr.toFixed(2)} s`);
  if (outdir) await writeFile(`${outdir}/${x.id}.md`, res.text);
}
const doc = shim.document();
if (outdir) await writeFile(`${outdir}/EXAMPLES.md`, doc);
console.log(`${scrambles.length} scrambles: solver ${tSolve.toFixed(0)} s, render ${tRender.toFixed(0)} s; ` +
  `largest output ${(maxOut / 1e6).toFixed(1)} MB, largest solver memory ${(maxMem / 2 ** 20).toFixed(0)} MiB`);
// (intro, examples): the examples start at the first corner-case heading
const split = (text) => {
  const i = text.search(/^## [0-9]/m);
  return [text.slice(0, i), text.slice(i)];
};
const [gi, ge] = split(doc);
const [wi, we] = split(await readFile(new URL('skeleton-variant-meta/report/EXAMPLES.md', root), 'utf8'));
let ok = ge === we;
console.log(`examples ${ok ? 'identical to' : 'DIFFER from'} report/EXAMPLES.md; intro ${gi === wi ? 'identical' : 'differs (hand-edited in the report)'}`);
if (native) {
  const same = doc === (await readFile(native, 'utf8'));
  console.log(`whole document ${same ? 'identical to' : 'DIFFERS from'} ${native} (CPython)`);
  ok &&= same;
}
exit(ok ? 0 : 1);
