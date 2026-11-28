// The page: a scramble and options in, the worker (worker.js) solves, the text comes back as Markdown and is shown.
// The address keeps the scramble and the options that differ from the defaults (#s=...&skeletons=...), so a solve can
// be linked; opening such a link solves it.
import { marked } from './marked.esm.js';
import { asMarkdown } from './pipeline.mjs';

const $ = (id) => document.getElementById(id);
const form = $('form');
const fields = [...form.querySelectorAll('[name]')];
const names = [...new Set(fields.map((f) => f.name))];
const inputs = (name) => fields.filter((f) => f.name === name);
const truthy = (v) => v === true || v === 1 || v === '1' || v === 'true';
const AXIS_NOTE = {
  'F/B': 'x, with F on top',
  'R/L': "z', with R on top",
};

let worker = null;
let defaults = null;
let busy = false;
let timer = null;
let markdown = '';

function setStatus(text, error = false) {
  $('status').textContent = text;
  $('status').classList.toggle('error', error);
}

/** The form's options by name: radio buttons give the chosen value, checkboxes true/false, numbers numbers. */
function options() {
  const o = {};
  for (const n of names) {
    const [f, ...more] = inputs(n);
    if (f.type === 'radio') o[n] = [f, ...more].find((r) => r.checked)?.value;
    else if (f.type === 'checkbox') o[n] = f.checked;
    else o[n] = f.type === 'number' ? Number(f.value) : f.value;
  }
  return o;
}

function setOptions(o) {
  for (const n of names) {
    if (!(n in o)) continue;
    const [f, ...more] = inputs(n);
    if (f.type === 'radio') for (const r of [f, ...more]) r.checked = r.value === String(o[n]);
    else if (f.type === 'checkbox') f.checked = truthy(o[n]);
    else f.value = o[n] ?? '';
  }
}

/** annotate.py's defaults for the options the form has (hcap is a number there, a checkbox here: 1 is on). */
function formDefaults(d) {
  return Object.fromEntries(names.filter((n) => n in d).map((n) => [n, d[n]]));
}

function fromHash() {
  const h = new URLSearchParams(location.hash.slice(1));
  const o = {};
  for (const n of names) if (h.has(n)) o[n] = h.get(n);
  return { scramble: h.get('s') ?? '', options: o };
}

/** The address of this solve: the scramble and the options that differ from the defaults. */
function permalink() {
  const h = new URLSearchParams({ s: $('scramble').value.trim().replace(/\s+/g, ' ') });
  const d = formDefaults(defaults);
  for (const [k, v] of Object.entries(options())) {
    if (typeof v === 'boolean') {
      if (v !== truthy(d[k])) h.set(k, v ? '1' : '0');
    } else if (String(v) !== String(d[k])) h.set(k, String(v));
  }
  return `${location.origin}${location.pathname}#${h.toString()}`;
}

function setBusy(on) {
  busy = on;
  $('run').disabled = on || !defaults;
  $('stop').hidden = !on;
  clearInterval(timer);
}

function startWorker() {
  worker?.terminate();
  defaults = null;
  setBusy(false);
  worker = new Worker(new URL('worker.js', import.meta.url), { type: 'module' });
  worker.onmessage = ({ data }) => onMessage(data);
  worker.onerror = (e) => setStatus(`The app stopped: ${e.message ?? 'worker error'}`, true);
}

function onMessage(m) {
  if (m.type === 'status') setStatus(m.text);
  else if (m.type === 'ready') {
    const first = defaults === null && !form.dataset.started;
    defaults = m.defaults;
    form.dataset.started = '1';
    if (first) {
      setOptions(formDefaults(defaults));
      const h = fromHash();
      setOptions(h.options);
      if (h.scramble) $('scramble').value = h.scramble;
      setBusy(false);
      setStatus('Ready.');
      if (h.scramble) solve();
    } else {
      setBusy(false);
      setStatus('Ready.');
    }
  } else if (m.type === 'stage') {
    const what = m.stage === 'solving' ? 'Going through the skeletons' : 'Writing the text';
    const t0 = performance.now();
    clearInterval(timer);
    const tick = () => setStatus(`${what}… ${Math.round((performance.now() - t0) / 1000)} s`);
    tick();
    timer = setInterval(tick, 1000);
  } else if (m.type === 'result') {
    setBusy(false);
    show(m);
    setStatus(`Done in ${m.seconds.toFixed(1)} s.`);
  } else if (m.type === 'error') {
    setBusy(false);
    if (m.fatal) $('run').disabled = true;
    setStatus(m.input ? `Can’t solve this: ${m.message}.` : `Something went wrong: ${m.message}`, true);
  }
}

function escapeHtml(s) {
  return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
}

/** annotate.py nests the near misses after a skeleton's first under one item, "N more near-miss HTRs": show each
 *  such item as a collapsed block. */
function collapseNearMisses(root) {
  for (const li of root.querySelectorAll('li')) {
    const head = li.firstChild;
    const list = li.querySelector(':scope > ul');
    if (!list || head?.nodeType !== Node.TEXT_NODE || !/^\s*\d+ more near-miss HTRs?\s*$/.test(head.textContent)) continue;
    const details = document.createElement('details');
    const summary = document.createElement('summary');
    summary.textContent = head.textContent.trim();
    details.append(summary, list);
    li.replaceChildren(details);
    li.classList.add('svm-more');
  }
}

function show(m) {
  const p = m.prepared;
  let note = '';
  if (p.axis !== 'U/D') {
    note = `The scramble is a DR on ${p.axis}. Hold the cube turned by ${AXIS_NOTE[p.axis]}: in that frame the scramble reads \`${p.scramble}\`, and the moves below are for it.\n\n`;
  }
  markdown = note + asMarkdown(m.text);
  // the text is the app's own (moves, numbers, fixed words), but never let it carry markup
  $('output').innerHTML = marked.parse(escapeHtml(markdown));
  collapseNearMisses($('output'));
  $('result').hidden = false;
}

function solve() {
  const scramble = $('scramble').value.trim();
  if (busy || !defaults) return;
  if (!scramble) {
    // the grey text in the box is only an example
    setStatus('Paste a scramble into the box first.', true);
    $('scramble').focus();
    return;
  }
  history.replaceState(null, '', permalink());
  setBusy(true);
  setStatus('Reading the scramble…');
  worker.postMessage({ type: 'solve', scramble, options: options() });
}

form.addEventListener('submit', (e) => {
  e.preventDefault();
  solve();
});
$('scramble').addEventListener('keydown', (e) => {
  if (e.key === 'Enter' && !e.shiftKey) {
    e.preventDefault();
    solve();
  }
});
$('stop').addEventListener('click', () => {
  // the solver cannot be interrupted from outside: start over with a fresh worker
  startWorker();
  setStatus('Stopped. Loading the solver again…');
});
$('reset').addEventListener('click', () => defaults && setOptions(formDefaults(defaults)));
$('copy').addEventListener('click', async () => {
  await navigator.clipboard.writeText(markdown);
  setStatus('Markdown copied.');
});
$('link').addEventListener('click', async () => {
  await navigator.clipboard.writeText(permalink());
  setStatus('Link copied.');
});
window.addEventListener('hashchange', () => {
  const h = fromHash();
  if (defaults && h.scramble && h.scramble !== $('scramble').value.trim()) {
    setOptions(formDefaults(defaults));
    setOptions(h.options);
    $('scramble').value = h.scramble;
    solve();
  }
});

startWorker();
