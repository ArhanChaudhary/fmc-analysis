// The page's worker: loads the solver and Pyodide once, then solves one scramble per message.
//
//   in:  {type: 'solve', scramble, options}
//   out: {type: 'status', text} | {type: 'ready', defaults} | {type: 'stage', stage} | {type: 'result', prepared, x,
//        text, info, seconds} | {type: 'error', message, input (the scramble could not be read), fatal (no start)}
import { Pipeline, installPython } from './pipeline.mjs';
import { loadPyodide } from './pyodide/pyodide.mjs';

const status = (text) => postMessage({ type: 'status', text });

async function compile(url) {
  try {
    return await WebAssembly.compileStreaming(fetch(url));
  } catch {
    // a server that does not say application/wasm
    return WebAssembly.compile(await (await fetch(url)).arrayBuffer());
  }
}

async function text(url) {
  const r = await fetch(url);
  if (!r.ok) throw new Error(`${url}: ${r.status}`);
  return r.text();
}

const ready = (async () => {
  status('Loading the solver and Python…');
  const [module, py] = await Promise.all([
    compile(new URL('svm_solver.wasm', import.meta.url)),
    loadPyodide({ indexURL: new URL('./pyodide/', import.meta.url).href }),
  ]);
  await installPython(py, (name) => text(new URL(`py/${name}`, import.meta.url)));
  status('Building the solver’s tables…');
  const pipeline = await Pipeline.create(module, py);
  postMessage({ type: 'ready', defaults: pipeline.defaults() });
  return pipeline;
})();
ready.catch((e) => postMessage({ type: 'error', message: `The app could not start: ${e.message ?? e}`, fatal: true }));

onmessage = async ({ data }) => {
  if (data.type !== 'solve') return;
  const pipeline = await ready;
  const t0 = performance.now();
  try {
    const res = await pipeline.solve(data.scramble, data.options, (stage) => postMessage({ type: 'stage', stage }));
    postMessage({ type: 'result', ...res, seconds: (performance.now() - t0) / 1000 });
  } catch (e) {
    postMessage({ type: 'error', message: e.message ?? String(e), input: e.name === 'InputError' });
  }
};
