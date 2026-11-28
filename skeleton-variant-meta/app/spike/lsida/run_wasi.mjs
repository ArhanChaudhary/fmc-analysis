// Runs the wasm32-wasip1 build of the spike under Node's WASI, to compare its speed with the native build:
//   node run_wasi.mjs time pair 20000 7
import { readFile } from 'node:fs/promises';
import { WASI } from 'node:wasi';
import { argv } from 'node:process';

const wasi = new WASI({ version: 'preview1', args: ['lsida', ...argv.slice(2)] });
const url = new URL('./target/wasm32-wasip1/release/lsida.wasm', import.meta.url);
const module = await WebAssembly.compile(await readFile(url));
wasi.start(await WebAssembly.instantiate(module, wasi.getImportObject()));
