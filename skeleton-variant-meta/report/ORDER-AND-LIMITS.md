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

- **Shallow first pass** Check up to 5 HTRs on each skeleton before moving to the next one. Then make a second depth-first pass
- **Both relative and absolute cap on HTR length** Restrict to E ≤ 5 and H ≤ G−2, with ≤ 1 extra move before 2qt
- **NISS after a single QT is enough for all but 0c3, 4c3, and 4c4**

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
while too shallow falls back to overall depth-first. Trying 5 HTRs per skeleton gives the best trade-off, roughly doubling the median place compared to the optimal.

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

We use the k=5, two-pass strategy from section 1 and consider three kinds of additional restrictions

- **H** Cap on the total moves to reach HTR
- **E** Cap on the extra moves to reach HTR
- **Combined** Cap both separately

For each corner case, the tables below show

- **HTR count multiplier.** How many times as many HTRs satisfy the restriction as satisfy H ≤ G−4, which is 1x
- **Misses within-goal solution.** The chance that a within-goal solution cannot be found under the restriction
- **Median place.** How many HTRs must be checked to find the first within-goal finish. A dash means more than half of the within-goal solutions are missed

The rows in bold are, the loosest restriction that still misses 5% or less.

Across corner cases, a combined restriction gives the best tradeoff: E ≤ 5, H ≤ G−2, which trims the HTR count
by 2x-4x while keeping misses below 5%.

### 2qt DRs (goal 12)

**4a2** · 376 DRs, 120 within-goal. The tightest restrictions that miss 5% or less: H ≤ 10 (17x the HTRs); E ≤ 4 (28x); and E ≤ 4 with H ≤ 10 (14x).

| Restriction | HTR count multiplier | Misses within-goal solution | Median place |
|---|---|---|---|
| H ≤ 8 | 1x | 29.2% | 11 |
| H ≤ 9 | 4.7x | 12.5% | 10 |
| **H ≤ 10** | **17x** | **4.2%** | **9** |
| H ≤ 11 | 48x | 2.5% | 9 |
| E ≤ 3 | 13x | 7.5% | 9 |
| **E ≤ 4** | **28x** | **2.5%** | **9** |
| E ≤ 5 | 43x | 2.5% | 9 |
| E ≤ 6 | 48x | 2.5% | 9 |
| **E ≤ 4, H ≤ 10** | **14x** | **4.2%** | **9** |
| E ≤ 5, H ≤ 10 | 17x | 4.2% | 9 |
| E ≤ 6, H ≤ 10 | 17x | 4.2% | 9 |

**4b2** · 1,584 DRs, 953 within-goal. The tightest restrictions that miss 5% or less: H ≤ 10 (17x the HTRs); E ≤ 4 (19x); and E ≤ 5 with H ≤ 10 (11x).

| Restriction | HTR count multiplier | Misses within-goal solution | Median place |
|---|---|---|---|
| H ≤ 8 | 1x | 28.3% | 7 |
| H ≤ 9 | 4.5x | 12.8% | 8 |
| **H ≤ 10** | **17x** | **3.8%** | **8** |
| H ≤ 11 | 54x | 0.9% | 8 |
| E ≤ 3 | 10x | 12.1% | 8 |
| **E ≤ 4** | **19x** | **3.7%** | **7** |
| E ≤ 5 | 27x | 2.0% | 8 |
| E ≤ 6 | 37x | 1.0% | 8 |
| E ≤ 4, H ≤ 10 | 7.7x | 6.3% | 7 |
| **E ≤ 5, H ≤ 10** | **11x** | **4.8%** | **8** |
| E ≤ 6, H ≤ 10 | 15x | 3.8% | 8 |

### 3qt DRs (goal 13)

**0c3** · 101 DRs, 15 within-goal (a small sample). Every restriction misses more than 5% of the within-goal solutions here, so no row is in bold.

| Restriction | HTR count multiplier | Misses within-goal solution | Median place |
|---|---|---|---|
| H ≤ 9 | 1x | 33.3% | 6 |
| H ≤ 10 | 7.9x | 33.3% | 7 |
| H ≤ 11 | 33x | 20.0% | 6 |
| H ≤ 12 | 107x | 6.7% | 6 |
| E ≤ 3 | 106x | 6.7% | 6 |
| E ≤ 4 | 107x | 6.7% | 6 |
| E ≤ 5 | 107x | 6.7% | 6 |
| E ≤ 6 | 107x | 6.7% | 6 |
| E ≤ 4, H ≤ 11 | 33x | 20.0% | 6 |
| E ≤ 5, H ≤ 11 | 33x | 20.0% | 6 |
| E ≤ 6, H ≤ 11 | 33x | 20.0% | 6 |

**2c3** · 1,048 DRs, 901 within-goal. The tightest restrictions that miss 5% or less: H ≤ 11 (18x the HTRs); E ≤ 4 (21x); and E ≤ 5 with H ≤ 11 (14x).

| Restriction | HTR count multiplier | Misses within-goal solution | Median place |
|---|---|---|---|
| H ≤ 9 | 1x | 21.4% | 11 |
| H ≤ 10 | 4.6x | 10.1% | 12 |
| **H ≤ 11** | **18x** | **3.4%** | **12** |
| H ≤ 12 | 60x | 1.0% | 12 |
| E ≤ 3 | 13x | 9.8% | 12 |
| **E ≤ 4** | **21x** | **4.1%** | **12** |
| E ≤ 5 | 32x | 1.8% | 12 |
| E ≤ 6 | 47x | 1.0% | 12 |
| E ≤ 4, H ≤ 11 | 8.4x | 6.4% | 12 |
| **E ≤ 5, H ≤ 11** | **14x** | **3.8%** | **12** |
| E ≤ 6, H ≤ 11 | 18x | 3.4% | 12 |

**4c3** · 851 DRs, 511 within-goal. The tightest restrictions that miss 5% or less: H ≤ 12 (68x the HTRs); and E ≤ 3 (33x). With H ≤ 11 everything misses more than 5%.

| Restriction | HTR count multiplier | Misses within-goal solution | Median place |
|---|---|---|---|
| H ≤ 9 | 1x | 44.4% | 22 |
| H ≤ 10 | 5.2x | 22.5% | 20 |
| H ≤ 11 | 21x | 8.2% | 27 |
| **H ≤ 12** | **68x** | **0.8%** | **31** |
| **E ≤ 3** | **33x** | **3.3%** | **31** |
| E ≤ 4 | 54x | 0.8% | 31 |
| E ≤ 5 | 67x | 0.8% | 30 |
| E ≤ 6 | 68x | 0.8% | 31 |
| E ≤ 4, H ≤ 11 | 20x | 8.2% | 27 |
| E ≤ 5, H ≤ 11 | 21x | 8.2% | 27 |
| E ≤ 6, H ≤ 11 | 21x | 8.2% | 27 |

### 4qt DRs (goal 14)

**0c4** · 66 DRs, 66 within-goal (a small sample). The tightest restrictions that miss 5% or less: H ≤ 12 (31x the HTRs); E ≤ 3 (74x); and E ≤ 3 with H ≤ 12 (28x).

| Restriction | HTR count multiplier | Misses within-goal solution | Median place |
|---|---|---|---|
| H ≤ 10 | 1x | 48.5% | 79 |
| H ≤ 11 | 6.4x | 24.2% | 64 |
| **H ≤ 12** | **31x** | **1.5%** | **85** |
| H ≤ 13 | 113x | 0.0% | 86 |
| **E ≤ 3** | **74x** | **1.5%** | **86** |
| E ≤ 4 | 102x | 0.0% | 86 |
| E ≤ 5 | 113x | 0.0% | 86 |
| E ≤ 6 | 113x | 0.0% | 86 |
| **E ≤ 3, H ≤ 12** | **28x** | **1.5%** | **79** |
| E ≤ 4, H ≤ 12 | 31x | 1.5% | 85 |
| E ≤ 5, H ≤ 12 | 31x | 1.5% | 85 |
| E ≤ 6, H ≤ 12 | 31x | 1.5% | 85 |

**2c4** · 1,243 DRs, 1,123 within-goal. The tightest restrictions that miss 5% or less: H ≤ 12 (20x the HTRs); E ≤ 3 (29x); and E ≤ 4 with H ≤ 12 (16x).

| Restriction | HTR count multiplier | Misses within-goal solution | Median place |
|---|---|---|---|
| H ≤ 10 | 1x | 23.1% | 16 |
| H ≤ 11 | 5.0x | 10.0% | 19 |
| **H ≤ 12** | **20x** | **2.1%** | **20** |
| H ≤ 13 | 69x | 0.4% | 21 |
| **E ≤ 3** | **29x** | **3.5%** | **20** |
| E ≤ 4 | 43x | 0.7% | 21 |
| E ≤ 5 | 57x | 0.4% | 21 |
| E ≤ 6 | 67x | 0.4% | 21 |
| **E ≤ 4, H ≤ 12** | **16x** | **2.2%** | **20** |
| E ≤ 5, H ≤ 12 | 20x | 2.1% | 20 |
| E ≤ 6, H ≤ 12 | 20x | 2.1% | 20 |

**4c4** · 691 DRs, 397 within-goal. The tightest restrictions that miss 5% or less: H ≤ 13 (162x the HTRs); and E ≤ 3 (129x). With H ≤ 12 everything misses more than 5%.

| Restriction | HTR count multiplier | Misses within-goal solution | Median place |
|---|---|---|---|
| H ≤ 10 | 1x | 70.0% | — |
| H ≤ 11 | 7.4x | 43.3% | 75 |
| H ≤ 12 | 39x | 13.1% | 80 |
| **H ≤ 13** | **162x** | **0.0%** | **81** |
| **E ≤ 3** | **129x** | **1.0%** | **82** |
| E ≤ 4 | 155x | 0.0% | 81 |
| E ≤ 5 | 162x | 0.0% | 81 |
| E ≤ 6 | 162x | 0.0% | 81 |
| E ≤ 4, H ≤ 12 | 39x | 13.1% | 80 |
| E ≤ 5, H ≤ 12 | 39x | 13.1% | 80 |
| E ≤ 6, H ≤ 12 | 39x | 13.1% | 80 |

## 3. NISS Strategy

The search strategy used above always uses linear search on both normal and inverse, and also checks NISS for skeletons that begin or end with a qt.
This section shows the effect of different NISS strategies:

- **None** No NISS on any skeleton
- **After 1 move** NISS only after a single qt (as in Sections 1 and 2)
- **After 1-2 moves** Also NISS after `X2 U`
- **After 1-3 moves** Also NISS after `U X2 U`

The statistics use the ordering of Section 1 and the restrictions of Section 2. 
Within each skeleton, the order is: 1) after-1 NISS 2) linear 3) after-2 NISS 4) after-3 NISS 

A NISS after 1 move is important. For most corner cases, it's enough to get the misses below 5%.
The exceptions are 0c3, 4c3, and 4c4, which get another boost at 1-2 moves.

| Corner case | NISS | HTR count multiplier | Misses within-goal solution | Median place |
|---|---|---|---|---|
| 4b2 | None | 8.9x | 12.5% | 8 |
| 4b2 | After 1 move | 11x | 4.8% | 8 |
| 4b2 | After 1-2 moves | 13x | 1.7% | 8 |
| 4b2 | After 1-3 moves | 15x | 1.5% | 8 |
| 4a2 | None | 16x | 8.3% | 10 |
| 4a2 | After 1 move | 17x | 4.2% | 9 |
| 4a2 | After 1-2 moves | 18x | 2.5% | 9 |
| 4a2 | After 1-3 moves | 19x | 2.5% | 9 |
| 2c3 | None | 11x | 7.2% | 16 |
| 2c3 | After 1 move | 14x | 3.8% | 12 |
| 2c3 | After 1-2 moves | 17x | 1.9% | 12 |
| 2c3 | After 1-3 moves | 20x | 1.1% | 12 |
| 4c3 | None | 16x | 13.9% | 46 |
| 4c3 | After 1 move | 21x | 8.2% | 27 |
| 4c3 | After 1-2 moves | 24x | 4.1% | 27 |
| 4c3 | After 1-3 moves | 26x | 2.7% | 27 |
| 2c4 | None | 15x | 5.7% | 24 |
| 2c4 | After 1 move | 20x | 2.1% | 20 |
| 2c4 | After 1-2 moves | 24x | 0.8% | 20 |
| 2c4 | After 1-3 moves | 28x | 0.6% | 20 |
| 0c3 | None | 30x | 46.7% | 257 |
| 0c3 | After 1 move | 33x | 20.0% | 7 |
| 0c3 | After 1-2 moves | 37x | 6.7% | 7 |
| 0c3 | After 1-3 moves | 38x | 6.7% | 7 |
| 0c4 | None | 22x | 12.1% | 126 |
| 0c4 | After 1 move | 31x | 1.5% | 84 |
| 0c4 | After 1-2 moves | 37x | 0.0% | 84 |
| 0c4 | After 1-3 moves | 41x | 0.0% | 84 |
| 4c4 | None | 27x | 30.7% | 124 |
| 4c4 | After 1 move | 39x | 13.1% | 80 |
| 4c4 | After 1-2 moves | 47x | 5.0% | 80 |
| 4c4 | After 1-3 moves | 53x | 3.0% | 79 |
