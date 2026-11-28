# Design: the skeleton/variant example generator as a client-side web app

Status: proposal, 27 Nov 2026. Nothing here is built yet.

## Summary

Compile the Rust solver (`drvar metaannot`) to WebAssembly. Run the current `annotate.py` unmodified in the browser
under Pyodide (CPython compiled to WebAssembly). Both run together in one Web Worker. The app is static files only,
so it can sit on the existing GitHub Pages site (fmc.arhan.sh).

The data tables first looked like the obstacle, but they aren't:

- **The 1.34 GB exact table (`lean_exact_table.u8`) is loaded but never used** on this path. `Model::new` reads it,
  but only other `drvar` commands call `md.opt`. With that load skipped, the output for 4b2-01 was byte-identical,
  and peak memory fell from 1.03 GB to 242 MB.
- **The 112 MB leave-slice table (`ls_depth.u8`)** feeds just 5 lookups per scramble (`lsopt` and `lsopt_turn` in
  the `dr` row, printed as "Optimal is N."). A small search with pruning tables built at startup can replace it.
- Everything else (`cases216.tsv` at 16 KB, `rules_1123.tsv` at 1.7 KB, and the tables `Model::new` builds itself)
  fits in a browser.

## Measurements (native, single thread)

| | |
|---|---|
| Startup (building the model's tables) | about 1.1 s |
| Search per scramble, all 61 examples | median 0.9 s, worst 10.9 s |
| Peak memory without the exact table | 242 MB (112 MB of it is the leave-slice table, so about 100–130 MB of tables) |
| Solver output per scramble | about 16 MB of JSONL on average, 24 MB for 4b2-01 |
| Threads used by `metaannot` | none (rayon is used only by other commands) |

WebAssembly usually runs 1.3–2× slower than native, so expect about 2 s for a typical scramble, up to about 20 s for
the worst, plus 2–4 s of one-time startup.

## Architecture

```
main thread (UI)                      Web Worker
───────────────                       ──────────────────────────────────────────
scramble box, options  ──postMessage──▶ 1. dr.wasm: check it's a DR on U/D (or
markdown view (marked)                    rotate it there), find a DR-move word,
copy / permalink (#scramble)              subset → section, lsopt
progress / errors      ◀─────────────── 2. drvar.wasm: annotate(scr, M, PMAX, CAP, GOAL)
                                          → JSONL string
                                        3. Pyodide: annotate.render(x, rows) →
                                          markdown (fmccube replay checks run too)
```

The two `.wasm` pieces can be one module; they are listed separately only to show the roles.

### 1. Solver crate (Rust → wasm32)

Restructure `dr-variants/research/drvar` into a library plus a binary, with a thin `drvar-web` crate (wasm-bindgen)
on top. The CLI keeps working exactly as it does now. The changes are all small:

- **lib/bin split.** Move the module list, `fatal!` and the crate-level constants (`STMAX`, …) from `main.rs` into
  `lib.rs`. The `#[path]` includes of `judging-a-dr/research/drtools` stay as they are.
- **No file I/O in the library:**
  - `Model::new` gets a variant that takes the text of `cases216.tsv` and does no exact-table read; the CLI's `new`
    keeps reading it.
  - `load_rules` takes the rules text instead of a path.
  - `leave_slice` splits into the `fin` part (computed) and the `ls` read (CLI only).
  - The web crate embeds both text files with `include_str!`.
- **`lsopt` falls back to a search** when `ls` is empty (see below). That would also let the CLI drop the 112 MB
  table if wanted.
- **`fatal!` panics** instead of calling `process::exit` in the library build, with `console_error_panic_hook` so the
  panic message reaches the UI.
- **`annot::annotate` becomes `pub`.** The web crate exports `annotate(dr_moves, m, pmax, cap, goal) -> String`, the
  same JSONL the CLI prints, plus helpers: `subset`, `dr_word`, `lsopt`.
- **rayon** compiles for wasm32 and is never called on this path. Put it behind a cargo feature anyway, so a stray
  call can't panic.

**Replacing the leave-slice table.** One small module covers two jobs:

- It is an IDA* search over DR moves to "corners and U/D edges solved, up to a turn of both layers".
- Its first job is `lsopt`/`lsopt_turn`. Its second is turning a pasted full scramble into a DR-move word (any word
  works; it needn't be optimal). That replaces nissy's `solve drudfin` step in `scrambles.py`.
- Heuristic: two pruning tables, corner symmetry class (2768) × positions of the 4 U-layer edges (and again for the
  D layer). That's about 4.6M 4-bit entries each, built in the browser in under a second, using the corner
  symmetries the code already has.
- **This is the one real feasibility risk.** Its worst-case speed is unproven. It's the first spike, checked
  exhaustively against `ls_depth.u8` locally.
- Fallback if it's too slow: download the leave-slice table compressed (measured: 27.5 MB with xz, 31.5 MB with
  gzip) only when the search times out.

### 2. Python layer: keep `annotate.py` as the single source

`render(x, rows, …)` needs only `id`, `section`, `scramble` and `dr_scramble` in `x`, plus the solver rows:

- `section` comes from the solver's `subset`. Keep the 4b3/4c3 alias that `label()` already expects.
- The options are module globals (`HH`, `NOGOOD`, `CAP`, `SLACK`, `HCAP`, `SKELETONS`, …). A roughly 30-line shim
  sets them from the UI, as `main()` does from argparse.
- The shim reads `A.SOLVE`, `A.PMAX`, `A.CAP`/`A.OPEN` to build the solver arguments. Python calls the solver
  synchronously through Pyodide's JS bridge, so `dump()`'s subprocess call is simply never reached.
- `annotate.py` and `fmccube.py` (pure Python, imports only `re` and `sys`) are copied into the bundle at build time.
  The `/data/fmc` path line in `sys.path` is harmless.
- **Result:** every wording or logic change committed to `annotate.py` reaches the app on the next Pages deploy, with
  no second copy to keep in sync.
- The `fmccube` sticker-model replay asserts in `render` also run in the browser, as a free end-to-end check.

**The other option, porting `render` to TypeScript,** would save the Pyodide download (about 6–8 MB compressed,
cacheable) and its 2–4 s start. The price is 500 lines of fast-changing selection logic kept in two languages. Do it
only if load time turns out to matter, and only once the meta settles.

### 3. UI (static HTML + JS, no framework)

- **Input:** a full scramble or a DR-move word. If the scramble is a DR on another axis, rotate it automatically and
  say so. If it isn't a DR, explain why.
- **Options:** skeletons, spare, hard, cap, hcap, slack, nogood, hh. These are `annotate.py`'s argparse flags, with
  the same defaults.
- **Output:** the markdown rendered with `marked`, with one collapsible block per skeleton. Buttons to copy the
  markdown and to make a permalink (`#s=<scramble>&…`, so no server is needed).
- **Progress:** a status line ("building tables…", "searching N side…", "rendering…"). Tables and Pyodide load as
  soon as the page opens, while the user is typing.
- **Optional:** "Open in app" links from each example heading in `EXAMPLES.md`.

## Build and deploy

- Code lives in `skeleton-variant-meta/app/`: `solver/` (the wasm crate) and `web/` (`index.html`, `worker.js`,
  `shim.py`).
- In `scripts/build-pages.sh`, add a step that:
  - runs `wasm-pack build --release`,
  - copies `annotate.py` and `fmccube.py` in,
  - writes the result under `skeleton-variant-meta/app/` in the site output.
- In the Pages workflow, add the wasm32 target and wasm-pack, with a cargo cache (about 1–2 minutes per deploy).
- Pyodide: load it from jsDelivr at first, and vendor it later if the site should be self-contained.
- No COOP/COEP headers are needed, because nothing uses `SharedArrayBuffer`. GitHub Pages can't set those headers
  anyway.

## Verification

1. **Leave-slice search vs `ls_depth.u8`:** exhaustive, or at least 10⁶ random states, run locally. Committed
   fixture: the `lsopt` values for the 61 example scrambles.
2. **Solver golden test (CI, in Node):** the wasm solver's JSONL for the 61 scrambles must match native `drvar`. The
   full output is 16 MB per scramble, so commit SHA-256 hashes generated locally.
3. **Render golden test:** Node + Pyodide end to end must reproduce the committed `report/EXAMPLES.md` exactly. CI
   can't run the native solver (it has no tables), so tests 2 and 3 compare against committed hashes and markdown.

## Phases

0. **Spike (about a day):** build the leave-slice IDA* and check its speed and correctness. Measure which in-memory
   tables dominate the ~100–130 MB (the HTR-group `HashMap` is a likely target).
1. **Solver:** lib/bin split, the wasm crate, golden hashes in Node.
2. **Python layer:** Pyodide shim; byte-identical `EXAMPLES.md` in Node.
3. **UI, Pages integration, permalinks.**
4. **Later, only if needed:**
   - Run the N and I sides in two workers. That doubles memory, since workers can't share tables without
     `SharedArrayBuffer`.
   - Have Rust emit fewer rows, to cut the 16–24 MB JSONL and the Python dicts built from it.
   - Random-DR generation for practice.

## Risks

- **Leave-slice search speed:** the spike settles it; the compressed-table download is the fallback.
- **Memory:** an estimated 300–400 MB per tab (100–130 MB of tables, 50–80 MB for Pyodide, plus the 16–24 MB JSONL
  and the Python objects built from it). Fine on desktop, tight on phones. Phase 4's row trimming is the main lever.
- **Worst-case runtime:** about 20 s for the slowest example. It runs in a worker with a progress line, so the page
  never freezes.
