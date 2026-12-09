# Design: the skeleton/variant example generator as a client-side web app

Since 28 Nov 2026, `report/EXAMPLES.md` is a static list of links to the app (the same scrambles and sections),
and annotate.py takes scrambles as input as well as example ids; the checks below that compared with the report
compare the browser's document with CPython's instead.

Since 9 Dec 2026 the bound is the doc's table of that day and counts reflected slices. The compiled-in rules file
is `rules_1209.tsv` (three lines per case, 5 KB), the solver's lines name the reflected slice of every HTR (`hrf`,
`hrr`; `rf`, `rr` on the members, which the lean output keeps), and the DR's line says that the rules count them
(`refl`) and carries a fingerprint of the rules file's text (`rules`), which annotate.py checks before it reuses
cached solver lines. `solver/golden/golden.tsv` was made again. The numbers in the phase results below are from
before.

Status: proposal, 27 Nov 2026. Phases 0–3 done 28 Nov 2026 (see [Phase 0 results](#phase-0-results),
[Phase 1 results](#phase-1-results), [Phase 2 results](#phase-2-results) and [Phase 3 results](#phase-3-results)).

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
| Peak memory without the exact table | 242 MB (112 MB of it is the leave-slice table; the model's own tables are about 95 MB) |
| Solver output per scramble | about 16 MB of JSONL on average, 24 MB for 4b2-01 |
| Threads used by `metaannot` | none (rayon is used only by other commands) |

WebAssembly ran 1.7× slower than native on the phase-0 search (Node 22). If `drvar` slows by the same factor, expect
about 1.5 s for a typical scramble, up to about 19 s for the worst, plus 2–4 s of one-time startup.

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

Restructure `dr-variants/research/drvar` into a library plus a binary, with a thin wasm crate (`solver/`,
a plain C ABI; built in phase 1) on top. The CLI keeps working exactly as it does now. The changes are all small:

- **lib/bin split.** Move the module list, `fatal!` and the crate-level constants (`STMAX`, …) from `main.rs` into
  `lib.rs`. The `#[path]` includes of `judging-a-dr/research/drtools` stay as they are.
- **`reduced.rs` doesn't build for wasm.** It imports `std::os::unix::fs::FileExt` for `read_exact_at`. Its
  file-reading parts need a `cfg(not(target_family = "wasm"))` gate (or a move to another module); `CornerClasses`,
  which `drvar` uses, needs no file I/O.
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
  same JSONL the CLI prints. Phase 1 built only `annotate`; the helpers (`subset`, `dr_word`, `lsopt`) come with the
  UI in phase 3, which is the first thing that needs them.
- **rayon** compiles for wasm32 and is never called on this path, so phase 1 left it as it is. A cargo feature would
  guard against a stray call panicking.

**Replacing the leave-slice table.** One small module covers two jobs:

- It is an IDA* search over DR moves to "corners and U/D edges solved, up to a turn of both layers".
- Its first job is `lsopt`/`lsopt_turn`. Its second is turning a pasted full scramble into a DR-move word (any word
  works; it needn't be optimal). That replaces nissy's `solve drudfin` step in `scrambles.py`.
- Heuristic (settled in phase 0): the max of two pruning tables, all corners × which 4 of the 8 edge positions
  hold the U-layer edges, and all edges × which 4 corner positions hold the U-layer corners. That's 2 × 40320 × 70
  bytes (5.6 MB), built by BFS in 0.14 s, with no symmetry handling.
- Fallback, no longer expected to be needed: download the leave-slice table compressed (measured: 27.5 MB with xz,
  31.5 MB with gzip).

### 2. Python layer: keep `annotate.py` as the single source

`render(x, rows, …)` needs only `id`, `section`, `scramble` and `dr_scramble` in `x`, plus the solver rows:

- `section` comes from the solver's `subset`. Keep the 4b3/4c3 alias that `label()` already expects.
- The options are module globals (`HH`, `CAP`, `SLACK`, `HCAP`, `SKELETONS`, …). A roughly 30-line shim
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
- **Options** (as revised 28 Nov): skeletons to check, minimum spare moves, maximum extra moves to HTR, the margin of
  spare moves over the bound; for skeletons ending with a quarter turn, premove only / linear only / premove then
  linear and whether the linear check needs an extra spare move after HTR (`hcap`); for extensions with extra
  quarter turns, ordered by HTR length or only after the skeletons with none (`ext_order`) and whether null
  extensions like U U' are included (`null_ext`). No-good variants: one per approach, the ones after a skeleton's
  first collapsed under "N more near-miss HTRs". A null insertion directly before or after a quarter turn is never
  allowed (annotate.py `qt_run`); `nogood` and `no_pair_end` are gone. These are `annotate.py`'s argparse flags, with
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
  - runs `cargo build --release --target wasm32-unknown-unknown` in `solver/`,
  - copies `annotate.py` and `fmccube.py` in,
  - writes the result under `skeleton-variant-meta/app/` in the site output.
- In the Pages workflow, add the `wasm32-unknown-unknown` target, with a cargo cache (about 1–2 minutes per deploy).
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

0. **Spike (done):** the leave-slice IDA* and the memory breakdown. See [Phase 0 results](#phase-0-results).
1. **Solver (done):** lib/bin split, the wasm crate, golden hashes in Node. See [Phase 1 results](#phase-1-results).
2. **Output size, then the Python layer (done).** See [Phase 2 results](#phase-2-results).
3. **UI, Pages integration, permalinks (done).** See [Phase 3 results](#phase-3-results).
4. **Later, only if needed:**
   - Run the N and I sides in two workers. That doubles memory, since workers can't share tables without
     `SharedArrayBuffer`.
   - Random-DR generation for practice.

## Risks

- **Leave-slice search speed:** settled by phase 0 (about 1.1 s worst case in wasm, under 2 ms typical).
- **Memory:** an estimated 250–350 MB per tab (about 95 MB of tables, 50–80 MB for Pyodide, plus the 16–24 MB JSONL
  and the Python objects built from it). Fine on desktop, tight on phones. Phase 4's row trimming is the main lever.
- **Worst-case output:** 2c4-07 writes 90 MB of JSONL and peaks at 533 MB natively. WebAssembly memory never
  shrinks, so a worker that has run it keeps that much. Phase 2's lean output cut it to 25 MB and the instance's
  peak to 206 MiB; the app replaces the solver instance after a large scramble (above 256 MiB), as the Node test
  does.
- **Worst-case runtime:** 26.5 s for the slowest example (2c4-07). It runs in a worker with a progress line, so the page
  never freezes.

## Phase 0 results

The spike is `spike/lsida/` (`cargo build --release`; usage in the header of `src/main.rs`). It runs IDA* on
(corner coordinate, U/D-edge coordinate), the goal `drtools lsbfs` writes, using drtools' `core.rs` move tables.

**Correctness.** Zero mismatches against `ls_depth.u8`:

- 100,000 random states, all 15 depth-18 states, and every 20th depth-17 entry (976 states): 100,985 in all.
- `lsopt` and `lsopt_turn` for the 61 example scrambles, against the "dr" rows of `drvar metaannot`.

**Speed (native, one thread).** Two heuristics were tried:

| Depth | `simple` (max of corner and edge distance, 2 × 40 KB) | `pair` (5.6 MB, chosen) |
|---|---|---|
| 13 | mean 5.7 ms | mean 0.27 ms, max 53 ms |
| 15 | mean 43 ms | mean 1.7 ms, max 22 ms |
| 16 | mean 186 ms | mean 6.4 ms, max 33 ms |
| 17 | (not run) | mean 29 ms, max 646 ms |
| 18 | mean 6.4 s, max 7.5 s | mean 238 ms, max 283 ms |

Over 100,000 random states, `pair` averages 0.9 ms. Real DR finishes are mostly at depths 12–15. A scramble needs 5
searches (`lsopt` and the 4 turns of `lsopt_turn`).

**Wasm.** The same code built for `wasm32-wasip1` and run under Node 22 (`spike/lsida/run_wasi.mjs`) was 1.7×
slower than native on the same 20,000 random states (mean 1.03 ms vs 0.60 ms; identical node counts). The binary is
146 KB.

**Memory.** `Model::bare()` (Core, Classes, CornerQuot, E630, Hgrp, CornerClasses, SliceIndex) peaks at 69 MB and
builds in 0.26 s natively. `metaannot` on a trivial DR, without the exact table, peaks at 222 MB, of which 112 MB is
the leave-slice table and 15 MB is the output. That leaves about 95 MB for the full model. By field sizes, the
HTR group (`Hgrp`: 663,552 states, a `HashMap` index and parent links) is the largest single item at about 37 MB;
a sorted-key index in place of the `HashMap` would be the first saving if memory gets tight.

**Found for phase 1.** `reduced.rs` doesn't compile for wasm (see the solver-crate section above).

## Phase 1 results

**What changed.**

- `dr-variants/research/drvar` is now a library (`src/lib.rs`: the modules, `fatal!`, `Rng`, `random_dr`,
  `scramble_of`) and a binary (`src/main.rs`: the commands and their file paths). `fatal!` panics on wasm.
- `Model::from_text` builds the model from the text of `cases216.tsv`; an empty exact table is allowed.
  `Model::new` reads the files and calls it, as before.
- `Model::leave_slice_search` computes the leave-slice finishes and uses `src/lsida.rs` (the phase-0 search) for
  `lsopt`; `leave_slice` still reads `ls_depth.u8`. `load_rules_text` takes the rules as text.
- `annot::Annotator` holds what `annotate` needs apart from the DR (context with rules, symmetries, skeleton
  forms); `drvar metaannot` goes through it too.
- `judging-a-dr/research/drtools/src/reduced.rs`: the `FileExt` import and its two readers
  (`RowDepths::load`, `exact_depth`) are behind `#[cfg(unix)]`. Nothing changes on unix; drtools builds as before.
- `solver/` is the wasm crate (`svm-solver`). It exports a plain C ABI (`alloc`, `dealloc`, `init`, `annotate`,
  `result_ptr`, `result_len`) instead of using wasm-bindgen, so the build needs only the `wasm32-unknown-unknown`
  target, not wasm-pack. A panic leaves its message in the result buffer before the trap. The module is 314 KB.

**Golden test.** `solver/golden/golden.tsv` has the length and SHA-256 of `drvar metaannot`'s output for each of the
61 example scrambles, with the arguments `annotate.py`'s `dump()` uses. It was made with `make_golden.py` from the
solver as it was before the split (paths patched for the machine, exact table not loaded, which changes nothing).
Both match it byte for byte, 0 of 61 differing:

- the refactored native CLI (`make_golden.py DRVAR RULES OUTDIR`, then `make_golden.py --check`);
- the wasm module in Node 22 (`node solver/golden/run_node.mjs`), which uses the leave-slice search.

**Wasm timings (Node 22).**

| | |
|---|---|
| `init` (building the model and the search tables) | 3.5 s |
| Per scramble | median 1.8 s, max 26.5 s (2c4-07), total 200 s for all 61 |

On 2c4-07 the native CLI takes 25.2 s, so on that scramble wasm is barely slower. Its cost is the size of the
output (90 MB; the next largest are 37 and 32 MB), not wasm overhead. That output, and the 533 MB native peak that
comes with it, is now the main risk, for memory and for Pyodide, which would have to parse it. That's why phase 2
now starts by cutting it.

**Build.**

    rustup target add wasm32-unknown-unknown
    cd skeleton-variant-meta/app/solver && cargo build --release --target wasm32-unknown-unknown
    node golden/run_node.mjs        # exits 1 if any output differs from golden.tsv

## Phase 2 results

**Lean output.** `drvar metaannot … lean` (and `annotate(…, lean)` in the wasm module) writes only what
`annotate.py` reads:

- `members` was 76% of the bytes, and `annotate.py` reads it only in the checks of `Variant.member()`: on the
  members as long as the class's shortest path, the fields `len`, `L`, `e`, `n`, `fe`, `re`, `bf`, `br`, `fr`,
  through all/min/set/first tests. Lean output keeps exactly those members, with those fields, each distinct one
  once in order, so every check runs on the same data.
- `hpairs`, `hn`, `approach` and `common` are never read and are left out.
- No row is dropped. `reduced()`, the mirror pairing and the consistency asserts look at every class, including ones
  never printed, so dropping rows would mean moving annotate.py's selection into Rust.

The full output stays the default; the golden test still passes on it (0 of 61 differ).

| | full | lean |
|---|---|---|
| All 61 scrambles | 1,428 MB | 266 MB |
| Largest (2c4-07) | 90 MB | 25 MB |

**Check.** `python/check_examples.py OUTDIR` runs annotate.py as it is (fmccube through `PYTHONPATH`, the solver
lines as its cache) and compares the document with `report/EXAMPLES.md`. From the native full output and from the
wasm module's lean output, annotate.py writes byte-identical documents.

**The committed intro was hand-edited.** At first those documents differed from `report/EXAMPLES.md` in the intro
(7 lines): the "Reword" commits had edited the report's intro directly, and annotate.py's `INTRO` was not updated.
The examples themselves matched byte for byte. `INTRO` (and `document()`, which added the line the report had
dropped) has since been brought into line with the report, so annotate.py writes the report byte for byte and the
checks require the whole document.

**Pyodide.** `pyodide/shim.py` stands in for annotate.py's command line and `dump()`: the options as `main()` sets
them, the solver arguments as `dump()` builds them, `render` and `document`. annotate.py and fmccube.py are copied in
unchanged. `pyodide/run_node.mjs` runs the whole pipeline in Node (Pyodide 314.0.8, Python 3.14.2): wasm solver
(lean), then annotate.py under Pyodide, then the document.

- The document is byte-identical to `report/EXAMPLES.md` (once `INTRO` matched; the examples were from the start),
  and to the one CPython writes from the same solver lines.
- Timings over the 61 scrambles: solver 195 s, rendering 13 s (under 1 s per scramble, 0.2 s on average); Pyodide
  and annotate.py load in 1.2 s, the solver's model in 3.4 s.
- Memory: the solver instance peaks at 206 MiB (replaced after a large scramble); the whole Node process,
  Pyodide included, at 498 MB.

    cd skeleton-variant-meta/app/pyodide && npm install
    node run_node.mjs [--native DOC]       # DOC: python/check_examples.py's document from the same lean lines

## Phase 3 results

**Reading a pasted scramble** (`solver/src/cube.rs`, exported as `prepare`).

- A cubie model of the whole cube in Kociemba's conventions applies any face turns. DR on U/D is his phase-1 goal:
  every orientation 0 and the E-slice edges in the E slice.
- A DR on F/B or R/L is turned onto U/D by renaming the scramble's faces by a cube rotation (x for F/B, z' for R/L)
  for the solver and annotate.py; the page then renames every move of the text back (`shim.unrotate`), so the
  scramble, skeletons and solutions read on the axis the scramble was pasted on. Corner and edge case names, which
  are named after the DR axis, stay as they are.
- drtools numbers positions its own way. The map from its positions to Kociemba's was found by searching all
  position permutations against drtools' move tables (exactly one fits) and is checked by a test on 500 random words.
- The solver needs DR moves: an optimal leave-slice finish (`Lsida::solution`), then a short search that solves the
  E slice left over, inverted. Any word that makes the state will do; it is checked against the state.
- The section comes from the solver's subset name, through annotate.py's own `NAME` map (`shim.section_of`).
- A scramble that is no DR on any axis is refused with what is wrong on U/D (misoriented corners and edges, E-slice
  edges out of the slice); anything other than face turns, with the token.

**Checks.**

- `cargo test` in `solver/`: the quarter turns have order 4; the position maps agree with drtools; the renamings are
  rotations (cycle structure with twists and flips is kept on 300 random words, and the test shows it would catch a
  reflection); all 61 example scrambles are read as DRs on U/D whose state is that of their `dr_scramble` (made
  independently, with nissy), with a DR word that makes it; 12 of them turned onto F/B and R/L are read back;
  non-DR scrambles are refused.
- `pyodide/run_node.mjs --prepare` takes every example from its full scramble alone, as the app does (`prepare`, then
  the section from the subset): the document is still byte-identical to CPython's, and its examples to the report
  (the intro was brought into line afterwards).

**The page** (`web/`): `index.html`, `app.css`, `app.js` (form, options with annotate.py's defaults, status with
elapsed time, Stop, copy as Markdown, copy link), `worker.js` (loads the solver and Pyodide, one scramble per message)
and `pipeline.mjs` (prepare, solve, render; shared with the Node test). The address keeps the scramble and the options
that differ from the defaults (`#s=…&skeletons=…`); opening such a link solves it. The solver instance is replaced
before the next solve when it has grown past 256 MiB, and after a failure.

**Build.** `build.sh OUTDIR` builds the solver and assembles the page, the solver, `annotate.py` and `fmccube.py` as
they are, `shim.py`, and Pyodide 314.0.8 and marked 18.3.0 vendored from npm (`package.json`/`package-lock.json`
pin them): 13 MB, nearly all Pyodide. Nothing is loaded from other sites.

- `web/test_node.mjs BUILD`: the built files in Node. For four examples from different corner cases, the text from
  the full scramble is annotate.py's for it, and the same scramble as a DR on F/B and on R/L gives the same text;
  non-DR input is refused as input; the options reach annotate.py. All pass.
- `web/test_browser.mjs BUILD`: the page in headless Chrome 158 over the DevTools protocol, served at its site path,
  solving through permalinks. It solves an example (6 s from page load, 1.5 s of it the solve), the same scramble
  as a DR on F/B (with the note), and refuses a non-DR on the status line. All pass. `SHOT=FILE.png` saves a
  screenshot.

**Site.** `scripts/build-pages.sh` runs `build.sh` into `skeleton-variant-meta/app/` of the site, and the Pages
workflow adds the `wasm32-unknown-unknown` target. Neither has been run: the site build expects Linux tools
(pandoc, GNU sed, sha1sum) that aren't on the machine this was written on; `build.sh` itself was run.

**Not done.**

- The skeletons are plain lists, as in the examples document, not collapsible blocks.
- No link to the app from the study's pages or from the examples ("Open in app" would mean changing annotate.py's
  document or the site template).
- The helpers `subset`/`dr_word`/`lsopt` became one `prepare` export; random DRs for practice are left for later.
