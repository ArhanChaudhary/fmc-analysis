# HTR search order and limits

24 Nov 2026

This is an analysis of different metas for prioritizing HTRs when searching for a DR finish.
The key decisions that the meta needs to make are:
 - **Breadth vs depth**: how many HTRs to check on a skeleton before moving to another skeleton
 - **Length restriction**: limits on the HTRs to check
 - **NISS strategy**: when to use NISS

The analysis is based on a sample of 2,000 random DRs for each 2qt/3qt/4qt corner case. The goal is
to find leave-slice in 12/13/14 for 2qt/3qt/4qt.

The analysis uses the following definitions:
 - **G** goal total move count to leave-slice: 12, 13, or 14
 - **L** length of the corner skeleton
 - **E** extra moves that must be added to the corner skeleton to reach HTR
 - **H** total moves to reach HTR

See [Advanced DR Bounding](https://docs.google.com/document/d/13F8HonrKJyHjU9EwfiHDRyY4X77vPriYeaVSrh5guq0/edit?usp=sharing) for definition of a corner skeleton, its length, and extra moves. In that doc's notation, E=P+S+T

## Conclusions

- **Shallow first pass** Check up to 3 HTRs on each skeleton before moving to the next one. Then make a second depth-first pass
- **Both relative and absolute cap on HTR length** Restrict to E ≤ 5 and H ≤ G−1, with ≤ 1 extra move before 2qt. This is not the DR Bounding meta: it ignores the post-HTR lower bound
- **NISS after a single QT is enough**

## 1. Breadth vs Depth

Finishing the shortest HTR first should find a solution soonest. But that order mixes the skeletons, and by hand it is easier to go through one skeleton at a time.
This section measures what that costs by comparing three strategies:

- **Breadth first** Strict ordering by H, mixing together all skeletons on both sides. The a-priori optimal ordering
- **Depth first** Order skeletons by L, then check all of a skeleton's HTRs before moving to the next
- **Two pass** Order skeletons by L, then check up to k HTRs per skeleton. Finish with a depth-first second pass through the skeletons

The HTRs found include linear in both directions, plus NISS after an initial U move.

For all DRs that have a within-goal solution, we compute

- **Median place.** How many HTRs must be checked to find the first within-goal finish, median over all DRs

Across all corner cases, a two-pass strategy works best, but the depth matters. Too deep is wasteful,
while too shallow falls back to overall depth-first. Trying 3 HTRs per skeleton gives the best trade-off, roughly doubling the median place compared to the optimal.

### 2qt DRs (goal 12)

**4a2** · 376 DRs, 120 within-goal · E ≤ 5, H ≤ 11 · 12 skeletons per DR (median) · misses 2.5%. Depth first puts the first solution at place 13 instead of 7. Of the two-pass orders, 5 per skeleton has the best median place (9).

| Order | Median place |
|---|---|
| Breadth first | 7 |
| Depth first | 13 |
| Two pass, 1 per skeleton | 15 |
| Two pass, 2 per skeleton | 19 |
| Two pass, 3 per skeleton | 13 |
| Two pass, 5 per skeleton | 9 |
| Two pass, 10 per skeleton | 11 |

**4b2** · 1,584 DRs, 953 within-goal · E ≤ 5, H ≤ 11 · 26 skeletons per DR (median) · misses 2.0%. Depth first puts the first solution at place 23 instead of 4. Of the two-pass orders, 3 per skeleton has the best median place (7).

| Order | Median place |
|---|---|
| Breadth first | 4 |
| Depth first | 23 |
| Two pass, 1 per skeleton | 12 |
| Two pass, 2 per skeleton | 8 |
| Two pass, 3 per skeleton | 7 |
| Two pass, 5 per skeleton | 8 |
| Two pass, 10 per skeleton | 11 |

### 3qt DRs (goal 13)

**0c3** · 101 DRs, 15 within-goal (a small sample) · E ≤ 5, H ≤ 12 · 4 skeletons per DR (median) · misses 6.7%. Depth first puts the first solution at place 17 instead of 5. Of the two-pass orders, 3 per skeleton has the best median place (4).

The analysis only extends skeletons to 2 extra qt, and 1 of the 15 within-goal DRs needs more, so 6.7% is always missed.

| Order | Median place |
|---|---|
| Breadth first | 5 |
| Depth first | 17 |
| Two pass, 1 per skeleton | 15 |
| Two pass, 2 per skeleton | 15 |
| Two pass, 3 per skeleton | 4 |
| Two pass, 5 per skeleton | 6 |
| Two pass, 10 per skeleton | 11 |

**2c3** · 1,048 DRs, 901 within-goal · E ≤ 5, H ≤ 12 · 63 skeletons per DR (median) · misses 1.8%. Depth first puts the first solution at place 69 instead of 6. Of the two-pass orders, 2 per skeleton has the best median place (10).

| Order | Median place |
|---|---|
| Breadth first | 6 |
| Depth first | 69 |
| Two pass, 1 per skeleton | 14 |
| Two pass, 2 per skeleton | 10 |
| Two pass, 3 per skeleton | 10 |
| Two pass, 5 per skeleton | 12 |
| Two pass, 10 per skeleton | 20 |

**4c3** · 851 DRs, 511 within-goal · E ≤ 5, H ≤ 12 · 37 skeletons per DR (median) · misses 0.8%. Depth first puts the first solution at place 118 instead of 15. Of the two-pass orders, 3 per skeleton has the best median place (31).

| Order | Median place |
|---|---|
| Breadth first | 15 |
| Depth first | 118 |
| Two pass, 1 per skeleton | 38 |
| Two pass, 2 per skeleton | 33 |
| Two pass, 3 per skeleton | 31 |
| Two pass, 5 per skeleton | 31 |
| Two pass, 10 per skeleton | 41 |

### 4qt DRs (goal 14)

**0c4** · 66 DRs, 66 within-goal (a small sample) · E ≤ 5, H ≤ 13 · 134 skeletons per DR (median) · misses 0.0%. Depth first puts the first solution at place 894 instead of 40. Of the two-pass orders, 1 per skeleton has the best median place (70).

| Order | Median place |
|---|---|
| Breadth first | 40 |
| Depth first | 894 |
| Two pass, 1 per skeleton | 70 |
| Two pass, 2 per skeleton | 72 |
| Two pass, 3 per skeleton | 76 |
| Two pass, 5 per skeleton | 86 |
| Two pass, 10 per skeleton | 96 |

**2c4** · 1,243 DRs, 1,123 within-goal · E ≤ 5, H ≤ 13 · 98 skeletons per DR (median) · misses 0.4%. Depth first puts the first solution at place 241 instead of 9. Of the two-pass orders, 2 per skeleton has the best median place (16).

| Order | Median place |
|---|---|
| Breadth first | 9 |
| Depth first | 241 |
| Two pass, 1 per skeleton | 22 |
| Two pass, 2 per skeleton | 16 |
| Two pass, 3 per skeleton | 16 |
| Two pass, 5 per skeleton | 20 |
| Two pass, 10 per skeleton | 29 |

**4c4** · 691 DRs, 397 within-goal · E ≤ 5, H ≤ 13 · 73 skeletons per DR (median) · misses 0.0%. Depth first puts the first solution at place 236 instead of 39. Of the two-pass orders, 1 per skeleton has the best median place (66).

| Order | Median place |
|---|---|
| Breadth first | 39 |
| Depth first | 236 |
| Two pass, 1 per skeleton | 66 |
| Two pass, 2 per skeleton | 70 |
| Two pass, 3 per skeleton | 67 |
| Two pass, 5 per skeleton | 81 |
| Two pass, 10 per skeleton | 102 |

## 2. Length Restrictions

An HTR too close to the goal has a very small chance of hitting the goal. We enforce these limits always, including for the analysis in Section 1:
 - **H < G** Must reach HTR with at least one move to spare
 - **≤ 1 extra move before 2qt** Usually unnecessary because we are checking both directions

We use the k=3, two-pass strategy from section 1 and consider two kinds of additional restrictions

- **H** Cap on the total moves to reach HTR
- **E, H** Cap on the extra moves to reach HTR, with H ≤ G−1

For each corner case, the tables below show

- **HTR count multiplier.** How many times as many HTRs satisfy the restriction as satisfy H ≤ G−4, which is 1x
- **Misses within-goal solution.** The chance that a within-goal solution cannot be found under the restriction
- **Median place.** How many HTRs must be checked to find the first within-goal finish. A dash means more than half of the within-goal solutions are missed

The rows in bold are, the loosest restriction that still misses 5% or less.

Across corner cases, a combined restriction gives the best tradeoff: E ≤ 5, H ≤ G−1, which trims the HTR count
by up to 2x while keeping misses below 5% in every corner case but 0c3.

Note that this is not the DR Bounding meta of [*DR Meta Comparison*](https://fmc.arhan.sh/skeleton-variant-meta/), because it ignores the post-HTR lower bound:
that meta also requires that the lower bound on the total solution is ≤ G.

### 2qt DRs (goal 12)

**4a2** · 376 DRs, 120 within-goal. The tightest restrictions that miss 5% or less: H ≤ 10 (17x the HTRs) and E ≤ 4 with H ≤ 11 (28x).

| Restriction | HTR count multiplier | Misses within-goal solution | Median place |
|---|---|---|---|
| H ≤ 8 | 1x | 29.2% | 11 |
| H ≤ 9 | 4.7x | 12.5% | 11 |
| **H ≤ 10** | **17x** | **4.2%** | **13** |
| H ≤ 11 | 48x | 2.5% | 14 |
| E ≤ 3, H ≤ 11 | 13x | 7.5% | 13 |
| **E ≤ 4, H ≤ 11** | **28x** | **2.5%** | **14** |
| E ≤ 5, H ≤ 11 | 43x | 2.5% | 14 |
| E ≤ 6, H ≤ 11 | 48x | 2.5% | 14 |

**4b2** · 1,584 DRs, 953 within-goal. The tightest restrictions that miss 5% or less: H ≤ 10 (17x the HTRs) and E ≤ 4 with H ≤ 11 (19x).

| Restriction | HTR count multiplier | Misses within-goal solution | Median place |
|---|---|---|---|
| H ≤ 8 | 1x | 28.3% | 6 |
| H ≤ 9 | 4.5x | 12.8% | 7 |
| **H ≤ 10** | **17x** | **3.8%** | **7** |
| H ≤ 11 | 54x | 0.9% | 7 |
| E ≤ 3, H ≤ 11 | 10x | 12.1% | 8 |
| **E ≤ 4, H ≤ 11** | **19x** | **3.7%** | **7** |
| E ≤ 5, H ≤ 11 | 27x | 2.0% | 7 |
| E ≤ 6, H ≤ 11 | 37x | 1.0% | 7 |

### 3qt DRs (goal 13)

**0c3** · 101 DRs, 15 within-goal (a small sample). Every restriction misses more than 5% of the within-goal solutions here, so no row is in bold.

| Restriction | HTR count multiplier | Misses within-goal solution | Median place |
|---|---|---|---|
| H ≤ 9 | 1x | 33.3% | 6 |
| H ≤ 10 | 7.9x | 33.3% | 6 |
| H ≤ 11 | 33x | 20.0% | 4 |
| H ≤ 12 | 107x | 6.7% | 4 |
| E ≤ 3, H ≤ 12 | 106x | 6.7% | 4 |
| E ≤ 4, H ≤ 12 | 107x | 6.7% | 4 |
| E ≤ 5, H ≤ 12 | 107x | 6.7% | 4 |
| E ≤ 6, H ≤ 12 | 107x | 6.7% | 4 |

**2c3** · 1,048 DRs, 901 within-goal. The tightest restrictions that miss 5% or less: H ≤ 11 (18x the HTRs) and E ≤ 4 with H ≤ 12 (21x).

| Restriction | HTR count multiplier | Misses within-goal solution | Median place |
|---|---|---|---|
| H ≤ 9 | 1x | 21.4% | 10 |
| H ≤ 10 | 4.6x | 10.1% | 10 |
| **H ≤ 11** | **18x** | **3.4%** | **10** |
| H ≤ 12 | 60x | 1.0% | 10 |
| E ≤ 3, H ≤ 12 | 13x | 9.8% | 10 |
| **E ≤ 4, H ≤ 12** | **21x** | **4.1%** | **10** |
| E ≤ 5, H ≤ 12 | 32x | 1.8% | 10 |
| E ≤ 6, H ≤ 12 | 47x | 1.0% | 10 |

**4c3** · 851 DRs, 511 within-goal. The tightest restrictions that miss 5% or less: H ≤ 12 (68x the HTRs) and E ≤ 3 with H ≤ 12 (33x).

| Restriction | HTR count multiplier | Misses within-goal solution | Median place |
|---|---|---|---|
| H ≤ 9 | 1x | 44.4% | 22 |
| H ≤ 10 | 5.2x | 22.5% | 19 |
| H ≤ 11 | 21x | 8.2% | 26 |
| **H ≤ 12** | **68x** | **0.8%** | **31** |
| **E ≤ 3, H ≤ 12** | **33x** | **3.3%** | **31** |
| E ≤ 4, H ≤ 12 | 54x | 0.8% | 31 |
| E ≤ 5, H ≤ 12 | 67x | 0.8% | 31 |
| E ≤ 6, H ≤ 12 | 68x | 0.8% | 31 |

### 4qt DRs (goal 14)

**0c4** · 66 DRs, 66 within-goal (a small sample). The tightest restrictions that miss 5% or less: H ≤ 12 (31x the HTRs) and E ≤ 3 with H ≤ 13 (74x).

| Restriction | HTR count multiplier | Misses within-goal solution | Median place |
|---|---|---|---|
| H ≤ 10 | 1x | 48.5% | 78 |
| H ≤ 11 | 6.4x | 24.2% | 51 |
| **H ≤ 12** | **31x** | **1.5%** | **65** |
| H ≤ 13 | 113x | 0.0% | 76 |
| **E ≤ 3, H ≤ 13** | **74x** | **1.5%** | **70** |
| E ≤ 4, H ≤ 13 | 102x | 0.0% | 76 |
| E ≤ 5, H ≤ 13 | 113x | 0.0% | 76 |
| E ≤ 6, H ≤ 13 | 113x | 0.0% | 76 |

**2c4** · 1,243 DRs, 1,123 within-goal. The tightest restrictions that miss 5% or less: H ≤ 12 (20x the HTRs) and E ≤ 3 with H ≤ 13 (29x).

| Restriction | HTR count multiplier | Misses within-goal solution | Median place |
|---|---|---|---|
| H ≤ 10 | 1x | 23.1% | 13 |
| H ≤ 11 | 5.0x | 10.0% | 16 |
| **H ≤ 12** | **20x** | **2.1%** | **16** |
| H ≤ 13 | 69x | 0.4% | 16 |
| **E ≤ 3, H ≤ 13** | **29x** | **3.5%** | **16** |
| E ≤ 4, H ≤ 13 | 43x | 0.7% | 16 |
| E ≤ 5, H ≤ 13 | 57x | 0.4% | 16 |
| E ≤ 6, H ≤ 13 | 67x | 0.4% | 16 |

**4c4** · 691 DRs, 397 within-goal. The tightest restrictions that miss 5% or less: H ≤ 13 (162x the HTRs) and E ≤ 3 with H ≤ 13 (129x).

| Restriction | HTR count multiplier | Misses within-goal solution | Median place |
|---|---|---|---|
| H ≤ 10 | 1x | 70.0% | — |
| H ≤ 11 | 7.4x | 43.3% | 72 |
| H ≤ 12 | 39x | 13.1% | 72 |
| **H ≤ 13** | **162x** | **0.0%** | **67** |
| **E ≤ 3, H ≤ 13** | **129x** | **1.0%** | **69** |
| E ≤ 4, H ≤ 13 | 155x | 0.0% | 67 |
| E ≤ 5, H ≤ 13 | 162x | 0.0% | 67 |
| E ≤ 6, H ≤ 13 | 162x | 0.0% | 67 |

## 3. NISS Strategy

The search strategy used above always uses linear search on both normal and inverse, and also checks NISS for skeletons that begin or end with a qt.
This section shows the effect of different NISS strategies:

- **None** No NISS on any skeleton
- **After 1 move** NISS only after a single qt (as in Sections 1 and 2)
- **After 1-2 moves** Also NISS after `X2 U`
- **After 1-3 moves** Also NISS after `U X2 U`

The statistics use the ordering of Section 1 and the restrictions of Section 2. 
Within each skeleton, the order is: 1) after-1 NISS 2) linear 3) after-2 NISS 4) after-3 NISS 

A NISS after 1 move is important: it lowers both the misses and the median place in every corner case.
NISS after more moves adds little: the misses drop by at most 0.8 points (2c3) and the median place stays the same. 0c3 misses 6.7% with any NISS (see Section 1).

| Corner case | NISS | HTR count multiplier | Misses within-goal solution | Median place |
|---|---|---|---|---|
| 4b2 | None | 19x | 7.3% | 8 |
| 4b2 | After 1 move | 27x | 2.0% | 7 |
| 4b2 | After 1-2 moves | 35x | 1.5% | 7 |
| 4b2 | After 1-3 moves | 41x | 1.5% | 7 |
| 4a2 | None | 39x | 5.8% | 19 |
| 4a2 | After 1 move | 43x | 2.5% | 13 |
| 4a2 | After 1-2 moves | 47x | 2.5% | 13 |
| 4a2 | After 1-3 moves | 49x | 2.5% | 13 |
| 2c3 | None | 23x | 5.0% | 15 |
| 2c3 | After 1 move | 32x | 1.8% | 10 |
| 2c3 | After 1-2 moves | 42x | 1.3% | 10 |
| 2c3 | After 1-3 moves | 50x | 1.0% | 10 |
| 4c3 | None | 51x | 5.7% | 52 |
| 4c3 | After 1 move | 67x | 0.8% | 31 |
| 4c3 | After 1-2 moves | 81x | 0.8% | 31 |
| 4c3 | After 1-3 moves | 90x | 0.8% | 31 |
| 2c4 | None | 42x | 2.9% | 23 |
| 2c4 | After 1 move | 57x | 0.4% | 16 |
| 2c4 | After 1-2 moves | 73x | 0.4% | 16 |
| 2c4 | After 1-3 moves | 88x | 0.3% | 16 |
| 0c3 | None | 100x | 13.3% | 132 |
| 0c3 | After 1 move | 107x | 6.7% | 5 |
| 0c3 | After 1-2 moves | 111x | 6.7% | 5 |
| 0c3 | After 1-3 moves | 115x | 6.7% | 5 |
| 0c4 | None | 71x | 4.5% | 157 |
| 0c4 | After 1 move | 113x | 0.0% | 76 |
| 0c4 | After 1-2 moves | 144x | 0.0% | 76 |
| 0c4 | After 1-3 moves | 160x | 0.0% | 76 |
| 4c4 | None | 103x | 11.8% | 169 |
| 4c4 | After 1 move | 162x | 0.0% | 69 |
| 4c4 | After 1-2 moves | 206x | 0.0% | 69 |
| 4c4 | After 1-3 moves | 234x | 0.0% | 69 |
