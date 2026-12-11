# HTR search order and limits

11 Dec 2026

## Overview

This study looks at how many HTRs to check on a skeleton before moving to another skeleton.
It uses the sample, the skeletons and the two metas of [DR Meta Comparison](./): a random sample of 2qt/3qt/4qt DRs, 2,000 of each, a goal move count **G** of
12/13/14, and corner skeletons checked in order of their shortest HTR.

Two orders are compared:
- **Depth first** Check all of a skeleton's HTRs within the threshold, then move to the next skeleton. This is the order used in DR Meta Comparison
- **Two pass** Check up to k HTRs on each skeleton, then go through the skeletons a second time for the HTRs that are left

On a skeleton, HTRs are checked shortest first. Among HTRs of the same length, those after a (U) pre-move come before the others, then those with more pairs.

Each order is shown for two thresholds:
- **Baseline** HTR in ≤ G-1
- **DR Bounding** HTR in ≤ G-1, and the corner-case-aware lower bound on the total solution is ≤ G

The order does not change which solutions can be found, and these two thresholds find the same ones. The chance of missing a within-goal solution
is the one given in DR Meta Comparison for each corner case.

## Conclusions

- **Depth first checks the fewest skeletons.** With DR Bounding it finds 75% of the within-goal solutions within 1-4 skeletons and 90% within 3-8, with 16-64 HTRs on the first skeleton
- **A shallow first pass takes more skeletons.** With DR Bounding and 10 HTRs per skeleton, 75% takes 2-13 skeletons and 90% takes 7-37
- **DR Bounding helps the first pass.** With 5 HTRs per skeleton, 75% takes 2-23 skeletons with DR Bounding and 2-36 with the Baseline
- **The (U) pre-move finds solutions that are otherwise missed.** Without it, the chance of missing a within-goal solution is 2.9% to 25.2%, with it 0.0% to 13.3%

## Breadth vs depth

The tables show:

- **Threshold.** The Baseline with HTR ≤ G-1, or the DR Bounding meta
- **Order.** Depth first, or two pass with up to k HTRs per skeleton in the first pass
- **Within-goal on first skeleton.** The chance that an existing within-goal solution is found on the first skeleton, among the HTRs checked there in the first pass
- **HTRs on first skeleton.** The median number of HTRs checked on the first skeleton in the first pass
- **Skeletons checked for 75% or 90%.** How many skeletons it takes to have a 75% or 90% chance of finding a within-goal solution. Each skeleton returned to in the second pass counts as one more skeleton. A skeleton with no HTRs left is not returned to

### 2qt DRs (goal 12)

#### 4a2

| Threshold | Order | Within-goal on first skeleton | HTRs on first skeleton | Skeletons checked for 75% | Skeletons checked for 90% |
|---|---|---|---|---|---|
| Baseline, HTR ≤ 11 | Depth first | 79.2% | 512 | 1 | 4 |
| Baseline, HTR ≤ 11 | Two pass, 3 per skeleton | 28.8% | 3 | 8 | 10 |
| Baseline, HTR ≤ 11 | Two pass, 5 per skeleton | 40.9% | 5 | 8 | 10 |
| Baseline, HTR ≤ 11 | Two pass, 10 per skeleton | 57.2% | 10 | 6 | 9 |
| Baseline, HTR ≤ 11 | Two pass, 20 per skeleton | 64.8% | 20 | 4 | 8 |
| **DR Bounding** | Depth first | 79.2% | 24 | 1 | 4 |
| **DR Bounding** | Two pass, 3 per skeleton | 37.3% | 3 | 8 | 9 |
| **DR Bounding** | Two pass, 5 per skeleton | 47.6% | 5 | 8 | 9 |
| **DR Bounding** | Two pass, 10 per skeleton | 64.5% | 10 | 4 | 8 |
| **DR Bounding** | Two pass, 20 per skeleton | 73.3% | 20 | 2 | 7 |

#### 4b2

| Threshold | Order | Within-goal on first skeleton | HTRs on first skeleton | Skeletons checked for 75% | Skeletons checked for 90% |
|---|---|---|---|---|---|
| Baseline, HTR ≤ 11 | Depth first | 66.1% | 282 | 3 | 8 |
| Baseline, HTR ≤ 11 | Two pass, 3 per skeleton | 42.5% | 3 | 15 | 20 |
| Baseline, HTR ≤ 11 | Two pass, 5 per skeleton | 49.4% | 5 | 11 | 18 |
| Baseline, HTR ≤ 11 | Two pass, 10 per skeleton | 56.0% | 10 | 6 | 15 |
| Baseline, HTR ≤ 11 | Two pass, 20 per skeleton | 60.0% | 20 | 5 | 11 |
| **DR Bounding** | Depth first | 66.1% | 16 | 3 | 8 |
| **DR Bounding** | Two pass, 3 per skeleton | 45.7% | 3 | 10 | 16 |
| **DR Bounding** | Two pass, 5 per skeleton | 52.3% | 5 | 7 | 15 |
| **DR Bounding** | Two pass, 10 per skeleton | 58.6% | 10 | 5 | 11 |
| **DR Bounding** | Two pass, 20 per skeleton | 62.8% | 16 | 4 | 9 |

### 3qt DRs (goal 13)

#### 0c3

| Threshold | Order | Within-goal on first skeleton | HTRs on first skeleton | Skeletons checked for 75% | Skeletons checked for 90% |
|---|---|---|---|---|---|
| Baseline, HTR ≤ 12 | Depth first | 86.7% | 1,016 | 1 | — |
| Baseline, HTR ≤ 12 | Two pass, 3 per skeleton | 49.5% | 3 | 2 | — |
| Baseline, HTR ≤ 12 | Two pass, 5 per skeleton | 57.8% | 5 | 2 | — |
| Baseline, HTR ≤ 12 | Two pass, 10 per skeleton | 66.7% | 10 | 2 | — |
| Baseline, HTR ≤ 12 | Two pass, 20 per skeleton | 73.3% | 20 | 2 | — |
| **DR Bounding** | Depth first | 86.7% | 62 | 1 | — |
| **DR Bounding** | Two pass, 3 per skeleton | 63.3% | 3 | 2 | — |
| **DR Bounding** | Two pass, 5 per skeleton | 66.7% | 5 | 2 | — |
| **DR Bounding** | Two pass, 10 per skeleton | 73.3% | 10 | 2 | — |
| **DR Bounding** | Two pass, 20 per skeleton | 73.3% | 20 | 2 | — |

#### 2c3

| Threshold | Order | Within-goal on first skeleton | HTRs on first skeleton | Skeletons checked for 75% | Skeletons checked for 90% |
|---|---|---|---|---|---|
| Baseline, HTR ≤ 12 | Depth first | 63.5% | 1,540 | 2 | 3 |
| Baseline, HTR ≤ 12 | Two pass, 3 per skeleton | 33.5% | 3 | 23 | 36 |
| Baseline, HTR ≤ 12 | Two pass, 5 per skeleton | 38.5% | 5 | 18 | 32 |
| Baseline, HTR ≤ 12 | Two pass, 10 per skeleton | 46.2% | 10 | 4 | 27 |
| Baseline, HTR ≤ 12 | Two pass, 20 per skeleton | 51.2% | 20 | 3 | 21 |
| **DR Bounding** | Depth first | 63.5% | 64 | 2 | 3 |
| **DR Bounding** | Two pass, 3 per skeleton | 36.5% | 3 | 17 | 30 |
| **DR Bounding** | Two pass, 5 per skeleton | 42.3% | 5 | 8 | 26 |
| **DR Bounding** | Two pass, 10 per skeleton | 49.8% | 10 | 3 | 18 |
| **DR Bounding** | Two pass, 20 per skeleton | 55.9% | 20 | 2 | 11 |

#### 4c3

| Threshold | Order | Within-goal on first skeleton | HTRs on first skeleton | Skeletons checked for 75% | Skeletons checked for 90% |
|---|---|---|---|---|---|
| Baseline, HTR ≤ 12 | Depth first | 60.9% | 1,008 | 2 | 7 |
| Baseline, HTR ≤ 12 | Two pass, 3 per skeleton | 25.8% | 3 | 19 | 25 |
| Baseline, HTR ≤ 12 | Two pass, 5 per skeleton | 31.5% | 5 | 15 | 25 |
| Baseline, HTR ≤ 12 | Two pass, 10 per skeleton | 39.1% | 10 | 12 | 21 |
| Baseline, HTR ≤ 12 | Two pass, 20 per skeleton | 44.4% | 20 | 9 | 19 |
| **DR Bounding** | Depth first | 60.9% | 38 | 2 | 7 |
| **DR Bounding** | Two pass, 3 per skeleton | 32.6% | 3 | 12 | 22 |
| **DR Bounding** | Two pass, 5 per skeleton | 39.2% | 5 | 9 | 19 |
| **DR Bounding** | Two pass, 10 per skeleton | 48.8% | 10 | 7 | 16 |
| **DR Bounding** | Two pass, 20 per skeleton | 54.1% | 20 | 4 | 11 |

### 4qt DRs (goal 14)

#### 0c4

| Threshold | Order | Within-goal on first skeleton | HTRs on first skeleton | Skeletons checked for 75% | Skeletons checked for 90% |
|---|---|---|---|---|---|
| Baseline, HTR ≤ 13 | Depth first | 45.5% | 1,403 | 3 | 6 |
| Baseline, HTR ≤ 13 | Two pass, 3 per skeleton | 9.1% | 3 | 37 | 39 |
| Baseline, HTR ≤ 13 | Two pass, 5 per skeleton | 10.9% | 5 | 36 | 39 |
| Baseline, HTR ≤ 13 | Two pass, 10 per skeleton | 15.1% | 10 | 34 | 39 |
| Baseline, HTR ≤ 13 | Two pass, 20 per skeleton | 20.9% | 20 | 34 | 39 |
| **DR Bounding** | Depth first | 45.5% | 36.5 | 3 | 6 |
| **DR Bounding** | Two pass, 3 per skeleton | 10.5% | 3 | 34 | 39 |
| **DR Bounding** | Two pass, 5 per skeleton | 15.0% | 5 | 23 | 39 |
| **DR Bounding** | Two pass, 10 per skeleton | 19.9% | 10 | 9 | 37 |
| **DR Bounding** | Two pass, 20 per skeleton | 31.0% | 20 | 6 | 34 |

#### 2c4

| Threshold | Order | Within-goal on first skeleton | HTRs on first skeleton | Skeletons checked for 75% | Skeletons checked for 90% |
|---|---|---|---|---|---|
| Baseline, HTR ≤ 13 | Depth first | 56.9% | 818 | 2 | 4 |
| Baseline, HTR ≤ 13 | Two pass, 3 per skeleton | 20.9% | 3 | 26 | 41 |
| Baseline, HTR ≤ 13 | Two pass, 5 per skeleton | 25.3% | 5 | 20 | 38 |
| Baseline, HTR ≤ 13 | Two pass, 10 per skeleton | 32.7% | 10 | 6 | 29 |
| Baseline, HTR ≤ 13 | Two pass, 20 per skeleton | 38.1% | 20 | 4 | 21 |
| **DR Bounding** | Depth first | 56.9% | 38 | 2 | 4 |
| **DR Bounding** | Two pass, 3 per skeleton | 24.5% | 3 | 15 | 35 |
| **DR Bounding** | Two pass, 5 per skeleton | 30.9% | 5 | 5 | 27 |
| **DR Bounding** | Two pass, 10 per skeleton | 39.6% | 10 | 4 | 7 |
| **DR Bounding** | Two pass, 20 per skeleton | 49.4% | 20 | 3 | 5 |

#### 4c4

| Threshold | Order | Within-goal on first skeleton | HTRs on first skeleton | Skeletons checked for 75% | Skeletons checked for 90% |
|---|---|---|---|---|---|
| Baseline, HTR ≤ 13 | Depth first | 50.4% | 736 | 4 | — |
| Baseline, HTR ≤ 13 | Two pass, 3 per skeleton | 10.2% | 3 | 21 | — |
| Baseline, HTR ≤ 13 | Two pass, 5 per skeleton | 13.0% | 5 | 20 | — |
| Baseline, HTR ≤ 13 | Two pass, 10 per skeleton | 17.8% | 10 | 18 | — |
| Baseline, HTR ≤ 13 | Two pass, 20 per skeleton | 23.7% | 20 | 14 | — |
| **DR Bounding** | Depth first | 50.4% | 27 | 4 | — |
| **DR Bounding** | Two pass, 3 per skeleton | 14.9% | 3 | 15 | — |
| **DR Bounding** | Two pass, 5 per skeleton | 21.2% | 5 | 14 | — |
| **DR Bounding** | Two pass, 10 per skeleton | 31.7% | 10 | 13 | — |
| **DR Bounding** | Two pass, 20 per skeleton | 42.5% | 20 | 7 | — |

## NISS

Both metas apply (U) as a pre-move when a skeleton ends with a quarter turn. This table shows the DR Bounding meta, depth first, with and without the pre-move.

| Corner case | Pre-move | Within-goal on first skeleton | HTRs on first skeleton | Misses within-goal solution | Skeletons checked for 75% | Skeletons checked for 90% |
|---|---|---|---|---|---|---|
| 4b2 | None | 66.1% | 16 | 7.5% | 4 | 11 |
| 4b2 | (U) | 66.1% | 16 | 1.7% | 3 | 8 |
| 4a2 | None | 79.2% | 24 | 5.0% | 1 | 4 |
| 4a2 | (U) | 79.2% | 24 | 3.3% | 1 | 4 |
| 2c3 | None | 63.4% | 41 | 2.9% | 2 | 3 |
| 2c3 | (U) | 63.5% | 64 | 1.2% | 2 | 3 |
| 4c3 | None | 60.1% | 30 | 8.4% | 2 | 11 |
| 4c3 | (U) | 60.9% | 38 | 3.3% | 2 | 7 |
| 2c4 | None | 53.4% | 26 | 3.3% | 2 | 5 |
| 2c4 | (U) | 56.9% | 38 | 1.1% | 2 | 4 |
| 0c3 | None | 80.0% | 40 | 20.0% | 1 | — |
| 0c3 | (U) | 86.7% | 62 | 13.3% | 1 | — |
| 0c4 | None | 43.9% | 27 | 6.1% | 4 | 16 |
| 0c4 | (U) | 45.5% | 36.5 | 0.0% | 3 | 6 |
| 4c4 | None | 45.3% | 19 | 25.2% | — | — |
| 4c4 | (U) | 50.4% | 27 | 12.8% | 4 | — |
