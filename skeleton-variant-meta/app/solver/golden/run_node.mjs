// The golden test of the wasm solver: every scramble of golden.tsv through the module, its output's length and
// SHA-256 against the native solver's (make_golden.py).
//
//   node run_node.mjs [WASM] [OUTDIR] [lean]
//       WASM: default ../target/wasm32-unknown-unknown/release/svm_solver.wasm; OUTDIR: also write each output there
//       as ID.jsonl; lean: the app's output (only what annotate.py reads), which has no hashes here: it is checked by
//       what annotate.py prints from it (../../python/check_examples.py), so the run only times it and writes it
import { readFile, writeFile } from 'node:fs/promises';
import { createHash } from 'node:crypto';
import { argv, exit } from 'node:process';
import { createSolver } from '../solver.mjs';

const here = new URL('.', import.meta.url);
const wasmPath = argv[2] || new URL('../target/wasm32-unknown-unknown/release/svm_solver.wasm', here);
const outdir = argv[3] || undefined;
const lean = argv[4] === 'lean';
const module = await WebAssembly.compile(await readFile(wasmPath));

const rows = (await readFile(new URL('golden.tsv', here), 'utf8')).trim().split('\n').map((l) => l.split('\t'));
let t = performance.now();
const s = await createSolver(module);
console.log(`init ${((performance.now() - t) / 1000).toFixed(2)} s`);
let bad = 0;
const times = [];
for (const [id, , scr, m, pmax, cap, goal, len, sha] of rows) {
  t = performance.now();
  const out = s.annotate(scr, { m, pmax, cap, goal, lean });
  const dt = (performance.now() - t) / 1000;
  times.push(dt);
  const h = createHash('sha256').update(out).digest('hex');
  const ok = lean || (String(out.length) === len && h === sha);
  if (!ok) bad++;
  console.log(`${id}  ${dt.toFixed(2)} s  ${(out.length / 1e6).toFixed(1)} MB  ${lean ? 'lean' : ok ? 'ok' : 'DIFFERS'}`);
  if (outdir) await writeFile(`${outdir}/${id}.jsonl`, out);
}
times.sort((a, b) => a - b);
const sum = times.reduce((a, b) => a + b, 0);
console.log(`${rows.length} scrambles, ${bad} differ; median ${times[times.length >> 1].toFixed(2)} s, max ${times.at(-1).toFixed(2)} s, total ${sum.toFixed(0)} s`);
exit(bad ? 1 : 0);
