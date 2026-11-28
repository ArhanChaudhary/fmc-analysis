// The golden test of the wasm solver: every scramble of golden.tsv through the module, its output's length and
// SHA-256 against the native solver's (make_golden.py).  Also a complete example of calling the module.
//
//   node run_node.mjs [WASM] [OUTDIR]     WASM: default ../target/wasm32-unknown-unknown/release/svm_solver.wasm;
//                                         OUTDIR: also write each output there as ID.jsonl
import { readFile, writeFile } from 'node:fs/promises';
import { createHash } from 'node:crypto';
import { argv, exit } from 'node:process';

const here = new URL('.', import.meta.url);
const wasmPath = argv[2] || new URL('../target/wasm32-unknown-unknown/release/svm_solver.wasm', here);
const outdir = argv[3] || undefined;
const module = await WebAssembly.compile(await readFile(wasmPath));

/** A solver instance: init() once, then annotate().  After a trap it is not to be used again. */
async function solver() {
  const inst = await WebAssembly.instantiate(module, {});
  const x = inst.exports;
  const result = () => new Uint8Array(x.memory.buffer, x.result_ptr(), x.result_len()).slice();
  const call = (f) => {
    try { return f(); } catch (e) { throw new Error(new TextDecoder().decode(result()) || String(e)); }
  };
  call(() => x.init());
  return {
    annotate(scramble, m, pmax, cap, goal) {
      const bytes = new TextEncoder().encode(scramble);
      const p = x.alloc(bytes.length);
      new Uint8Array(x.memory.buffer, p, bytes.length).set(bytes);
      call(() => x.annotate(p, bytes.length, m, pmax, cap, goal));
      x.dealloc(p, bytes.length);
      return result();
    },
  };
}

const num = (v) => (v === '-' ? -1 : Number(v));
const rows = (await readFile(new URL('golden.tsv', here), 'utf8')).trim().split('\n').map((l) => l.split('\t'));
let t = performance.now();
const s = await solver();
console.log(`init ${((performance.now() - t) / 1000).toFixed(2)} s`);
let bad = 0;
const times = [];
for (const [id, , scr, m, pmax, cap, goal, len, sha] of rows) {
  t = performance.now();
  const out = s.annotate(scr, num(m), num(pmax), num(cap), num(goal));
  const dt = (performance.now() - t) / 1000;
  times.push(dt);
  const h = createHash('sha256').update(out).digest('hex');
  const ok = String(out.length) === len && h === sha;
  if (!ok) bad++;
  console.log(`${id}  ${dt.toFixed(2)} s  ${(out.length / 1e6).toFixed(1)} MB  ${ok ? 'ok' : 'DIFFERS'}`);
  if (outdir) await writeFile(`${outdir}/${id}.jsonl`, out);
}
times.sort((a, b) => a - b);
const sum = times.reduce((a, b) => a + b, 0);
console.log(`${rows.length} scrambles, ${bad} differ; median ${times[times.length >> 1].toFixed(2)} s, max ${times.at(-1).toFixed(2)} s, total ${sum.toFixed(0)} s`);
exit(bad ? 1 : 0);
