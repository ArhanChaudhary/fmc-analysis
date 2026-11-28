// The built app (build.sh) in a real browser: headless Chrome, driven over the DevTools protocol, opens the page on
// a local server at the path it has on the site, and solves through permalinks as a visitor would.
//
//   node web/test_browser.mjs BUILD_DIR [CHROME]     CHROME: the browser binary (default: Google Chrome on macOS)
//   SHOT=FILE.png: also save a screenshot of the page after the first solve
//
// Checks: Solve with the box empty asks for a scramble, and Solve with one typed in solves it; an example scramble
// opened by permalink is solved and the page shows annotate.py's last line for it (from MD_DIR, as in
// test_node.mjs); the same scramble as a DR on F/B is solved with the note about holding the cube turned; a scramble
// that is no DR is refused on the status line.  A throwaway profile is used (a temporary directory).  Exits 1 on any
// failure.
import { createServer } from 'node:http';
import { readFile, writeFile, mkdtemp, rm } from 'node:fs/promises';
import { spawn } from 'node:child_process';
import { tmpdir } from 'node:os';
import { extname, join, normalize } from 'node:path';
import { argv, env, exit } from 'node:process';

const build = argv[2];
const chrome = argv[3] ?? '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const mdDir = env.MD_DIR ?? '/tmp/svm/pyo';
const BASE = '/skeleton-variant-meta/app/';
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.mjs': 'text/javascript',
  '.wasm': 'application/wasm', '.json': 'application/json', '.zip': 'application/zip', '.py': 'text/plain' };

// the site's paths: the app under BASE, the site's stylesheet at the root (a stand-in)
const server = createServer(async (req, res) => {
  const path = decodeURIComponent(new URL(req.url, 'http://x').pathname);
  try {
    if (path === '/style.css') return res.writeHead(200, { 'content-type': 'text/css' }).end('');
    if (!path.startsWith(BASE)) throw new Error('outside');
    const rel = normalize(path.slice(BASE.length) || 'index.html');
    if (rel.startsWith('..')) throw new Error('outside');
    const body = await readFile(join(build, rel));
    res.writeHead(200, { 'content-type': TYPES[extname(rel)] ?? 'application/octet-stream' }).end(body);
  } catch {
    res.writeHead(404).end();
  }
});
await new Promise((ok) => server.listen(0, '127.0.0.1', ok));
const site = `http://127.0.0.1:${server.address().port}${BASE}`;

const profile = await mkdtemp(join(tmpdir(), 'svm-chrome-'));
const port = 9300 + Math.floor(Math.random() * 500);
const browser = spawn(chrome, ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`,
  '--no-first-run', '--no-default-browser-check', 'about:blank'], { stdio: 'ignore' });
const sleep = (ms) => new Promise((ok) => setTimeout(ok, ms));
async function cdpJson(path, method = 'GET') {
  for (let i = 0; i < 100; i++) {
    try {
      return await (await fetch(`http://127.0.0.1:${port}${path}`, { method })).json();
    } catch {
      await sleep(200);
    }
  }
  throw new Error('Chrome did not start');
}
await cdpJson('/json/version');

/** A page: open(url), evaluate(expression). */
async function page() {
  const target = await cdpJson('/json/new?about:blank', 'PUT');
  const ws = new WebSocket(target.webSocketDebuggerUrl);
  await new Promise((ok) => ws.addEventListener('open', ok));
  let id = 0;
  const waiting = new Map();
  ws.addEventListener('message', (e) => {
    const m = JSON.parse(e.data);
    if (m.id && waiting.has(m.id)) {
      waiting.get(m.id)(m);
      waiting.delete(m.id);
    }
  });
  const send = (method, params = {}) => new Promise((ok) => {
    waiting.set(++id, ok);
    ws.send(JSON.stringify({ id, method, params }));
  });
  return {
    open: (url) => send('Page.navigate', { url }),
    async screenshot(file) {
      await send('Emulation.setDeviceMetricsOverride', { width: 1000, height: 1400, deviceScaleFactor: 1, mobile: false });
      const r = await send('Page.captureScreenshot', { format: 'png' });
      await writeFile(file, Buffer.from(r.result.data, 'base64'));
    },
    async evaluate(expression) {
      const r = await send('Runtime.evaluate', { expression, returnByValue: true });
      return r.result?.result?.value;
    },
    close: () => ws.close(),
  };
}

let failed = 0;
const check = (ok, what) => {
  if (!ok) failed++;
  console.log(`${ok ? 'ok  ' : 'FAIL'} ${what}`);
};

/** Open a permalink and wait until the status line says it is done or failed. */
async function solveAt(p, scramble, limit = 180) {
  // a fresh load each time (a new hash alone would keep the last status line until the next solve starts)
  await p.open('about:blank');
  await sleep(300);
  await p.open(`${site}#${new URLSearchParams({ s: scramble })}`);
  const t0 = Date.now();
  let status = '';
  while ((Date.now() - t0) / 1000 < limit) {
    await sleep(500);
    status = (await p.evaluate("document.getElementById('status')?.textContent")) ?? '';
    if (/^Done|^Can’t|^Something went wrong|could not start|stopped/.test(status)) break;
  }
  const output = (await p.evaluate("document.getElementById('output')?.innerText")) ?? '';
  return { status, output, seconds: (Date.now() - t0) / 1000 };
}

try {
  const p = await page();
  const x = JSON.parse((await readFile(new URL('../../examples/data/scrambles.jsonl', import.meta.url), 'utf8')).split('\n')[0]);
  const last = (await readFile(`${mdDir}/${x.id}.md`, 'utf8')).trim().split('\n').at(-1);

  // the Solve button, as a visitor uses it
  await p.open('about:blank');
  await sleep(300);
  await p.open(site);
  const status = () => p.evaluate("document.getElementById('status').textContent");
  for (let i = 0; i < 120 && (await status()) !== 'Ready.'; i++) await sleep(500);
  await p.evaluate("document.getElementById('run').click()");
  await sleep(300);
  let s = await status();
  check(s.startsWith('Paste a scramble'), `Solve with the box empty: "${s}"`);
  await p.evaluate(`document.getElementById('scramble').value = ${JSON.stringify(x.scramble)}; document.getElementById('run').click()`);
  for (let i = 0; i < 120 && !/^Done|^Can’t|wrong/.test((s = await status())); i++) await sleep(500);
  const shown = (await p.evaluate("document.getElementById('output').innerText")) ?? '';
  check(s.startsWith('Done') && shown.includes(last), `Solve with a scramble typed in: "${s}"`);

  let r = await solveAt(p, x.scramble);
  check(r.status.startsWith('Done') && r.output.includes(last), `${x.id}: "${r.status}" in ${r.seconds.toFixed(0)} s, shows "${last}"`);
  // the near misses after each skeleton's first are in closed blocks "N more near-miss HTRs"
  const blocks = await p.evaluate("[...document.querySelectorAll('#output details')].map((d) => [d.open, d.querySelector('summary').textContent])");
  const groups = (await readFile(`${mdDir}/${x.id}.md`, 'utf8')).match(/^- \d+ more near-miss HTRs?$/gm) ?? [];
  check(blocks.length === groups.length && blocks.length > 0 && blocks.every(([open, t]) => !open && /^\d+ more near-miss HTRs?$/.test(t)),
    `${x.id}: ${blocks.length} near-miss block(s), closed, for ${groups.length} in the text`);
  if (env.SHOT) await p.screenshot(env.SHOT);

  const fb = x.scramble.replace(/[URFDLB]/g, (c) => ({ U: 'F', B: 'U', D: 'B', F: 'D', R: 'R', L: 'L' })[c]);
  r = await solveAt(p, fb);
  check(r.status.startsWith('Done') && r.output.startsWith(fb) && !r.output.includes('Hold the cube') && r.output.includes(last),
    `${x.id} as a DR on F/B: "${r.status}", shown as pasted, moves on F/B`);

  // options from a permalink reach the form, and the defaults stay where they are
  await p.open('about:blank');
  await sleep(300);
  await p.open(`${site}#${new URLSearchParams({ s: x.scramble, ext_order: 'length', null_ext: '0', hh: 'premove' })}`);
  for (let i = 0; i < 240 && !/^Done|^Can’t|wrong/.test(await p.evaluate("document.getElementById('status').textContent")); i++) await sleep(500);
  const form = await p.evaluate(`(() => { const v = (n) => [...document.querySelectorAll('[name=' + n + ']')].find((r) => r.checked)?.value;
    const c = (n) => document.querySelector('[name=' + n + ']').checked;
    return { hh: v('hh'), ext_order: v('ext_order'), null_ext: c('null_ext'), hcap: c('hcap') }; })()`);
  check(form.hh === 'premove' && form.ext_order === 'length' && form.null_ext === false && form.hcap === true,
    `options from a permalink: ${JSON.stringify(form)}`);

  r = await solveAt(p, "R U R' U'", 60);
  check(r.status.startsWith('Can’t solve this: not a DR'), `not a DR: "${r.status}"`);
  p.close();
} finally {
  browser.kill();
  server.close();
  await sleep(300);
  await rm(profile, { recursive: true, force: true });
}
console.log(failed ? `${failed} failed` : 'all passed');
exit(failed ? 1 : 0);
