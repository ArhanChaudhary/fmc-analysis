# Pruning the search for a DR solution

You have a DR and a goal: a leave-slice solution in 12 from a 2qt DR, 13 from a 3qt, 14 from a 4qt. You go through corner skeletons and their variants, and nearly every HTR you could finish is a waste of time. This page measures which ones are: what the rule bound of Advanced DR Bounding removes, what a pair count at HTR removes on top of it, what pairs and HTR-equivalent pairs tell you before HTR, in which order to finish what's left, what NISS adds, and when to give up on the DR.

Every HTR in reach of the goal was finished exactly, on normal and on inverse, for about 2,000 uniformly random DRs of each kind (55 million HTRs). The two pair floors are proved in Lean.

November 2026. A date in brackets is a link to that message on the FMC solvers Discord (#fmc-theory or #fmc-discussion).

**This builds on:**

- **Levi Gibson's [DR Bounding](https://docs.google.com/document/d/1q7rig4GEo26GunBMtuagZdGyzyjCGlduH84CHLpGLSA)** ([27 Nov 2024](https://discord.com/channels/1007840975726575667/1007841273111117924/1311464464737898589)) and **Rodney Kinney's [Advanced DR Bounding [Beta]](https://docs.google.com/document/d/13F8HonrKJyHjU9EwfiHDRyY4X77vPriYeaVSrh5guq0)** ([29 Aug 2026](https://discord.com/channels/1007840975726575667/1007841335434285126/1543125354120609832)): corner skeletons and variants, the penalty L + S + T (+N), the NISS@1qt cases, bad slices and parity, and the rules that bound N from below. On the server Levi posts as beef beans; this page says Levi.
- **The doc's *HTR Search Meta***, which is the search this page prunes: "Start by writing down all of the distinct ways to reach 2qt, and explore each one in turn. DR Bounding will prune the search heavily." The goals are the ones of its random-scramble examples: "a leave-E-slice solution in 12 moves for 2qt, 13 for 3qt, and 14 for 4qt".
- **Rodney Kinney's sheet [Adv DR Bounding](https://docs.google.com/spreadsheets/d/1jRvikzLlm3yHlDQmQ0DLyj3Aw6uinL3Oa-U9_U7R5mY)** ([18 Sep 2026](https://discord.com/channels/1007840975726575667/1007841335434285126/1550498925528485992)), tab *Optimals (Advanced)*: the 216 NISS@1qt cases with the rule's value for each (column *Heuristic*). From the doc: "Lorenzo Mauro has computed optimal algorithms for all 216 of the corner/edge combined cases."
- **Rodney Kinney on pseudo-pairs** ([27 Aug 2026](https://discord.com/channels/1007840975726575667/1007841335434285126/1542387618862465055)): "Pseudo-pairs are HTR-equivalent corner-edge pairs that are not true pairs." He uses the ones that go with a corner case to bound the finish. Here true pairs and pseudo-pairs are counted together, as HTR-equivalent pairs, to read how far HTR is.
- **Rodney Kinney's [DRM Subsets](https://docs.google.com/document/d/1AUQVrecEFZyR6okXAyJgtQZA-A0AJmAUevhJZlQMjAs)** ([14 Jun 2025](https://discord.com/channels/1007840975726575667/1007841335434285126/1383615680179601449)): precision, recall, and the score used here to weigh them, "mutual info ≡ p(objective | subset) \* N(subset, objective)".
- **Levi Gibson's sheet [Pairs in DR](https://docs.google.com/spreadsheets/d/1jY9dLAO6CbxF9Eu7BR-kD34KNnIvAVC8uh49aVDBTn8)** ([4 Sep 2023](https://discord.com/channels/1007840975726575667/1007841335434285126/1148330628358623242)) on how much pairs matter in each DR subset, and what Levi said about it ([4 Sep 2023](https://discord.com/channels/1007840975726575667/1007841335434285126/1148362613500162228)): "There are wild departures. HTR for example! In HTR, pairs matter so little compared to other DR states".
- **[*Judging a DR by hand*](../judging-a-dr/)** on this site: the exact optimal leave-slice finish of every DR state, the sorting of the HTR states into the 216 cases, and the Lean cube model the floors are proved on.

**What it adds:**

- **What the rule bound is worth as a filter**: how many HTRs it removes, and that it never removes a within-goal one (section 5).
- **A second floor, read at HTR by counting pairs.** With n moves left for the finish you need 16 − 4n pairs. It's proved in Lean, and together with the rule it leaves a few dozen HTRs per DR (sections 6 and 7).
- **What pairs tell you at 2qt, at 1qt and at HTR**, with and without the rule, and how often a within-goal solution has to split them (section 8).
- **What HTR-equivalent pairs tell you with 2 and 3 quarter turns left**, on normal and on inverse: a floor on the moves to HTR (proved in Lean), the exact table for every subset, which side has the shorter HTR, and what's left of the read once S+T is known (section 9).
- **Which order to finish HTRs in**, against a baseline that counts pairs too, which skeleton to start with, what NISS adds and when to abandon, in precision, recall and mutual info (sections 10 to 13).
- **How often a within-goal solution exists and where it sits**: how many extra moves, which side, how many quarter turns (sections 3 and 4).

**Terms.**

- **Leave-slice solution.** DR moves that solve the corners and the eight U/D edges and leave the E slice as it falls. Lengths are HTM. Finishes that leave the DR group (the M-slice algs of the sheet, 3e insertions) aren't counted.
- **HTR, variant.** Here an HTR is a sequence of DR moves that ends with a quarter turn and lands in HTR, on the normal scramble or on the inverse. Checking it means finishing from there: the solution has (moves to HTR) + (finish) moves.
  - U and D are the same quarter turn for a leave-slice solution (the doc: "we can freely choose between U and D moves in our variants"), and the direction of the last quarter turn is settled while finishing. HTRs that differ only in those choices are counted once.
  - A sequence stops at the first HTR it reaches. Going on from there with more quarter turns is that HTR's finish, not another HTR.
- **Skeleton, L, M.** The skeleton of an HTR is (side, number of quarter turns, NISS@1qt corner case). L is the length of the shortest corner path of that kind. The corner case then needs 0 more moves for H-H, 1 for R-D and F-D, 2 for R-V and F-V, 3 for D-D. **M**, the doc's maximum penalty, is the goal minus both.
- **S+T, extra moves.** Moves to HTR minus L. The part spent before 2qt is given separately where it matters.
- **Level.** All the HTRs with the same S+T, on both sides and in every skeleton: level 0 is the skeletons as they are, level 1 the HTRs one move longer than their own skeleton, and so on. *Level by level* means finishing all of level 0, then level 1, and so on, with the most pairs at HTR first inside a level. *One level deeper* means raising the cap on S+T by one.
- **2qt, 3qt (on a route).** The state with 2 or 3 quarter turns left before HTR. For a 2qt DR's shortest skeletons the 2qt state is the DR itself.
- **Rule bound.** Moves to HTR + the corner case's own moves + the rule's N for the case the HTR lands on. An HTR **passes the rule** if that is at most the goal.
- **Pairs.** True corner-edge pairs in the U and D layers: a corner and an edge of the same layer joined as on a solved cube. 16 when the layers are solved. The count is the same on the inverse of any state (a pair there is a pair here, somewhere else), so there is nothing extra to read on the inverse.
- **HTR-equivalent pairs.** A corner and an edge next to each other in the U or D layer whose two stickers on the shared side face are the same colour or opposite colours. A true pair is one, and so is a pseudo-pair. 16 in HTR. Unlike true pairs, the count is not the same on the inverse.
- **Pair floor.** With n moves left for the finish (goal minus moves to HTR), the HTR needs at least 16 − 4n pairs.
- **Within goal.** The HTR's optimal leave-slice finish fits the goal. A **solvable** DR is one with a leave-slice solution within the goal.
- **Reach, found within N finishes.** The reach of a search is the share of solvable DRs that have a within-goal HTR among the HTRs it generates. *Found within N finishes* is the share of solvable DRs for which one of the first N HTRs it finishes is within goal. The **fixed reach** used for comparing orders is every HTR with S+T ≤ 3 and at most 1 extra move before 2qt, on both sides.
- **The baseline.** The pair floor, shortest HTR first, most pairs first among HTRs of the same length. It counts pairs, so it gets the same floor on pairs at HTR as the meta it's compared with.
- **Precision, recall, mutual info.** For a set of HTRs: the share that are within goal; the share of solvable DRs with a within-goal HTR in the set; and precision times the number of such DRs, as in *DRM Subsets*.
- **Ranker score.** For a count read on each HTR: the chance that a within-goal HTR has a higher count than one that isn't. 0.5 is useless, 1 is perfect.
- **Population.** Uniformly random DR states with 2, 3 or 4 quarter turns (4a2 and 4b2; 0c3, 2c3, 4a3, 4b3; 0c4, 2c4, 4a4, 4b4). The tables write 4c3 for 4a3 and 4b3 together, which swap on the inverse, and 4c4 likewise. Not states as they come up in attempts.

**How to read this.** Section 1 is the whole answer. Section 14 puts it in the order you'd use it, and section 15 walks ten scrambles through it. Sections 3 to 13 are the tables behind each line of section 1, always for 2qt, 3qt and 4qt DRs side by side, each with its own goal.

What each read takes at the table:

| Read | What it takes |
|---|---|
| L, M, S+T | finding the skeleton and the HTR (a search), then arithmetic |
| Rule bound | tracing the NISS@1qt case by colour at 1qt, per the doc |
| Pair floor | counting pairs at HTR, at a glance |
| HTR-equivalent pairs | counting 16 slots by colour at 2qt or 3qt, at a glance on the side you're on; the other side's count is read on the inverse scramble |
| Finishing an HTR | a search |
| 216-case table | **computer only** |

Counts per DR are exact for the DRs in the sample. A share of DRs carries about ±3 points.

| Section | What is in it |
|---|---|
| [1. The short version](#1-the-short-version) | The answer, with the headline numbers. |
| [2. What was asked](#2-what-was-asked) | The eight questions. |
| [3. How often a within-goal solution exists](#3-how-often-a-within-goal-solution-exists) | Base rates by quarter turns and by subset. |
| [4. Where the within-goal solutions are](#4-where-the-within-goal-solutions-are) | By extra moves, by side, before or after 2qt. |
| [5. The rule bound as a filter](#5-the-rule-bound-as-a-filter) | What it removes, what it never removes, how much slack it leaves. |
| [6. The pair floor](#6-the-pair-floor) | The floor, its proof, and why it only bites under a goal. |
| [7. Both floors together](#7-both-floors-together) | The card: chance of a within-goal finish by pairs at HTR and moves left. |
| [8. Pairs along the route](#8-pairs-along-the-route) | Pairs at 2qt, at 1qt and at HTR, with and without the rule, and how often they get split. |
| [9. HTR-equivalent pairs](#9-htr-equivalent-pairs) | The count on normal and on inverse at 2qt and 3qt: a floor, the exact table, which side, and what it adds to S+T. |
| [10. Which order to finish in](#10-which-order-to-finish-in) | Twelve orders, the baseline among them. |
| [11. Skeletons: which first, how far](#11-skeletons-which-first-how-far) | By maximum penalty M, and the mutual info level by level. |
| [12. NISS](#12-niss) | The inverse, and NISS in the middle of a skeleton. |
| [13. When to abandon](#13-when-to-abandon) | Each stop signal: how often it comes up, how often it's wrong. |
| [14. The meta](#14-the-meta) | The steps, and what they cost and find. |
| [15. Examples](#15-examples) | Ten scrambles. |
| [16. The claims, checked](#16-the-claims-checked) | What the doc, Levi and the questions themselves say, against the numbers. |
| [17. What this does not cover](#17-what-this-does-not-cover) | Limits. |
| [Appendix: how it was computed, and what is proved in Lean](#appendix-how-it-was-computed-and-what-is-proved-in-lean) | The sample, the checks, the Lean theorems by name, what changed. |

## 1. The short version

What a search finds. A row is one measure, a column one kind of DR with its goal. The searches go on both sides with at most 1 extra move before 2qt, and every share is among the DRs that have a solution.

| What a search finds | 2qt, goal 12 | 3qt, goal 13 | 4qt, goal 14 |
|---|---:|---:|---:|
| **Solvable DRs it can reach** with S+T ≤ 2 | 54% | 66% | 74% |
| Solvable DRs it can reach with S+T ≤ 3 | 75% | 82% | 86% |
| Solvable DRs it can reach with S+T ≤ 4 | 88% | 92% | 94% |
| **Found within 5 finishes** at S+T ≤ 3: the baseline | 48% | 38% | 29% |
| Found within 5 finishes: both floors, same order | 59% | 52% | 47% |
| Found within 5 finishes: both floors, most pairs first | 65% | 64% | 71% |
| **Found within 10 finishes**: the baseline | 59% | 49% | 40% |
| Found within 10 finishes: both floors, same order | 71% | 68% | 66% |
| Found within 10 finishes: both floors, most pairs first | 73% | 75% | 80% |
| Found within 20 finishes: the baseline | 66% | 61% | 51% |
| Found within 40 finishes: the baseline | 72% | 70% | 63% |
| HTRs to finish on a DR with no solution: the baseline | 31.8 | 58.0 | 65.8 |
| HTRs to finish on a DR with no solution: both floors | 5.0 | 7.3 | 6.8 |

The filters behind it:

| The filters | 2qt, goal 12 | 3qt, goal 13 | 4qt, goal 14 |
|---|---:|---:|---:|
| DRs that have a solution within goal | 53% | 72% | 80% |
| HTRs in reach of the goal, per DR | 3,673 | 8,575 | 15,173 |
| Of those, HTRs that pass the rule bound | 137 | 281 | 478 |
| HTRs that pass the pair floor | 142 | 277 | 381 |
| HTRs that pass the rule bound and the pair floor | 25 | 45 | 61 |
| Share of those that are within goal | 16% | 17% | 20% |
| Within-goal HTRs that fail the rule bound | 0 | 0 | 0 |

- **The rule bound removes 96–97% of the HTRs and never a within-goal one.** None of the 47,122 within-goal HTRs in the sample fails it, and it is a floor on all 663,552 HTR states. The parity half of the rule matters: counting bad slices alone keeps 4.4 to 4.6 times as many.

- **A pair floor at HTR does the same job again.** A side half turn makes at most 4 pairs. So with n moves left for the finish you need at least 16 − 4n pairs at HTR: 16 with none left, 12 with one, 8 with two, 4 with three. That's proved in Lean. On its own it leaves as few HTRs as the rule or fewer, and the two overlap little, which is how thousands of HTRs become a few dozen.

- **The baseline has the pair floor too, and the rule still changes the search.** At S+T ≤ 3 the baseline has 37 / 82 / 127 HTRs to finish per DR and finds a solution within 5 finishes for 48% / 38% / 29% of the solvable DRs (2qt / 3qt / 4qt). Both floors leave 8.2 / 15.9 / 20.5 and find 59% / 52% / 47% in the same order, 65% / 64% / 71% with most pairs first. On a DR with no solution the baseline finishes 32 / 58 / 66 HTRs before it can stop, both floors 5.0 / 7.3 / 6.8.

- **Most pairs first is the order to use past the rule.** With both floors it finds 65% / 64% / 71% within 5 finishes against 59% / 52% / 47% shortest first. With the pair floor alone the same switch gives 38% / 40% / 46% against 48% / 38% / 29%: it helps at 4qt and hurts at 2qt.

- **New: pairs at 2qt are worth acting on once the rule is passed.** Among HTRs of the fixed reach that pass the rule, one whose route had 6–7 pairs at 2qt is within goal 10.9% / 13.0% / 12.4% of the time, against 4.2% / 3.3% / 1.9% with 0–1. Without the rule it's 1.1% / 1.0% / 0.9% against 0.3% / 0.2% / 0.1%. Finishing most pairs at 2qt first then finds 42% / 37% / 39% within 5 finishes, against 39% / 28% / 22% in any order and 7% / 6% / 10% with the same order and no rule. The count itself is no sharper a read than before (ranker score 0.58 / 0.62 / 0.66 without the rule, 0.59 / 0.61 / 0.67 with): the rule has cleared out most of what it couldn't tell apart. Pairs at HTR still do better, 62% / 62% / 68%.

- **New: HTR-equivalent pairs are a good read on how far HTR is, on the side you count them.** With t quarter turns left and k of them, HTR is at least t + (16 − k) / 4 moves away (proved in Lean). Exactly, over all 2qt states: with 12, an HTR within 4 moves exists 17% of the time; with 10, 4%; with 8 or fewer, never. At 2qt the counts on normal and on inverse are unrelated, and each one speaks for its own side: when one side has 4 or more extra, that side has the shorter HTR 57% of the time and the longer one 18%.

- **New: and they are redundant with S+T.** Once an HTR is in reach and passes the rule, the count its route had at 2qt says nothing about whether it's within goal: the ranker score is 0.52 / 0.52 / 0.53, and finishing most HTR-equivalent pairs first finds nothing sooner than any order. The count on the side you're on only depends on the moves from there to HTR. The count on the inverse also feels the finish and scores 0.55 / 0.59 / 0.65, which true pairs do as well or better (0.59 / 0.61 / 0.67). Use HTR-equivalent pairs before the trigger is found, to pick the side and the 2qt states to look at first.

- **Within-goal solutions rarely split pairs.** The finish splits a pair that stood at HTR in 4% / 2% / 1% of them (2qt / 3qt / 4qt), and only with 5 or more moves left. The setup or trigger splits a 2qt pair in 33% / 30% / 23%, against 64% / 63% / 60% for HTRs in general.

- **One extra move before 2qt is worth it, a second mostly isn't.** For 4qt DRs, allowing none caps the reach at 60% (S+T ≤ 3 after 2qt), allowing one gives 92%, two 98%, while the routes to 2qt go from 95 to 498 to 1,318.

- **The inverse is worth about one extra move.** Normal and inverse to S+T ≤ k reach about what normal alone reaches at k + 1. A NISS after the first quarter turn of each shortest route adds 3.0% / 3.3% / 3.5% more at S+T ≤ 2.

- **Skeletons with two more quarter turns can't be skipped.** They hold the only within-goal solutions of 32% of solvable 2qt DRs, 13% of 3qt and 9% of 4qt.

- **Start with the skeleton with the most room.** Among skeletons with the fewest quarter turns of a 3qt DR, one with maximum penalty M = 3 holds a within-goal HTR 20% of the time, with M = 5 48%, with M = 7 73%. Skip M ≤ 1.

- **Abandoning.** If no HTR with S+T ≤ 3 passes the rule on either side, a solution still exists in 3% of 2qt DRs. If you've finished everything that passes both floors through S+T ≤ 3 and found nothing, one still exists 19% / 25% / 19% of the time; through S+T ≤ 4, 8% / 10% / 4%.

- **The hand rule is close to what the 216 cases can give.** Looking every case up in an exact table instead (**computer only**) would leave 15 / 29 / 41 HTRs per DR instead of 23 / 41 / 55.

- **What's left is depth.** The floors only help with HTRs you get to, and a within-goal solution is rarely cheap: skeletons as they are (S+T = 0) hold one for 11% to 15% of solvable DRs.

## 2. What was asked

The search is the usual one from a DR. You go through corner skeletons one at a time, add extra moves to a skeleton's variants up to some point, then move to the next skeleton or give up on the DR. You know the moves to HTR at any point, you can work out the Advanced DR Bounding lower bound for what comes after HTR, and you can count corner-edge pairs on both sides of the scramble, with no finer tracing on the inverse. Long insertions have too many possibilities to try speculatively, so NISS is there to find the solutions with a long insertion near the beginning of the skeleton, and sometimes in the middle.

The baseline is to check variants in order of moves to HTR, on both sides, with no speculative mid-skeleton NISS, preferring variants that form pairs.

1. **What are the best heuristics for pruning that search, and how does the DR Bounding lower bound fit into a better meta than the baseline?** *Answer*: two floors and one order. The rule bound and the pair floor decide what to finish (sections 5 to 7), most pairs first decides the order (section 10), and section 14 puts it together.
2. **How good is each heuristic in precision and recall terms?** The weighing is the mutual info of *DRM Subsets*: how likely a variant is to give a leave-slice solution within the goal, against how many DRs have a within-goal solution starting with that variant's prefix. *Answer*: the tables give precision as the share within goal and recall as the share of solvable DRs covered. The mutual info level by level is in section 11.
3. **Where does NISS belong?** *Answer*: the inverse from the start is worth about one extra move. A NISS after the first quarter turn is cheap and adds a few points. Later ones find less than going a level deeper does (section 12).
4. **When should you abandon a DR that has no solution within the goal?** *Answer*: there is one safe signal and it's rare. After that it's a trade, with the numbers in section 13.
5. **Is forming pairs a poor heuristic?** The suspicion: pairs often have to be broken up after HTR or during the trigger, but forming pairs is a good way of telling apart variants with similar lower bounds. *Answer*: pairs seldom have to be broken up in a within-goal solution, and they tell variants apart well at HTR, weakly before the trigger (section 8).
6. **Shouldn't the baseline have the pair floor too?** It counts pairs, so a fair comparison gives it the same floor on pairs at HTR as the meta that uses the rule bound. *Answer*: yes, and it is the baseline of every table here. The floor takes its list from 192 / 570 / 1,265 HTRs per DR to 37 / 82 / 127, but it hardly changes what it finds early, because it goes shortest first and the floor only bites on long HTRs. The rule on top is what moves found-within-5 (sections 1 and 10).
7. **How useful is the pair count at 2qt once the S+T rule has been passed?** The intuition: much more useful than pairs alone. *Answer*: yes, in what it finds. The chance behind each pair count is 13 / 16 / 21 times higher with the rule, and finishing most pairs at 2qt first finds 42% / 37% / 39% within 5 finishes against 7% / 6% / 10% without it. The count itself separates good HTRs from bad ones no better than before; what changes is the list it has to rank. Pairs at HTR do better still (section 8).
8. **Are HTR-equivalent pairs, counted on normal and on inverse at 2qt and 3qt, a fair signal of a short HTR, or redundant with the S+T threshold?** *Answer*: both. They say how far HTR is on the side you count them, with a floor and an exact table, and which side is shorter. Once you hold an HTR and know its S+T, they add nothing (section 9).

Only 2qt, 3qt and 4qt DRs, with goals of 12, 13 and 14.

## 3. How often a within-goal solution exists

Share of DR states whose optimal leave-slice solution is within the goal (20 million random states, exact lengths).

| DR | Share of all DR states | Goal | Solution within goal − 2 | Within goal − 1 | Within goal | Mean optimal leave-slice |
|---|---:|---:|---:|---:|---:|---:|
| 2qt | 14.3% | 12 | 5.4% | 19.3% | 52.7% | 12.34 |
| 3qt | 28.1% | 13 | 9.5% | 32.7% | 72.0% | 12.88 |
| 4qt | 35.2% | 14 | 11.0% | 39.1% | 80.1% | 13.68 |

The same by subset, in the sample. A row is one subset with its number of bad edges.

| Subset | DRs in the sample | With a solution within goal |
|---|---:|---:|
| 4a2 2e | 172 | 18% |
| 4a2 4e | 193 | 45% |
| 4b2 0e | 47 | 62% |
| 4b2 2e | 719 | 62% |
| 4b2 4e | 818 | 58% |
| 0c3 4e | 49 | 16% |
| 2c3 2e | 231 | 97% |
| 2c3 4e | 537 | 87% |
| 2c3 6e | 241 | 76% |
| 4c3 2e | 374 | 58% |
| 4c3 4e | 450 | 62% |
| 2c4 2e | 293 | 91% |
| 2c4 4e | 599 | 90% |
| 2c4 6e | 314 | 90% |
| 4c4 2e | 296 | 55% |
| 4c4 4e | 376 | 59% |

A solvable DR has few within-goal HTRs: the median is 4 / 7 / 10 over both sides, against thousands in reach.

## 4. Where the within-goal solutions are

**By extra moves and side.** Share of solvable DRs with a within-goal HTR at that S+T or less.

2qt, goal 12:

| S+T at most | Normal only | Normal and inverse | Both, shortest-qt skeletons only |
|---|---:|---:|---:|
| 0 | 6% | 11% | 8% |
| 1 | 20% | 36% | 26% |
| 2 | 35% | 56% | 38% |
| 3 | 58% | 80% | 54% |
| 4 | 78% | 93% | 63% |
| 5 | 90% | 98% | 65% |

3qt, goal 13:

| S+T at most | Normal only | Normal and inverse | Both, shortest-qt skeletons only |
|---|---:|---:|---:|
| 0 | 8% | 14% | 12% |
| 1 | 27% | 43% | 37% |
| 2 | 49% | 68% | 57% |
| 3 | 74% | 87% | 72% |
| 4 | 89% | 95% | 81% |
| 5 | 96% | 99% | 84% |

4qt, goal 14:

| S+T at most | Normal only | Normal and inverse | Both, shortest-qt skeletons only |
|---|---:|---:|---:|
| 0 | 7% | 15% | 12% |
| 1 | 30% | 51% | 44% |
| 2 | 61% | 79% | 69% |
| 3 | 85% | 94% | 83% |
| 4 | 95% | 99% | 89% |
| 5 | 99% | 100% | 90% |

- **You need extra moves.** Skeletons as they are (S+T = 0) cover 11%–15%.
- **The inverse is worth about one extra move.** Both sides at S+T ≤ 2 reach 56% / 68% / 79%, normal alone at 3 reaches 58% / 74% / 85%. Both at 3 reach 80% / 87% / 94%, normal alone at 4 78% / 89% / 95%.
- **Shortest-qt skeletons run out.** The last column stalls at 65% / 84% / 90%. For 32% / 13% / 9% of solvable DRs every within-goal solution has two more quarter turns than the minimum. A further 0.5% / 0.1% / 0.0% need four more and are outside this page.

**Before or after 2qt.** Share of solvable DRs reached on both sides, all skeletons, by where the extra moves may sit. A 2qt DR has no moves before 2qt in its shortest-qt skeletons, so the table is for 3qt and 4qt.

| DR | Extra moves before 2qt | Reached with S+T after 2qt ≤ 2 | With ≤ 3 | With ≤ 4 | Routes to 2qt per DR (at ≤ 3) |
|---|---:|---:|---:|---:|---:|
| 3qt | none | 53% | 67% | 76% | 41 |
| 3qt | at most 1 | 74% | 88% | 94% | 196 |
| 3qt | at most 2 | 81% | 93% | 97% | 493 |
| 4qt | none | 48% | 60% | 68% | 95 |
| 4qt | at most 1 | 82% | 92% | 95% | 498 |
| 4qt | at most 2 | 92% | 98% | 99% | 1,318 |

The first extra move before 2qt buys a lot and the second little, while the routes to 2qt multiply. That's the split of section 2: short insertions early, the longer ones in the setup and the trigger, where the bound tells you which to make.

## 5. The rule bound as a filter

HTRs left per DR on both sides, at any depth, after each filter.

| HTRs left per DR after | 2qt | 3qt | 4qt |
|---|---:|---:|---:|
| Every HTR in reach | 3,673 | 8,575 | 15,173 |
| Bad slices only, no parity (0 / +3, +2 for R-V and F-V / +5) | 601 | 1,271 | 2,213 |
| Rule bound (the Advanced rule) | 137 | 281 | 478 |
| Pair floor alone | 142 | 277 | 381 |
| Rule bound and pair floor | 25 | 45 | 61 |
| Rule bound and exact pair floor | 23 | 41 | 55 |
| 216-case table and exact pair floor (computer only) | 15 | 29 | 41 |

The share of them that are within goal:

| Share within goal among the HTRs left after | 2qt | 3qt | 4qt |
|---|---:|---:|---:|
| Every HTR in reach | 0.1% | 0.1% | 0.1% |
| Bad slices only, no parity (0 / +3, +2 for R-V and F-V / +5) | 0.7% | 0.6% | 0.5% |
| Rule bound (the Advanced rule) | 2.9% | 2.8% | 2.5% |
| Pair floor alone | 2.8% | 2.8% | 3.1% |
| Rule bound and pair floor | 16% | 17% | 20% |
| Rule bound and exact pair floor | 18% | 19% | 21% |
| 216-case table and exact pair floor (computer only) | 26% | 27% | 29% |

- **It never loses a solution.** All 47,122 within-goal HTRs pass the rule, and the rule is a floor on every HTR state (appendix).
- **It's a floor, not an estimate.** Over all HTR states, only 1.7% sit exactly at the rule's value, 8% within 1, 25% within 2. Case by case, the best state of a case sits exactly at the rule's value in 46 of the 216 cases, 1 over in 57 and 2 or more over in 113. An H-H HTR with zero bad slices and good parity can still need 12 moves: `R2 U2 D2 F2 U2 L2 U2 B2 L2 F2 U2 B2 U2 B2` is one.
- **Slack under the goal is rare.** How far the rule bound is under the goal:

| Rule bound against the goal | 2qt: HTRs per DR | 2qt: within goal | 3qt: HTRs per DR | 3qt: within goal | 4qt: HTRs per DR | 4qt: within goal |
|---|---:|---:|---:|---:|---:|---:|
| over the goal | 3,536.9 | 0.0% | 8,294.1 | 0.0% | 14,694.2 | 0.0% |
| equal to the goal | 107.0 | 2.3% | 224.5 | 2.3% | 393.0 | 2.2% |
| 1 under | 23.0 | 3.4% | 45.5 | 3.2% | 70.6 | 2.7% |
| 2 under | 5.2 | 9.1% | 8.6 | 8.9% | 12.3 | 7.2% |
| 3 or more under | 1.4 | 18.5% | 2.1 | 17.1% | 2.4 | 14.2% |

Of the HTRs that pass, 95–97% sit exactly at the goal or 1 under, and that's also where most within-goal HTRs are. An HTR 2 or more under is a better bet, but there are few of them. Ordering by the bound doesn't get you far; you need another read.

- **Bad slices.** Of the HTRs that pass the rule, 94% / 95% / 97% have zero bad slices. At these goals a bad slice almost always means the HTR is out. The one-bad-slice HTRs that do pass are within goal more often (6.5% against 2.6% at 3qt).

## 6. The pair floor

U and D moves never change the number of pairs in the U and D layers: each layer turns as a whole. A side half turn carries four corner-edge slots as a whole and splits four, so it changes the count by at most 4. A leave-slice finish ends with all 16 pairs. So:

| Moves left for the finish | Pairs needed at HTR |
|---:|---:|
| 0 | 16 |
| 1 | 12 |
| 2 | 8 |
| 3 | 4 |
| 4 or more | any |

- **Proved in Lean.** `pair_floor`: if a sequence of DR moves solves the corners and the U/D edges of a state with p pairs, it has at least (16 − p) / 4 side half turns. It holds for any DR state, not only at HTR, and for full finishes too. The proof is on the cube model the exact table of DR finishes is certified on, and uses no computation outside the kernel. The floor is reached at every step: `R2` (12 pairs), `R2 L2` (8), `R2 L2 F2` (4), `R2 L2 F2 B2` (0).
- **Two refinements at HTR** (exact over all 663,552 HTR states, not in Lean): 10 pairs need 3 moves, not 2 (`R2 U2 R2`), and 2 pairs need 5, not 4 (`R2 U2 R2 F2 B2`). The tables call the floor with these two the exact pair floor. From section 8 on, the pair floor is the exact one: the two refinements are as easy to remember as the floor.
- **Pairs aren't an estimate either.** Over all HTR states the pair count hardly moves the finish, which is what Levi said in 2023:

| Pairs at HTR | HTR states | Shortest finish of any of them | Mean finish | Longest finish |
|---|---:|---:|---:|---:|
| 0 | 32,352 | 4 | 8.8 | 12 |
| 2 | 167,424 | 5 | 8.7 | 12 |
| 4 | 282,240 | 3 | 8.7 | 12 |
| 6 | 144,384 | 3 | 8.5 | 12 |
| 8 | 26,688 | 2 | 8.4 | 12 |
| 10 | 7,680 | 3 | 7.0 | 9 |
| 12 | 2,688 | 1 | 7.5 | 10 |
| 16 | 96 | 0 | 5.2 | 10 |

`U2 R2 L2 U2 R2 L2 F2 R2 L2 B2` has all 16 pairs and needs 10 moves. The floor only bites because the goal leaves so few moves.

## 7. Both floors together

Neither floor knows what the other knows: the rule reads the NISS@1qt case, the pairs read how close the layers are.

The card: of the HTRs that pass the rule, the share that are within goal, by pairs at HTR and moves left (1,785,650 HTRs, 2qt to 4qt pooled). × fails the pair floor, · has under 150 HTRs.

| Moves left for the finish | 0 pairs | 2 pairs | 4 pairs | 6 pairs | 8 pairs | 10 pairs | 12 pairs | 16 pairs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | × | × | × | × | × | × | × | 50% |
| 1 | × | × | × | × | × | × | 49% | 50% |
| 2 | × | × | × | × | 15% | × | 51% | 55% |
| 3 | × | × | 3% | 5% | 24% | 48% | 51% | 38% |
| 4 | 2% | × | 5% | 12% | 25% | 26% | 50% | · |
| 5 | 3% | 2% | 7% | 11% | 10% | 15% | 18% | · |
| 6 | 7% | 13% | 15% | 16% | 19% | · | · | · |

- **At the floor with 0 or 1 move left, it's close to a coin flip:** 50% for 16 pairs with nothing left, 49% for 12 with 1.
- **At the floor with 2 or more moves left, it's a long shot:** 15% for 8 pairs with 2 left, 3% and 5% for 4 and 6 pairs with 3 left.
- **A step above the floor is the good bet:** 12 pairs with 2 or 3 left (51%, 51%), 8 pairs with 3 or 4 left (24%, 25%).

## 8. Pairs along the route

How well the pair count ranks the HTRs that pass the rule, at any depth (the ranker score of the terms).

| DR | Pairs at 2qt | Pairs at 1qt | Pairs at HTR |
|---|---:|---:|---:|
| 2qt | 0.64 | 0.76 | 0.88 |
| 3qt | 0.69 | 0.81 | 0.90 |
| 4qt | 0.74 | 0.85 | 0.92 |

Share within goal of the HTRs that pass the rule, by pairs at 2qt:

| Pairs at 2qt | 2qt | 3qt | 4qt |
|---|---:|---:|---:|
| 0–1 | 1.7% | 1.2% | 0.8% |
| 2–3 | 2.7% | 2.3% | 1.9% |
| 4–5 | 4.4% | 4.6% | 4.1% |
| 6–7 | 9.5% | 10.6% | 10.8% |
| 8 or more | 25.8% | 32.4% | 35.6% |

The same by pairs at HTR:

| Pairs at HTR | 2qt | 3qt | 4qt |
|---|---:|---:|---:|
| 0 | 0.1% | 0.0% | 0.0% |
| 2 | 0.4% | 0.3% | 0.1% |
| 4 | 1.2% | 0.8% | 0.5% |
| 6 | 3.0% | 2.6% | 1.8% |
| 8 | 2.9% | 2.4% | 1.9% |
| 10 | 13.0% | 10.8% | 8.8% |
| 12 or 16 | 48.7% | 50.7% | 49.4% |

**Pairs at 2qt, with and without the rule.** Now inside the fixed reach, where the comparison with a search without the rule makes sense. Share within goal by pairs at 2qt, among all HTRs of the reach and among those that pass the rule. · is under 150 HTRs.

| Pairs at 2qt | 2qt: no rule | 2qt: rule passed | 3qt: no rule | 3qt: rule passed | 4qt: no rule | 4qt: rule passed |
|---|---:|---:|---:|---:|---:|---:|
| 0–1 | 0.3% | 4.2% | 0.2% | 3.3% | 0.1% | 1.9% |
| 2–3 | 0.5% | 6.1% | 0.3% | 4.7% | 0.2% | 3.6% |
| 4–5 | 0.7% | 8.9% | 0.5% | 7.6% | 0.3% | 6.6% |
| 6–7 | 1.1% | 10.9% | 1.0% | 13.0% | 0.9% | 12.4% |
| 8 or more | 2.1% | · | 2.3% | 24.1% | 2.8% | 25.4% |
| **Ranker score** | 0.58 | 0.59 | 0.62 | 0.61 | 0.66 | 0.67 |
| Ranker score inside one DR | 0.54 | 0.55 | 0.57 | 0.59 | 0.64 | 0.65 |

The rule multiplies the chance in every row, 13 / 16 / 21 times over all rows (2qt / 3qt / 4qt). It doesn't make the count a better ranker: 6–7 pairs against 0–1 is 3.2 / 4.8 / 8.7 to 1 without the rule and 2.6 / 4.0 / 6.5 to 1 with it. The second ranker row compares HTRs of the same DR only, which is the choice a solver has.

The same HTRs, rule passed, by how many extra moves follow 2qt. 4qt DRs:

| S+T after 2qt | 0–1 pairs at 2qt | 2–3 pairs at 2qt | 4–5 pairs at 2qt | 6–7 pairs at 2qt | 8 or more pairs at 2qt | Ranker score |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 2% | 5% | 7% | 15% | 34% | 0.68 |
| 1 | 2% | 4% | 7% | 15% | 22% | 0.68 |
| 2 | 2% | 3% | 6% | 9% | 19% | 0.65 |
| 3 | 2% | 3% | 5% | 7% | · | 0.63 |

3qt DRs:

| S+T after 2qt | 0–1 pairs at 2qt | 2–3 pairs at 2qt | 4–5 pairs at 2qt | 6–7 pairs at 2qt | 8 or more pairs at 2qt | Ranker score |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 4% | 7% | 9% | 18% | · | 0.63 |
| 1 | 4% | 5% | 9% | 15% | · | 0.61 |
| 2 | 3% | 4% | 7% | 11% | 14% | 0.62 |
| 3 | 3% | 4% | 6% | 9% | · | 0.57 |

As an order of finishing, inside the fixed reach:

| Order of finishing | 2qt: found within 5 | 2qt: within 10 | 3qt: found within 5 | 3qt: within 10 | 4qt: found within 5 | 4qt: within 10 |
|---|---:|---:|---:|---:|---:|---:|
| No rule, any order | 5% | 10% | 3% | 7% | 2% | 3% |
| No rule, most pairs at 2qt first | 7% | 11% | 6% | 10% | 10% | 14% |
| Rule passed, any order | 39% | 59% | 28% | 47% | 22% | 37% |
| Rule passed, most pairs at 2qt first | 42% | 61% | 37% | 54% | 39% | 54% |
| Rule passed, most pairs at HTR first | 62% | 72% | 62% | 72% | 68% | 76% |
| Both floors, any order | 54% | 70% | 48% | 68% | 50% | 69% |
| Both floors, most pairs at 2qt first | 56% | 70% | 53% | 70% | 57% | 72% |
| Both floors, most pairs at HTR first | 65% | 73% | 64% | 75% | 71% | 80% |

And on the routes to 2qt of the fixed reach, 4qt DRs. A route holds a within-goal HTR if one of its HTRs in reach is within goal.

| Pairs at 2qt | Routes to 2qt per DR | Hold a within-goal HTR | Have an HTR that passes the rule | Hold a within-goal HTR, of those |
|---|---:|---:|---:|---:|
| 0–1 | 143.3 | 0.3% | 9% | 3% |
| 2–3 | 206.2 | 0.4% | 7% | 6% |
| 4–5 | 73.1 | 0.9% | 8% | 11% |
| 6–7 | 11.2 | 2.2% | 11% | 20% |
| 8 or more | 1.0 | 7.4% | 20% | 37% |

How often pairs get split, among within-goal HTRs:

| Among within-goal HTRs | 2qt | 3qt | 4qt |
|---|---:|---:|---:|
| Pairs at 2qt (mean) | 3.1 | 3.7 | 4.3 |
| Of those, still together at HTR (mean) | 2.7 | 3.3 | 4.0 |
| Setup or trigger splits at least one 2qt pair | 33% | 30% | 23% |
| Same, among all HTRs that pass the rule | 64% | 63% | 60% |
| Pairs at HTR (mean) | 10.6 | 11.2 | 11.9 |
| Every optimal finish splits a pair that stood at HTR | 3.9% | 2.4% | 1.0% |

Share of within-goal HTRs whose every optimal finish splits a pair that stood at HTR, by finish length:

| Finish length | 2qt | 3qt | 4qt |
|---|---:|---:|---:|
| 3 moves | 0% | 0% | 0% |
| 4 moves | 1% | 1% | 2% |
| 5 moves | 24% | 22% | 24% |
| 6 moves | 50% | 54% | 51% |
| 7 moves | 78% | 84% | 74% |

- **Forming pairs on the way to 2qt says little about the HTRs behind it.** Past the rule, an HTR whose route had 6–7 pairs at 2qt is within goal 9.5% / 10.6% / 10.8% of the time against 1.7% / 1.2% / 0.8% with 0–1, and few routes have that many.
- **Once the rule is passed the same pair count is a bigger bet, not a sharper one.** Every row of the table is higher with the rule and the ranker score is about the same.
- **As an order it pays once the rule is passed.** Past the rule, most pairs at 2qt first finds 42% / 37% / 39% within 5 finishes against 39% / 28% / 22% in any order. Without the rule it's 7% / 6% / 10% against 5% / 3% / 2%: the list is too long for any order by pairs at 2qt to matter. Most pairs at HTR first still finds more, 62% / 62% / 68%. A 2qt DR's shortest skeletons all start from the same 2qt state, the DR itself, so there the count only tells skeletons with two more quarter turns apart.
- **The count at 2qt fades with the moves that follow.** Its ranker score among HTRs with nothing extra after 2qt is 0.63 / 0.63 / 0.68, and with 3 extra moves 0.54 / 0.57 / 0.63.
- **Routes with many pairs are rare.** Of the routes to 2qt of the fixed reach, 2.2% / 2.5% / 2.8% have 6 or more pairs.
- **The suspicion of section 2, checked.** Pairs seldom need to be broken after HTR: not at all in finishes of up to 3 moves, and those are 86% of the within-goal HTRs at 3qt. During the setup and trigger a 2qt pair is split in 33% / 30% / 23% of within-goal solutions, against 64% / 63% / 60% of HTRs at large. So a split pair is a mild warning, not a need.
- **Where pairs do separate variants with similar bounds is at HTR.** With the same moves left and the same rule bound, the pair count is what tells the HTRs apart: that's the card of section 7.

## 9. HTR-equivalent pairs

A corner and an edge next to each other in the U or D layer are an HTR-equivalent pair when their two stickers on the shared side face are the same colour or opposite colours. A true pair is one. The others are pseudo-pairs. Count the 16 slots: 16 means every slot looks paired once opposite colours are taken as the same, which is what an HTR looks like.

The same count another way: a slot counts when its corner and its edge are both in their own half-turn orbit (the corner in its tetrad, the edge in its slice) or both out of it.

**The floor.** U and D moves never change the count, a side half turn changes it by at most 4, and an HTR has all 16. So with t quarter turns left on a route and k HTR-equivalent pairs, HTR is at least t + (16 − k) / 4 moves away. With 2 quarter turns left:

| HTR-equivalent pairs at 2qt | Moves to HTR, at least |
|---:|---:|
| 16 | 2 |
| 12 | 3 |
| 8 or 10 | 4 |
| 4 or 6 | 5 |
| 0 | 6 |

- **Proved in Lean** (`htr_pair_floor`, `htr_pair_floor_length`), the same way as the pair floor of section 6.
- **Reached at every step:** `U R2 U` has 12, `U R2 L2 U` 8, `U R2 F2 B2 U` 4 and `U R2 L2 F2 B2 U` 0. Among 4a2 and 4b2 states it is exact at 12, 10 and 4 and one move short at 8 and 6 (next table): `U R2 L2 U` isn't a 4a2 or a 4b2.
- **16 isn't only HTR.** A 0c3 with no bad edges has all 16 and is three quarter turns away.
- **On the inverse it's another number.** The state `U' B2 F2 R2 U'` has 4 and its inverse has 12. Over the 4a2 and 4b2 states with 2 quarter turns left in the sample the two counts differ for 72–73% of them and are unrelated (correlation 0.00). With 3 quarter turns left they go together a little (correlation +0.40 to +0.42).

**The exact table.** The count and the fewest moves to HTR are both the same on every state of a class (an HTR state followed by the same moves), and the 29,400 classes are of equal size. One state per class gives the table over all DR states. States with 2 quarter turns left (4a2 and 4b2, 14.3% of all DR states):

| HTR-equivalent pairs | Share of states | Shortest HTR | Mean moves to HTR | HTR within 3 moves | HTR within 4 moves | HTR within 5 moves | HTR within 6 moves |
|---|---:|---:|---:|---:|---:|---:|---:|
| 4 | 8.8% | 5 | 7.8 | – | – | 4% | 20% |
| 6 | 21.3% | 6 | 7.4 | – | – | – | 18% |
| 8 | 39.7% | 5 | 7.4 | – | – | 5% | 28% |
| 10 | 21.3% | 4 | 6.8 | – | 4% | 21% | 46% |
| 12 | 8.8% | 3 | 6.5 | 4% | 17% | 30% | 46% |

States with 3 quarter turns left (28.1% of all DR states):

| HTR-equivalent pairs | Share of states | Shortest HTR | Mean moves to HTR | HTR within 5 moves | HTR within 6 moves | HTR within 7 moves | HTR within 8 moves |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2 | 0.8% | 8 | 8.0 | – | – | – | 100% |
| 4 | 9.5% | 7 | 8.8 | – | – | 14% | 37% |
| 6 | 20.9% | 6 | 8.2 | – | 2% | 22% | 63% |
| 8 | 37.4% | 6 | 8.4 | – | 5% | 26% | 54% |
| 10 | 20.9% | 5 | 7.5 | 4% | 24% | 54% | 76% |
| 12 | 9.5% | 5 | 8.1 | 8% | 16% | 39% | 54% |
| 14 | 0.8% | 6 | 6.0 | – | 100% | 100% | 100% |

Mean moves to HTR by subset and count, 2qt:

| Subset | Share of states | 4 pairs | 6 pairs | 8 pairs | 10 pairs | 12 pairs |
|---|---:|---:|---:|---:|---:|---:|
| 4b2 2e | 37% | 6.5 | 6.8 | 6.4 | 5.6 | 4.5 |
| 4b2 4e | 41% | 8.2 | 7.4 | 7.6 | 7.2 | 6.8 |
| 4b2 0e | 2% | – | – | 7.5 | – | – |
| 4a2 4e | 10% | 7.8 | – | 8.1 | – | 7.8 |
| 4a2 2e | 9% | 11.0 | 9.5 | 9.2 | 9.5 | 11.0 |

3qt:

| Subset | Share of states | 4 pairs | 6 pairs | 8 pairs | 10 pairs | 12 pairs |
|---|---:|---:|---:|---:|---:|---:|
| 2c3 2e | 12% | – | – | 6.8 | 6.5 | 6.4 |
| 2c3 4e | 28% | 7.8 | 7.8 | 7.3 | 7.0 | 6.8 |
| 2c3 6e | 12% | 8.1 | 7.7 | 8.6 | – | – |
| 4c3 2e | 19% | 9.0 | 9.0 | 8.6 | 8.5 | 8.6 |
| 4c3 4e | 21% | 9.4 | 9.3 | 9.1 | 9.2 | 8.8 |
| 0c3 4e | 3% | – | – | 11.6 | – | – |

- **12 at 2qt is the read.** An HTR within 4 moves needs 10 or 12, and a 3-move HTR needs 12. Over all 2qt states an HTR within 4 moves is there 17% of the time with 12 and 4% with 10. In a 4b2 2e it's 50% with 12 and 8% with 10.
- **The subset comes first.** A 4b2 4e with 12 is still further from HTR on average (6.8 moves) than a 4b2 2e with 8 (6.4). Inside 4b2 2e the mean goes from 6.8 with 6 to 4.5 with 12, inside 4b2 4e from 8.2 with 4 to 6.8 with 12. In 4a2 the count says little.
- **At 3qt it's the same shape, flatter.** An HTR within 5 moves needs 10 or 12, and it's there 8% of the time with 12 and 4% with 10.

**Which side.** States with 2 quarter turns left in the sample (2qt, 3qt and 4qt DRs pooled, routes with at most 1 extra move so far), by how the count on the state and on its inverse compare:

| HTR-equivalent pairs | Share of states | HTR is shorter on normal | Same length | Shorter on inverse | Moves saved on normal (mean) |
|---|---:|---:|---:|---:|---:|
| 8 more on inverse | 0.8% | 14% | 19% | 67% | -1.2 |
| 6 more on inverse | 3.9% | 20% | 23% | 57% | -0.8 |
| 4 more on inverse | 11.4% | 23% | 29% | 48% | -0.5 |
| 2 more on inverse | 20.1% | 30% | 31% | 39% | -0.2 |
| the same on both | 27.5% | 39% | 37% | 25% | +0.2 |
| 2 more on normal | 20.1% | 51% | 29% | 20% | +0.5 |
| 4 more on normal | 11.4% | 59% | 25% | 16% | +0.9 |
| 6 more on normal | 4.0% | 67% | 19% | 14% | +1.3 |
| 8 more on normal | 0.8% | 79% | 14% | 8% | +1.9 |

With 3 quarter turns left:

| HTR-equivalent pairs | Share of states | HTR is shorter on normal | Same length | Shorter on inverse | Moves saved on normal (mean) |
|---|---:|---:|---:|---:|---:|
| 8 more on inverse | 0.1% | 9% | 25% | 66% | -0.9 |
| 6 more on inverse | 1.7% | 13% | 30% | 57% | -0.7 |
| 4 more on inverse | 8.9% | 24% | 32% | 44% | -0.3 |
| 2 more on inverse | 22.4% | 33% | 32% | 35% | -0.1 |
| the same on both | 33.4% | 32% | 44% | 24% | +0.1 |
| 2 more on normal | 22.5% | 41% | 32% | 26% | +0.3 |
| 4 more on normal | 9.0% | 52% | 31% | 18% | +0.6 |
| 6 more on normal | 1.8% | 58% | 29% | 14% | +0.8 |
| 8 more on normal | 0.1% | 77% | 15% | 7% | +1.3 |

- **Each count speaks for its own side.** As a ranker of the 2qt states with an HTR within 4 moves on normal, the count on normal scores 0.94, the count on the inverse 0.50, true pairs 0.66. For an HTR within 4 moves on the inverse it's the count on the inverse that scores 0.92.
- **Go to the side with more.** With 4 or more extra on one side, that side has the shorter HTR 57% of the time and the longer one 18% at 2qt, 50% and 19% at 3qt. A gap of 2 is a weak hint.
- **For the DR itself** (a 2qt DR is its own 2qt state, a 3qt DR its own 3qt state): when the two counts differ, the first within-goal solution, the one with the least S+T, is on the side with more for 60% of the solvable 2qt DRs and on the other side for 29%; for 3qt DRs 48% and 34%. A short HTR isn't yet a solution.

**Against the goal.** HTRs of the fixed reach, by the count their route had at 2qt. 4qt DRs:

| HTR-equivalent pairs at 2qt | In reach: share of HTRs | In reach: within goal | Rule passed: share of HTRs | Rule passed: within goal | Rule passed, counted on the inverse: share of HTRs | Rule passed, counted on the inverse: within goal |
|---|---:|---:|---:|---:|---:|---:|
| 4 | 4% | 0.2% | 4% | 3.8% | 10% | 1.8% |
| 6 | 10% | 0.1% | 8% | 3.2% | 20% | 2.2% |
| 8 | 31% | 0.2% | 29% | 3.5% | 41% | 3.0% |
| 10 | 31% | 0.2% | 34% | 4.2% | 19% | 6.0% |
| 12 | 23% | 0.2% | 24% | 4.4% | 10% | 9.0% |
| **Ranker score** | – | 0.55 | – | 0.53 | – | 0.65 |

Ranker scores of each read at 2qt, among the HTRs of the fixed reach that pass the rule:

| Read at 2qt | 2qt | 3qt | 4qt |
|---|---:|---:|---:|
| True pairs | 0.59 | 0.61 | 0.67 |
| HTR-equivalent pairs | 0.52 | 0.52 | 0.53 |
| HTR-equivalent pairs on the inverse | 0.55 | 0.59 | 0.65 |
| True pairs, then the inverse count among equals | 0.59 | 0.62 | 0.68 |
| Fewer moves from 2qt to HTR | 0.56 | 0.57 | 0.57 |
| Pairs at HTR, for comparison | 0.75 | 0.78 | 0.83 |

As an order of finishing:

| Order of finishing | 2qt: found within 5 | 2qt: within 10 | 3qt: found within 5 | 3qt: within 10 | 4qt: found within 5 | 4qt: within 10 |
|---|---:|---:|---:|---:|---:|---:|
| Rule passed, any order | 39% | 59% | 28% | 47% | 22% | 37% |
| Rule passed, most HTR-equivalent pairs at 2qt first | 38% | 59% | 25% | 44% | 21% | 37% |
| Rule passed, most true pairs at 2qt first | 42% | 61% | 37% | 54% | 39% | 54% |
| Rule passed, most pairs at HTR first | 62% | 72% | 62% | 72% | 68% | 76% |

- **Redundant with S+T.** An HTR in reach already has a short route. Among those, the count at 2qt doesn't separate the ones that finish: 0.52 / 0.52 / 0.53 as a ranker, and finishing most HTR-equivalent pairs first is no better than any order.
- **Why: the count on your side can't see the finish.** What an HTR state does first never changes the count (`hpairs_after_htr`, in Lean). So the count at 2qt is the same whichever HTR state the route lands on. It depends on the moves from 2qt to HTR and on nothing else.
- **The inverse count can see it, like a pair count.** The inverse of the 2qt state is the rest of the solution played backwards from solved, trigger and finish, and each side half turn in it costs at most 4. So the count on the inverse goes down with a long finish: it scores 0.55 / 0.59 / 0.65. True pairs at 2qt read the same thing and score 0.59 / 0.61 / 0.67, and a state never has fewer HTR-equivalent pairs than true pairs, so the pair count is the tighter of the two. Taking the inverse count among HTRs with the same pairs at 2qt gives 0.59 / 0.62 / 0.68.
- **Its use is before the trigger.** At 2qt you don't know S+T yet. The count says which states can have a short trigger at all, and on which side, and that's where the HTRs in reach come from.

The 4a2 and 4b2 states one quarter turn into the shortest skeletons of a 3qt DR (at most 1 extra move so far, both sides):

| HTR-equivalent pairs | States per DR | Mean moves to HTR | Have an HTR in reach | Have one that passes the rule | Hold a within-goal HTR |
|---|---:|---:|---:|---:|---:|
| 4 | 8.2 | 7.9 | 30% | 7.2% | 0.91% |
| 6 | 20.3 | 7.5 | 36% | 6.2% | 0.56% |
| 8 | 34.8 | 7.4 | 42% | 9.8% | 1.12% |
| 10 | 19.6 | 6.8 | 52% | 15.6% | 1.89% |
| 12 | 8.7 | 6.9 | 55% | 20.1% | 2.90% |

Two quarter turns into the shortest skeletons of a 4qt DR:

| HTR-equivalent pairs | States per DR | Mean moves to HTR | Have an HTR in reach | Have one that passes the rule | Hold a within-goal HTR |
|---|---:|---:|---:|---:|---:|
| 4 | 52.7 | 7.7 | 14% | 1.5% | 0.12% |
| 6 | 138.8 | 7.1 | 22% | 1.9% | 0.10% |
| 8 | 231.8 | 7.1 | 27% | 3.2% | 0.21% |
| 10 | 143.5 | 6.3 | 44% | 6.3% | 0.46% |
| 12 | 55.2 | 6.3 | 49% | 8.9% | 0.89% |

Looking only at the 2qt states with enough of them:

| Keep the 2qt states with at least | 3qt: states per DR | 3qt: HTRs in reach per DR | 3qt: solvable DRs still reached | 4qt: states per DR | 4qt: HTRs in reach per DR | 4qt: solvable DRs still reached |
|---|---:|---:|---:|---:|---:|---:|
| any number | 91.6 | 344 | 70% | 622.0 | 848 | 77% |
| 6 HTR-equivalent pairs | 83.4 | 301 | 68% | 569.3 | 796 | 76% |
| 8 HTR-equivalent pairs | 63.1 | 268 | 61% | 430.5 | 700 | 72% |
| 10 HTR-equivalent pairs | 28.3 | 131 | 41% | 198.8 | 406 | 57% |
| 12 HTR-equivalent pairs | 8.7 | 74 | 20% | 55.3 | 175 | 31% |

- **It's an order, not a filter.** A state with 12 holds 2.5 / 3.0 times as many HTRs in reach as a state with 8 or fewer (3qt / 4qt), but every cut loses solutions, which the two floors of sections 5 and 6 never do. Start with the 2qt states that have 12, on the side that has more.
- **Knowing the trigger beats it.** As a ranker of the 2qt states that hold a within-goal HTR in reach, the count scores 0.61 / 0.63 / 0.69, true pairs 0.57 / 0.62 / 0.68, and the fewest moves to HTR from the state, which is what you know once you've found the trigger, 0.73 / 0.77 / 0.76.

## 10. Which order to finish in

Fix what's in reach: S+T ≤ 3, at most 1 extra move before 2qt, both sides, all skeletons. A row is one order. The first two columns say how many HTRs it has to finish, the others the chance of having found a within-goal solution after so many finishes, among DRs that have one.

2qt (the reach is 75%):

| Order | HTRs to finish per DR | Same, on a DR with no solution | Found within 3 finishes | Within 5 | Within 10 | Within 20 | Within 40 |
|---|---:|---:|---:|---:|---:|---:|---:|
| No floors, shortest HTR first, ties at random | 192 | 199 | 37% | 44% | 53% | 60% | 66% |
| No floors, shortest first, most pairs among equals | 192 | 199 | 41% | 48% | 58% | 64% | 70% |
| **Pair floor, shortest first, most pairs among equals (the baseline)** | 37.3 | 31.8 | 41% | 48% | 59% | 66% | 72% |
| Pair floor, look at all, then most pairs first | 37.3 | 31.8 | 30% | 38% | 53% | 67% | 74% |
| Rule bound, shortest first, most pairs among equals | 15.0 | 11.3 | 48% | 57% | 70% | 74% | 75% |
| Rule bound, look at all, then most pairs first | 15.0 | 11.3 | 50% | 62% | 72% | 75% | 75% |
| Both floors, in random order | 8.2 | 5.0 | 40% | 54% | 70% | 75% | 75% |
| Both floors, shortest first, most pairs among equals | 8.2 | 5.0 | 49% | 59% | 71% | 75% | 75% |
| Both floors, level by level, most pairs first inside a level | 8.2 | 5.0 | 49% | 62% | 73% | 75% | 75% |
| Both floors, skeleton by skeleton (largest M first) | 8.2 | 5.0 | 46% | 59% | 70% | 75% | 75% |
| Both floors, 12+ pairs on sight, the rest level by level | 8.2 | 5.0 | 51% | 63% | 73% | 75% | 75% |
| **Both floors, look at all, then most pairs first** | 8.2 | 5.0 | 54% | 65% | 73% | 75% | 75% |

3qt (the reach is 82%):

| Order | HTRs to finish per DR | Same, on a DR with no solution | Found within 3 finishes | Within 5 | Within 10 | Within 20 | Within 40 |
|---|---:|---:|---:|---:|---:|---:|---:|
| No floors, shortest HTR first, ties at random | 570 | 676 | 26% | 33% | 42% | 52% | 61% |
| No floors, shortest first, most pairs among equals | 570 | 676 | 31% | 38% | 49% | 59% | 68% |
| **Pair floor, shortest first, most pairs among equals (the baseline)** | 82.4 | 58.0 | 31% | 38% | 49% | 61% | 70% |
| Pair floor, look at all, then most pairs first | 82.4 | 58.0 | 33% | 40% | 52% | 63% | 74% |
| Rule bound, shortest first, most pairs among equals | 35.8 | 27.4 | 39% | 49% | 64% | 76% | 81% |
| Rule bound, look at all, then most pairs first | 35.8 | 27.4 | 53% | 62% | 72% | 79% | 82% |
| Both floors, in random order | 15.9 | 7.3 | 34% | 48% | 68% | 79% | 82% |
| Both floors, shortest first, most pairs among equals | 15.9 | 7.3 | 40% | 52% | 68% | 79% | 82% |
| Both floors, level by level, most pairs first inside a level | 15.9 | 7.3 | 40% | 52% | 68% | 79% | 82% |
| Both floors, skeleton by skeleton (largest M first) | 15.9 | 7.3 | 35% | 47% | 65% | 79% | 82% |
| Both floors, 12+ pairs on sight, the rest level by level | 15.9 | 7.3 | 51% | 60% | 73% | 80% | 82% |
| **Both floors, look at all, then most pairs first** | 15.9 | 7.3 | 56% | 64% | 75% | 81% | 82% |

4qt (the reach is 86%):

| Order | HTRs to finish per DR | Same, on a DR with no solution | Found within 3 finishes | Within 5 | Within 10 | Within 20 | Within 40 |
|---|---:|---:|---:|---:|---:|---:|---:|
| No floors, shortest HTR first, ties at random | 1,265 | 1,546 | 18% | 24% | 33% | 42% | 52% |
| No floors, shortest first, most pairs among equals | 1,265 | 1,546 | 22% | 29% | 39% | 49% | 60% |
| **Pair floor, shortest first, most pairs among equals (the baseline)** | 127 | 65.8 | 22% | 29% | 40% | 51% | 63% |
| Pair floor, look at all, then most pairs first | 127 | 65.8 | 38% | 46% | 57% | 67% | 77% |
| Rule bound, shortest first, most pairs among equals | 61.5 | 45.6 | 31% | 42% | 59% | 74% | 83% |
| Rule bound, look at all, then most pairs first | 61.5 | 45.6 | 60% | 68% | 76% | 83% | 86% |
| Both floors, in random order | 20.5 | 6.8 | 36% | 50% | 69% | 82% | 86% |
| Both floors, shortest first, most pairs among equals | 20.5 | 6.8 | 35% | 47% | 66% | 81% | 86% |
| Both floors, level by level, most pairs first inside a level | 20.5 | 6.8 | 33% | 46% | 65% | 81% | 86% |
| Both floors, skeleton by skeleton (largest M first) | 20.5 | 6.8 | 34% | 47% | 65% | 82% | 86% |
| Both floors, 12+ pairs on sight, the rest level by level | 20.5 | 6.8 | 53% | 61% | 73% | 83% | 86% |
| **Both floors, look at all, then most pairs first** | 20.5 | 6.8 | 62% | 71% | 80% | 85% | 86% |

- **The pair floor alone shortens the baseline's list, not its search.** It takes 192 / 570 / 1,265 HTRs per DR down to 37 / 82 / 127, and found-within-5 goes from 48% / 38% / 29% to 48% / 38% / 29%: shortest first meets the long HTRs, the ones the floor removes, last.
- **The rule is what the baseline is missing.** Same order, both floors: 59% / 52% / 47% within 5 and 71% / 68% / 66% within 10, against 48% / 38% / 29% and 59% / 49% / 40%. On a DR with no solution you're done after 5.0 / 7.3 / 6.8 finishes instead of 32 / 58 / 66.
- **Most pairs first is the order past the rule.** With both floors it beats shortest first at every kind of DR (65% / 64% / 71% against 59% / 52% / 47% within 5), and with the rule alone too (62% / 62% / 68% against 57% / 49% / 42%). With the pair floor alone it's 38% / 40% / 46% against 48% / 38% / 29%: better at 4qt, worse at 2qt, where a list the rule hasn't thinned still holds HTRs with many pairs and a bad case.
- **Skeleton by skeleton costs a few points at most** against level by level (59% / 47% / 47% against 62% / 52% / 46% within 5), so the order of section 2 works as long as pairs decide inside it.
- **12+ pairs on sight** finds 63% / 60% / 61% within 5 without looking at everything first.

## 11. Skeletons: which first, how far

Share of skeletons that hold a within-goal HTR, by maximum penalty M. First the skeletons with the fewest quarter turns (· is under 60 skeletons):

| Maximum penalty M | 2qt | 3qt | 4qt |
|---|---:|---:|---:|
| 1 | · | 1% | 4% |
| 2 | · | 10% | 12% |
| 3 | 17% | 20% | 33% |
| 4 | 24% | 34% | 59% |
| 5 | 35% | 48% | 77% |
| 6 | 38% | 56% | 92% |
| 7 | 50% | 73% | 97% |
| 8 | 52% | 77% | · |
| 9 | 53% | · | · |

Then the skeletons with two more quarter turns:

| Maximum penalty M | 2qt | 3qt | 4qt |
|---|---:|---:|---:|
| 1 | 1% | 1% | 2% |
| 2 | 2% | 3% | 6% |
| 3 | 4% | 8% | 16% |
| 4 | 11% | 20% | 30% |
| 5 | 18% | 34% | 57% |
| 6 | 29% | 46% | · |
| 7 | 28% | · | · |

- **More room, more often.** The doc starts its walkthrough with the longer skeleton, "since DR Bounding works best with longer skeletons". A longer skeleton has a smaller M, so fewer of its HTRs pass the rule, but it's also the one that holds a within-goal HTR less often.
- **How far to go in a skeleton.** Level by level, both sides and all skeletons. The mutual info is the share within goal among the HTRs that pass the rule, times the number of DRs with a within-goal HTR at that level, per 1,000 DRs.

4qt:

| S+T exactly | HTRs per DR | Pass the rule | Pass both floors | Within goal, of those passing the rule | Within goal, of those passing both floors | Solvable DRs with a within-goal HTR here | Mutual info per 1,000 DRs |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0 | 19 | 2.8 | 2.0 | 6.8% | 9% | 15% | 8.1 |
| 1 | 181 | 13.4 | 6.7 | 5.1% | 10% | 45% | 18.1 |
| 2 | 762 | 34.6 | 10.3 | 3.6% | 12% | 64% | 18.5 |
| 3 | 1,920 | 69.7 | 12.1 | 2.8% | 16% | 75% | 17.0 |
| 4 | 3,051 | 101.7 | 12.0 | 2.5% | 21% | 69% | 14.0 |
| 5 | 3,676 | 112.6 | 6.9 | 2.2% | 37% | 51% | 9.1 |
| 6 | 3,107 | 86.1 | 3.6 | 2.0% | 48% | 27% | 4.3 |

3qt:

| S+T exactly | HTRs per DR | Pass the rule | Pass both floors | Within goal, of those passing the rule | Within goal, of those passing both floors | Solvable DRs with a within-goal HTR here | Mutual info per 1,000 DRs |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0 | 7 | 1.6 | 1.3 | 10.3% | 13% | 14% | 10.2 |
| 1 | 65 | 6.6 | 4.2 | 6.6% | 11% | 37% | 17.5 |
| 2 | 243 | 14.7 | 6.3 | 4.8% | 11% | 52% | 17.7 |
| 3 | 709 | 32.0 | 8.7 | 3.6% | 13% | 65% | 16.8 |
| 4 | 1,538 | 54.2 | 9.3 | 3.1% | 18% | 68% | 14.9 |
| 5 | 2,112 | 66.3 | 6.4 | 2.3% | 24% | 54% | 9.0 |
| 6 | 1,738 | 52.2 | 3.0 | 2.3% | 40% | 31% | 5.1 |

2qt:

| S+T exactly | HTRs per DR | Pass the rule | Pass both floors | Within goal, of those passing the rule | Within goal, of those passing both floors | Solvable DRs with a within-goal HTR here | Mutual info per 1,000 DRs |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0 | 2 | 0.6 | 0.5 | 12.4% | 15% | 11% | 7.8 |
| 1 | 16 | 2.3 | 1.7 | 8.5% | 12% | 28% | 13.1 |
| 2 | 60 | 4.9 | 2.5 | 5.9% | 12% | 35% | 11.5 |
| 3 | 210 | 11.3 | 4.4 | 4.6% | 12% | 55% | 13.8 |
| 4 | 536 | 21.6 | 5.0 | 3.4% | 14% | 59% | 10.9 |
| 5 | 771 | 26.5 | 3.7 | 2.7% | 19% | 49% | 7.2 |
| 6 | 802 | 27.2 | 2.6 | 2.3% | 24% | 32% | 4.1 |

The rule keeps 1 HTR in 3 to 7 at S+T = 0 and 1 in 18 to 36 from S+T = 3 on. Of those that pass, 7–12% are within goal at S+T = 0, 2–6% from S+T = 2 on. The mutual info peaks at S+T = 3 for 2qt, 2 for 3qt and 2 for 4qt. Past that the HTRs multiply faster than the DRs they add.

## 12. NISS

Share of solvable DRs reached, and what a mid-skeleton NISS costs in finishes after both floors. The NISS is: do a route's moves through a quarter turn on normal, switch, and search the inverse from there to the same S+T.

| DR | S+T at most | Normal only | Normal and inverse | Plus NISS after the first qt (shortest routes) | Extra finishes per DR for that | Plus NISS after any qt (routes with ≤ 1 extra) | Extra finishes per DR for that |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2qt | 1 | 20% | 36% | 38% | 0.1 | 41% | 0.4 |
| 2qt | 2 | 35% | 56% | 59% | 0.3 | 63% | 1.0 |
| 2qt | 3 | 58% | 80% | 82% | 0.6 | 85% | 1.8 |
| 3qt | 1 | 27% | 43% | 46% | 0.6 | 54% | 2.0 |
| 3qt | 2 | 49% | 68% | 72% | 1.1 | 79% | 4.7 |
| 3qt | 3 | 74% | 87% | 88% | 1.9 | 92% | 7.7 |
| 4qt | 1 | 30% | 51% | 57% | 1.9 | 70% | 7.0 |
| 4qt | 2 | 61% | 79% | 82% | 3.8 | 90% | 15.5 |
| 4qt | 3 | 85% | 94% | 96% | 6.4 | 98% | 23.4 |

- **The inverse is the big one.** It finds the solutions whose first section is long, because on the inverse that section is the finish.
- **A NISS after the first quarter turn of a shortest route is cheap and adds a few points.** There are only one or two such routes per DR.
- **After later quarter turns, or from routes with 1 extra move, it adds more,** but from many more starting points: about 60 routes after the second quarter turn of a 4qt DR and 463 after the third.
- **Against going one level deeper on both sides.** After both sides at S+T ≤ 2, the next level reaches 24% / 18% / 15% more of the solvable DRs for 4.4 / 8.7 / 12.1 finishes per DR. NISS at S+T ≤ 2 (any quarter turn, routes with at most 1 extra) reaches 7% / 11% / 11% more for 1.0 / 4.7 / 15.5.

## 13. When to abandon

How often each signal comes up, and how often a within-goal solution exists all the same. *Finished* means every HTR that passes both floors.

| Signal | 2qt: share of DRs | 2qt: still has a solution | 3qt: share of DRs | 3qt: still has a solution | 4qt: share of DRs | 4qt: still has a solution |
|---|---:|---:|---:|---:|---:|---:|
| No HTR with S+T ≤ 2 passes the rule | 13.4% | 31% | 2.6% | 17% | 0.0% | · |
| No HTR with S+T ≤ 3 passes the rule | 3.9% | 3% | 2.0% | 2% | 0.0% | · |
| No HTR with S+T ≤ 3 passes both floors | 9.7% | 7% | 4.3% | 3% | 1.9% | 0% |
| Everything with S+T ≤ 2 finished, nothing within goal | 69.3% | 35% | 51.2% | 44% | 37.4% | 45% |
| Everything with S+T ≤ 3 finished, nothing | 56.2% | 19% | 38.2% | 25% | 25.4% | 19% |
| Everything with S+T ≤ 4 finished, nothing | 49.0% | 8% | 31.9% | 10% | 21.6% | 4% |
| Same with at most 1 extra move before 2qt, S+T ≤ 3 | 58.8% | 23% | 41.4% | 31% | 31.5% | 34% |
| Same, S+T ≤ 4 | 51.6% | 12% | 34.6% | 17% | 25.6% | 19% |

- **Before any search,** the subset is the first signal (section 3): a 0c3 has a 13 less than one time in five, a 4a2 2e has a 12 about as rarely.
- **Nothing passes the rule with S+T ≤ 3: a safe stop,** but it only comes up for 3.9% of 2qt DRs, 2.0% of 3qt and 0.0% of 4qt. Example F is one; example G is one of the 3% where a solution exists anyway.
- **After the finishes** the numbers are what they are: stopping at S+T ≤ 3 gives up a solution on 19% / 25% / 19% of the DRs you stop on.
- **On a DR with no solution** the whole of S+T ≤ 3 costs 5.0 / 7.3 / 6.8 finishes.

## 14. The meta

What the numbers above add up to, for one DR and one goal.

1. **Check the subset.** Drop the ones that rarely make the goal.
2. **List the skeletons on both sides,** two more quarter turns included, with M for each. Skip M ≤ 1. Take them in order of M, largest first.
3. **At 2qt, count HTR-equivalent pairs** before looking for triggers. Start with the states that have 12, and with the side that has more.
4. **In a skeleton, go by S+T,** with at most one extra move before 2qt. For each HTR work out the rule bound at 1qt. If it's over the goal, don't execute it.
5. **Execute the ones that pass and count pairs.** With n moves left you need 16 − 4n, and 10 pairs need 3 moves, 2 pairs 5. Below that, move on.
6. **Finish on sight** anything with 12 or more pairs. Keep the rest in a list.
7. **When a level is done, finish the list, most pairs first.**
8. **NISS** after the first quarter turn of each shortest route, same steps on the inverse.
9. **Stop** at S+T = 3 unless the DR is one you'd rather not leave. Section 13 says what you leave behind.

What that costs and finds, with everything looked at before finishing. A row is one kind of DR and one depth, and the last two columns are the baseline at the same depth.

| DR | S+T at most | Solvable DRs it can reach | Routes to 2qt per DR | HTRs that pass the rule, on a DR with a solution | Finishes on a DR with no solution | Found within 5 finishes (most pairs first) | Within 10 | The baseline: found within 5 | The baseline: within 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2qt | 2 | 54% | 25 | 8 | 2.8 | 48% | 53% | 40% | 48% |
| 2qt | 3 | 75% | 50 | 18 | 5.0 | 65% | 73% | 48% | 59% |
| 2qt | 4 | 88% | 75 | 37 | 7.1 | 73% | 85% | 51% | 60% |
| 3qt | 2 | 66% | 92 | 20 | 5.6 | 52% | 61% | 36% | 45% |
| 3qt | 3 | 82% | 150 | 39 | 7.3 | 64% | 75% | 38% | 49% |
| 3qt | 4 | 92% | 199 | 70 | 8.6 | 74% | 84% | 38% | 49% |
| 4qt | 2 | 74% | 315 | 38 | 5.8 | 58% | 67% | 29% | 39% |
| 4qt | 3 | 86% | 435 | 66 | 6.8 | 71% | 80% | 29% | 40% |
| 4qt | 4 | 94% | 503 | 105 | 7.2 | 81% | 88% | 29% | 40% |

The routes to 2qt are the part no floor shortens: tens for a 2qt DR, hundreds for a 4qt one at S+T ≤ 3. Step 3 only puts them in order.

## 15. Examples

Each scramble is a sequence of DR moves; apply it to a solved cube to get the DR. A `|` marks HTR. Solutions on the inverse are given as found there and as a normal solution. The pair counts at 2qt are those of the state with 2 quarter turns left on that solution's route.

**A. The doc's first walkthrough**, `U D L2 D' B2 U R2 F2 B2 D2 L2 D' R2 L2 D2 B2` (subset 2c3 6e, quarter turns 3, goal 13, optimal leave-slice 13).

- **In reach** (S+T ≤ 3, at most 1 extra move before 2qt, both sides): 133 HTRs. 55 pass the pair floor, 27 pass the rule, 20 pass both, 1 is within goal.
- **First within-goal HTR:** number 6 in the baseline order, number 6 with both floors in the same order, number 6 with both floors and most pairs first.
- **Within-goal solutions, cheapest first:**
  - on normal, `R2 B2 U' L2 B2 U L2 B2 D | B2 R2 D2 F2` (13): 3qt F-V skeleton of 6, S+T = 3 (1 before 2qt), 0 bad slices, rule +1, 6 pairs at HTR; at 2qt 1 pair and 6 HTR-equivalent pairs, 6 on the inverse.
  - on inverse, `F2 U2 L2 F2 U' R2 B2 U' R2 B2 D | B2 R2` (13): 3qt F-D skeleton of 7, S+T = 4 (2 before 2qt), 0 bad slices, rule +1, 8 pairs at HTR; at 2qt 4 pairs and 6 HTR-equivalent pairs, 12 on the inverse (as a normal solution: `R2 B2 D' B2 R2 U B2 R2 U F2 L2 U2 F2`).
  - on normal, `U F2 R2 D2 L2 F2 U L2 F2 U' | F2 L2 B2` (13): 3qt H-H skeleton of 5, S+T = 5 (1 before 2qt), 1 bad slice, rule +3, 6 pairs at HTR; at 2qt 1 pair and 8 HTR-equivalent pairs, 10 on the inverse.
- This is the first random scramble of the doc. None of its 13s is cheap: the F-V one, the 13 the doc finds first, has S+T = 3 and the H-H one 5, so only the F-V one is in reach here. It has 6 pairs with 4 moves left, a long shot on the card of section 7, which is why it's the sixth finish and not the first. The baseline gets to it at number 6 too: on this DR the rule only shortens the list, from 55 HTRs to 20.

**B. A 4qt DR where the floors leave one obvious HTR**, `B2 L2 D' R2 D F2 D F2 D2 B2 R2 D R2 D' U'` (subset 2c4 2e, quarter turns 4, goal 14, optimal leave-slice 14).

- **In reach** (S+T ≤ 3, at most 1 extra move before 2qt, both sides): 1,049 HTRs. 92 pass the pair floor, 51 pass the rule, 8 pass both, 1 is within goal.
- **First within-goal HTR:** number 83 in the baseline order, number 8 with both floors in the same order, number 1 with both floors and most pairs first.
- **Within-goal solutions, cheapest first:**
  - on normal, `U2 F2 U' R2 B2 U2 B2 U' L2 U' R2 D | L2 B2` (14): 4qt R-D skeleton of 11, S+T = 1 (1 before 2qt), 0 bad slices, rule +1, 8 pairs at HTR; at 2qt 4 pairs and 10 HTR-equivalent pairs, 8 on the inverse.
  - on inverse, `B2 L2 U' B2 U F2 U L2 U2 L2 B2 D | B2 D2` (14): 4qt F-V skeleton of 9, S+T = 3 (2 before 2qt), 0 bad slices, rule +0, 12 pairs at HTR; at 2qt 3 pairs and 8 HTR-equivalent pairs, 8 on the inverse (as a normal solution: `D2 B2 D' B2 L2 U2 L2 U' F2 U' B2 U L2 B2`).
- The baseline has 92 HTRs past the pair floor and reaches the 14 at number 83. With the rule there are 51 to look at and 8 to finish, and the one with 8 pairs and 2 moves left is the solution.

**C. Only the inverse has it cheaply**, `D B2 R2 D L2 D R2 D' B2 D' L2 R2 D2` (subset 4c3 2e, quarter turns 3, goal 13, optimal leave-slice 13).

- **In reach** (S+T ≤ 3, at most 1 extra move before 2qt, both sides): 688 HTRs. 88 pass the pair floor, 47 pass the rule, 10 pass both, 1 is within goal.
- **First within-goal HTR:** number 13 in the baseline order, number 4 with both floors in the same order, number 1 with both floors and most pairs first.
- **Within-goal solutions, cheapest first:**
  - on inverse, `U R2 F2 U R2 U B2 U' F2 D' | R2 L2 U2` (13): 5qt H-H skeleton of 9, S+T = 1 (1 before 2qt), 0 bad slices, rule +0, 8 pairs at HTR; at 2qt 5 pairs and 10 HTR-equivalent pairs, 10 on the inverse (as a normal solution: `U2 L2 R2 D F2 U B2 U' R2 U' F2 R2 U'`).
  - on normal, `U2 R2 L2 U L2 U R2 D' L2 D' R2 B2 D' |` (13): 5qt H-H skeleton of 9, S+T = 4 (3 before 2qt), 0 bad slices, rule +0, 16 pairs at HTR; at 2qt 5 pairs and 10 HTR-equivalent pairs, 12 on the inverse.
- On normal the only 13 needs 3 extra moves before 2qt. On the inverse it's a 1-extra variant of a skeleton with two more quarter turns.

**D. A mid-skeleton NISS**, `D2 R2 U' L2 B2 L2 R2 D2 F2 D' B2 U' B2` (subset 4c3 4e, quarter turns 3, goal 13, optimal leave-slice 13).

- **In reach** (S+T ≤ 3, at most 1 extra move before 2qt, both sides): 1,218 HTRs. 146 pass the pair floor, 92 pass the rule, 32 pass both, 2 are within goal.
- **First within-goal HTR:** number 115 in the baseline order, number 26 with both floors in the same order, number 2 with both floors and most pairs first.
- **Within-goal solutions, cheapest first:**
  - on normal, `B2 U B2 U L2 U2 F2 B2 L2 F2 D | L2 U2` (13): 3qt R-V skeleton of 8, S+T = 3 (0 before 2qt), 0 bad slices, rule +0, 12 pairs at HTR; at 2qt 1 pair and 8 HTR-equivalent pairs, 8 on the inverse.
  - on inverse, `U2 L2 U' R2 F2 R2 L2 U2 F2 U' L2 D' | B2` (13): 3qt F-D skeleton of 9, S+T = 3 (0 before 2qt), 0 bad slices, rule +0, 12 pairs at HTR; at 2qt 1 pair and 4 HTR-equivalent pairs, 12 on the inverse (as a normal solution: `B2 D L2 U F2 U2 L2 R2 F2 R2 U L2 U2`).
- **NISS:** `B2 U B2 U (U2 L2 D')` then `(F2 L2 F2 B2 U2 L2)`, the parts in brackets on the inverse, 13 moves.
- Both sides need S+T = 3 here. After `B2 U B2 U` on normal, a shortest route to 1qt, the inverse reaches HTR in 3 moves with nothing extra. The 6-move finish there is the long insertion, and on normal it sits in the middle of the solution.

**E. Only a skeleton with two more quarter turns**, `R2 D2 U L2 B2 D' L2 U' F2 D L2 U2` (subset 4b2 2e, quarter turns 2, goal 12, optimal leave-slice 11).

- **In reach** (S+T ≤ 3, at most 1 extra move before 2qt, both sides): 325 HTRs. 60 pass the pair floor, 16 pass the rule, 7 pass both, 2 are within goal.
- **First within-goal HTR:** number 21 in the baseline order, number 4 with both floors in the same order, number 1 with both floors and most pairs first.
- **Within-goal solutions, cheapest first:**
  - on inverse, `R2 U' R2 F2 U' B2 U' L2 U | R2 D2` (11): 4qt R-V skeleton of 8, S+T = 1 (1 before 2qt), 0 bad slices, rule +0, 12 pairs at HTR; at 2qt 6 pairs and 12 HTR-equivalent pairs, 10 on the inverse (as a normal solution: `D2 R2 U' L2 U B2 U F2 R2 U R2`).
  - on normal, `U2 L2 U' R2 U F2 D L2 F2 D | R2` (11): 4qt R-D skeleton of 8, S+T = 2 (1 before 2qt), 0 bad slices, rule +0, 12 pairs at HTR; at 2qt 4 pairs and 10 HTR-equivalent pairs, 10 on the inverse.
- Every within-goal solution of this 4b2 has four quarter turns. Both 11s sit one or two extra moves into an 8-move 4qt skeleton, with 12 pairs at HTR.

**F. Nothing passes the rule: abandon**, `D2 F2 L2 D F2 L2 D2 R2 D' B2 D2 L2 B2` (subset 4a2 4e, quarter turns 2, goal 12, optimal leave-slice 13).

- **In reach** (S+T ≤ 3, at most 1 extra move before 2qt, both sides): 300 HTRs. 32 pass the pair floor, 0 pass the rule, 0 pass both, 0 are within goal.
- **Nothing within goal in reach.** At any depth: 300 HTRs, 0 pass the rule, 0 pass both floors, 0 are within goal.
- A 4a2 4e whose optimal leave-slice is 13. Not one HTR with S+T ≤ 3 on either side passes the rule bound for 12, so there's nothing to look at. The baseline would still finish the 32 that pass the pair floor.

**G. Nothing passes the rule with S+T ≤ 3, and a 12 exists**, `D' B2 D2 F2 L2 B2 U' B2 D2 L2 F2 U2` (subset 4b2 4e, quarter turns 2, goal 12, optimal leave-slice 12).

- **In reach** (S+T ≤ 3, at most 1 extra move before 2qt, both sides): 92 HTRs. 34 pass the pair floor, 0 pass the rule, 0 pass both, 0 are within goal.
- **Nothing within goal in reach.** At any depth: 7,844 HTRs, 160 pass the rule, 19 pass both floors, 2 are within goal.
- **Within-goal solutions, cheapest first:**
  - on inverse, `U' L2 U2 L2 B2 R2 D' | F2 U2 L2 F2 U2` (12): 2qt R-D skeleton of 3, S+T = 4 (0 before 2qt), 1 bad slice, rule +4, 6 pairs at HTR; at 2qt 5 pairs and 12 HTR-equivalent pairs, 12 on the inverse (as a normal solution: `U2 F2 L2 U2 F2 D R2 B2 L2 U2 L2 U`).
  - on normal, `U2 F2 L2 U2 F2 U F2 R2 B2 U2 B2 D |` (12): 2qt H-H skeleton of 4, S+T = 8 (0 before 2qt), 0 bad slices, rule +0, 16 pairs at HTR; at 2qt 5 pairs and 12 HTR-equivalent pairs, 12 on the inverse.
- The counterexample to abandoning on that signal: the 12s are there, but the cheapest needs S+T = 4 on the inverse. The DR has 12 HTR-equivalent pairs on both sides, the most a 4b2 4e has, and that's a read on how far HTR is, not on whether the HTRs finish (section 9).

**H. Within goal after splitting every pair it had at 2qt**, `L2 B2 D U2 L2 U' R2 F2 L2 B2 U' F2` (subset 2c3 4e, quarter turns 3, goal 13, optimal leave-slice 11).

- **In reach** (S+T ≤ 3, at most 1 extra move before 2qt, both sides): 306 HTRs. 93 pass the pair floor, 34 pass the rule, 29 pass both, 8 are within goal.
- **First within-goal HTR:** number 18 in the baseline order, number 14 with both floors in the same order, number 1 with both floors and most pairs first.
- **Within-goal solutions, cheapest first:**
  - on normal, `R2 B2 U' F2 D L2 B2 U' | R2 F2 B2 R2 B2` (13): 3qt F-D skeleton of 6, S+T = 2 (1 before 2qt), 0 bad slices, rule +0, 0 pairs at HTR; at 2qt 4 pairs and 12 HTR-equivalent pairs, 10 on the inverse.
  - on normal, `R2 F2 U' L2 D B2 R2 U' | R2 B2 L2 B2 L2` (13): 3qt F-D skeleton of 6, S+T = 2 (1 before 2qt), 1 bad slice, rule +4, 2 pairs at HTR; at 2qt 4 pairs and 12 HTR-equivalent pairs, 8 on the inverse.
  - on inverse, `F2 U F2 R2 L2 U F2 D' | R2 B2 L2 F2 R2` (13): 3qt F-D skeleton of 6, S+T = 2 (0 before 2qt), 1 bad slice, rule +4, 2 pairs at HTR; at 2qt 4 pairs and 8 HTR-equivalent pairs, 8 on the inverse (as a normal solution: `R2 F2 L2 B2 R2 D F2 U' L2 R2 F2 U' F2`).
- The first 13 above has 4 pairs at 2qt, keeps none of them through the trigger and lands on an HTR with 0 pairs and 5 moves left. Rare, but it happens. The 11s of this DR are the ordinary kind: `F2 D L2 F2 R2 B2 D R2 D | B2 L2` has 8 pairs at HTR and a 2-move finish.

**I. A finish that splits a pair**, `R2 U B2 D2 B2 R2 U' R2 D2 L2 U' F2 U` (subset 2c4 2e, quarter turns 4, goal 14, optimal leave-slice 13).

- **In reach** (S+T ≤ 3, at most 1 extra move before 2qt, both sides): 1,536 HTRs. 303 pass the pair floor, 79 pass the rule, 50 pass both, 9 are within goal.
- **First within-goal HTR:** number 3 in the baseline order, number 3 with both floors in the same order, number 1 with both floors and most pairs first.
- **Within-goal solutions, cheapest first:**
  - on normal, `L2 U B2 U2 L2 U B2 U F2 U | F2 U2 R2` (13): 4qt D-D skeleton of 10, S+T = 0 (0 before 2qt), 0 bad slices, rule +0, 8 pairs at HTR; at 2qt 5 pairs and 10 HTR-equivalent pairs, 12 on the inverse.
  - on normal, `L2 U' L2 U2 B2 U' B2 U F2 U | F2 U2 R2` (13): 4qt D-D skeleton of 10, S+T = 0 (0 before 2qt), 0 bad slices, rule +0, 8 pairs at HTR; at 2qt 5 pairs and 10 HTR-equivalent pairs, 12 on the inverse.
  - on inverse, `U F2 U R2 U' L2 U L2 U' L2 D' | B2 D2 L2` (14): 6qt D-D skeleton of 11, S+T = 0 (0 before 2qt), 0 bad slices, rule +0, 8 pairs at HTR; at 2qt 8 pairs and 12 HTR-equivalent pairs, 12 on the inverse (as a normal solution: `L2 D2 B2 D L2 U L2 U' L2 U R2 U' F2 U'`).
- The one to look at is `B2 U' L2 F2 U L2 U' B2 U' | F2 L2 U2 R2 B2` (14): 10 pairs at HTR and a 5-move finish, and every optimal finish splits some of them (6 of the 10 survive at best). This only shows up with 5 or more moves left.

**J. Deep on both sides**, `U F2 D2 L2 U2 R2 D' L2 D' L2 B2 R2 U'` (subset 4b2 4e, quarter turns 2, goal 12, optimal leave-slice 12).

- **In reach** (S+T ≤ 3, at most 1 extra move before 2qt, both sides): 85 HTRs. 35 pass the pair floor, 6 pass the rule, 4 pass both, 0 are within goal.
- **Nothing within goal in reach.** At any depth: 10,123 HTRs, 395 pass the rule, 22 pass both floors, 2 are within goal.
- **Within-goal solutions, cheapest first:**
  - on normal, `U R2 B2 L2 U B2 U L2 F2 U2 R2 U |` (12): 4qt H-H skeleton of 6, S+T = 6 (3 before 2qt), 0 bad slices, rule +0, 16 pairs at HTR; at 2qt 3 pairs and 6 HTR-equivalent pairs, 12 on the inverse.
  - on inverse, `U' R2 U2 F2 L2 U' B2 U' L2 B2 R2 U' |` (12): 4qt H-H skeleton of 6, S+T = 6 (3 before 2qt), 0 bad slices, rule +0, 16 pairs at HTR; at 2qt 5 pairs and 12 HTR-equivalent pairs, 12 on the inverse (as a normal solution: `U R2 B2 L2 U B2 U L2 F2 U2 R2 U`).
- The 12s need S+T = 6 on normal and on inverse. Nothing within reach finds them; this is the kind of DR the abandon numbers are about.


## 16. The claims, checked

| Claim | Who | Result |
|---|---|---|
| "Tweaking the baseline by hand to minimize the difference with the computed optimal yields these improved rules, which give a correct lower bound 100% of the time, and are within 1 of the true lower bound 80% of the time." | Rodney Kinney, [*Advanced DR Bounding*](https://docs.google.com/document/d/13F8HonrKJyHjU9EwfiHDRyY4X77vPriYeaVSrh5guq0) | **The lower bound holds** for leave-slice finishes in DR moves on all 663,552 HTR states. The 80% is against the sheet's penalties, which allow finishes that leave DR, and isn't rechecked here. Against leave-slice finishes in DR moves the rule is exact for 46 of the 216 cases and 1 under for 57 (section 5). |
| "There are wild departures. HTR for example! In HTR, pairs matter so little compared to other DR states" | Levi Gibson ([4 Sep 2023](https://discord.com/channels/1007840975726575667/1007841335434285126/1148362613500162228)) | **Holds** over all HTR states: the mean finish is 8.8 moves with 0 pairs and 8.4 with 8. Under a goal it's another matter: the pair floor removes most HTRs (section 6). |
| "In the standard meta, one rarely makes a long-ish insertion (such as a non-cancelling corner swap) in the middle of the skeleton, because there are too many possible insertions to consider, and the ones that actually help can't be identified just by looking at pairs formed." | Rodney Kinney, [*Advanced DR Bounding*](https://docs.google.com/document/d/13F8HonrKJyHjU9EwfiHDRyY4X77vPriYeaVSrh5guq0), *HTR Search Meta* | **In line with section 8**: pairs at 2qt are a weak read on which routes lead to a within-goal HTR (0.64 to 0.74 as a ranker, where 0.5 is useless). Long insertions weren't tested on their own. |
| "Worthwhile long insertions at 3qt are still best found via NISS, but in general there is no need to ever NISS mid-skeleton when using DR Bounding." | Rodney Kinney, [*Advanced DR Bounding*](https://docs.google.com/document/d/13F8HonrKJyHjU9EwfiHDRyY4X77vPriYeaVSrh5guq0), *HTR Search Meta* | **Mostly.** After both sides at S+T ≤ 2, one more level reaches 24% / 18% / 15% more of the solvable DRs. NISS in the middle of a route reaches 7% / 11% / 11% more, and 3.0% / 3.3% / 3.5% if it's kept to the first quarter turn of each shortest route (section 12). |
| "Let's start with skeleton #2, since DR Bounding works best with longer skeletons" | Rodney Kinney, [*Advanced DR Bounding*](https://docs.google.com/document/d/13F8HonrKJyHjU9EwfiHDRyY4X77vPriYeaVSrh5guq0), first random scramble | **Depends on what you want from it.** A longer skeleton has a smaller M, so the rule leaves less to finish. The within-goal solutions are more often in the skeleton with the larger M (section 11). |
| Pairs often have to be broken up after HTR | Section 2, question 5 | **Not at these goals**: 4% / 2% / 1% of within-goal HTRs. Example I is one. |
| Pairs often have to be broken up during the trigger | Section 2, question 5 | **Sometimes**: in 33% / 30% / 23% of within-goal HTRs, about half the rate of HTRs at large. Example H. |
| Forming pairs is a good way of telling apart variants with similar lower bounds | Section 2, question 5 | **Yes at HTR, weakly at 2qt** (section 8). |
| The pair count at 2qt is much more useful once the S+T rule has been passed than pairs alone | Section 2, question 7 | **Holds for what it finds; the count itself is no sharper.** With the rule the chance behind every pair count is 13 / 16 / 21 times higher, and most pairs at 2qt first finds 42% / 37% / 39% within 5 finishes against 7% / 6% / 10% without the rule. The ranker score is 0.58 / 0.62 / 0.66 without the rule and 0.59 / 0.61 / 0.67 with it (section 8). |
| HTR-equivalent pairs on normal and on inverse at 2qt and 3qt are a fair signal of a short HTR | Section 2, question 8 | **Holds**, for the side they're counted on: 0.94 as a ranker of the 2qt states with an HTR within 4 moves, against 0.66 for true pairs. There is a floor, and an exact table (section 9). |
| That signal may be redundant with the S+T threshold | Section 2, question 8 | **Holds** for the count on the side of the HTR: among HTRs in reach that pass the rule it scores 0.52 / 0.52 / 0.53. The count on the inverse keeps a little, 0.55 / 0.59 / 0.65, because it feels the finish (section 9). |

Nothing checked here turned out wrong, so there is no errata page.

## 17. What this does not cover

- **Uniform DRs.** Real attempts reach DRs through EO and a trigger; the mix of subsets and of pairs differs.
- **DR moves only.** A finish that leaves the DR group can be shorter than the best leave-slice finish counted here.
- **Counts, not minutes.** A route to 2qt, a rule read, a look at HTR and a finish don't cost the same, and how fast a solver finds the setups that pass the rule isn't measured.
- **Depth.** The floors only help with HTRs you get to. Solutions with S+T of 5 or more on both sides stay out of reach by hand (example J).
- **The doc's NISS advice by subset** (convert 4a3 to 4b3; from 0c4, 4a4 and 4b4, NISS after the first qt and set up to 4b3) isn't tested subset by subset. Section 12 pools all 3qt and all 4qt DRs.
- **Pseudo-pairs by kind.** Rodney Kinney reads which pseudo-pairs go with a corner case. Section 9 only counts them, together with the true pairs.
- **Other goals.** One goal per kind of DR. A looser goal lets more HTRs past both floors.

## Appendix: how it was computed, and what is proved in Lean

**The sample.** 2,000 uniformly random DRs for each of 2qt, 3qt and 4qt. 40 of the 2qt draws have 0c0 corners up to a turn of both layers and are left out. Of the 1,960, 2,000 and 2,000 DRs, 1,073, 1,427 and 1,586 have a within-goal solution, so a share of DRs carries about ±3 points (95%).

**Every HTR in reach.** For each DR, on normal and on inverse, every HTR with up to two quarter turns more than the minimum whose moves plus corner-case moves fit the goal: 54,694,636 HTRs in all. Each one gets its optimal leave-slice finish from the exact table of HTR states, its rule value, its pairs at 2qt, 1qt and HTR, and the HTR-equivalent pairs of its 2qt and 3qt states on both sides. The case of an HTR is read the way the sheet lists it, on the inverse of the state the HTR lands on.

**The states on the way.** For the same DRs, every state with 2 or 3 quarter turns left on a route with at most 1 extra move so far, on both sides (10,612,690 4a2 and 4b2 states with 2 left): pairs, HTR-equivalent pairs on the state and on its inverse, and the fewest moves to HTR on both sides.

**Checks.**

- The best HTR of each side equals the optimal leave-slice length of the DR, for every solvable DR in the sample but 7: 5 of the 2qt DRs and 2 of the 3qt DRs have all their within-goal solutions four quarter turns past the minimum (section 4), and the search stops at two.
- A second search that prunes with the exact leave-slice table instead finds the same within-goal HTRs with the same totals (450 DRs, 91,910 solutions).
- Every solution printed on this page was replayed on an independent sticker model, and the pair counts of the examples, true and HTR-equivalent, at 2qt on both sides and at HTR, were read off its stickers.
- The HTR-equivalent pair count: 16 on all 663,552 HTR states and on their inverses; on 300,000 random DR states the sticker form agrees with the orbit form, U and D moves keep it, a side half turn moves it by at most 4, an HTR state played first changes neither the count nor the fewest moves to HTR, and the floor holds on the state and on its inverse.

**Base rates** come from 20 million random DR states looked up in the exact table.

**The rule on all HTR states.** In each of the 216 cases, the shortest leave-slice finish over its 3,072 states is at least the corner moves plus the rule's value. That is all 663,552 HTR states.

**Lean** (project *PairFloor*, no library, on the cube model of [*Judging a DR by hand*](../judging-a-dr/); builds in under a minute).

| Theorem | What it says |
|---|---|
| `pairs_move_ud` | U and D moves, quarter or half, keep the number of pairs. |
| `pairs_step` | One DR move changes the number of pairs by at most 4 if it's a side half turn, and not at all otherwise. |
| `pairs_of_lsSolved` | With the corners and the U/D edges solved there are 16 pairs. |
| `pair_floor` | If a sequence of DR moves solves the corners and the U/D edges of a state with p pairs, then 16 ≤ p + 4 × (its side half turns). |
| `pair_floor_length` | The same with the length of the sequence: a finish of n moves needs at least 16 − 4n pairs. |
| `pair_floor_full` | The same for a full solve. |
| `htrPair_iff_orbits` | A slot holds an HTR-equivalent pair exactly when its corner is out of its tetrad and its edge out of its slice orbit, or neither is. |
| `pairs_le_hpairs` | A state has at least as many HTR-equivalent pairs as true pairs. |
| `hpairs_move_ud`, `hpairs_step` | U and D moves keep the number of HTR-equivalent pairs, and a side half turn changes it by at most 4. |
| `hpairs_of_isHTR` | A state reached from the solved cube by half turns has all 16. |
| `hpairs_after_htr` | After the same moves, an HTR state and the solved cube have the same number of HTR-equivalent pairs: the count on the way to HTR doesn't depend on the HTR state the route lands on. |
| `htr_pair_floor` | If a sequence of DR moves takes a state with k HTR-equivalent pairs to HTR, then 16 ≤ k + 4 × (its side half turns). |
| `htr_pair_floor_length` | The same with the length: 16 + 4 × (its quarter turns) ≤ k + 4 × (its length). |

All of them are checked by Lean's kernel, with no compiled computation. Examples in the same files show the floors are reached: `R2`, `R2 L2`, `R2 L2 F2`, `R2 L2 F2 B2` for pairs; `U R2 U`, `U R2 L2 U`, `U R2 F2 B2 U`, `U R2 L2 F2 B2 U` for HTR-equivalent pairs.

Not in Lean: the two refinements at HTR (10 pairs need 3 moves, 2 pairs need 5), which are exact counts over the 663,552 HTR states; that the pair count is the same on the inverse, which held on every state of the sample and on 300,000 random DR states; the exact table of section 9; and every percentage on this page.

**Changed on 18 November 2026.**

- **A sequence now stops at the first HTR it reaches.** Before, a route that reached an HTR and went on through two more quarter turns to another HTR state was counted as a further HTR. Most of those were the same HTR with a `U D` after it, which is a `U2` of its finish. They were 17% of the 66,178,100 HTRs counted, so every count of HTRs per DR came down, by 28% / 20% / 13% (2qt / 3qt / 4qt), and the shares within goal went up with it. No DR lost a solution: the reach of every search, the share of DRs left with nothing found and the NISS reach are what they were. With fewer repeats to finish, found-within-5 for both floors and most pairs first went from 61% / 63% / 69% to 65% / 64% / 71%.
- **The baseline has the pair floor.** It was shortest HTR first with pairs as the tie-break and no floor.
- **New:** pairs at 2qt with and without the rule (section 8), HTR-equivalent pairs (section 9) and the Lean theorems that go with them.
