// The wasm solver (src/lib.rs) from JavaScript: one loader for the Node checks and the web app's worker.
//
//   const solver = await createSolver(await WebAssembly.compile(bytes));
//   const out = solver.annotate(drMoves, { m, pmax, cap, goal, lean });   // Uint8Array: the JSONL lines
//   const p = solver.prepare(pastedScramble);   // {ok, axis, scramble, dr, subset, section, qt} or {ok: false, error}
//
// m and goal: a number, or null/undefined/'-' for no override.  A failure inside the solver throws an Error with the
// solver's panic message.  After a failure the instance is spent; createSolver makes a fresh one (keep the compiled
// module to make that quick).  Each instance builds its own model in init (a few seconds).

/** A solver instance on a compiled module: init() has run when the promise resolves. */
export async function createSolver(module) {
  const inst = await WebAssembly.instantiate(module, {});
  const x = inst.exports;
  let spent = false;
  const result = () => new Uint8Array(x.memory.buffer, x.result_ptr(), x.result_len()).slice();
  const call = (f) => {
    if (spent) throw new Error('solver instance failed earlier: make a new one');
    try {
      return f();
    } catch (e) {
      spent = true;
      throw new Error(new TextDecoder().decode(result()) || String(e));
    }
  };
  call(() => x.init());
  const opt = (v) => (v === null || v === undefined || v === '-' ? -1 : Number(v));
  const input = (text) => {
    const bytes = new TextEncoder().encode(text);
    const p = x.alloc(bytes.length);
    new Uint8Array(x.memory.buffer, p, bytes.length).set(bytes);
    return [p, bytes.length];
  };
  return {
    /** A pasted scramble (any face turns) read for the solver: the DR's axis, the scramble renamed onto U/D, DR
     *  moves for it, its subset; or {ok: false, error} when it is no DR. */
    prepare(text) {
      const [p, n] = input(text);
      try {
        call(() => x.prepare(p, n));
      } finally {
        if (!spent) x.dealloc(p, n);
      }
      return JSON.parse(new TextDecoder().decode(result()));
    },
    /** The lines of one DR given in DR moves, as `drvar metaannot` prints them (lean: what annotate.py reads). */
    annotate(drMoves, { m, pmax = 1, cap = 99, goal, lean = false } = {}) {
      const [p, n] = input(drMoves);
      try {
        call(() => x.annotate(p, n, opt(m), Number(pmax), Number(cap), opt(goal), lean ? 1 : 0));
      } finally {
        if (!spent) x.dealloc(p, n);
      }
      return result();
    },
    /** Bytes of wasm memory the instance holds (it never shrinks). */
    memoryBytes: () => x.memory.buffer.byteLength,
  };
}
