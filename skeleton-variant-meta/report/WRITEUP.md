# The skeleton/variant meta

9 Dec 2026

This study compares the suggested meta for finding DR finishes from [*Advanced DR Bounding*](https://docs.google.com/document/d/13F8HonrKJyHjU9EwfiHDRyY4X77vPriYeaVSrh5guq0) to a 
standard approach based on absolute moves to HTR.

We start with a goal move count **G**, which is 12/13/14 for 2qt/3qt/4qt skeletons.

Both metas have the same basic structure:
- Check corner skeletons in order of their shortest HTR
  - Include skeletons with up to 2 extra qt
  - Skip skeletons of length ≥ G-1
- For each skeleton, check all HTRs with move counts within some threshold
- If a skeleton ends with a quarter turn, also try applying (U) as a pre-move
- Repeat on inverse

Both metas discard HTRs using > 1 extra move in the approach to 2qt. Because we are checking both directions,
this does not significantly raise the chance of missing a within-goal solution, but significantly
reduces the number of HTRs to check.

The difference between the metas is how the threshold is defined. The **Baseline** uses a fixed move-count threshold
between G-4 and G-1. Using G-4 implies an 8/9/10-move HTR for 2qt/3qt/4qt. Higher thresholds
decrease the chance of missing a within-goal solution, but increase the number of 
HTRs that must be checked. 
 
## The DR Bounding suggested meta

The meta suggested in [*Advanced DR Bounding*](https://docs.google.com/document/d/13F8HonrKJyHjU9EwfiHDRyY4X77vPriYeaVSrh5guq0) is based on the extra moves used on top of a corner skeleton. 
It enforces moves to HTR ≤ G-1, but also requires that the lower bound on the total solution (given by DR Bounding)
is ≤ G, using the "corner-case-aware" estimate defined in the doc.

The DR Bounding suggested meta is implemented in the [Annotated DR Solver](app/)

### Skeleton definition 

A skeleton is any algorithm that solves corners, modulo corner swaps and rotations. It will have

 - Before the first quarter turn:
   - nothing, X2, U2 X2, or X2 U2 Y2
  - Between each quarter turn:
    - nothing, X2, or X2 U2 Y2
  - After the final quarter turn:
    - nothing, X2, X2 U2, or X2 U2 Y2

Examples:
- `U R2 F2 U` is a 3-move skeleton (`U F2 U'`) with one extra move
- `U R2 U R2 F2 R2` is a 3-move skeleton (`U R2 U`), with three extra moves
- `L2 U B2 U' F2 D' F2 B2 U F2` is an 8-move skeleton (`L2 U B2 U' F2 D' D B2`) with two extra moves


### Prior chance of within-goal finish

These stats are based on a random sample of 2qt/3qt/4qt DRs, 2,000 of each. This table gives the chance that 
a corner case has a within-goal solution at all. Of course, it is easy to adjust the goal depending on the situation. 

| Corner case | Within-goal DRs | DRs in the sample |
|---|---|---|
| 4b2 | 60.2% | 1,584 |
| 4a2 | 31.9% | 376 |
| 2c3 | 86.0% | 1,048 |
| 4c3 | 60.0% | 851 |
| 2c4 | 90.3% | 1,243 |
| 0c3 | 14.9% | 101 |
| 0c4 | 100.0% | 66 |
| 4c4 | 57.5% | 691 |

## Comparison stats

Below are stats on how many skeletons must be checked to find a within-goal solution, if possible.

- **Threshold.** The standard meta with different HTR move-count thresholds, or the DR Bounding meta
- **Within-goal on first skeleton.** For DRs with a within-goal solution, the chance that it can be found on the first skeleton (the one with the shortest HTR)
- **HTRs on first skeleton.** The median number of HTRs that the first skeleton has within the threshold
- **Misses a within-goal solution.** The chance that a within-goal solution does not pass the threshold
- **Skeletons checked for 75% and for 90%.** How many skeletons it takes, in order of their shortest HTR, to have a 75%/90% chance of finding a within-goal solution, assuming one exists

### 2qt DRs (goal 12)

**4a2** · 376 DRs, 120 within-goal · 7 skeletons with 2 or more spare moves per DR (median). The bound leaves 21× fewer HTRs on skeleton #1 than the baseline with the same cap, and finds the same on the same skeletons.

| Threshold | Within-goal on first skeleton | HTRs on first skeleton | Misses within-goal solution | Skeletons checked for 75% | Skeletons checked for 90% |
|---|---|---|---|---|---|
| Baseline, HTR ≤ 8 | 60.8% | 24 | 34.2% | — | — |
| Baseline, HTR ≤ 9 | 75.0% | 82 | 14.2% | 1 | — |
| Baseline, HTR ≤ 10 | 78.3% | 258 | 5.8% | 1 | 4 |
| Baseline, HTR ≤ 11 | 79.2% | 512 | 3.3% | 1 | 4 |
| **DR Bounding** | 79.2% | 24 | 3.3% | 1 | 4 |

**4b2** · 1,584 DRs, 953 within-goal · 14 skeletons with 2 or more spare moves per DR (median). The bound leaves 18× fewer HTRs on skeleton #1 than the baseline with the same cap, and finds the same on the same skeletons.

| Threshold | Within-goal on first skeleton | HTRs on first skeleton | Misses within-goal solution | Skeletons checked for 75% | Skeletons checked for 90% |
|---|---|---|---|---|---|
| Baseline, HTR ≤ 8 | 59.7% | 24 | 29.4% | — | — |
| Baseline, HTR ≤ 9 | 64.0% | 70 | 13.9% | 5 | — |
| Baseline, HTR ≤ 10 | 66.0% | 164 | 4.5% | 3 | 9 |
| Baseline, HTR ≤ 11 | 66.1% | 282 | 1.7% | 3 | 8 |
| **DR Bounding** | 66.1% | 16 | 1.7% | 3 | 8 |

### 3qt DRs (goal 13)

**0c3** · 101 DRs, 15 within-goal (a small sample) · 1 skeleton with 2 or more spare moves per DR (median). The bound leaves 16× fewer HTRs on skeleton #1 than the baseline with the same cap, and finds the same on the same skeletons.

| Threshold | Within-goal on first skeleton | HTRs on first skeleton | Misses within-goal solution | Skeletons checked for 75% | Skeletons checked for 90% |
|---|---|---|---|---|---|
| Baseline, HTR ≤ 9 | 66.7% | 28 | 33.3% | — | — |
| Baseline, HTR ≤ 10 | 66.7% | 110 | 33.3% | — | — |
| Baseline, HTR ≤ 11 | 73.3% | 296 | 26.7% | — | — |
| Baseline, HTR ≤ 12 | 86.7% | 1,016 | 13.3% | 1 | — |
| **DR Bounding** | 86.7% | 62 | 13.3% | 1 | — |

**2c3** · 1,048 DRs, 901 within-goal · 29 skeletons with 2 or more spare moves per DR (median). The bound leaves 24× fewer HTRs on skeleton #1 than the baseline with the same cap, and finds the same on the same skeletons.

| Threshold | Within-goal on first skeleton | HTRs on first skeleton | Misses within-goal solution | Skeletons checked for 75% | Skeletons checked for 90% |
|---|---|---|---|---|---|
| Baseline, HTR ≤ 9 | 52.2% | 37 | 21.6% | 3 | — |
| Baseline, HTR ≤ 10 | 59.6% | 159 | 10.7% | 2 | — |
| Baseline, HTR ≤ 11 | 62.8% | 577 | 3.6% | 2 | 3 |
| Baseline, HTR ≤ 12 | 63.5% | 1,540 | 1.2% | 2 | 3 |
| **DR Bounding** | 63.5% | 64 | 1.2% | 2 | 3 |

**4c3** · 851 DRs, 511 within-goal · 14 skeletons with 2 or more spare moves per DR (median). The bound leaves 27× fewer HTRs on skeleton #1 than the baseline with the same cap, and finds the same on the same skeletons.

| Threshold | Within-goal on first skeleton | HTRs on first skeleton | Misses within-goal solution | Skeletons checked for 75% | Skeletons checked for 90% |
|---|---|---|---|---|---|
| Baseline, HTR ≤ 9 | 43.6% | 24 | 44.6% | — | — |
| Baseline, HTR ≤ 10 | 53.8% | 104 | 24.7% | 13 | — |
| Baseline, HTR ≤ 11 | 60.1% | 352 | 10.0% | 2 | 16 |
| Baseline, HTR ≤ 12 | 60.9% | 1,008 | 3.3% | 2 | 7 |
| **DR Bounding** | 60.9% | 38 | 3.3% | 2 | 7 |

### 4qt DRs (goal 14)

**0c4** · 66 DRs, 66 within-goal (a small sample) · 33 skeletons with 2 or more spare moves per DR (median). The bound leaves 38× fewer HTRs on skeleton #1 than the baseline with the same cap, and finds the same on the same skeletons.

| Threshold | Within-goal on first skeleton | HTRs on first skeleton | Misses within-goal solution | Skeletons checked for 75% | Skeletons checked for 90% |
|---|---|---|---|---|---|
| Baseline, HTR ≤ 10 | 22.7% | 12 | 48.5% | — | — |
| Baseline, HTR ≤ 11 | 31.8% | 72 | 25.8% | — | — |
| Baseline, HTR ≤ 12 | 45.5% | 334 | 1.5% | 3 | 6 |
| Baseline, HTR ≤ 13 | 45.5% | 1,403 | 0.0% | 3 | 6 |
| **DR Bounding** | 45.5% | 36.5 | 0.0% | 3 | 6 |

**2c4** · 1,243 DRs, 1,123 within-goal · 33 skeletons with 2 or more spare moves per DR (median). The bound leaves 22× fewer HTRs on skeleton #1 than the baseline with the same cap, and finds the same on the same skeletons.

| Threshold | Within-goal on first skeleton | HTRs on first skeleton | Misses within-goal solution | Skeletons checked for 75% | Skeletons checked for 90% |
|---|---|---|---|---|---|
| Baseline, HTR ≤ 10 | 37.0% | 19 | 23.2% | 6 | — |
| Baseline, HTR ≤ 11 | 47.2% | 81 | 10.8% | 3 | — |
| Baseline, HTR ≤ 12 | 54.4% | 313 | 2.8% | 2 | 5 |
| Baseline, HTR ≤ 13 | 56.9% | 818 | 1.1% | 2 | 4 |
| **DR Bounding** | 56.9% | 38 | 1.1% | 2 | 4 |

**4c4** · 691 DRs, 397 within-goal · 11 skeletons with 2 or more spare moves per DR (median). The bound leaves 27× fewer HTRs on skeleton #1 than the baseline with the same cap, and finds the same on the same skeletons.

| Threshold | Within-goal on first skeleton | HTRs on first skeleton | Misses within-goal solution | Skeletons checked for 75% | Skeletons checked for 90% |
|---|---|---|---|---|---|
| Baseline, HTR ≤ 10 | 18.4% | 6 | 73.0% | — | — |
| Baseline, HTR ≤ 11 | 33.5% | 46 | 49.4% | — | — |
| Baseline, HTR ≤ 12 | 47.1% | 224 | 23.9% | 10 | — |
| Baseline, HTR ≤ 13 | 50.4% | 736 | 12.8% | 4 | — |
| **DR Bounding** | 50.4% | 27 | 12.8% | 4 | — |

### Where the misses come from

Here we show the reason why the suggested meta misses an existing within-bound solution. We include the effect
of not checking skeletons with two additional qt, even though the metas allow them

| Corner case | Needs two extra qt | Missed | Needs a second pre-2qt move | Needs four extra qt | Needs a skeleton of length ≥ G-1 |
|---|---|---|---|---|---|
| 4b2 | 32.2% | 1.7% | 0.7% | 0.2% | 0.6% |
| 4a2 | 17.5% | 3.3% | 0.0% | 2.5% | 0.8% |
| 2c3 | 7.9% | 1.2% | 1.0% | 0.0% | 0.2% |
| 4c3 | 21.1% | 3.3% | 0.6% | 0.2% | 2.5% |
| 2c4 | 1.7% | 1.1% | 0.4% | 0.0% | 0.7% |
| 0c3 | 0.0% | 13.3% | 0.0% | 6.7% | 6.7% |
| 0c4 | 6.1% | 0.0% | 0.0% | 0.0% | 0.0% |
| 4c4 | 21.2% | 12.8% | 0.0% | 0.0% | 12.8% |

Cells are shares of the within-goal DRs. The DRs of the first column are found, but only on a skeleton with two extra qt. The three columns after Missed add up to it, up to rounding, except for one 4b2 DR that needs a skeleton with three quarter turns in a row, which the solver skips as well.

### Varying the lower-bound rules

[*Advanced DR Bounding*](https://docs.google.com/document/d/13F8HonrKJyHjU9EwfiHDRyY4X77vPriYeaVSrh5guq0) doc 
defines three estimates for the lower bound: simple, corner-case-aware, and comprehensive. We have chosen
the middle one. Simple prunes the HTRs by a factor of 4-10x over the baseline, corner-case-aware by 2-5x over simple,
and comprehensive by 1.5-2.1x over corner-case-aware, each at the cost of more complicated recognition.

#### 2qt DRs (goal 12)

**4a2** · 376 DRs, 120 within-goal. Corner-case-aware leaves 2.2× fewer HTRs on the first skeleton than simple, and comprehensive 1.5× fewer again.

| Bound | HTRs on first skeleton | Chance of missing a within-goal finish |
|---|---|---|
| Simple | 52 | 8.3% |
| **Corner-case-aware** | 24 | 3.3% |
| Comprehensive | 16 | 3.3% |

**4b2** · 1,584 DRs, 953 within-goal. Corner-case-aware leaves 2× fewer HTRs on the first skeleton than simple, and comprehensive 1.6× fewer again.

| Bound | HTRs on first skeleton | Chance of missing a within-goal finish |
|---|---|---|
| Simple | 32 | 1.8% |
| **Corner-case-aware** | 16 | 1.7% |
| Comprehensive | 10 | 1.7% |

#### 3qt DRs (goal 13)

**0c3** · 101 DRs, 15 within-goal (a small sample). Corner-case-aware leaves 4× fewer HTRs on the first skeleton than simple, and comprehensive 1.8× fewer again.

| Bound | HTRs on first skeleton | Chance of missing a within-goal finish |
|---|---|---|
| Simple | 249 | 13.3% |
| **Corner-case-aware** | 62 | 13.3% |
| Comprehensive | 34 | 13.3% |

**2c3** · 1,048 DRs, 901 within-goal. Corner-case-aware leaves 5× fewer HTRs on the first skeleton than simple, and comprehensive 2.1× fewer again.

| Bound | HTRs on first skeleton | Chance of missing a within-goal finish |
|---|---|---|
| Simple | 294 | 1.3% |
| **Corner-case-aware** | 64 | 1.2% |
| Comprehensive | 31 | 1.2% |

**4c3** · 851 DRs, 511 within-goal. Corner-case-aware leaves 4× fewer HTRs on the first skeleton than simple, and comprehensive 1.9× fewer again.

| Bound | HTRs on first skeleton | Chance of missing a within-goal finish |
|---|---|---|
| Simple | 150 | 4.1% |
| **Corner-case-aware** | 38 | 3.3% |
| Comprehensive | 20 | 3.3% |

#### 4qt DRs (goal 14)

**0c4** · 66 DRs, 66 within-goal (a small sample). Corner-case-aware leaves 5× fewer HTRs on the first skeleton than simple, and comprehensive 2.1× fewer again.

| Bound | HTRs on first skeleton | Chance of missing a within-goal finish |
|---|---|---|
| Simple | 174.5 | 0.0% |
| **Corner-case-aware** | 36.5 | 0.0% |
| Comprehensive | 17 | 0.0% |

**2c4** · 1,243 DRs, 1,123 within-goal. Corner-case-aware leaves 5× fewer HTRs on the first skeleton than simple, and comprehensive 2× fewer again.

| Bound | HTRs on first skeleton | Chance of missing a within-goal finish |
|---|---|---|
| Simple | 172 | 1.4% |
| **Corner-case-aware** | 38 | 1.1% |
| Comprehensive | 19 | 1.1% |

**4c4** · 691 DRs, 397 within-goal. Corner-case-aware leaves 5× fewer HTRs on the first skeleton than simple, and comprehensive 2.1× fewer again.

| Bound | HTRs on first skeleton | Chance of missing a within-goal finish |
|---|---|---|
| Simple | 132 | 12.8% |
| **Corner-case-aware** | 27 | 12.8% |
| Comprehensive | 13 | 12.8% |
