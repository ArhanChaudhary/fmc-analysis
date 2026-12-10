# The skeleton/variant meta

9 Dec 2026

A meta for finding DR finishes within a certain goal move count, based on [*Advanced DR Bounding*](https://docs.google.com/document/d/13F8HonrKJyHjU9EwfiHDRyY4X77vPriYeaVSrh5guq0).
The meta is based on the extra moves needed on top of a corner skeleton: any algorithm that solves corners, modulo corner swaps and rotations. Its length L is counted after removing any corner swaps.
The extra moves are broken down as in the doc:

 - **P**: Additional moves used to reach 2qt
 - **S**: Additional moves used to set up the 2qt trigger
 - **T**: Additional moves in the trigger
 - **N**: Additional moves after reaching HTR 

With L the length of the skeleton and G the goal, a solution has L+P+S+T+N moves, and G−L is the number of spare moves.

These stats use a goal of 12/13/14 moves for 2qt/3qt/4qt cases, counting the moves from DR to a leave-slice finish.

**What a skeleton looks like.** Between two quarter turns it has a single half turn, an X2 U2 Y2 sequence, or nothing. Before its first quarter turn it has nothing, X2, U2 X2 or X2 U2 Y2, and after its last one nothing, X2, X2 U2 or X2 U2 Y2 (X and Y are side faces on different axes). Whatever else a solution has is extra moves:

- `U R2 F2 U` is a 3-move skeleton with T=1. `R2 F2` is `R2` with a corner swap in it (`R2 F2 R2` then `R2`), so the skeleton is `U R2 U`.
- `U R2 U R2 F2 R2` is also a 3-move skeleton, with N=3.
- On the 4b2 DR `F2 D' L2 R2 U B2 D R2 D U2 L2`, the solution `L2 U B2 U' F2 D' F2 B2 U F2` has the 8-move skeleton `L2 U B2 U' F2 D' U F2` and T=2: the slice `F2 B2` sits between two quarter turns that have nothing between them in the skeleton (a cancelling pair).

Every corner solution of that shape is a skeleton, with its own L, so a DR has many of them (section 2 counts them). Every solution in these stats is read against its own skeleton, section by section (appendix C).

**The inverse reads a solution backwards**, so the values swap places:

| Skeleton | On normal | On inverse |
|---|---|---|
| 2qt | (S, T, N) | (N, T, S) |
| 3qt | (P, S, T, N) | (N, T, S, P) |
| 4qt | (P, P, S, T, N) | (N, T, S, P, P) |
| 5qt | (P, P, P, S, T, N) | (N, T, S, P, P, P) |

For example, on the 2c3 DR `F2 L2 F2 L2 R2 D' F2 D2 U' B2 D' R2`, the solution `B2 R2 U' B2 U R2 L2 F2 D' R2 L2 F2 B2` has a 6-move skeleton and reads (P, S, T, N) = (1, 0, 2, 4). Its inverse, `B2 F2 L2 R2 D F2 L2 R2 U' B2 U R2 B2`, solves the inverse scramble and reads (4, 2, 0, 1).

## 1. The meta

The standard meta, roughly speaking, is to spam HTRs whose length is not too far from the goal, on both normal and inverse.
You don't want too many extra moves early in the skeleton, and block building is of limited value, because preserving blocks is often incompatible
with the approach to HTR.  

Here, we formalize the meta in terms of skeletons and their variants. We quantify "not too far from the goal"
and "too many extra early moves" as follows:

1. **Sort the attempt's DRs by corner case**, shortest skeleton first, in the order of the table below.
2. **Within a DR, find the skeletons on normal and inverse.** Skeletons with two more quarter turns than the DR count too.
3. **For each skeleton, take the variants with P ≤ 1 and P+S+T ≤ 5 whose HTR is at most G−1 moves away.** At G moves there is no move left for a finish.
4. **Leave a variant to the other side when it comes earlier there.** A variant's early extra moves on one side are its late extra moves on the other, so each side only needs the variants with:
    - N ≥ S on a 2qt skeleton
    - N ≥ P on a 3qt skeleton
    - T+N ≥ P on a 4qt skeleton
    - S+T+N ≥ P on a 5qt skeleton
5. **Discard a variant when L+P+S+T+N > G**, where N is the bound's N, or the smallest N step 4 allows if that is larger.
6. **Finish the rest in order of moves to HTR, fewest first**, with the skeletons and the two sides mixed. Among HTRs equally far, take the ones with the most pairs first. Count the corner/edge pairs in the U and D layers right after the variant's last insertion, before the next quarter turn.

For example, a 2qt skeleton of 6 moves has 6 spare moves at goal 12. With step 4, a setup with S=2 can only take a trigger with T ≤ 2, and a setup with S=3 only T=0, whatever the bound says.

The pairs settle which of two HTRs equally far goes first. On the inverse of the 4b2 DR `R2 F2 D F2 R2 D U R2 U R2 B2`, `R2 F2 U L2 F2 D2 R2 U` and `R2 F2 U R2 B2 U2 R2 D'` are variants of the same 5-move skeleton, both with (S, T) = (1, 3), and both reach HTR in 8 moves. There are 8 pairs after `R2 F2 U L2 F2 D2 R2` and 6 after `R2 F2 U R2 B2 U2 R2`, so the first is finished first: `R2 B2` makes it 10 moves. The second can't be finished in fewer than 17.

**A skeleton that ends in HH gets a premove pass as well.** When a skeleton of 3 or more quarter turns ends with its last quarter turn (HH corners), apply that turn as a premove on the other side and NISS. What is left is a one-fewer-qt case with a goal one lower: take its variants with steps 2, 3 and 5. The premove counts as a move to HTR in steps 3 and 6. The skeleton is also checked linearly, as in the steps above. A skeleton that also starts with a quarter turn ends with one on both sides, and gets the pass on both.

Checking a skeleton linearly means going through its variants on the side it is on, with no premove, as in steps 3 to 5. The pass reads the same moves one section later: the last section before 2qt becomes the setup, the setup becomes the trigger, and the trigger becomes the finish. So it gets to solutions that have too many early extra moves on both sides. For example, on the 4b2 DR `U F2 D2 L2 U2 R2 D' L2 D' L2 B2 R2 U'`, the 12-move solution `U R2 B2 L2 U B2 D F2 R2 D2 F2 D` reads (P, P, S, T, N) = (0, 3, 0, 3, 0) on its 4qt skeleton, and the same on inverse: 3 extra moves before 2qt either way. With its last `D` as a premove, what is left reads (P, S, T, N) = (0, 3, 0, 2) on a 3qt skeleton, and steps 3 and 5 let it through.

This is the NISS rule of the Suggested Meta in [*Advanced DR Bounding*](https://docs.google.com/document/d/13F8HonrKJyHjU9EwfiHDRyY4X77vPriYeaVSrh5guq0), with one difference. There the pass takes the place of checking that side linearly. Here the skeleton is still checked linearly as well, because the pass alone loses the solutions that go on after that quarter turn (section 2).

In the **baseline** meta, you do the same without DR Bounding: the only N you have is the one from step 4. The order of step 6 is the same.
Advanced DR Bounding adds a way to compute N. The stats below show the benefit of using it
to discard variants. 

The cap of step 3 was chosen by scoring every combination of up to three caps on S, T, N and their partial sums (appendix B). Step 4 cuts the HTRs to finish by 15%. It loses no within-goal DR of the sample. The best two or three caps together finish 5% fewer HTRs than P+S+T ≤ 5 alone without missing more in any corner case, and caps that include N, like S+T+N or T+N, give up more within-goal finishes than they save in HTRs.

### Corner cases

These stats are based on a random sample of 2qt/3qt/4qt DRs, 2,000 of each (1,960 for 2qt; see appendix C). This table gives the chance that 
a corner case has a within-goal solution, and the chance that the recommended meta will miss it.

| Corner case | Shortest skeleton length | Within-goal DRs | The meta misses a within-goal finish | DRs in the sample |
|---|---|---|---|---|
| 4b2 | 3 | 60.2% | 2.2% | 1,584 |
| 4a2 | 5 | 31.9% | 3.3% | 376 |
| 2c3 | 5 | 86.0% | 1.8% | 1,048 |
| 4c3 | 7 | 60.0% | 0.8% | 851 |
| 2c4 | 7 | 90.3% | 0.4% | 1,243 |
| 0c3 | 9 | 14.9% | 6.7% | 101 |
| 0c4 | 9 | 100.0% | 0.0% | 66 |
| 4c4 | 9 | 57.5% | 0.0% | 691 |

As we'll see below, the miss percentages do not depend on whether you use DR Bounding to prune the search.
The misses come from the two caps of step 3. Of the 51 within-goal DRs the meta misses in the sample, a second move before 2qt is needed for 23, P+S+T of 6 or more for 21 and both for 0. Section 2 has the rest.
Extra moves before 2qt on normal are extra moves at the end on inverse, 
so a cap loses a DR when its solutions need two moves before 2qt on both sides, or more than 5 extra moves before HTR on both sides.
For example, the 2c3 DR `U L2 U B2 D2 B2 F2 L2 D L2 U F2 U' R2` has a 13-move solution on normal, `L2 U2 F2 L2 U R2 U L2 U' F2 D2 F2 B2`, which reads (P, S, T, N) = (2, 0, 0, 2) on its 9-move skeleton. On inverse, the nearest it gets is `F2 B2 U2 B2 U R2 U' L2 U' R2 B2 D2 L2`, which reads (2, 0, 0, 2) on a 9-move skeleton: 2 extra moves before 2qt again. The meta finds neither, with or without a premove.

## 2. Stats for the recommended meta

Filtering by the DR Bounding lower limit **reduces the number of HTRs to finish on the first skeleton by 16-38x**, with no change in missed within-goal finishes, or in the skeleton they are found on. The bound's N is never more than an HTR's shortest finish, so it only takes away HTRs that are no good.

A cap on the moves to HTR (H) doesn't do the bound's job. Without the bound, H ≤ 10/11/12 for 2qt/3qt/4qt, two below the goal, still has 5-11x the HTRs on skeleton #1 and misses 1.5-13.3 points more often. H ≤ 8/9/10 has 0.2-1.5x the bound's, and misses 22-73% of the within-goal DRs.

The stats below use the "corner-case-aware" bound from [*Advanced DR Bounding*](https://docs.google.com/document/d/13F8HonrKJyHjU9EwfiHDRyY4X77vPriYeaVSrh5guq0) as the doc has it on 9 Dec 2026, with its +2 for reflected slices. See the doc for details.

**What is measured.** What the [Annotated DR Solver](app/) does on every DR of the sample with its default options, the way the [example solves](EXAMPLES.md) are made, except that all of a DR's skeletons are gone through where the solver stops at 8. The solver:

- goes through a DR one skeleton at a time. A skeleton and its mirror, the skeleton the other side reads the same solutions on, count as one. Skeletons with the DR's own quarter turns come before the ones with two more. Among those, the skeleton whose own HTR is nearest goes first, and among skeletons equally far, the one with the most pairs after its first quarter turn.
- numbers the skeletons that have 2 or more spare moves. Skeletons with three quarter turns in a row are left out.
- takes to HTR, on each of them, every variant with P ≤ 1 and L+P+S+T+N ≤ G whose HTR is at most G−1 moves away, with step 4 and the premove pass as in section 1.

That is the meta of section 1 with two differences: there is no cap on P+S+T, and the HTRs are finished skeleton by skeleton, not in the order of step 6. A skeleton is on the solver's list when one of its variants with P ≤ 1 fits the spare moves before any bound, so it has its number whether or not the bound leaves anything to finish on it.

How to read the columns:

- **Limit.** The last row is the solver as it is: the bound, and HTRs at most G−1 moves away. A baseline row is the solver without the bound, where the only N is step 4's, with a cap on H, the moves to HTR (a premove counts as one). The skeletons and their order are the same in every row.
- **Within-goal on #1.** The share of within-goal DRs, the ones whose optimal is within goal, with a within-goal finish on the first skeleton.
- **Skeletons checked for 75% and for 90%.** How many skeletons it takes, from #1 on, for 75% or 90% of the within-goal DRs to have a within-goal finish on one of them. A dash means the limit never gets that far, however many skeletons are checked.
- **HTRs on skeleton #1.** The HTRs the row's limit leaves to finish on the first skeleton, as a median over the within-goal DRs.
- **Missed within-goal.** The share of within-goal DRs with no within-goal finish on any skeleton.

The skeleton that counts here is the first one with a within-goal finish. The solver's last line, "Found N on skeleton #K", goes by its shortest solution, which can be on a later skeleton. For example, on the 4b2 DR `F2 L2 U2 R2 U F2 D2 U' R2 D F2 D'`, skeleton #1 has `U2 L2 U F2 L2 D' L2 B2 U2 F2 B2 L2` (12 moves) and skeleton #2 has `D F2 D' R2 U' B2 U' L2 D2 L2 F2` (11). The solver prints "Found 11 on skeleton #2", and this section counts #1. The two differ on 12% of the within-goal DRs with a finish on the solver's 8 skeletons.

### 2qt DRs (goal 12)

**4a2** · 376 DRs, 120 within-goal · 7 skeletons with 2 or more spare moves per DR (median). The bound leaves 21× fewer HTRs on skeleton #1 than the baseline with the same cap, and finds the same on the same skeletons.

| Limit | Within-goal on #1 | Skeletons checked for 75% | Skeletons checked for 90% | HTRs on skeleton #1 (median) | Missed within-goal |
|---|---|---|---|---|---|
| Baseline, H ≤ 8 | 60.8% | — | — | 24 | 34.2% |
| Baseline, H ≤ 9 | 75.0% | 1 | — | 82 | 14.2% |
| Baseline, H ≤ 10 | 78.3% | 1 | 4 | 258 | 5.8% |
| Baseline, H ≤ 11 | 79.2% | 1 | 4 | 512 | 3.3% |
| **Corner-case-aware bound, H ≤ 11** | 79.2% | 1 | 4 | 24 | 3.3% |

**4b2** · 1,584 DRs, 953 within-goal · 14 skeletons with 2 or more spare moves per DR (median). The bound leaves 18× fewer HTRs on skeleton #1 than the baseline with the same cap, and finds the same on the same skeletons.

| Limit | Within-goal on #1 | Skeletons checked for 75% | Skeletons checked for 90% | HTRs on skeleton #1 (median) | Missed within-goal |
|---|---|---|---|---|---|
| Baseline, H ≤ 8 | 59.7% | — | — | 24 | 29.4% |
| Baseline, H ≤ 9 | 64.0% | 5 | — | 70 | 13.9% |
| Baseline, H ≤ 10 | 66.0% | 3 | 9 | 164 | 4.5% |
| Baseline, H ≤ 11 | 66.1% | 3 | 8 | 282 | 1.7% |
| **Corner-case-aware bound, H ≤ 11** | 66.1% | 3 | 8 | 16 | 1.7% |

### 3qt DRs (goal 13)

**0c3** · 101 DRs, 15 within-goal (a small sample) · 1 skeleton with 2 or more spare moves per DR (median). The bound leaves 16× fewer HTRs on skeleton #1 than the baseline with the same cap, and finds the same on the same skeletons.

| Limit | Within-goal on #1 | Skeletons checked for 75% | Skeletons checked for 90% | HTRs on skeleton #1 (median) | Missed within-goal |
|---|---|---|---|---|---|
| Baseline, H ≤ 9 | 66.7% | — | — | 28 | 33.3% |
| Baseline, H ≤ 10 | 66.7% | — | — | 110 | 33.3% |
| Baseline, H ≤ 11 | 73.3% | — | — | 296 | 26.7% |
| Baseline, H ≤ 12 | 86.7% | 1 | — | 1,016 | 13.3% |
| **Corner-case-aware bound, H ≤ 12** | 86.7% | 1 | — | 62 | 13.3% |

**2c3** · 1,048 DRs, 901 within-goal · 29 skeletons with 2 or more spare moves per DR (median). The bound leaves 24× fewer HTRs on skeleton #1 than the baseline with the same cap, and finds the same on the same skeletons.

| Limit | Within-goal on #1 | Skeletons checked for 75% | Skeletons checked for 90% | HTRs on skeleton #1 (median) | Missed within-goal |
|---|---|---|---|---|---|
| Baseline, H ≤ 9 | 52.2% | 3 | — | 37 | 21.6% |
| Baseline, H ≤ 10 | 59.6% | 2 | — | 159 | 10.7% |
| Baseline, H ≤ 11 | 62.8% | 2 | 3 | 577 | 3.6% |
| Baseline, H ≤ 12 | 63.5% | 2 | 3 | 1,540 | 1.2% |
| **Corner-case-aware bound, H ≤ 12** | 63.5% | 2 | 3 | 64 | 1.2% |

**4c3** · 851 DRs, 511 within-goal · 14 skeletons with 2 or more spare moves per DR (median). The bound leaves 27× fewer HTRs on skeleton #1 than the baseline with the same cap, and finds the same on the same skeletons.

| Limit | Within-goal on #1 | Skeletons checked for 75% | Skeletons checked for 90% | HTRs on skeleton #1 (median) | Missed within-goal |
|---|---|---|---|---|---|
| Baseline, H ≤ 9 | 43.6% | — | — | 24 | 44.6% |
| Baseline, H ≤ 10 | 53.8% | 13 | — | 104 | 24.7% |
| Baseline, H ≤ 11 | 60.1% | 2 | 16 | 352 | 10.0% |
| Baseline, H ≤ 12 | 60.9% | 2 | 7 | 1,008 | 3.3% |
| **Corner-case-aware bound, H ≤ 12** | 60.9% | 2 | 7 | 38 | 3.3% |

### 4qt DRs (goal 14)

**0c4** · 66 DRs, 66 within-goal (a small sample) · 33 skeletons with 2 or more spare moves per DR (median). The bound leaves 38× fewer HTRs on skeleton #1 than the baseline with the same cap, and finds the same on the same skeletons.

| Limit | Within-goal on #1 | Skeletons checked for 75% | Skeletons checked for 90% | HTRs on skeleton #1 (median) | Missed within-goal |
|---|---|---|---|---|---|
| Baseline, H ≤ 10 | 22.7% | — | — | 12 | 48.5% |
| Baseline, H ≤ 11 | 31.8% | — | — | 72 | 25.8% |
| Baseline, H ≤ 12 | 45.5% | 3 | 6 | 334 | 1.5% |
| Baseline, H ≤ 13 | 45.5% | 3 | 6 | 1,403 | 0.0% |
| **Corner-case-aware bound, H ≤ 13** | 45.5% | 3 | 6 | 36.5 | 0.0% |

**2c4** · 1,243 DRs, 1,123 within-goal · 33 skeletons with 2 or more spare moves per DR (median). The bound leaves 22× fewer HTRs on skeleton #1 than the baseline with the same cap, and finds the same on the same skeletons.

| Limit | Within-goal on #1 | Skeletons checked for 75% | Skeletons checked for 90% | HTRs on skeleton #1 (median) | Missed within-goal |
|---|---|---|---|---|---|
| Baseline, H ≤ 10 | 37.0% | 6 | — | 19 | 23.2% |
| Baseline, H ≤ 11 | 47.2% | 3 | — | 81 | 10.8% |
| Baseline, H ≤ 12 | 54.4% | 2 | 5 | 313 | 2.8% |
| Baseline, H ≤ 13 | 56.9% | 2 | 4 | 818 | 1.1% |
| **Corner-case-aware bound, H ≤ 13** | 56.9% | 2 | 4 | 38 | 1.1% |

**4c4** · 691 DRs, 397 within-goal · 11 skeletons with 2 or more spare moves per DR (median). The bound leaves 27× fewer HTRs on skeleton #1 than the baseline with the same cap, and finds the same on the same skeletons.

| Limit | Within-goal on #1 | Skeletons checked for 75% | Skeletons checked for 90% | HTRs on skeleton #1 (median) | Missed within-goal |
|---|---|---|---|---|---|
| Baseline, H ≤ 10 | 18.4% | — | — | 6 | 73.0% |
| Baseline, H ≤ 11 | 33.5% | — | — | 46 | 49.4% |
| Baseline, H ≤ 12 | 47.1% | 10 | — | 224 | 23.9% |
| Baseline, H ≤ 13 | 50.4% | 4 | — | 736 | 12.8% |
| **Corner-case-aware bound, H ≤ 13** | 50.4% | 4 | — | 27 | 12.8% |

### Found within k skeletons

This table shows how the solver's finds build up with the skeletons checked: the share of within-goal DRs with a within-goal finish on one of the first k skeletons. The first skeleton has one for 45-87% of them. The solver's default is to stop at 8, which gets it to 84-98%.

| Corner case | Skeleton #1 | Skeletons #1 to #2 | Skeletons #1 to #3 | Skeletons #1 to #4 | Skeletons #1 to #8 | Skeletons #1 to #16 | Every skeleton |
|---|---|---|---|---|---|---|---|
| 4b2 | 66.1% | 71.0% | 76.2% | 80.4% | 91.0% | 98.2% | 98.3% |
| 4a2 | 79.2% | 85.0% | 87.5% | 93.3% | 96.7% | 96.7% | 96.7% |
| 2c3 | 63.5% | 84.1% | 90.9% | 91.2% | 93.5% | 97.0% | 98.8% |
| 4c3 | 60.9% | 76.7% | 79.5% | 82.6% | 92.8% | 96.5% | 96.7% |
| 2c4 | 56.9% | 79.0% | 86.1% | 90.3% | 97.6% | 98.5% | 98.9% |
| 0c3 | 86.7% | 86.7% | 86.7% | 86.7% | 86.7% | 86.7% | 86.7% |
| 0c4 | 45.5% | 66.7% | 77.3% | 83.3% | 92.4% | 97.0% | 100.0% |
| 4c4 | 50.4% | 69.3% | 73.0% | 76.8% | 83.9% | 87.2% | 87.2% |

### Where the misses come from

With every skeleton checked, the solver misses 113 of the sample's 4,086 within-goal DRs (2.8%). Each one is filed under the first of these that holds. For 82 there is a within-goal finish on a skeleton with fewer than 2 spare moves, and for 1 on a skeleton with three quarter turns in a row. For the other 30 there is none on any skeleton of the list among the variants with P ≤ 1.

Cells are shares of within-goal DRs, and the three columns on the right add up to the first, up to rounding.

| Corner case | Missed | Fewer than 2 spare moves | Three quarter turns in a row | On no skeleton of the list |
|---|---|---|---|---|
| 4b2 | 1.7% | 0.6% | 0.1% | 0.9% |
| 4a2 | 3.3% | 0.8% | 0.0% | 2.5% |
| 2c3 | 1.2% | 0.2% | 0.0% | 1.0% |
| 4c3 | 3.3% | 2.5% | 0.0% | 0.8% |
| 2c4 | 1.1% | 0.7% | 0.0% | 0.4% |
| 0c3 | 13.3% | 6.7% | 0.0% | 6.7% |
| 0c4 | 0.0% | 0.0% | 0.0% | 0.0% |
| 4c4 | 12.8% | 12.8% | 0.0% | 0.0% |

The 2 spare moves are an option of the solver. This table shows what a lower minimum would add: the skeletons to go through per DR (median) and the share of within-goal DRs missed.

| Corner case | Skeletons, 2 or more spare moves (the default) | Skeletons, 1 or more | Skeletons, any | Missed, 2 or more spare moves (the default) | Missed, 1 or more | Missed, any |
|---|---|---|---|---|---|---|
| 4b2 | 14 | 16 | 17 | 1.7% | 1.0% | 1.0% |
| 4a2 | 7 | 7 | 8 | 3.3% | 2.5% | 2.5% |
| 2c3 | 29 | 36 | 42 | 1.2% | 1.0% | 1.0% |
| 4c3 | 14 | 20 | 24 | 3.3% | 0.8% | 0.8% |
| 2c4 | 33 | 50 | 71 | 1.1% | 0.4% | 0.4% |
| 0c3 | 1 | 2 | 4 | 13.3% | 6.7% | 6.7% |
| 0c4 | 33 | 65.5 | 88 | 0.0% | 0.0% | 0.0% |
| 4c4 | 11 | 24 | 47 | 12.8% | 2.0% | 0.0% |

### What the cap on the moves to HTR changes

An HTR that is G moves away is within goal only when it solves the DR as it stands. The solver leaves those out, as step 3 does. That takes 0-21% off the HTRs on skeleton #1, and loses no within-goal DR of the sample.

A cap one lower, H ≤ 10/11/12 for 2qt/3qt/4qt, does lose within-goal DRs. With the bound in place it misses 1.5-13.3 points more often, for 0-52% fewer HTRs on skeleton #1.

This table shows the solver with HTRs at any distance, with its own cap and with a cap one lower.

| Corner case | The solver's cap on H | HTRs on skeleton #1, any distance (median) | HTRs on skeleton #1, the solver's cap (median) | HTRs on skeleton #1, one lower (median) | Missed, any distance | Missed, the solver's cap | Missed, one lower |
|---|---|---|---|---|---|---|---|
| 4b2 | 11 | 16 | 16 | 16 | 1.7% | 1.7% | 4.5% |
| 4a2 | 11 | 24 | 24 | 24 | 3.3% | 3.3% | 5.8% |
| 2c3 | 12 | 75 | 64 | 49 | 1.2% | 1.2% | 3.6% |
| 4c3 | 12 | 40 | 38 | 32 | 3.3% | 3.3% | 10.0% |
| 2c4 | 13 | 42 | 38 | 27 | 1.1% | 1.1% | 2.8% |
| 0c3 | 12 | 78 | 62 | 30 | 13.3% | 13.3% | 26.7% |
| 0c4 | 13 | 44.5 | 36.5 | 25.5 | 0.0% | 0.0% | 1.5% |
| 4c4 | 13 | 29 | 27 | 16 | 12.8% | 12.8% | 23.9% |

### What the premove pass changes

The pass finds within-goal DRs that the linear check misses: 177 of the sample's 4,086. Without it the solver would miss 290 of them (7.1%), and with it 113 (2.8%). With the pass in place of the linear check of that side, as the doc has it, it would miss 234 (5.7%): 177 gained and 121 lost.

This table shows the share of within-goal DRs missed in the three versions, which are the solver's three options for a skeleton that ends with a quarter turn. Lost and gained count within-goal DRs against the solver with no pass.

| Corner case | Within-goal DRs | Missed, no pass | Missed, pass instead of linear | Lost, pass instead of linear | Gained by the pass | Missed, pass and linear (the solver) |
|---|---|---|---|---|---|---|
| 4b2 | 953 | 7.5% | 4.1% | 23 | 55 | 1.7% |
| 4a2 | 120 | 5.0% | 5.0% | 2 | 2 | 3.3% |
| 2c3 | 901 | 2.9% | 3.6% | 21 | 15 | 1.2% |
| 4c3 | 511 | 8.4% | 10.0% | 34 | 26 | 3.3% |
| 2c4 | 1,123 | 3.3% | 2.6% | 17 | 25 | 1.1% |
| 0c3 | 15 | 20.0% | 13.3% | 0 | 1 | 13.3% |
| 0c4 | 66 | 6.1% | 3.0% | 2 | 4 | 0.0% |
| 4c4 | 397 | 25.2% | 18.4% | 22 | 49 | 12.8% |
| All | 4,086 | 7.1% | 5.7% | 121 | 177 | 2.8% |

**Why the pass alone loses DRs.** What is left after the premove only holds the solutions that end on that quarter turn. A solution that goes on after it, with a slice or a corner swap, is not among them, and on the other side those moves come before 2qt. For example, on the 4c3 DR `B2 U' R2 B2 D2 F2 D' R2 B2 U' L2 R2`, the only within-goal solution the solver finds is `B2 U' R2 B2 D2 F2 U' B2 L2 D' R2 L2` on inverse, which reads (P, S, T, N) = (0, 1, 1, 2). Its skeleton ends with the `D'`, and the slice `R2 L2` comes after. On normal it reads (P, S, T, N) = (2, 1, 1, 0): 2 extra moves before 2qt, so it isn't found there. With the `D'` as a premove, what is left has no solution within the goal.

This table shows the work: the HTRs on skeleton #1 (median) in the three versions.

| Corner case | HTRs on skeleton #1, no pass | HTRs on skeleton #1, pass instead of linear | HTRs on skeleton #1, pass and linear |
|---|---|---|---|
| 4b2 | 16 | 16 | 16 |
| 4a2 | 24 | 24 | 24 |
| 2c3 | 41 | 46 | 64 |
| 4c3 | 30 | 31 | 38 |
| 2c4 | 26 | 32 | 38 |
| 0c3 | 40 | 46 | 62 |
| 0c4 | 27 | 28 | 36.5 |
| 4c4 | 19 | 22 | 27 |

### When there is nothing to find

A DR with no within-goal finish goes through all its skeletons. Over all of them the bound leaves 23-31x fewer HTRs to finish (0c3 aside, where it leaves a median of 0), and nothing at all on 50-72% of the skeletons (without it, 1-7%).

This table shows the skeletons and the HTRs finished on all of them per DR, as medians over all the case's DRs, within-goal or not.

| Corner case | Skeletons per DR (median) | HTRs on all skeletons, baseline with the solver's cap (median) | HTRs on all skeletons, the solver (median) | Skeletons with nothing to finish, baseline | Skeletons with nothing to finish, the solver |
|---|---|---|---|---|---|
| 4b2 | 14 | 850 | 37 | 1% | 57% |
| 4a2 | 7 | 273 | 12 | 1% | 65% |
| 2c3 | 29 | 3,755 | 145 | 2% | 64% |
| 4c3 | 14 | 1,574 | 58 | 2% | 57% |
| 2c4 | 33 | 4,639 | 197 | 4% | 63% |
| 0c3 | 1 | 168 | 0 | 7% | 72% |
| 0c4 | 33 | 7,064 | 243 | 3% | 50% |
| 4c4 | 11 | 1,443 | 46 | 2% | 51% |

### Where the skeletons come from

Most of a DR's skeletons have two more quarter turns than the DR. Some of those have a cancelling pair: two quarter turns with nothing between them in the skeleton, like the `D' U` of the example at the top. The solver calls them null extensions, and leaving them out is one of its options. This table counts the skeletons with 2 or more spare moves per DR (medians, so the parts don't add up exactly to the totals above), and shows what is missed with and without the cancelling pairs.

| Corner case | Skeletons, own quarter turns | Skeletons, two more, no cancelling pair | Skeletons, two more, cancelling pair | Missed (the default) | Missed without the cancelling pairs |
|---|---|---|---|---|---|
| 4a2 | 1 | 0 | 6 | 3.3% | 20.8% |
| 4b2 | 1 | 5 | 8 | 1.7% | 12.1% |
| 0c3 | 1 | 0 | 0 | 13.3% | 13.3% |
| 2c3 | 3 | 8 | 19 | 1.2% | 3.8% |
| 4c3 | 2 | 6 | 6 | 3.3% | 7.6% |
| 0c4 | 7 | 12 | 14 | 0.0% | 0.0% |
| 2c4 | 6 | 7 | 20 | 1.1% | 1.4% |
| 4c4 | 2 | 6 | 0 | 12.8% | 13.4% |

The solver's other option for these skeletons is their place in the order: after all the others (the default), or among them, by the length of their HTR. This table shows the two orders. What is missed is the same, since the skeletons are the same.

| Corner case | Within-goal on #1, two more after | Within-goal on #1, two more among the others | Skeletons checked for 90%, two more after | Skeletons checked for 90%, two more among the others |
|---|---|---|---|---|
| 4a2 | 79.2% | 76.7% | 4 | 5 |
| 4b2 | 66.1% | 66.1% | 8 | 8 |
| 0c3 | 86.7% | 86.7% | — | — |
| 2c3 | 63.5% | 63.5% | 3 | 3 |
| 4c3 | 60.9% | 60.9% | 7 | 7 |
| 0c4 | 45.5% | 45.5% | 6 | 6 |
| 2c4 | 56.9% | 56.9% | 4 | 4 |
| 4c4 | 50.4% | 49.1% | — | — |

### Misses of the meta as written in section 1

The table of corner cases in section 1 counts the misses of the meta as it is written there: every skeleton, with P+S+T ≤ 5. This is where those come from.

Skeletons with two more quarter turns are part of the meta. Without them, 4b2 would miss 36.2% of the time instead of 2.2%, and 4c4 30.7% instead of 0.0%. Skeletons with four more quarter turns would save at most 3 within-goal DRs in any corner case.

Each missed DR is filed under what its nearest within-goal HTR breaks, on the side where it breaks the least, in the premove pass or linearly. Cells are shares of within-goal DRs, and the four columns on the right add up to the meta's chance of missing, up to rounding. No DR is lost to the bound: its N is never more than the HTR's shortest finish.

| Corner case | Missed with only the DR's own quarter turns | Missed | Needs a second pre-2qt move | Needs P+S+T of 6 or more | Needs both | Needs four more quarter turns |
|---|---|---|---|---|---|---|
| 4a2 | 21.7% | 3.3% | 0.0% | 0.8% | 0.0% | 2.5% |
| 4b2 | 36.2% | 2.2% | 0.7% | 1.3% | 0.0% | 0.2% |
| 0c3 | 6.7% | 6.7% | 0.0% | 0.0% | 0.0% | 6.7% |
| 2c3 | 10.0% | 1.8% | 1.0% | 0.8% | 0.0% | 0.0% |
| 4c3 | 24.3% | 0.8% | 0.6% | 0.0% | 0.0% | 0.2% |
| 0c4 | 6.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| 2c4 | 2.8% | 0.4% | 0.4% | 0.1% | 0.0% | 0.0% |
| 4c4 | 30.7% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

## Appendix A. Varying the bound

[*Advanced DR Bounding*](https://docs.google.com/document/d/13F8HonrKJyHjU9EwfiHDRyY4X77vPriYeaVSrh5guq0) doc 
defines three estimates for the lower bound: simple, corner-case-aware, and comprehensive. We have chosen
the middle one. Simple prunes the HTRs by a factor of 5-7x over the baseline, corner-case-aware by 4-8x over simple,
and comprehensive by 2x over corner-case-aware, each at the cost of more complicated recognition.

### 2qt DRs (goal 12)

**4a2** · 376 DRs, 120 within-goal. Corner-case-aware makes a finished HTR 17.3× likelier to be within goal than the baseline does; comprehensive adds 1.9× on top.

| Bound | HTRs to finish per DR (median) | Within goal | Chance of missing a within-goal finish |
|---|---|---|---|
| Baseline (no DR Bounding) | 281 | 1 in 427 | 3.3% |
| Simple | 43 | 1 in 94 | 8.3% |
| **Corner-case-aware** | 12 | 1 in 25 | 3.3% |
| Comprehensive | 6 | 1 in 13 | 3.3% |

**4b2** · 1,584 DRs, 953 within-goal. Corner-case-aware makes a finished HTR 17.6× likelier to be within goal than the baseline does; comprehensive adds 1.8× on top.

| Bound | HTRs to finish per DR (median) | Within goal | Chance of missing a within-goal finish |
|---|---|---|---|
| Baseline (no DR Bounding) | 746 | 1 in 379 | 2.2% |
| Simple | 154 | 1 in 82 | 2.3% |
| **Corner-case-aware** | 37 | 1 in 22 | 2.2% |
| Comprehensive | 20 | 1 in 12 | 2.2% |

### 3qt DRs (goal 13)

**0c3** · 101 DRs, 15 within-goal (a small sample). Corner-case-aware makes a finished HTR 23.6× likelier to be within goal than the baseline does; comprehensive adds 2.0× on top.

| Bound | HTRs to finish per DR (median) | Within goal | Chance of missing a within-goal finish |
|---|---|---|---|
| Baseline (no DR Bounding) | 320 | 1 in 847 | 6.7% |
| Simple | 64 | 1 in 171 | 6.7% |
| **Corner-case-aware** | 8 | 1 in 36 | 6.7% |
| Comprehensive | 4 | 1 in 18 | 6.7% |

**2c3** · 1,048 DRs, 901 within-goal. Corner-case-aware makes a finished HTR 16.1× likelier to be within goal than the baseline does; comprehensive adds 1.9× on top.

| Bound | HTRs to finish per DR (median) | Within goal | Chance of missing a within-goal finish |
|---|---|---|---|
| Baseline (no DR Bounding) | 2,224 | 1 in 371 | 1.8% |
| Simple | 451 | 1 in 81 | 1.9% |
| **Corner-case-aware** | 121 | 1 in 23 | 1.8% |
| Comprehensive | 61 | 1 in 12 | 1.8% |

**4c3** · 851 DRs, 511 within-goal. Corner-case-aware makes a finished HTR 22.0× likelier to be within goal than the baseline does; comprehensive adds 1.9× on top.

| Bound | HTRs to finish per DR (median) | Within goal | Chance of missing a within-goal finish |
|---|---|---|---|
| Baseline (no DR Bounding) | 1,645 | 1 in 536 | 0.8% |
| Simple | 286 | 1 in 113 | 1.6% |
| **Corner-case-aware** | 60 | 1 in 24 | 0.8% |
| Comprehensive | 29 | 1 in 13 | 0.8% |

### 4qt DRs (goal 14)

**0c4** · 66 DRs, 66 within-goal (a small sample). Corner-case-aware makes a finished HTR 26.2× likelier to be within goal than the baseline does; comprehensive adds 2.0× on top.

| Bound | HTRs to finish per DR (median) | Within goal | Chance of missing a within-goal finish |
|---|---|---|---|
| Baseline (no DR Bounding) | 7,609 | 1 in 793 | 0.0% |
| Simple | 1,402 | 1 in 170 | 0.0% |
| **Corner-case-aware** | 266 | 1 in 30 | 0.0% |
| Comprehensive | 122 | 1 in 15 | 0.0% |

**2c4** · 1,243 DRs, 1,123 within-goal. Corner-case-aware makes a finished HTR 20.9× likelier to be within goal than the baseline does; comprehensive adds 1.9× on top.

| Bound | HTRs to finish per DR (median) | Within goal | Chance of missing a within-goal finish |
|---|---|---|---|
| Baseline (no DR Bounding) | 4,109 | 1 in 525 | 0.4% |
| Simple | 864 | 1 in 112 | 0.8% |
| **Corner-case-aware** | 192 | 1 in 25 | 0.4% |
| Comprehensive | 99 | 1 in 13 | 0.4% |

**4c4** · 691 DRs, 397 within-goal. Corner-case-aware makes a finished HTR 26.1× likelier to be within goal than the baseline does; comprehensive adds 2.0× on top.

| Bound | HTRs to finish per DR (median) | Within goal | Chance of missing a within-goal finish |
|---|---|---|---|
| Baseline (no DR Bounding) | 1,796 | 1 in 736 | 0.0% |
| Simple | 353 | 1 in 152 | 0.0% |
| **Corner-case-aware** | 60 | 1 in 28 | 0.0% |
| Comprehensive | 30 | 1 in 14 | 0.0% |

## Appendix B. Varying the caps

The cap on P+S+T of step 3 and the rule of step 4 come from a sweep. A rule is P ≤ 1, the goal, at most G−1 moves to HTR, step 4 on or off, and up to three caps taken from S, T, N, P+S, S+T, T+N, P+S+T, S+T+N and P+S+T+N, each set to anything from 0 to 8: 128,468 rules in all. Each one was scored on every corner case with the corner-case-aware bound.

This table compares a few of them with the rule that has no cap and no step 4. HTRs to finish is the mean per DR as a share of that rule's, averaged over the six corner cases with at least 100 within-goal DRs (a geometric mean). Extra misses are points added to the chance of missing a within-goal finish.

| Rule on top of P ≤ 1 and the goal | HTRs to finish, against no cap | Extra misses, average | Extra misses, worst corner case |
|---|---|---|---|
| Step 4 | 83% | +0.0 points | +0.0 points |
| Step 4, P+S+T ≤ 6 | 79% | +0.0 points | +0.1 points (4b2) |
| **Step 4, P+S+T ≤ 5** | 72% | +0.5 points | +1.3 points (4b2) |
| Step 4, P+S+T ≤ 4 | 61% | +1.2 points | +3.1 points (4b2) |
| Step 4, the best two caps that miss no more than the meta in any corner case (S ≤ 3, T ≤ 5) | 69% | +0.5 points | +1.0 points (2c3) |
| Step 4, the best three caps that miss no more than the meta in any corner case (S ≤ 3, T ≤ 5, S+T ≤ 6) | 69% | +0.5 points | +1.0 points (2c3) |
| Step 4, the best single cap that includes N and misses no more than the meta (T+N ≤ 7) | 82% | +0.1 points | +0.6 points (4b2) |
| Step 4, S+T+N ≤ 5 | 63% | +3.8 points | +13.9 points (4b2) |
| Step 4, T+N ≤ 4 | 64% | +3.6 points | +13.1 points (4b2) |
| P+S+T+N ≤ 5, without step 4 (the doc's S+T+N ≤ min(G−L, 5) − P) | 73% | +3.9 points | +13.0 points (4b2) |

What the sweep says:

- **Step 4 costs nothing.** With P+S+T ≤ 5 in place, it loses no within-goal DR of the sample. With no cap it loses no within-goal DR.
- **One cap on P+S+T is enough.** Among the rules that miss no more than the meta in any corner case, the best with two or three caps finishes 5% fewer HTRs than P+S+T ≤ 5 alone (the two rows of the table that name them).
- **Caps that include N don't pay.** N is read off the bound at 2qt for free, and a variant with a big N is already discarded by the goal. S+T+N ≤ 5 and T+N ≤ 4 finish about as many HTRs as P+S+T ≤ 5, and miss 14.8% and 14.1% of the time on 4b2 instead of 2.2%: a short skeleton leaves room for a long finish.
- **Finer caps don't help either.** The sweep's caps are the same for every skeleton. Caps on P+S+T that change with the spare moves, with P, with the skeleton's quarter turns or with the bound's N, and arbitrary sets of (quarter turns, spare moves, P, S, T, N), were fitted on half of the DRs and scored on the other half, over 8 random splits. At the misses of P+S+T ≤ 5, the single cap finishes 88% of the HTRs that step 4 alone does on the held-out half, and the finer rules 87% to 91%.

The tables below show the stats of each corner case with different caps, using the corner-case-aware bound. The meta's row is in bold. Skeletons and routes to 2qt are counted before the bound, so they only change with the caps.

### 2qt DRs (goal 12)

**4a2** · 376 DRs, 120 within-goal. P+S+T ≤ 4 misses no more often (3.3%); a second pre-2qt move finds nothing more, for 12 HTRs instead of 12 and 44 routes to 2qt instead of 42.

| Rule | Skeletons per DR (median) | Routes to 2qt per DR (median) | HTRs to finish per DR (median) | Within goal | Chance of missing a within-goal finish |
|---|---|---|---|---|---|
| P ≤ 1 | 11 | 60 | 16 | 1 in 27 | 2.5% |
| P ≤ 1, step 4 | 10 | 42 | 12 | 1 in 25 | 2.5% |
| P ≤ 1, step 4, P+S+T ≤ 3 | 10 | 40 | 9 | 1 in 23 | 9.2% |
| P ≤ 1, step 4, P+S+T ≤ 4 | 10 | 42 | 12 | 1 in 24 | 3.3% |
| **P ≤ 1, step 4, P+S+T ≤ 5** | **10** | **42** | **12** | **1 in 25** | **3.3%** |
| P ≤ 1, step 4, P+S+T ≤ 6 | 10 | 42 | 12 | 1 in 25 | 2.5% |
| P ≤ 1, P+S+T ≤ 5, without step 4 | 11 | 60 | 16 | 1 in 26 | 3.3% |
| P = 0, step 4, P+S+T ≤ 5 | 9 | 37 | 10 | 1 in 25 | 5.0% |
| P ≤ 2, step 4, P+S+T ≤ 5 | 10 | 44 | 12 | 1 in 25 | 3.3% |
| Any P, step 4, P+S+T ≤ 5 | 10 | 44 | 12 | 1 in 25 | 3.3% |
| P ≤ 1, step 4, T+N ≤ 4 | 10 | 42 | 10 | 1 in 23 | 7.5% |
| P ≤ 1, step 4, S+T+N ≤ 5 | 10 | 42 | 12 | 1 in 24 | 4.2% |
| The meta on skeletons with 2 or more spare moves | 10 | 41 | 12 | 1 in 25 | 4.2% |
| The meta with P = 0 on skeletons with two more quarter turns | 9 | 37 | 10 | 1 in 25 | 5.0% |
| The meta without skeletons that have a cancelling pair | 2 | 2 | 4 | 1 in 24 | 20.8% |
| The meta on skeletons with the DR's own quarter turns only | 2 | 2 | 4 | 1 in 23 | 21.7% |
| P ≤ 1, P+S+T+N ≤ 5, without step 4 (the doc's S+T+N ≤ min(G−L, 5) − P) | 11 | 60 | 16 | 1 in 26 | 4.2% |

**4b2** · 1,584 DRs, 953 within-goal. P+S+T ≤ 4 misses 4.1% of the time instead of 2.2%; a second pre-2qt move takes it to 1.5%, for 39 HTRs instead of 37 and 198 routes to 2qt instead of 159.

| Rule | Skeletons per DR (median) | Routes to 2qt per DR (median) | HTRs to finish per DR (median) | Within goal | Chance of missing a within-goal finish |
|---|---|---|---|---|---|
| P ≤ 1 | 25 | 192 | 61 | 1 in 25 | 0.9% |
| P ≤ 1, step 4 | 24 | 159 | 38 | 1 in 22 | 0.9% |
| P ≤ 1, step 4, P+S+T ≤ 3 | 23 | 130 | 22 | 1 in 19 | 13.5% |
| P ≤ 1, step 4, P+S+T ≤ 4 | 24 | 156 | 33 | 1 in 21 | 4.1% |
| **P ≤ 1, step 4, P+S+T ≤ 5** | **24** | **159** | **37** | **1 in 22** | **2.2%** |
| P ≤ 1, step 4, P+S+T ≤ 6 | 24 | 159 | 38 | 1 in 22 | 1.0% |
| P ≤ 1, P+S+T ≤ 5, without step 4 | 25 | 192 | 51 | 1 in 23 | 2.2% |
| P = 0, step 4, P+S+T ≤ 5 | 23 | 79 | 30 | 1 in 21 | 7.8% |
| P ≤ 2, step 4, P+S+T ≤ 5 | 26 | 198 | 39 | 1 in 22 | 1.5% |
| Any P, step 4, P+S+T ≤ 5 | 26 | 243 | 41 | 1 in 22 | 1.5% |
| P ≤ 1, step 4, T+N ≤ 4 | 24 | 158 | 29 | 1 in 22 | 14.1% |
| P ≤ 1, step 4, S+T+N ≤ 5 | 24 | 159 | 28 | 1 in 21 | 14.8% |
| The meta on skeletons with 2 or more spare moves | 21 | 151 | 36 | 1 in 21 | 2.8% |
| The meta with P = 0 on skeletons with two more quarter turns | 23 | 79 | 30 | 1 in 21 | 7.8% |
| The meta without skeletons that have a cancelling pair | 16 | 99 | 28 | 1 in 20 | 13.2% |
| The meta on skeletons with the DR's own quarter turns only | 2 | 2 | 12 | 1 in 17 | 36.2% |
| P ≤ 1, P+S+T+N ≤ 5, without step 4 (the doc's S+T+N ≤ min(G−L, 5) − P) | 25 | 192 | 36 | 1 in 23 | 14.0% |

### 3qt DRs (goal 13)

**0c3** · 101 DRs, 15 within-goal (a small sample). P+S+T ≤ 4 misses no more often (6.7%); a second pre-2qt move changes nothing.

| Rule | Skeletons per DR (median) | Routes to 2qt per DR (median) | HTRs to finish per DR (median) | Within goal | Chance of missing a within-goal finish |
|---|---|---|---|---|---|
| P ≤ 1 | 4 | 16 | 8 | 1 in 37 | 6.7% |
| P ≤ 1, step 4 | 4 | 14 | 8 | 1 in 36 | 6.7% |
| P ≤ 1, step 4, P+S+T ≤ 3 | 4 | 14 | 8 | 1 in 34 | 6.7% |
| P ≤ 1, step 4, P+S+T ≤ 4 | 4 | 14 | 8 | 1 in 36 | 6.7% |
| **P ≤ 1, step 4, P+S+T ≤ 5** | **4** | **14** | **8** | **1 in 36** | **6.7%** |
| P ≤ 1, step 4, P+S+T ≤ 6 | 4 | 14 | 8 | 1 in 36 | 6.7% |
| P ≤ 1, P+S+T ≤ 5, without step 4 | 4 | 16 | 8 | 1 in 37 | 6.7% |
| P = 0, step 4, P+S+T ≤ 5 | 4 | 8 | 8 | 1 in 34 | 6.7% |
| P ≤ 2, step 4, P+S+T ≤ 5 | 4 | 14 | 8 | 1 in 36 | 6.7% |
| Any P, step 4, P+S+T ≤ 5 | 4 | 14 | 8 | 1 in 36 | 6.7% |
| P ≤ 1, step 4, T+N ≤ 4 | 4 | 14 | 8 | 1 in 36 | 6.7% |
| P ≤ 1, step 4, S+T+N ≤ 5 | 4 | 14 | 8 | 1 in 36 | 6.7% |
| The meta on skeletons with 2 or more spare moves | 1 | 6 | 0 | 1 in 29 | 13.3% |
| The meta with P = 0 on skeletons with two more quarter turns | 4 | 14 | 8 | 1 in 36 | 6.7% |
| The meta without skeletons that have a cancelling pair | 2 | 8 | 8 | 1 in 35 | 6.7% |
| The meta on skeletons with the DR's own quarter turns only | 2 | 8 | 8 | 1 in 34 | 6.7% |
| P ≤ 1, P+S+T+N ≤ 5, without step 4 (the doc's S+T+N ≤ min(G−L, 5) − P) | 4 | 16 | 8 | 1 in 37 | 6.7% |

**2c3** · 1,048 DRs, 901 within-goal. P+S+T ≤ 4 misses 4.1% of the time instead of 1.8%; a second pre-2qt move takes it to 0.8%, for 133 HTRs instead of 121 and 696 routes to 2qt instead of 520.

| Rule | Skeletons per DR (median) | Routes to 2qt per DR (median) | HTRs to finish per DR (median) | Within goal | Chance of missing a within-goal finish |
|---|---|---|---|---|---|
| P ≤ 1 | 55 | 590 | 166 | 1 in 25 | 1.0% |
| P ≤ 1, step 4 | 53 | 521 | 151 | 1 in 25 | 1.0% |
| P ≤ 1, step 4, P+S+T ≤ 3 | 51 | 449 | 57 | 1 in 19 | 9.8% |
| P ≤ 1, step 4, P+S+T ≤ 4 | 52 | 515 | 93 | 1 in 21 | 4.1% |
| **P ≤ 1, step 4, P+S+T ≤ 5** | **53** | **520** | **121** | **1 in 23** | **1.8%** |
| P ≤ 1, step 4, P+S+T ≤ 6 | 53 | 521 | 142 | 1 in 24 | 1.0% |
| P ≤ 1, P+S+T ≤ 5, without step 4 | 55 | 590 | 130 | 1 in 23 | 1.8% |
| P = 0, step 4, P+S+T ≤ 5 | 50 | 230 | 91 | 1 in 23 | 8.1% |
| P ≤ 2, step 4, P+S+T ≤ 5 | 58 | 696 | 133 | 1 in 23 | 0.8% |
| Any P, step 4, P+S+T ≤ 5 | 58 | 904 | 141 | 1 in 23 | 0.8% |
| P ≤ 1, step 4, T+N ≤ 4 | 53 | 521 | 124 | 1 in 24 | 3.1% |
| P ≤ 1, step 4, S+T+N ≤ 5 | 53 | 521 | 90 | 1 in 22 | 6.9% |
| The meta on skeletons with 2 or more spare moves | 35 | 454 | 117 | 1 in 23 | 2.0% |
| The meta with P = 0 on skeletons with two more quarter turns | 51 | 275 | 109 | 1 in 22 | 3.3% |
| The meta without skeletons that have a cancelling pair | 37 | 360 | 109 | 1 in 22 | 4.3% |
| The meta on skeletons with the DR's own quarter turns only | 6 | 64 | 87 | 1 in 22 | 10.0% |
| P ≤ 1, P+S+T+N ≤ 5, without step 4 (the doc's S+T+N ≤ min(G−L, 5) − P) | 55 | 590 | 95 | 1 in 23 | 8.0% |

**4c3** · 851 DRs, 511 within-goal. P+S+T ≤ 4 misses no more often (0.8%); a second pre-2qt move takes it to 0.4%, for 63 HTRs instead of 60 and 351 routes to 2qt instead of 301.

| Rule | Skeletons per DR (median) | Routes to 2qt per DR (median) | HTRs to finish per DR (median) | Within goal | Chance of missing a within-goal finish |
|---|---|---|---|---|---|
| P ≤ 1 | 33 | 339 | 66 | 1 in 25 | 0.8% |
| P ≤ 1, step 4 | 31 | 301 | 60 | 1 in 24 | 0.8% |
| P ≤ 1, step 4, P+S+T ≤ 3 | 31 | 284 | 45 | 1 in 22 | 3.3% |
| P ≤ 1, step 4, P+S+T ≤ 4 | 31 | 300 | 57 | 1 in 24 | 0.8% |
| **P ≤ 1, step 4, P+S+T ≤ 5** | **31** | **301** | **60** | **1 in 24** | **0.8%** |
| P ≤ 1, step 4, P+S+T ≤ 6 | 31 | 301 | 60 | 1 in 24 | 0.8% |
| P ≤ 1, P+S+T ≤ 5, without step 4 | 33 | 339 | 66 | 1 in 25 | 0.8% |
| P = 0, step 4, P+S+T ≤ 5 | 30 | 134 | 44 | 1 in 24 | 9.4% |
| P ≤ 2, step 4, P+S+T ≤ 5 | 32 | 351 | 63 | 1 in 24 | 0.4% |
| Any P, step 4, P+S+T ≤ 5 | 32 | 375 | 65 | 1 in 25 | 0.2% |
| P ≤ 1, step 4, T+N ≤ 4 | 31 | 301 | 58 | 1 in 24 | 1.6% |
| P ≤ 1, step 4, S+T+N ≤ 5 | 31 | 301 | 57 | 1 in 25 | 1.6% |
| The meta on skeletons with 2 or more spare moves | 20 | 266 | 57 | 1 in 24 | 3.3% |
| The meta with P = 0 on skeletons with two more quarter turns | 30 | 149 | 50 | 1 in 24 | 5.3% |
| The meta without skeletons that have a cancelling pair | 26 | 237 | 55 | 1 in 24 | 4.9% |
| The meta on skeletons with the DR's own quarter turns only | 4 | 24 | 36 | 1 in 24 | 24.3% |
| P ≤ 1, P+S+T+N ≤ 5, without step 4 (the doc's S+T+N ≤ min(G−L, 5) − P) | 33 | 339 | 61 | 1 in 25 | 1.6% |

### 4qt DRs (goal 14)

**0c4** · 66 DRs, 66 within-goal (a small sample). P+S+T ≤ 4 misses no more often (0.0%); a second pre-2qt move finds nothing more, for 286 HTRs instead of 266 and 1,818 routes to 2qt instead of 1,426.

| Rule | Skeletons per DR (median) | Routes to 2qt per DR (median) | HTRs to finish per DR (median) | Within goal | Chance of missing a within-goal finish |
|---|---|---|---|---|---|
| P ≤ 1 | 108 | 1,714 | 288 | 1 in 31 | 0.0% |
| P ≤ 1, step 4 | 104 | 1,426 | 266 | 1 in 30 | 0.0% |
| P ≤ 1, step 4, P+S+T ≤ 3 | 104 | 1,392 | 214 | 1 in 30 | 1.5% |
| P ≤ 1, step 4, P+S+T ≤ 4 | 104 | 1,424 | 264 | 1 in 30 | 0.0% |
| **P ≤ 1, step 4, P+S+T ≤ 5** | **104** | **1,426** | **266** | **1 in 30** | **0.0%** |
| P ≤ 1, step 4, P+S+T ≤ 6 | 104 | 1,426 | 266 | 1 in 30 | 0.0% |
| P ≤ 1, P+S+T ≤ 5, without step 4 | 108 | 1,714 | 288 | 1 in 31 | 0.0% |
| P = 0, step 4, P+S+T ≤ 5 | 99 | 602 | 156 | 1 in 30 | 6.1% |
| P ≤ 2, step 4, P+S+T ≤ 5 | 124 | 1,818 | 286 | 1 in 29 | 0.0% |
| Any P, step 4, P+S+T ≤ 5 | 124 | 2,006 | 308 | 1 in 30 | 0.0% |
| P ≤ 1, step 4, T+N ≤ 4 | 104 | 1,426 | 266 | 1 in 30 | 0.0% |
| P ≤ 1, step 4, S+T+N ≤ 5 | 104 | 1,426 | 266 | 1 in 30 | 0.0% |
| The meta on skeletons with 2 or more spare moves | 38 | 1,081 | 243 | 1 in 29 | 0.0% |
| The meta with P = 0 on skeletons with two more quarter turns | 99 | 859 | 254 | 1 in 31 | 1.5% |
| The meta without skeletons that have a cancelling pair | 104 | 1,234 | 260 | 1 in 31 | 0.0% |
| The meta on skeletons with the DR's own quarter turns only | 22 | 392 | 220 | 1 in 30 | 6.1% |
| P ≤ 1, P+S+T+N ≤ 5, without step 4 (the doc's S+T+N ≤ min(G−L, 5) − P) | 108 | 1,714 | 288 | 1 in 31 | 0.0% |

**2c4** · 1,243 DRs, 1,123 within-goal. P+S+T ≤ 4 misses 0.7% of the time instead of 0.4%; a second pre-2qt move takes it to 0.1%, for 221 HTRs instead of 192 and 1,434 routes to 2qt instead of 1,078.

| Rule | Skeletons per DR (median) | Routes to 2qt per DR (median) | HTRs to finish per DR (median) | Within goal | Chance of missing a within-goal finish |
|---|---|---|---|---|---|
| P ≤ 1 | 78 | 1,242 | 222 | 1 in 26 | 0.4% |
| P ≤ 1, step 4 | 76 | 1,080 | 208 | 1 in 26 | 0.4% |
| P ≤ 1, step 4, P+S+T ≤ 3 | 76 | 980 | 120 | 1 in 24 | 3.5% |
| P ≤ 1, step 4, P+S+T ≤ 4 | 76 | 1,060 | 161 | 1 in 25 | 0.7% |
| **P ≤ 1, step 4, P+S+T ≤ 5** | **76** | **1,078** | **192** | **1 in 25** | **0.4%** |
| P ≤ 1, step 4, P+S+T ≤ 6 | 76 | 1,080 | 207 | 1 in 26 | 0.4% |
| P ≤ 1, P+S+T ≤ 5, without step 4 | 78 | 1,241 | 203 | 1 in 26 | 0.4% |
| P = 0, step 4, P+S+T ≤ 5 | 74 | 464 | 112 | 1 in 25 | 8.5% |
| P ≤ 2, step 4, P+S+T ≤ 5 | 81 | 1,434 | 221 | 1 in 25 | 0.1% |
| Any P, step 4, P+S+T ≤ 5 | 81 | 1,751 | 241 | 1 in 26 | 0.1% |
| P ≤ 1, step 4, T+N ≤ 4 | 76 | 1,080 | 193 | 1 in 25 | 0.8% |
| P ≤ 1, step 4, S+T+N ≤ 5 | 76 | 1,080 | 185 | 1 in 25 | 0.8% |
| The meta on skeletons with 2 or more spare moves | 37 | 836 | 182 | 1 in 25 | 1.2% |
| The meta with P = 0 on skeletons with two more quarter turns | 74 | 739 | 181 | 1 in 25 | 0.7% |
| The meta without skeletons that have a cancelling pair | 65 | 927 | 187 | 1 in 25 | 0.8% |
| The meta on skeletons with the DR's own quarter turns only | 15 | 417 | 163 | 1 in 25 | 2.8% |
| P ≤ 1, P+S+T+N ≤ 5, without step 4 (the doc's S+T+N ≤ min(G−L, 5) − P) | 78 | 1,241 | 185 | 1 in 26 | 1.3% |

**4c4** · 691 DRs, 397 within-goal. P+S+T ≤ 4 misses no more often (0.0%); a second pre-2qt move finds nothing more, for 67 HTRs instead of 60 and 796 routes to 2qt instead of 667.

| Rule | Skeletons per DR (median) | Routes to 2qt per DR (median) | HTRs to finish per DR (median) | Within goal | Chance of missing a within-goal finish |
|---|---|---|---|---|---|
| P ≤ 1 | 58 | 774 | 68 | 1 in 28 | 0.0% |
| P ≤ 1, step 4 | 56 | 667 | 60 | 1 in 28 | 0.0% |
| P ≤ 1, step 4, P+S+T ≤ 3 | 56 | 664 | 58 | 1 in 27 | 1.0% |
| P ≤ 1, step 4, P+S+T ≤ 4 | 56 | 667 | 60 | 1 in 28 | 0.0% |
| **P ≤ 1, step 4, P+S+T ≤ 5** | **56** | **667** | **60** | **1 in 28** | **0.0%** |
| P ≤ 1, step 4, P+S+T ≤ 6 | 56 | 667 | 60 | 1 in 28 | 0.0% |
| P ≤ 1, P+S+T ≤ 5, without step 4 | 58 | 774 | 68 | 1 in 28 | 0.0% |
| P = 0, step 4, P+S+T ≤ 5 | 54 | 314 | 40 | 1 in 29 | 10.6% |
| P ≤ 2, step 4, P+S+T ≤ 5 | 59 | 796 | 67 | 1 in 28 | 0.0% |
| Any P, step 4, P+S+T ≤ 5 | 59 | 850 | 69 | 1 in 28 | 0.0% |
| P ≤ 1, step 4, T+N ≤ 4 | 56 | 667 | 60 | 1 in 28 | 0.3% |
| P ≤ 1, step 4, S+T+N ≤ 5 | 56 | 667 | 60 | 1 in 28 | 0.0% |
| The meta on skeletons with 2 or more spare moves | 14 | 383 | 46 | 1 in 27 | 12.8% |
| The meta with P = 0 on skeletons with two more quarter turns | 54 | 375 | 49 | 1 in 29 | 5.5% |
| The meta without skeletons that have a cancelling pair | 56 | 627 | 59 | 1 in 28 | 0.5% |
| The meta on skeletons with the DR's own quarter turns only | 6 | 106 | 36 | 1 in 29 | 30.7% |
| P ≤ 1, P+S+T+N ≤ 5, without step 4 (the doc's S+T+N ≤ min(G−L, 5) − P) | 58 | 774 | 68 | 1 in 28 | 0.0% |

## Appendix C. Data and method

Every number above comes from an exhaustive search of random DRs, with each HTR's finish taken from an exact table.

- **Sample.** 2,000 uniformly random DR states each with 2, 3 and 4 quarter turns to HTR. 40 of the 2qt states are 0c0 up to a turn of both layers and are dropped, leaving 1,960.
- **Search.** On both sides, every HTR in reach with the DR's quarter turns or two more, up to 6. In reach means the moves to HTR plus the corner moves left after it fit the goal. That's 53,654,751 HTRs, and the premove pass adds 11,378,756. Of those, 31,990,225 are at most G−1 moves away. Every table is counted on these, with its own caps on top.
- **Finish.** The shortest leave-slice finish in half turns from that HTR, from an exact table. An HTR is within goal when its moves plus that finish fit the goal.
- **Bound.** N is read on the HTR's NISS@1qt case from the tables of [*Advanced DR Bounding*](https://docs.google.com/document/d/13F8HonrKJyHjU9EwfiHDRyY4X77vPriYeaVSrh5guq0) as they stand on 9 Dec 2026, reflected slices included. The corner-case-aware N is at most the shortest finish on every HTR state. The comprehensive table's "+2 per reflected slice" is taken only when cs-parity is good for the edges (cs=0 with H edges, cs=1 with DD or VV edges), and for HH corners with fr=1 only for a second reflected slice. Taken every time, it asks for more than the shortest finish on some HTRs: `R2 U2 R2 U2 L2 U'` has HH corners, cs/fr 0/1 and one reflected slice, which would make +7, and `U L2 U2 R2 U2 R2` solves it in +5.
- **Reading a solution.** A solution is cut at its quarter turns into sections. The skeleton of a section is the fewest half turns that do the same to the corners, up to a corner swap of the side axes (`R2 F2 R2`), a slice, and a U2 or D2 next to a quarter turn, which only turns that quarter turn the other way. L is the quarter turns plus those moves, and a section's extra moves are its length minus its skeleton's. P is the extra moves of the sections before 2qt, S of the setup at 2qt, T of the trigger and N of the finish. Two HTRs are on the same skeleton when they are in the same corner case at every quarter turn.
- **Checks of that reading.** On 20,965 skeletons (the first 100 DRs of each sample), L is the length of the shortest corner-only path through the same corner cases at each quarter turn. All 2,898 within-goal solutions of those DRs read as mirror images on normal and inverse. Over the whole sample, all but 10 of the 47,122 within-goal HTRs have their mirror image among the other side's HTRs.
- **Step 4 on a 6qt skeleton.** S+T+N ≥ P, not counting an extra move in the skeleton's middle section, which the inverse also reads as its middle.
- **Premove pass.** On each side, a quarter turn is made first on the other side, and every HTR of what is left is listed on skeletons with one quarter turn fewer than the DR or one more, so the whole skeleton, premove included, has the DR's quarter turns or two more. The premove is made all four ways, on the U or the D layer and in either direction. The same paths reach HTR each time, so a path counts as one HTR with the best of its four finishes. P, S, T and N are read on the left-over skeleton, with the cap, the bound and the goal as in steps 3 and 5. L and the solution's length count the premove. Step 4 is not applied, because only one side of what is left is searched. A left-over skeleton that again ends with its last quarter turn is gone through like any other, with no second premove. A left-over path that is solved at its last quarter turn is left out: with the premove it ends on two U/D quarter turns in a row, which is a solution of the skeleton two quarter turns shorter. A skeleton that starts and ends with a quarter turn gets the pass on both sides. A solution that ends on its last quarter turn is reached twice, in the pass and linearly, and counts as an HTR in each.
- **Pairs.** A pair is a corner and an edge next to each other in the U or D layer with both stickers matching, so there are 0 to 16. A variant's pairs are counted right after its last insertion: on the state just before the quarter turn that closes its last section with extra moves, or just before its last quarter turn when it has no extra moves. A quarter turn of U or D keeps the count, and so does turning D where the variant turns U. Every pair count printed on this page was counted again on the stickers.
- **Section 2: the solver's rules on the sample's HTRs.** Section 2 counts what the solver of the web app and the example solves does with its default options: per skeleton of its list, in its order, the variants it takes to HTR and the shortest within-goal solution among them. The counts are made from the sample's HTRs as they are stored (every HTR in reach on both sides, and the premove pass's), read with the solver's rules, so that another limit can be counted without solving the sample again. They were set against the solver's own run, DR by DR, on every DR of the sample (1,960 2qt, 2,000 3qt and 2,000 4qt). On every one of them the skeletons and their order are the same, and so are the first skeleton with a within-goal solution and the HTRs on skeleton #1, under every limit of section 2. Two things differ. The stored premove pass leaves out a solution that is solved on reaching HTR: it ends with two quarter turns of the U/D layers in a row, so it is a solution of the skeleton two quarter turns shorter, where the linear check has it. The solver counts it on the longer skeleton as well: 875 variants on 472 DRs. And on 3 DRs a stored finish is one move longer than the solver's, which takes the finish up to a turn of both layers. Between them they move one number of section 2's tables: the HTRs on all skeletons for 2c4, 197 here and 198 in the solver's run. The run's own tally was first checked against what the solver prints, its last line and its HTR count, on all 5,960 DRs. A baseline row counts the same on the same skeletons with the bound taken out: every variant with P ≤ 1 that fits the spare moves with step 4's N, and an HTR within the row's cap.
- **Order of step 6.** By moves to HTR, fewest first, over all the DR's skeletons on both sides and the premove pass, whose premove counts as a move. Among HTRs equally far, the ones with the most pairs go first. Ties are taken in random order, and the found-within-10 shares of the change list below are averages over 20 such orders.
- **Routes to 2qt.** Distinct move sequences, on either side, up to the point where the skeleton has 2 quarter turns left, that lead to at least one HTR the table's limits allow. They're counted before any bound, so they don't depend on it.
- **Skeletons of appendix B.** Counted the same way, per side: the skeletons with at least one HTR the table's limits allow, before any bound. They are counted in the linear check only: a skeleton of the premove pass is a skeleton of the DR with its last quarter turn made first.

### Changes from the 24 Nov version

- **Reflected slices count.** The bound is the doc's corner-case-aware table as it stands on 9 Dec 2026, with its +2 for reflected slices. That takes the HTRs to finish per DR from 62 to 37 on 4b2 and from 195 to 121 on 2c3.
- **The bound loses no DR.** The table of 23 Nov asked +5 for RD or FD corners with 1 bad slice and cs/fr 1/1, where +4 is enough, and 3 within-goal DRs of the sample were lost to that. The doc has +4 now.

### Changes from the 19 Nov version

- **P is its own number**, as in the doc. Before, the moves before 2qt were counted inside S.
- **Every solution is read against its own skeleton.** Before, extra moves were counted against the shortest corner path with the same quarter turns and the same NISS@1qt corner case, so a solution on a longer corner route looked like a variant with extra moves, often before 2qt. Now that route is a skeleton of its own, with a longer L and fewer spare moves. More solutions fit P ≤ 1 this way, so, before the premove pass and the cap on the moves to HTR, the meta misses less (4b2 3.9% instead of 8.2%, 2c3 3.3% instead of 6.9%) and has more routes to 2qt to go through (4b2 148 instead of 77, 2c3 578 instead of 169).
- **Step 4 is new.**
- **The order of finishing is new.** HTRs are finished by moves to HTR, fewest first, and the most pairs first among HTRs equally far. Before, the skeletons were gone through shortest first and each skeleton's variants by fewest P+S+T, at most 3 per skeleton in a first pass. On the HTRs the meta finishes now, that order finds a within-goal finish within 10 for 66% of 4b2's within-goal DRs and 54% of 2c3's, and the new one for 74% and 69% (69% and 64% without the pairs).
- **The premove pass is new.** With the cap on the moves to HTR in place, it takes the chance of missing from 7.9% to 2.2% on 4b2 and from 5.0% to 1.8% on 2c3, and the HTRs to finish per DR from 27 to 37 and from 87 to 121 (section 2).
- **The cap on the moves to HTR is new.** HTRs G moves away are left out. It takes the HTRs to finish per DR from 44 to 37 on 4b2 and from 137 to 121 on 2c3, and loses no within-goal DR of the sample (section 2).

### Left out of the meta

- **cs-parity.** Only the comprehensive bound needs it, and checking it during a solve is slow.
