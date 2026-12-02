# Premove abuse: the edges after the premove, and how many EOs make a switch pay

After switching (P), the lone inverse turn of a NISS EO (P) N, every linear EO done on normal on the other two axes is
an EO with (P) on it, checked for DR on its target axis (the axis that is neither the EO's nor P's). Two things to count
before checking: the edges after the premove (e + 4 - 2b, or the NISS EO's bad edges at a glance) and the 3- and 4-movers
of the switch (sub-12 chance about 1 - 2^(-count/16), count = 4-movers + 3 x 3-movers). Exact over every EO-solved state
with each premove, and real on the EO to DR study's 50,000 scrambles; the edge rules are proved in Lean.

Live at https://fmc.arhan.sh/premove-abuse/ ([examples](https://fmc.arhan.sh/premove-abuse/examples.html)).

## What is in the folder

| Path | What |
|---|---|
| `report/WRITEUP.md`, `EXAMPLES.md` | The pages. Generated: edit the sources in `research/src/report_build/` and run `assemble.py`. |
| `research/patools/` | Rust: `pairs` (the exact (linear, premoved) corner and slice pairs of the canonical frame), `joint` (exact joint histograms over them), `scr` (every linear EO of at most 5 turns on real scrambles, every premove, and the NISS EOs). It reuses eo-to-dr's `common.rs` and is-dr-xs-worth-it's `cubie.rs` as they are. |
| `research/src/load.py` | Loaders for patools' outputs and the shared tables. |
| `research/src/check_nissy.py` | Random linear and premoved DR distances against nissy 2.0.8: `research/out/checks_nissy.tsv`. |
| `research/src/combos.py` | The long table of the real sample, one line per (scramble, linear EO, premove): `research/out/big/combos.npz`. |
| `research/src/analysis.py` | Every number of the write-up: the exact edge tables, the per-EO rates, the edge rule checked on every row, the switches and the fitted count rule: `research/out/results.json`. |
| `research/src/examples.py`, `exlib.py` | The examples page's switches and the server line, every number, line and e + 4 - 2b replayed on is-dr-xs-worth-it's sticker model (`exlib.py`): `research/out/examples.json`. |
| `research/src/report_build/` | Page sources (`writeup.md`, `examples.md`), the numbers they may use (`env.py`), `assemble.py`, and `check_quotes.py` (every quotation against the cited message or document). |
| `lean/PremoveAbuse/` | The Lean proofs. Its README lists the theorems and what each trusts. |

## Reproduce

Needs eo-to-dr's `research/out/big/eo-fb_dr_eo0.u8` and `research/out/scrambles.txt`, and eo-switch's
`research/out/big/feat.npz` (their READMEs: how to build them), and nissy 2.0.8 on the path.

    source /data/fmc/env.sh
    cd research/patools && cargo build --release && cd ..
    patools/target/release/patools pairs out/big                                              # 20 s per premove
    patools/target/release/patools scr ../../eo-to-dr/research/out/scrambles.txt 0 50000 out/big/scr50k
    cd src && python check_nissy.py 600 && python combos.py && python analysis.py && python examples.py
    cd report_build && python check_quotes.py && python assemble.py
    cd ../../../lean/PremoveAbuse && lake build

`research/out/big/` (about 4 GB) is not in the repository; the lines above rebuild it. Run the heavy steps one at a
time on a small machine: `scr` and `combos.py` each need several GB.

## Conventions

- (P) on the inverse side is P' in front of the scramble: the state premove abuse works on is P' S E.
- The *premove's axis* is the axis of P (and of the NISS EO), the *EO's axis* is the linear EO's, the *target axis* is
  the third: the DR axis the premove changes and the only one premove abuse checks. The canonical frame of the exact
  tables: EO on F/B, DR on U/D, premove (R), (R'), (L) or (L').
- A DR is EO-kept (no quarter turn of the EO's axis); its length is the fewest turns, from eo-to-dr's exact table.
  Totals are 1 + the EO + the DR; *sub-12* is 11 or fewer.
- EOs are canonical move sequences that reach EO for the first time at their last turn, both directions of the last
  turn counted, as nissy's `-a` lists them. *Switched* means (P) is the inverse turn of a NISS EO (P) N with N of at
  most 4 turns.
- A *switch* is a scramble and a (P) that starts a NISS EO of at most 1+4; its *count* is the 4-movers plus three times the
  3-movers on the other two axes.
- Error bars are 95%, with each scramble as one draw. The count rule is fitted on even scrambles and graded on odd.
