# Premove abuse: worked examples

Examples to play along with [the write-up](./). Each one is a switch you'd make anyway: a NISS EO (P) N of at most 5 turns (in parts 2 and 3, 4 or 5). Next to it is the list of linear EOs of at most 4 turns on the other two axes, the ones premove abuse checks, each for DR on its target axis. Count the EOs, work out the edges, then open the answers.

- **Part 1** is three switches read step by step.
- **Part 2** is 100 switches as they come: drawn at random from the study's uniformly random scrambles, among switches with between 3 and 10 such EOs (a list you can actually work through). Most of them give nothing: 16 of the 100 have a sub-12, which is what premove abuse is like at these counts.
- **Part 3** is 40 more switches, drawn the same way among those that do have a sub-12. That's 73 premove-abuse DRs of 11 or less, so you can see what the good ones look like.
- **Part 4** is a line from the server.

**How to read a switch.**

- `(F') R L2 U' F` is a NISS EO with F' on the inverse side. Switching it puts F in front of the scramble. A premove-abuse DR is written `E D (P)`: the linear EO E and the DR turns D on normal, with (P) on the inverse side. Counted in all: 1 + the EO + the DR.
- *The count*, under the NISS EO: the 4-movers on the other two axes plus three times the 3-movers, and how often a switch with that count gives a sub-12 (write-up, 4.3). At a glance.
- *Qt of the premove's axis in the EO*: when it's 0, the edges after the premove are the NISS EO's bad edges, at a glance (write-up, 3.2).
- *Linear case on the DR axis*: what your normal search showed on that EO's target axis, with its best DR in turns in all. Its edge count is e.
- *Bad edges of the premove's colour*: the edges with that colour (pieces, wherever they sit) that are among the e, by name. There are b of them, found by tracing four edges. *Edges after* is e + 4 − 2b (write-up, 3.1).
- The answers, folded: the case after the premove (its corners take Zagros's trace), the premove-abuse DR of every EO, and a line for each one of 12 or less. Every turn count is the fewest there are for an EO-kept DR (exact). A sub-12 is in bold.

**Replay check.** Every move sequence and every count on this page was checked on a sticker model independent of the study's engine (54 stickers built from geometry) before the page was written: 6,793 checks, 0 mismatches. Each NISS EO is an EO on its axis, of the stated length. Each linear EO is an EO, and stays one after the premove. Every case is read off the stickers and matches the tables. On all 970 EOs the edges after the premove are e + 4 − 2b, with b read off the stickers, and the glance holds on every EO it applies to. Each DR line reaches DR, with the stated number of turns (nissy 2.0.8 found the lines). Where every shortest DR starts with a turn on the axis of the EO's last turn (29 of the 369 lines), that turn merges into the EO. The line below it shows the merged form, which is often the line of another EO on the list.

## Part 1. Three switches, step by step

**1. A short NISS EO with lots of EOs**

```
U' R2 F2 R2 F2 D2 U B2 L2 D' L2 B2 F2 U' B' R' U2 L' B2 R2 F' L U  // scramble
(R) B2 L  // NISS EO on R/L, 1 + 2: switch, so R' goes in front of the scramble
```

After the switch the R/L axis has 4 bad edges (the ones `B2 L` fixes). On the other two axes: 4 3-movers and 32 4-movers, a count of 32 + 3 × 4 = 44. A switch with a count of 42+ gives a sub-12 86% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad red edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `L2 U F` | F/B | U/D | 0 | 6c4e (12) | DR, FR | 4 + 4 − 4 = 4 |
| 2 | `L2 U F'` | F/B | U/D | 0 | 6c4e (12) | DR, FR | 4 + 4 − 4 = 4 |
| 3 | `U L2 F` | F/B | U/D | 0 | 7c4e (11) | DR, FR | 4 + 4 − 4 = 4 |
| 4 | `U L2 F'` | F/B | U/D | 0 | 7c4e (10) | DR, FR | 4 + 4 − 4 = 4 |
| 5 | `D2 R U' B` | F/B | U/D | 1 | 3c4e (12) | DR, FR | 4 + 4 − 4 = 4 |
| 6 | `D2 R U' B'` | F/B | U/D | 1 | 3c4e (11) | DR, FR | 4 + 4 − 4 = 4 |
| 7 | `L' U L' F` | F/B | U/D | 2 | 7c4e (12) | BR, DR | 4 + 4 − 4 = 4 |
| 8 | `L' U L' F'` | F/B | U/D | 2 | 7c4e (13) | BR, DR | 4 + 4 − 4 = 4 |
| 9 | `L2 B2 U F` | F/B | U/D | 0 | 7c4e (13) | DR, FR | 4 + 4 − 4 = 4 |
| 10 | `L2 B2 U F'` | F/B | U/D | 0 | 7c4e (13) | DR, FR | 4 + 4 − 4 = 4 |
| 11 | `R U' D2 B` | F/B | U/D | 1 | 3c6e (12) | DR, FR | 6 + 4 − 4 = 6 |
| 12 | `R U' D2 B'` | F/B | U/D | 1 | 3c6e (13) | DR, FR | 6 + 4 − 4 = 6 |
| 13 | `U' D2 R2 B` | F/B | U/D | 0 | 7c4e (11) | DR, FR | 4 + 4 − 4 = 4 |
| 14 | `U' D2 R2 B'` | F/B | U/D | 0 | 7c4e (10) | DR, FR | 4 + 4 − 4 = 4 |
| 15 | `U' L2 U2 F` | F/B | U/D | 0 | 5c4e (12) | DR, FR | 4 + 4 − 4 = 4 |
| 16 | `U' L2 U2 F'` | F/B | U/D | 0 | 5c4e (11) | DR, FR | 4 + 4 − 4 = 4 |
| 17 | `U' R2 D2 B` | F/B | U/D | 0 | 5c4e (11) | DR, FR | 4 + 4 − 4 = 4 |
| 18 | `U' R2 D2 B'` | F/B | U/D | 0 | 5c4e (12) | DR, FR | 4 + 4 − 4 = 4 |
| 19 | `U2 L U' F` | F/B | U/D | 1 | 3c6e (12) | BR, DR, FR | 6 + 4 − 6 = 4 |
| 20 | `U2 L U' F'` | F/B | U/D | 1 | 3c6e (12) | BR, DR, FR | 6 + 4 − 6 = 4 |
| 21 | `F U F' U` | U/D | F/B | 0 | 7c4e (11) | DR, FR | 4 + 4 − 4 = 4 |
| 22 | `F U F' U'` | U/D | F/B | 0 | 7c4e (12) | DR, FR | 4 + 4 − 4 = 4 |
| 23 | `F' U F U` | U/D | F/B | 0 | 7c4e (13) | DR, FR | 4 + 4 − 4 = 4 |
| 24 | `F' U F U'` | U/D | F/B | 0 | 7c4e (12) | DR, FR | 4 + 4 − 4 = 4 |
| 25 | `F2 D R2 D` | U/D | F/B | 0 | 6c4e (13) | DR, FR | 4 + 4 − 4 = 4 |
| 26 | `F2 D R2 D'` | U/D | F/B | 0 | 6c4e (13) | DR, FR | 4 + 4 − 4 = 4 |
| 27 | `F2 U F2 U` | U/D | F/B | 0 | 6c4e (12) | DR, FR | 4 + 4 − 4 = 4 |
| 28 | `F2 U F2 U'` | U/D | F/B | 0 | 6c4e (12) | DR, FR | 4 + 4 − 4 = 4 |
| 29 | `R U' R' U` | U/D | F/B | 2 | 8c4e (12) | DR | 4 + 4 − 2 = 6 |
| 30 | `R U' R' U'` | U/D | F/B | 2 | 8c4e (13) | DR | 4 + 4 − 2 = 6 |
| 31 | `R' U' R U` | U/D | F/B | 2 | 4c2e (12) | DR | 2 + 4 − 2 = 4 |
| 32 | `R' U' R U'` | U/D | F/B | 2 | 4c2e (12) | DR | 2 + 4 − 2 = 4 |
| 33 | `R2 D' F2 D` | U/D | F/B | 0 | 7c4e (12) | DR, FR | 4 + 4 − 4 = 4 |
| 34 | `R2 D' F2 D'` | U/D | F/B | 0 | 7c4e (13) | DR, FR | 4 + 4 − 4 = 4 |
| 35 | `R2 U' R2 U` | U/D | F/B | 0 | 7c4e (12) | DR, FR | 4 + 4 − 4 = 4 |
| 36 | `R2 U' R2 U'` | U/D | F/B | 0 | 7c4e (13) | DR, FR | 4 + 4 − 4 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `L2 U F` | 4c4e | **9** | 12 |
| 2 | `L2 U F'` | 4c4e | **10** | 12 |
| 3 | `U L2 F` | 4c4e | **11** | 11 |
| 4 | `U L2 F'` | 4c4e | **11** | 10 |
| 5 | `D2 R U' B` | 4c4e | 12 | 12 |
| 6 | `D2 R U' B'` | 4c4e | 13 | 11 |
| 7 | `L' U L' F` | 5c4e | 13 | 12 |
| 8 | `L' U L' F'` | 5c4e | 13 | 13 |
| 9 | `L2 B2 U F` | 4c4e | **11** | 13 |
| 10 | `L2 B2 U F'` | 4c4e | **11** | 13 |
| 11 | `R U' D2 B` | 4c6e | 13 | 12 |
| 12 | `R U' D2 B'` | 4c6e | 14 | 13 |
| 13 | `U' D2 R2 B` | 4c4e | 12 | 11 |
| 14 | `U' D2 R2 B'` | 4c4e | 12 | 10 |
| 15 | `U' L2 U2 F` | 3c4e | 13 | 12 |
| 16 | `U' L2 U2 F'` | 3c4e | 13 | 11 |
| 17 | `U' R2 D2 B` | 3c4e | 13 | 11 |
| 18 | `U' R2 D2 B'` | 3c4e | 13 | 12 |
| 19 | `U2 L U' F` | 4c4e | 12 | 12 |
| 20 | `U2 L U' F'` | 4c4e | 13 | 12 |
| 21 | `F U F' U` | 5c4e | 12 | 11 |
| 22 | `F U F' U'` | 5c4e | 13 | 12 |
| 23 | `F' U F U` | 7c4e | 14 | 13 |
| 24 | `F' U F U'` | 7c4e | 13 | 12 |
| 25 | `F2 D R2 D` | 4c4e | 12 | 13 |
| 26 | `F2 D R2 D'` | 4c4e | 13 | 13 |
| 27 | `F2 U F2 U` | 4c4e | 12 | 12 |
| 28 | `F2 U F2 U'` | 4c4e | 13 | 12 |
| 29 | `R U' R' U` | 6c6e | 14 | 12 |
| 30 | `R U' R' U'` | 6c6e | 14 | 13 |
| 31 | `R' U' R U` | 6c4e | 14 | 12 |
| 32 | `R' U' R U'` | 6c4e | 13 | 12 |
| 33 | `R2 D' F2 D` | 4c4e | 12 | 12 |
| 34 | `R2 D' F2 D'` | 4c4e | 13 | 13 |
| 35 | `R2 U' R2 U` | 4c4e | 12 | 12 |
| 36 | `R2 U' R2 U'` | 4c4e | 13 | 13 |

Sub-12: 6 of 36 (#1, #2, #3, #4, #9, #10). Best: 9.

```
L2 U F L2 D' B2 D L (R)                // #1: DR on U/D, 1 + 3 + 5 = 9
L2 U F' U' L' D R' U2 R (R)            // #2: DR on U/D, 1 + 3 + 6 = 10
U L2 F L D2 R2 D B2 D' R (R)           // #3: DR on U/D, 1 + 3 + 7 = 11
U L2 F' L D2 R2 D B2 D' R (R)          // #4: DR on U/D, 1 + 3 + 7 = 11
D2 R U' B U D B2 R' U2 F2 R (R)        // #5: DR on U/D, 1 + 4 + 7 = 12
L2 B2 U F L2 B2 D2 R2 D' L (R)         // #9: DR on U/D, 1 + 4 + 6 = 11
L2 B2 U F' R2 F2 U2 R2 U L (R)         // #10: DR on U/D, 1 + 4 + 6 = 11
U' D2 R2 B D2 L2 D' B2 R2 U' R (R)     // #13: DR on U/D, 1 + 4 + 7 = 12
U' D2 R2 B' D2 L2 D' B2 R2 U' R (R)    // #14: DR on U/D, 1 + 4 + 7 = 12
U2 L U' F U D F2 R' F2 U2 R (R)        // #19: DR on U/D, 1 + 4 + 7 = 12
F U F' U F2 L2 F R' U2 F R (R)         // #21: DR on F/B, 1 + 4 + 7 = 12
F2 D R2 D B R2 L2 U2 F' B2 L (R)       // #25: DR on F/B, 1 + 4 + 7 = 12
F2 U F2 U F D2 F' B2 D2 U2 L (R)       // #27: DR on F/B, 1 + 4 + 7 = 12
R2 D' F2 D B D2 B U2 R2 F2 R (R)       // #33: DR on F/B, 1 + 4 + 7 = 12
R2 U' R2 U B' U2 L B' R2 D2 L (R)      // #35: DR on F/B, 1 + 4 + 7 = 12
```

</details>


This is the switch of the write-up's section 3.1. (R) B2 L is a 1+2, and after (R) there are 4 bad R/L edges.

- **The count.** 4 3-movers and 32 4-movers make 32 + 3 × 4 = 44. The rule says 85%, and switches with a count of 42+ give a sub-12 86% of the time. Worth it.
- **Edges at a glance.** Every EO above with 0 in the qt column has no R or L quarter turn, so it's 4e after (R) without looking. That's all four 3-movers and most of the list.
- **Edges by the rule.** `U2 L U' F` has an L. Its U/D case is 3c6e, and three red edges are among the 6 bad ones (BR, DR, FR), so after (R) it's 6 + 4 − 6 = 4. `R U' R' U` is 8c4e, with only DR bad among the red edges: 4 + 4 − 2 = 6, a step the wrong way.
- **What the edges don't tell you.** Most of this list is 4e after (R). The sub-12s are the four 3-movers and the `L2 B2 U F` pair; the corners decide which 4e cases come out short.

**2. Eight 8e cases that all become 4e**

```
L2 D' R2 U F2 L2 B2 R2 U2 B2 U L2 U' L2 R2 B' D2 L F L2 U L2 R' D' L2  // scramble
(L) D F2 U' R  // NISS EO on R/L, 1 + 4: switch, so L' goes in front of the scramble
```

After the switch the R/L axis has 4 bad edges (the ones `D F2 U' R` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad orange edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `D2 F U D` | U/D | F/B | 0 | 3c8e (12) | BL, DL, FL, UL | 8 + 4 − 8 = 4 |
| 2 | `D2 F U D'` | U/D | F/B | 0 | 3c8e (13) | BL, DL, FL, UL | 8 + 4 − 8 = 4 |
| 3 | `D2 F U' D` | U/D | F/B | 0 | 3c8e (13) | BL, DL, FL, UL | 8 + 4 − 8 = 4 |
| 4 | `D2 F U' D'` | U/D | F/B | 0 | 3c8e (12) | BL, DL, FL, UL | 8 + 4 − 8 = 4 |
| 5 | `D2 F' U D` | U/D | F/B | 0 | 3c8e (13) | BL, DL, FL, UL | 8 + 4 − 8 = 4 |
| 6 | `D2 F' U D'` | U/D | F/B | 0 | 3c8e (13) | BL, DL, FL, UL | 8 + 4 − 8 = 4 |
| 7 | `D2 F' U' D` | U/D | F/B | 0 | 3c8e (12) | BL, DL, FL, UL | 8 + 4 − 8 = 4 |
| 8 | `D2 F' U' D'` | U/D | F/B | 0 | 3c8e (13) | BL, DL, FL, UL | 8 + 4 − 8 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `D2 F U D` | 4c4e | **10** | 12 |
| 2 | `D2 F U D'` | 4c4e | **9** | 13 |
| 3 | `D2 F U' D` | 4c4e | **11** | 13 |
| 4 | `D2 F U' D'` | 4c4e | **10** | 12 |
| 5 | `D2 F' U D` | 4c4e | **11** | 13 |
| 6 | `D2 F' U D'` | 4c4e | **10** | 13 |
| 7 | `D2 F' U' D` | 4c4e | 12 | 12 |
| 8 | `D2 F' U' D'` | 4c4e | **11** | 13 |

Sub-12: 7 of 8 (#1, #2, #3, #4, #5, #6, #8). Best: 9.

```
D2 F U D F B' L2 B' L (L)          // #1: DR on F/B, 1 + 4 + 5 = 10
D2 F U D' F U2 F2 R (L)            // #2: DR on F/B, 1 + 4 + 4 = 9
D2 F U' D D2 F' B L2 B' R (L)      // #3: DR on F/B, 1 + 4 + 6 = 11
= D2 F U' D' F' B L2 B' R (L)      // merges into the EO: 10, the line of #4
D2 F U' D' F' B L2 B' R (L)        // #4: DR on F/B, 1 + 4 + 5 = 10
D2 F' U D F' B R2 D2 B' R (L)      // #5: DR on F/B, 1 + 4 + 6 = 11
D2 F' U D' L2 F U2 F2 R (L)        // #6: DR on F/B, 1 + 4 + 5 = 10
D2 F' U' D U2 F' B R2 D2 B' R (L)  // #7: DR on F/B, 1 + 4 + 7 = 12
= D2 F' U D F' B R2 D2 B' R (L)    // merges into the EO: 11, the line of #5
D2 F' U' D' R' F2 R2 U2 B L (L)    // #8: DR on F/B, 1 + 4 + 6 = 11
```

</details>


(L) D F2 U' R is a 1+4 with 4 bad R/L edges after (L), and the list is one family of eight U/D EOs.

- **The count** is 8: a switch like this gives a sub-12 28% of the time. Not much on paper.
- **The edges.** None of the eight has an R or L quarter turn, so all eight are 4e after (L) at a glance. The rule agrees. The normal search showed 3c8e on F/B, and all four orange edges are among the 8 bad ones, so it's 8 + 4 − 8 = 4.
- **The answer.** 7 of the 8 are sub-12, the best a 9. Their linear DRs on F/B were 12 and 13, so a short linear DR on the target axis isn't what to look for.

**3. A NISS EO that leaves 8 bad edges**

```
D B2 U B2 L2 D2 B2 L2 F2 D R2 D' B' L' D R2 F U2 L B' F  // scramble
(B') B D F  // NISS EO on F/B, 1 + 3: switch, so B goes in front of the scramble
```

After the switch the F/B axis has 8 bad edges (the ones `B D F` fixes). On the other two axes: 10 4-movers, a count of 10. A switch with a count of 10–12 gives a sub-12 40% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `B' D' F R` | R/L | U/D | 2 | 4c4e (9) | BL, BR, DB | 4 + 4 − 6 = 2 |
| 2 | `B' D' F R'` | R/L | U/D | 2 | 4c4e (10) | BL, BR, DB | 4 + 4 − 6 = 2 |
| 3 | `F B' D' R` | R/L | U/D | 2 | 5c4e (13) | BL, BR, DB | 4 + 4 − 6 = 2 |
| 4 | `F B' D' R'` | R/L | U/D | 2 | 5c4e (12) | BL, BR, DB | 4 + 4 − 6 = 2 |
| 5 | `F R2 U R` | R/L | U/D | 1 | 8c4e (12) | BL | 4 + 4 − 2 = 6 |
| 6 | `F R2 U R'` | R/L | U/D | 1 | 8c4e (12) | BL | 4 + 4 − 2 = 6 |
| 7 | `R' F U R` | R/L | U/D | 1 | 6c4e (12) | none | 4 + 4 − 0 = 8 |
| 8 | `R' F U R'` | R/L | U/D | 1 | 6c4e (12) | none | 4 + 4 − 0 = 8 |
| 9 | `R2 B' U' R` | R/L | U/D | 1 | 3c4e (11) | BL, BR | 4 + 4 − 4 = 4 |
| 10 | `R2 B' U' R'` | R/L | U/D | 1 | 3c4e (10) | BL, BR | 4 + 4 − 4 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `B' D' F R` | 5c2e | 13 | 9 |
| 2 | `B' D' F R'` | 5c2e | 13 | 10 |
| 3 | `F B' D' R` | 3c2e | **10** | 13 |
| 4 | `F B' D' R'` | 3c2e | **11** | 12 |
| 5 | `F R2 U R` | 6c6e | 12 | 12 |
| 6 | `F R2 U R'` | 6c6e | 13 | 12 |
| 7 | `R' F U R` | 5c8e | 14 | 12 |
| 8 | `R' F U R'` | 5c8e | 13 | 12 |
| 9 | `R2 B' U' R` | 6c4e | 13 | 11 |
| 10 | `R2 B' U' R'` | 6c4e | 13 | 10 |

Sub-12: 2 of 10 (#3, #4). Best: 10.

```
F B' D' R U' D' F' D' F (B')       // #3: DR on U/D, 1 + 4 + 5 = 10
F B' D' R' R2 U' D' F' D' F (B')   // #4: DR on U/D, 1 + 4 + 6 = 11
= F B' D' R U' D' F' D' F (B')     // merges into the EO: 10, the line of #3
F R2 U R U' B U D2 F' D' F (B')    // #5: DR on U/D, 1 + 4 + 7 = 12
```

</details>


(B') B D F is a 1+3 that leaves 8 bad F/B edges after (B'), the worst count at a glance. But every EO here has an F or B quarter turn, so the glance doesn't apply, and the rule tells them apart.

- **The count** is 10: 40% for a switch like this, a bit less with 8 bad edges on the NISS EO (write-up, 4.4).
- **Three bad blue edges.** `B' D' F R` and `F B' D' R` each have BL, BR, DB among their 4 bad U/D edges: 4 + 4 − 6 = 2. Both are 2e after (B').
- **No bad blue edge.** `R' F U R` has none: 4 + 4 − 0 = 8.
- **The answer.** `F B' D' R` was a 13 on U/D without the premove and is a 10 after it (3c2e). `B' D' F R`, the best linear DR on the list at 9, is a 13 after it (5c2e): the same edges, worse corners.

## Part 2. 100 switches as they come

**1.**

```
L2 B2 R2 U R2 U' L2 U B2 R2 U2 L2 R2 F' D2 U B2 L D2 B' D2 R U  // scramble
(F') R L2 U' F  // NISS EO on F/B, 1 + 4: switch, so F goes in front of the scramble
```

After the switch the F/B axis has 4 bad edges (the ones `R L2 U' F` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad green edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `R B U L` | R/L | U/D | 1 | 6c6e (12) | DF, FR | 6 + 4 − 4 = 6 |
| 2 | `R B U L'` | R/L | U/D | 1 | 6c6e (12) | DF, FR | 6 + 4 − 4 = 6 |
| 3 | `R' B U L` | R/L | U/D | 1 | 7c8e (11) | DF, FL, FR, UF | 8 + 4 − 8 = 4 |
| 4 | `R' B U L'` | R/L | U/D | 1 | 7c8e (12) | DF, FL, FR, UF | 8 + 4 − 8 = 4 |
| 5 | `U' R B L` | R/L | U/D | 1 | 8c4e (13) | FR | 4 + 4 − 2 = 6 |
| 6 | `U' R B L'` | R/L | U/D | 1 | 8c4e (14) | FR | 4 + 4 − 2 = 6 |
| 7 | `U' R' B L` | R/L | U/D | 1 | 6c6e (11) | DF, FL, FR | 6 + 4 − 6 = 4 |
| 8 | `U' R' B L'` | R/L | U/D | 1 | 6c6e (12) | DF, FL, FR | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `R B U L` | 4c6e | 13 | 12 |
| 2 | `R B U L'` | 4c6e | 13 | 12 |
| 3 | `R' B U L` | 6c4e | 13 | 11 |
| 4 | `R' B U L'` | 6c4e | 13 | 12 |
| 5 | `U' R B L` | 6c6e | 12 | 13 |
| 6 | `U' R B L'` | 6c6e | 13 | 14 |
| 7 | `U' R' B L` | 6c4e | 13 | 11 |
| 8 | `U' R' B L'` | 6c4e | 14 | 12 |

Sub-12: 0 of 8. Best: 12.

```
U' R B L B' D2 L2 B2 U2 D F (F')    // #5: DR on U/D, 1 + 4 + 7 = 12
```

</details>

**2.**

```
B2 U2 R2 F2 L2 R2 U F2 U B2 L2 F2 D' L' D F2 L2 R' F' L2 R D' R'  // scramble
(F) B' D F B  // NISS EO on F/B, 1 + 4: switch, so F' goes in front of the scramble
```

After the switch the F/B axis has 6 bad edges (the ones `B' D F B` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad green edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `F L D2 R` | R/L | U/D | 1 | 7c4e (12) | FL, FR | 4 + 4 − 4 = 4 |
| 2 | `F L D2 R'` | R/L | U/D | 1 | 7c4e (11) | FL, FR | 4 + 4 − 4 = 4 |
| 3 | `F R F2 L` | R/L | U/D | 1 | 7c4e (13) | FL, FR | 4 + 4 − 4 = 4 |
| 4 | `F R F2 L'` | R/L | U/D | 1 | 7c4e (12) | FL, FR | 4 + 4 − 4 = 4 |
| 5 | `L D2 F R` | R/L | U/D | 1 | 7c4e (12) | FR | 4 + 4 − 2 = 6 |
| 6 | `L D2 F R'` | R/L | U/D | 1 | 7c4e (12) | FR | 4 + 4 − 2 = 6 |
| 7 | `L F D2 R` | R/L | U/D | 1 | 6c4e (11) | FR | 4 + 4 − 2 = 6 |
| 8 | `L F D2 R'` | R/L | U/D | 1 | 6c4e (12) | FR | 4 + 4 − 2 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `F L D2 R` | 4c4e | 14 | 12 |
| 2 | `F L D2 R'` | 4c4e | 14 | 11 |
| 3 | `F R F2 L` | 4c4e | 14 | 13 |
| 4 | `F R F2 L'` | 4c4e | 14 | 12 |
| 5 | `L D2 F R` | 4c6e | 13 | 12 |
| 6 | `L D2 F R'` | 4c6e | 12 | 12 |
| 7 | `L F D2 R` | 4c6e | 14 | 11 |
| 8 | `L F D2 R'` | 4c6e | 14 | 12 |

Sub-12: 0 of 8. Best: 12.

```
L D2 F R' D R2 F U2 B D B (F)    // #6: DR on U/D, 1 + 4 + 7 = 12
```

</details>

**3.**

```
L2 F2 R2 F2 D R2 D2 R2 U B2 R2 B2 D2 L' F U2 L' F2 R F2 D B2  // scramble
(U) D R' L2 U  // NISS EO on U/D, 1 + 4: switch, so U' goes in front of the scramble
```

After the switch the U/D axis has 6 bad edges (the ones `D R' L2 U` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of U/D in the EO | Linear case on the DR axis (turns in all) | Bad white edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `R2 L' U' B` | F/B | R/L | 1 | 5c4e (11) | UB, UL | 4 + 4 − 4 = 4 |
| 2 | `R2 L' U' B'` | F/B | R/L | 1 | 5c4e (12) | UB, UL | 4 + 4 − 4 = 4 |
| 3 | `U' D2 L' F` | F/B | R/L | 1 | 8c4e (12) | UB | 4 + 4 − 2 = 6 |
| 4 | `U' D2 L' F'` | F/B | R/L | 1 | 8c4e (13) | UB | 4 + 4 − 2 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `R2 L' U' B` | 4c4e | 13 | 11 |
| 2 | `R2 L' U' B'` | 4c4e | 13 | 12 |
| 3 | `U' D2 L' F` | 6c6e | 12 | 12 |
| 4 | `U' D2 L' F'` | 6c6e | 12 | 13 |

Sub-12: 0 of 4. Best: 12.

```
U' D2 L' F R2 B2 U' L B2 R U (U)      // #3: DR on R/L, 1 + 4 + 7 = 12
U' D2 L' F' U2 L' D U' R' F2 U (U)    // #4: DR on R/L, 1 + 4 + 7 = 12
```

</details>

**4.**

```
F2 D B2 D2 L2 B2 D' B2 U' L2 U L2 F2 U2 L' D2 R B' R2 F D F' R' U2  // scramble
(D) F' B R D  // NISS EO on U/D, 1 + 4: switch, so D' goes in front of the scramble
```

After the switch the U/D axis has 4 bad edges (the ones `F' B R D` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of U/D in the EO | Linear case on the DR axis (turns in all) | Bad yellow edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `R D L2 F` | F/B | R/L | 1 | 6c2e (12) | DR | 2 + 4 − 2 = 4 |
| 2 | `R D L2 F'` | F/B | R/L | 1 | 6c2e (11) | DR | 2 + 4 − 2 = 4 |
| 3 | `R L' D F` | F/B | R/L | 1 | 6c4e (12) | DF, DR | 4 + 4 − 4 = 4 |
| 4 | `R L' D F'` | F/B | R/L | 1 | 6c4e (11) | DF, DR | 4 + 4 − 4 = 4 |
| 5 | `R' U2 D' B` | F/B | R/L | 1 | 7c4e (12) | DB, DR | 4 + 4 − 4 = 4 |
| 6 | `R' U2 D' B'` | F/B | R/L | 1 | 7c4e (13) | DB, DR | 4 + 4 − 4 = 4 |
| 7 | `U2 R' D' B` | F/B | R/L | 1 | 5c4e (11) | DB, DR | 4 + 4 − 4 = 4 |
| 8 | `U2 R' D' B'` | F/B | R/L | 1 | 5c4e (11) | DB, DR | 4 + 4 − 4 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `R D L2 F` | 5c4e | 13 | 12 |
| 2 | `R D L2 F'` | 5c4e | 14 | 11 |
| 3 | `R L' D F` | 5c4e | 13 | 12 |
| 4 | `R L' D F'` | 5c4e | 14 | 11 |
| 5 | `R' U2 D' B` | 6c4e | 14 | 12 |
| 6 | `R' U2 D' B'` | 6c4e | 14 | 13 |
| 7 | `U2 R' D' B` | 5c4e | 13 | 11 |
| 8 | `U2 R' D' B'` | 5c4e | 13 | 11 |

Sub-12: 0 of 8. Best: 13.


</details>

**5.**

```
L2 R2 D' B2 D B2 D' R2 D L2 F2 D' F2 L2 U' F' U B U' B' L U' B' D' U'  // scramble
(L') R' L B R  // NISS EO on R/L, 1 + 4: switch, so L goes in front of the scramble
```

After the switch the R/L axis has 6 bad edges (the ones `R' L B R` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad orange edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `B U' D F` | F/B | U/D | 0 | 7c4e (12) | FL | 4 + 4 − 2 = 6 |
| 2 | `B U' D F'` | F/B | U/D | 0 | 7c4e (13) | FL | 4 + 4 − 2 = 6 |
| 3 | `B' U' D F` | F/B | U/D | 0 | 7c4e (12) | FL | 4 + 4 − 2 = 6 |
| 4 | `B' U' D F'` | F/B | U/D | 0 | 7c4e (12) | FL | 4 + 4 − 2 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `B U' D F` | 7c6e | 13 | 12 |
| 2 | `B U' D F'` | 7c6e | 13 | 13 |
| 3 | `B' U' D F` | 4c6e | 14 | 12 |
| 4 | `B' U' D F'` | 4c6e | 14 | 12 |

Sub-12: 0 of 4. Best: 13.


</details>

**6.**

```
R2 B2 D' B2 F2 U2 L2 U' B2 D L2 R' F U' F D2 L U L2 R' D'  // scramble
(L) B D B L  // NISS EO on R/L, 1 + 4: switch, so L' goes in front of the scramble
```

After the switch the R/L axis has 4 bad edges (the ones `B D B L` fixes). On the other two axes: 10 4-movers, a count of 10. A switch with a count of 10–12 gives a sub-12 40% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad orange edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `D F R F` | F/B | U/D | 1 | 7c4e (12) | BL | 4 + 4 − 2 = 6 |
| 2 | `D F R F'` | F/B | U/D | 1 | 7c4e (13) | BL | 4 + 4 − 2 = 6 |
| 3 | `D' F' L' F` | F/B | U/D | 1 | 4c4e (11) | BL, DL | 4 + 4 − 4 = 4 |
| 4 | `D' F' L' F'` | F/B | U/D | 1 | 4c4e (10) | BL, DL | 4 + 4 − 4 = 4 |
| 5 | `U F L F` | F/B | U/D | 1 | 6c4e (11) | BL | 4 + 4 − 2 = 6 |
| 6 | `U F L F'` | F/B | U/D | 1 | 6c4e (12) | BL | 4 + 4 − 2 = 6 |
| 7 | `U' F' R' F` | F/B | U/D | 1 | 3c4e (11) | BL | 4 + 4 − 2 = 6 |
| 8 | `U' F' R' F'` | F/B | U/D | 1 | 3c4e (12) | BL | 4 + 4 − 2 = 6 |
| 9 | `D' L2 F U` | U/D | F/B | 0 | 5c4e (10) | BL, UL | 4 + 4 − 4 = 4 |
| 10 | `D' L2 F U'` | U/D | F/B | 0 | 5c4e (11) | BL, UL | 4 + 4 − 4 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `D F R F` | 7c6e | 13 | 12 |
| 2 | `D F R F'` | 7c6e | 14 | 13 |
| 3 | `D' F' L' F` | 5c4e | 13 | 11 |
| 4 | `D' F' L' F'` | 5c4e | 13 | 10 |
| 5 | `U F L F` | 8c6e | 14 | 11 |
| 6 | `U F L F'` | 8c6e | 13 | 12 |
| 7 | `U' F' R' F` | 5c6e | 12 | 11 |
| 8 | `U' F' R' F'` | 5c6e | 12 | 12 |
| 9 | `D' L2 F U` | 4c4e | **10** | 10 |
| 10 | `D' L2 F U'` | 4c4e | **9** | 11 |

Sub-12: 2 of 10 (#9, #10). Best: 9.

```
U' F' R' F R' D' L' B2 U' D R (L)    // #7: DR on U/D, 1 + 4 + 7 = 12
U' F' R' F' L U R2 B2 L D R (L)      // #8: DR on U/D, 1 + 4 + 7 = 12
D' L2 F U R2 B2 D2 U2 R (L)          // #9: DR on F/B, 1 + 4 + 5 = 10
D' L2 F U' D2 R2 B2 R (L)            // #10: DR on F/B, 1 + 4 + 4 = 9
```

</details>

**7.**

```
U F2 L2 B2 F2 D2 R2 U' F2 U R2 D' R2 F2 R' B L' F U B2 F2 U2 F U'  // scramble
(F) D' R F B  // NISS EO on F/B, 1 + 4: switch, so F' goes in front of the scramble
```

After the switch the F/B axis has 8 bad edges (the ones `D' R F B` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad green edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `L D B2 U` | U/D | R/L | 0 | 6c6e (12) | DF | 6 + 4 − 2 = 8 |
| 2 | `L D B2 U'` | U/D | R/L | 0 | 6c6e (12) | DF | 6 + 4 − 2 = 8 |
| 3 | `L U R2 D` | U/D | R/L | 0 | 6c6e (11) | DF | 6 + 4 − 2 = 8 |
| 4 | `L U R2 D'` | U/D | R/L | 0 | 6c6e (12) | DF | 6 + 4 − 2 = 8 |
| 5 | `L' D B2 U` | U/D | R/L | 0 | 6c6e (12) | DF | 6 + 4 − 2 = 8 |
| 6 | `L' D B2 U'` | U/D | R/L | 0 | 6c6e (12) | DF | 6 + 4 − 2 = 8 |
| 7 | `L' U R2 D` | U/D | R/L | 0 | 6c6e (11) | DF | 6 + 4 − 2 = 8 |
| 8 | `L' U R2 D'` | U/D | R/L | 0 | 6c6e (12) | DF | 6 + 4 − 2 = 8 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `L D B2 U` | 6c8e | 12 | 12 |
| 2 | `L D B2 U'` | 6c8e | 13 | 12 |
| 3 | `L U R2 D` | 6c8e | 12 | 11 |
| 4 | `L U R2 D'` | 6c8e | 12 | 12 |
| 5 | `L' D B2 U` | 6c8e | 13 | 12 |
| 6 | `L' D B2 U'` | 6c8e | 13 | 12 |
| 7 | `L' U R2 D` | 6c8e | 13 | 11 |
| 8 | `L' U R2 D'` | 6c8e | 14 | 12 |

Sub-12: 0 of 8. Best: 12.

```
L D B2 U L' U2 B R2 F2 L F (F)     // #1: DR on R/L, 1 + 4 + 7 = 12
L U R2 D B' L' U2 B U2 R' F (F)    // #3: DR on R/L, 1 + 4 + 7 = 12
L U R2 D' B' R' L2 F L U2 B (F)    // #4: DR on R/L, 1 + 4 + 7 = 12
```

</details>

**8.**

```
D2 R2 F2 L2 F2 D L2 U R2 D2 R2 U' F' R U' B2 L2 R' U' L F'  // scramble
(U') U L D  // NISS EO on U/D, 1 + 3: switch, so U goes in front of the scramble
```

After the switch the U/D axis has 8 bad edges (the ones `U L D` fixes). On the other two axes: 6 4-movers, a count of 6. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of U/D in the EO | Linear case on the DR axis (turns in all) | Bad white edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `B2 U2 R' F` | F/B | R/L | 0 | 5c4e (12) | none | 4 + 4 − 0 = 8 |
| 2 | `B2 U2 R' F'` | F/B | R/L | 0 | 5c4e (11) | none | 4 + 4 − 0 = 8 |
| 3 | `F2 D2 L F` | F/B | R/L | 0 | 6c4e (11) | none | 4 + 4 − 0 = 8 |
| 4 | `F2 D2 L F'` | F/B | R/L | 0 | 6c4e (10) | none | 4 + 4 − 0 = 8 |
| 5 | `F2 L D2 F` | F/B | R/L | 0 | 5c4e (11) | none | 4 + 4 − 0 = 8 |
| 6 | `F2 L D2 F'` | F/B | R/L | 0 | 5c4e (11) | none | 4 + 4 − 0 = 8 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `B2 U2 R' F` | 6c8e | 13 | 12 |
| 2 | `B2 U2 R' F'` | 6c8e | 13 | 11 |
| 3 | `F2 D2 L F` | 5c8e | 13 | 11 |
| 4 | `F2 D2 L F'` | 5c8e | 13 | 10 |
| 5 | `F2 L D2 F` | 6c8e | 12 | 11 |
| 6 | `F2 L D2 F'` | 6c8e | 13 | 11 |

Sub-12: 0 of 6. Best: 12.

```
F2 L D2 F L' B2 D2 U' R' L D (U')    // #5: DR on R/L, 1 + 4 + 7 = 12
```

</details>

**9.**

```
D2 R2 D F2 D R2 D' L2 D F2 D L2 U' B2 L2 B' D R' B D' F2 U' B2 L U'  // scramble
(B') U2 B R' F  // NISS EO on F/B, 1 + 4: switch, so B goes in front of the scramble
```

After the switch the F/B axis has 8 bad edges (the ones `U2 B R' F` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `D F' U' L` | R/L | U/D | 1 | 4c4e (12) | none | 4 + 4 − 0 = 8 |
| 2 | `D F' U' L'` | R/L | U/D | 1 | 4c4e (12) | none | 4 + 4 − 0 = 8 |
| 3 | `F' U' D L` | R/L | U/D | 1 | 3c4e (10) | DB | 4 + 4 − 2 = 6 |
| 4 | `F' U' D L'` | R/L | U/D | 1 | 3c4e (11) | DB | 4 + 4 − 2 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `D F' U' L` | 6c8e | 13 | 12 |
| 2 | `D F' U' L'` | 6c8e | 13 | 12 |
| 3 | `F' U' D L` | 6c6e | 13 | 10 |
| 4 | `F' U' D L'` | 6c6e | 12 | 11 |

Sub-12: 0 of 4. Best: 12.

```
F' U' D L' D' L2 U' B' F U F (B')    // #4: DR on U/D, 1 + 4 + 7 = 12
```

</details>

**10.**

```
R2 U' L2 R2 F2 D2 R2 D L2 D R2 F2 U' F' D' R B2 U L D B L2 D  // scramble
(F) U D L2 B  // NISS EO on F/B, 1 + 4: switch, so F' goes in front of the scramble
```

After the switch the F/B axis has 4 bad edges (the ones `U D L2 B` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad green edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `R' F' U L` | R/L | U/D | 1 | 6c6e (12) | FL, FR | 6 + 4 − 4 = 6 |
| 2 | `R' F' U L'` | R/L | U/D | 1 | 6c6e (12) | FL, FR | 6 + 4 − 4 = 6 |
| 3 | `R' U F2 L` | R/L | U/D | 0 | 4c6e (11) | DF, FL, FR | 6 + 4 − 6 = 4 |
| 4 | `R' U F2 L'` | R/L | U/D | 0 | 4c6e (12) | DF, FL, FR | 6 + 4 − 6 = 4 |
| 5 | `U L' U2 R` | R/L | U/D | 0 | 4c6e (11) | DF, FL, FR | 6 + 4 − 6 = 4 |
| 6 | `U L' U2 R'` | R/L | U/D | 0 | 4c6e (12) | DF, FL, FR | 6 + 4 − 6 = 4 |
| 7 | `U R' F2 L` | R/L | U/D | 0 | 4c6e (11) | DF, FL, FR | 6 + 4 − 6 = 4 |
| 8 | `U R' F2 L'` | R/L | U/D | 0 | 4c6e (12) | DF, FL, FR | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `R' F' U L` | 7c6e | 13 | 12 |
| 2 | `R' F' U L'` | 7c6e | 13 | 12 |
| 3 | `R' U F2 L` | 6c4e | 13 | 11 |
| 4 | `R' U F2 L'` | 6c4e | 13 | 12 |
| 5 | `U L' U2 R` | 4c4e | 13 | 11 |
| 6 | `U L' U2 R'` | 4c4e | 13 | 12 |
| 7 | `U R' F2 L` | 4c4e | 13 | 11 |
| 8 | `U R' F2 L'` | 4c4e | 13 | 12 |

Sub-12: 0 of 8. Best: 13.


</details>

**11.**

```
R2 D' B2 U R2 U' F2 R2 D B2 U2 B2 F2 U2 B' L B' D' L' D2 L F' L F2  // scramble
(U) F B2 R U  // NISS EO on U/D, 1 + 4: switch, so U' goes in front of the scramble
```

After the switch the U/D axis has 4 bad edges (the ones `F B2 R U` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of U/D in the EO | Linear case on the DR axis (turns in all) | Bad white edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `F B L B` | F/B | R/L | 0 | 8c4e (12) | UB, UR | 4 + 4 − 4 = 4 |
| 2 | `F B L B'` | F/B | R/L | 0 | 8c4e (12) | UB, UR | 4 + 4 − 4 = 4 |
| 3 | `F' B L B` | F/B | R/L | 0 | 7c4e (12) | UB, UR | 4 + 4 − 4 = 4 |
| 4 | `F' B L B'` | F/B | R/L | 0 | 7c4e (12) | UB, UR | 4 + 4 − 4 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `F B L B` | 5c4e | 13 | 12 |
| 2 | `F B L B'` | 5c4e | 14 | 12 |
| 3 | `F' B L B` | 6c4e | 13 | 12 |
| 4 | `F' B L B'` | 6c4e | 14 | 12 |

Sub-12: 0 of 4. Best: 13.


</details>

**12.**

```
B2 D2 L2 B2 U' L2 R2 B2 L2 U L2 D2 F2 U' R' D F' L' D' L2 R' B' R2 U'  // scramble
(U') F2 B' R U  // NISS EO on U/D, 1 + 4: switch, so U goes in front of the scramble
```

After the switch the U/D axis has 4 bad edges (the ones `F2 B' R U` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of U/D in the EO | Linear case on the DR axis (turns in all) | Bad white edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `R L B' R` | R/L | F/B | 0 | 8c6e (12) | UF, UL, UR | 6 + 4 − 6 = 4 |
| 2 | `R L B' R'` | R/L | F/B | 0 | 8c6e (11) | UF, UL, UR | 6 + 4 − 6 = 4 |
| 3 | `R L' B' R` | R/L | F/B | 0 | 8c6e (10) | UF, UL, UR | 6 + 4 − 6 = 4 |
| 4 | `R L' B' R'` | R/L | F/B | 0 | 8c6e (11) | UF, UL, UR | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `R L B' R` | 7c4e | 13 | 12 |
| 2 | `R L B' R'` | 7c4e | 13 | 11 |
| 3 | `R L' B' R` | 6c4e | 14 | 10 |
| 4 | `R L' B' R'` | 6c4e | 13 | 11 |

Sub-12: 0 of 4. Best: 13.


</details>

**13.**

```
R2 D L2 U L2 U B2 L2 D2 B2 U B2 L2 U L' D B L R' B' R2 F' U2  // scramble
(D) F R2 B' D  // NISS EO on U/D, 1 + 4: switch, so D' goes in front of the scramble
```

After the switch the U/D axis has 4 bad edges (the ones `F R2 B' D` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of U/D in the EO | Linear case on the DR axis (turns in all) | Bad yellow edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `R D F' L` | R/L | F/B | 1 | 6c8e (12) | DB, DL, DR | 8 + 4 − 6 = 6 |
| 2 | `R D F' L'` | R/L | F/B | 1 | 6c8e (13) | DB, DL, DR | 8 + 4 − 6 = 6 |
| 3 | `R F' D L` | R/L | F/B | 1 | 6c6e (12) | DB, DR | 6 + 4 − 4 = 6 |
| 4 | `R F' D L'` | R/L | F/B | 1 | 6c6e (12) | DB, DR | 6 + 4 − 4 = 6 |
| 5 | `R' D F' L` | R/L | F/B | 1 | 5c6e (11) | DB, DL, DR | 6 + 4 − 6 = 4 |
| 6 | `R' D F' L'` | R/L | F/B | 1 | 5c6e (12) | DB, DL, DR | 6 + 4 − 6 = 4 |
| 7 | `R' F' D L` | R/L | F/B | 1 | 6c4e (12) | DB, DR | 4 + 4 − 4 = 4 |
| 8 | `R' F' D L'` | R/L | F/B | 1 | 6c4e (12) | DB, DR | 4 + 4 − 4 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `R D F' L` | 4c6e | 13 | 12 |
| 2 | `R D F' L'` | 4c6e | 13 | 13 |
| 3 | `R F' D L` | 6c6e | 12 | 12 |
| 4 | `R F' D L'` | 6c6e | 12 | 12 |
| 5 | `R' D F' L` | 2c4e | 12 | 11 |
| 6 | `R' D F' L'` | 2c4e | 13 | 12 |
| 7 | `R' F' D L` | 6c4e | 12 | 12 |
| 8 | `R' F' D L'` | 6c4e | 13 | 12 |

Sub-12: 0 of 8. Best: 12.

```
R F' D L B U L2 D R2 F' U (D)      // #3: DR on F/B, 1 + 4 + 7 = 12
R F' D L' B U2 B U D' F' D (D)     // #4: DR on F/B, 1 + 4 + 7 = 12
R' D F' L B U' B2 L2 D R2 U (D)    // #5: DR on F/B, 1 + 4 + 7 = 12
R' F' D L F2 U B' L2 U B' D (D)    // #7: DR on F/B, 1 + 4 + 7 = 12
```

</details>

**14.**

```
F2 U' B2 U' B2 D B2 U L2 U R2 U2 R' B' D' L R' F' D' F' R2 U  // scramble
(R') U F' U' L  // NISS EO on R/L, 1 + 4: switch, so R goes in front of the scramble
```

After the switch the R/L axis has 4 bad edges (the ones `U F' U' L` fixes). On the other two axes: 6 4-movers, a count of 6. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad red edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `D' R2 F D` | U/D | F/B | 0 | 6c6e (11) | BR, DR, UR | 6 + 4 − 6 = 4 |
| 2 | `D' R2 F D'` | U/D | F/B | 0 | 6c6e (12) | BR, DR, UR | 6 + 4 − 6 = 4 |
| 3 | `D2 B' R2 D` | U/D | F/B | 0 | 6c6e (12) | BR, DR, UR | 6 + 4 − 6 = 4 |
| 4 | `D2 B' R2 D'` | U/D | F/B | 0 | 6c6e (12) | BR, DR, UR | 6 + 4 − 6 = 4 |
| 5 | `D2 R B' D` | U/D | F/B | 1 | 5c8e (12) | BR, DR, FR, UR | 8 + 4 − 8 = 4 |
| 6 | `D2 R B' D'` | U/D | F/B | 1 | 5c8e (12) | BR, DR, FR, UR | 8 + 4 − 8 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `D' R2 F D` | 6c4e | 12 | 11 |
| 2 | `D' R2 F D'` | 6c4e | 13 | 12 |
| 3 | `D2 B' R2 D` | 7c4e | 14 | 12 |
| 4 | `D2 B' R2 D'` | 7c4e | 14 | 12 |
| 5 | `D2 R B' D` | 6c4e | 14 | 12 |
| 6 | `D2 R B' D'` | 6c4e | 14 | 12 |

Sub-12: 0 of 6. Best: 12.

```
D' R2 F D F B L B' L2 B' L (R')    // #1: DR on F/B, 1 + 4 + 7 = 12
```

</details>

**15.**

```
U B2 D' F2 D L2 D2 F2 D' R2 B2 D' L2 B2 R' B2 F' D' B' L2 B2 F' L R'  // scramble
(R') U2 D F' L  // NISS EO on R/L, 1 + 4: switch, so R goes in front of the scramble
```

After the switch the R/L axis has 4 bad edges (the ones `U2 D F' L` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad red edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `D F B' U` | U/D | F/B | 0 | 5c6e (13) | BR, DR, UR | 6 + 4 − 6 = 4 |
| 2 | `D F B' U'` | U/D | F/B | 0 | 5c6e (12) | BR, DR, UR | 6 + 4 − 6 = 4 |
| 3 | `D' F B' U` | U/D | F/B | 0 | 7c6e (12) | BR, DR, UR | 6 + 4 − 6 = 4 |
| 4 | `D' F B' U'` | U/D | F/B | 0 | 7c6e (11) | BR, DR, UR | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `D F B' U` | 6c4e | 12 | 13 |
| 2 | `D F B' U'` | 6c4e | 12 | 12 |
| 3 | `D' F B' U` | 7c4e | 13 | 12 |
| 4 | `D' F B' U'` | 7c4e | 12 | 11 |

Sub-12: 0 of 4. Best: 12.

```
D F B' U D2 F2 B R F' B' R (R')        // #1: DR on F/B, 1 + 4 + 7 = 12
D F B' U' B2 L2 F L F' B' L (R')       // #2: DR on F/B, 1 + 4 + 7 = 12
D' F B' U' B' D2 F2 L' F' B2 L (R')    // #4: DR on F/B, 1 + 4 + 7 = 12
```

</details>

**16.**

```
U2 F2 D' L2 D' B2 U2 L2 B2 D' L2 D' R2 U2 R' B' U2 F' U' R2 U2 R' F' U2  // scramble
(F) R2 F U' B  // NISS EO on F/B, 1 + 4: switch, so F' goes in front of the scramble
```

After the switch the F/B axis has 8 bad edges (the ones `R2 F U' B` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad green edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `L D R2 U` | U/D | R/L | 0 | 6c8e (11) | DF, UF | 8 + 4 − 4 = 8 |
| 2 | `L D R2 U'` | U/D | R/L | 0 | 6c8e (11) | DF, UF | 8 + 4 − 4 = 8 |
| 3 | `L U F2 D` | U/D | R/L | 0 | 6c8e (12) | DF, UF | 8 + 4 − 4 = 8 |
| 4 | `L U F2 D'` | U/D | R/L | 0 | 6c8e (12) | DF, UF | 8 + 4 − 4 = 8 |
| 5 | `L' D R2 U` | U/D | R/L | 0 | 4c8e (13) | DF, UF | 8 + 4 − 4 = 8 |
| 6 | `L' D R2 U'` | U/D | R/L | 0 | 4c8e (13) | DF, UF | 8 + 4 − 4 = 8 |
| 7 | `L' U F2 D` | U/D | R/L | 0 | 4c8e (12) | DF, UF | 8 + 4 − 4 = 8 |
| 8 | `L' U F2 D'` | U/D | R/L | 0 | 4c8e (13) | DF, UF | 8 + 4 − 4 = 8 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `L D R2 U` | 6c8e | 13 | 11 |
| 2 | `L D R2 U'` | 6c8e | 13 | 11 |
| 3 | `L U F2 D` | 6c8e | 13 | 12 |
| 4 | `L U F2 D'` | 6c8e | 13 | 12 |
| 5 | `L' D R2 U` | 5c8e | 13 | 13 |
| 6 | `L' D R2 U'` | 5c8e | 14 | 13 |
| 7 | `L' U F2 D` | 5c8e | 14 | 12 |
| 8 | `L' U F2 D'` | 5c8e | 14 | 13 |

Sub-12: 0 of 8. Best: 13.


</details>

**17.**

```
U R2 U L2 F2 L2 R2 U' R2 B2 D2 R2 D R' B2 U B D' U L' D2 F2 U2  // scramble
(B) U R' B  // NISS EO on F/B, 1 + 3: switch, so B' goes in front of the scramble
```

After the switch the F/B axis has 4 bad edges (the ones `U R' B` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `B' L' B2 R` | R/L | U/D | 1 | 3c6e (12) | BL, BR, UB | 6 + 4 − 6 = 4 |
| 2 | `B' L' B2 R'` | R/L | U/D | 1 | 3c6e (12) | BL, BR, UB | 6 + 4 − 6 = 4 |
| 3 | `B' R' U2 L` | R/L | U/D | 1 | 3c6e (12) | BL, BR, UB | 6 + 4 − 6 = 4 |
| 4 | `B' R' U2 L'` | R/L | U/D | 1 | 3c6e (11) | BL, BR, UB | 6 + 4 − 6 = 4 |
| 5 | `R' B' U2 L` | R/L | U/D | 1 | 2c6e (12) | BL, BR, DB, UB | 6 + 4 − 8 = 2 |
| 6 | `R' B' U2 L'` | R/L | U/D | 1 | 2c6e (13) | BL, BR, DB, UB | 6 + 4 − 8 = 2 |
| 7 | `R' U2 B' L` | R/L | U/D | 1 | 6c6e (11) | BL, BR, DB, UB | 6 + 4 − 8 = 2 |
| 8 | `R' U2 B' L'` | R/L | U/D | 1 | 6c6e (12) | BL, BR, DB, UB | 6 + 4 − 8 = 2 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `B' L' B2 R` | 7c4e | 13 | 12 |
| 2 | `B' L' B2 R'` | 7c4e | 12 | 12 |
| 3 | `B' R' U2 L` | 7c4e | 13 | 12 |
| 4 | `B' R' U2 L'` | 7c4e | 13 | 11 |
| 5 | `R' B' U2 L` | 4c2e | 13 | 12 |
| 6 | `R' B' U2 L'` | 4c2e | 12 | 13 |
| 7 | `R' U2 B' L` | 6c2e | 14 | 11 |
| 8 | `R' U2 B' L'` | 6c2e | 14 | 12 |

Sub-12: 0 of 8. Best: 12.

```
B' L' B2 R' U2 D' B F2 U D2 B (B)    // #2: DR on U/D, 1 + 4 + 7 = 12
R' B' U2 L' F2 D B U2 F2 U B (B)     // #6: DR on U/D, 1 + 4 + 7 = 12
```

</details>

**18.**

```
R2 B2 U' B2 D B2 U' R2 U B2 U2 F2 R2 B2 U' R' U' R2 D2 B' U F2 L D2  // scramble
(F) B' R2 L F  // NISS EO on F/B, 1 + 4: switch, so F' goes in front of the scramble
```

After the switch the F/B axis has 6 bad edges (the ones `B' R2 L F` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad green edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `R D R L` | R/L | U/D | 0 | 5c4e (12) | FL | 4 + 4 − 2 = 6 |
| 2 | `R D R L'` | R/L | U/D | 0 | 5c4e (11) | FL | 4 + 4 − 2 = 6 |
| 3 | `R D R' L` | R/L | U/D | 0 | 5c4e (11) | FL | 4 + 4 − 2 = 6 |
| 4 | `R D R' L'` | R/L | U/D | 0 | 5c4e (12) | FL | 4 + 4 − 2 = 6 |
| 5 | `R D' R L` | R/L | U/D | 0 | 5c4e (12) | FL | 4 + 4 − 2 = 6 |
| 6 | `R D' R L'` | R/L | U/D | 0 | 5c4e (11) | FL | 4 + 4 − 2 = 6 |
| 7 | `R D' R' L` | R/L | U/D | 0 | 5c4e (11) | FL | 4 + 4 − 2 = 6 |
| 8 | `R D' R' L'` | R/L | U/D | 0 | 5c4e (10) | FL | 4 + 4 − 2 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `R D R L` | 2c6e | 14 | 12 |
| 2 | `R D R L'` | 2c6e | 14 | 11 |
| 3 | `R D R' L` | 2c6e | 14 | 11 |
| 4 | `R D R' L'` | 2c6e | 14 | 12 |
| 5 | `R D' R L` | 2c6e | 14 | 12 |
| 6 | `R D' R L'` | 2c6e | 14 | 11 |
| 7 | `R D' R' L` | 2c6e | 13 | 11 |
| 8 | `R D' R' L'` | 2c6e | 13 | 10 |

Sub-12: 0 of 8. Best: 13.


</details>

**19.**

```
F2 U' L2 U B2 F2 U' R2 D' R2 U R2 B2 U L' B' D' F' L' B' D' F' L  // scramble
(F') U' D2 R F  // NISS EO on F/B, 1 + 4: switch, so F goes in front of the scramble
```

After the switch the F/B axis has 4 bad edges (the ones `U' D2 R F` fixes). On the other two axes: 6 4-movers, a count of 6. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad green edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `B2 U' F L` | R/L | U/D | 1 | 4c4e (12) | DF, FL | 4 + 4 − 4 = 4 |
| 2 | `B2 U' F L'` | R/L | U/D | 1 | 4c4e (13) | DF, FL | 4 + 4 − 4 = 4 |
| 3 | `F B2 U' L` | R/L | U/D | 1 | 3c6e (13) | DF, FL | 6 + 4 − 4 = 6 |
| 4 | `F B2 U' L'` | R/L | U/D | 1 | 3c6e (13) | DF, FL | 6 + 4 − 4 = 6 |
| 5 | `U R2 L D` | U/D | R/L | 0 | 7c6e (11) | DF, FL, UF | 6 + 4 − 6 = 4 |
| 6 | `U R2 L D'` | U/D | R/L | 0 | 7c6e (11) | DF, FL, UF | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `B2 U' F L` | 3c4e | 13 | 12 |
| 2 | `B2 U' F L'` | 3c4e | 13 | 13 |
| 3 | `F B2 U' L` | 4c6e | 13 | 13 |
| 4 | `F B2 U' L'` | 4c6e | 13 | 13 |
| 5 | `U R2 L D` | 6c4e | 12 | 11 |
| 6 | `U R2 L D'` | 6c4e | 13 | 11 |

Sub-12: 0 of 6. Best: 12.

```
U R2 L D F2 R2 B' U2 B2 L B (F')    // #5: DR on R/L, 1 + 4 + 7 = 12
```

</details>

**20.**

```
F2 D R2 U2 B2 L2 B2 L2 D' L2 D F2 D' B' R2 U' L R B' L B2  // scramble
(U') F B R' D  // NISS EO on U/D, 1 + 4: switch, so U goes in front of the scramble
```

After the switch the U/D axis has 4 bad edges (the ones `F B R' D` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of U/D in the EO | Linear case on the DR axis (turns in all) | Bad white edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `L' B R L` | R/L | F/B | 0 | 5c6e (12) | UB, UF, UR | 6 + 4 − 6 = 4 |
| 2 | `L' B R L'` | R/L | F/B | 0 | 5c6e (11) | UB, UF, UR | 6 + 4 − 6 = 4 |
| 3 | `L' B R' L` | R/L | F/B | 0 | 5c6e (11) | UB, UF, UR | 6 + 4 − 6 = 4 |
| 4 | `L' B R' L'` | R/L | F/B | 0 | 5c6e (10) | UB, UF, UR | 6 + 4 − 6 = 4 |
| 5 | `L' B' R L` | R/L | F/B | 0 | 5c6e (11) | UB, UF, UR | 6 + 4 − 6 = 4 |
| 6 | `L' B' R L'` | R/L | F/B | 0 | 5c6e (11) | UB, UF, UR | 6 + 4 − 6 = 4 |
| 7 | `L' B' R' L` | R/L | F/B | 0 | 5c6e (11) | UB, UF, UR | 6 + 4 − 6 = 4 |
| 8 | `L' B' R' L'` | R/L | F/B | 0 | 5c6e (11) | UB, UF, UR | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `L' B R L` | 2c4e | 13 | 12 |
| 2 | `L' B R L'` | 2c4e | 13 | 11 |
| 3 | `L' B R' L` | 2c4e | 12 | 11 |
| 4 | `L' B R' L'` | 2c4e | 13 | 10 |
| 5 | `L' B' R L` | 2c4e | **11** | 11 |
| 6 | `L' B' R L'` | 2c4e | 12 | 11 |
| 7 | `L' B' R' L` | 2c4e | 12 | 11 |
| 8 | `L' B' R' L'` | 2c4e | 12 | 11 |

Sub-12: 1 of 8 (#5). Best: 11.

```
L' B R' L U2 L2 U F' L2 B D (U')       // #3: DR on F/B, 1 + 4 + 7 = 12
L' B' R L B' U' B2 U L2 U (U')         // #5: DR on F/B, 1 + 4 + 6 = 11
L' B' R L' L2 B' U' B2 U L2 U (U')     // #6: DR on F/B, 1 + 4 + 7 = 12
= L' B' R L B' U' B2 U L2 U (U')       // merges into the EO: 11, the line of #5
L' B' R' L U F2 U' B' D L2 U (U')      // #7: DR on F/B, 1 + 4 + 7 = 12
L' B' R' L' U B' U2 F' R2 F2 U (U')    // #8: DR on F/B, 1 + 4 + 7 = 12
```

</details>

**21.**

```
B2 R2 B2 U' L2 U2 L2 F2 U B2 D2 F2 R2 F' L D' B F' R' F' R D  // scramble
(R') U' D' F' R  // NISS EO on R/L, 1 + 4: switch, so R goes in front of the scramble
```

After the switch the R/L axis has 4 bad edges (the ones `U' D' F' R` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad red edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `D F R' B` | F/B | U/D | 1 | 4c4e (11) | BR, UR | 4 + 4 − 4 = 4 |
| 2 | `D F R' B'` | F/B | U/D | 1 | 4c4e (11) | BR, UR | 4 + 4 − 4 = 4 |
| 3 | `D F' R' B` | F/B | U/D | 1 | 3c4e (11) | BR | 4 + 4 − 2 = 6 |
| 4 | `D F' R' B'` | F/B | U/D | 1 | 3c4e (10) | BR | 4 + 4 − 2 = 6 |
| 5 | `F R' D' B` | F/B | U/D | 1 | 3c4e (12) | BR, FR, UR | 4 + 4 − 6 = 2 |
| 6 | `F R' D' B'` | F/B | U/D | 1 | 3c4e (11) | BR, FR, UR | 4 + 4 − 6 = 2 |
| 7 | `F' R' D' B` | F/B | U/D | 1 | 4c6e (12) | BR, FR, UR | 6 + 4 − 6 = 4 |
| 8 | `F' R' D' B'` | F/B | U/D | 1 | 4c6e (12) | BR, FR, UR | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `D F R' B` | 4c4e | 12 | 11 |
| 2 | `D F R' B'` | 4c4e | 12 | 11 |
| 3 | `D F' R' B` | 4c6e | 13 | 11 |
| 4 | `D F' R' B'` | 4c6e | 13 | 10 |
| 5 | `F R' D' B` | 4c2e | 13 | 12 |
| 6 | `F R' D' B'` | 4c2e | 13 | 11 |
| 7 | `F' R' D' B` | 5c4e | **11** | 12 |
| 8 | `F' R' D' B'` | 5c4e | 12 | 12 |

Sub-12: 1 of 8 (#7). Best: 11.

```
D F R' B L2 D2 F2 D' B2 D L (R')     // #1: DR on U/D, 1 + 4 + 7 = 12
D F R' B' U2 B2 L2 U R2 U R (R')     // #2: DR on U/D, 1 + 4 + 7 = 12
F' R' D' B U' R' L2 B2 D R (R')      // #7: DR on U/D, 1 + 4 + 6 = 11
F' R' D' B' B2 U' R' L2 B2 D R (R')  // #8: DR on U/D, 1 + 4 + 7 = 12
= F' R' D' B U' R' L2 B2 D R (R')    // merges into the EO: 11, the line of #7
```

</details>

**22.**

```
B2 R2 B2 U' L2 B2 U2 B2 U' F2 D R2 F2 U' B' R' D' U F' L F2 L D  // scramble
(L') R U' F L  // NISS EO on R/L, 1 + 4: switch, so L goes in front of the scramble
```

After the switch the R/L axis has 8 bad edges (the ones `R U' F L` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad orange edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `B R F B` | F/B | U/D | 1 | 6c4e (12) | FL | 4 + 4 − 2 = 6 |
| 2 | `B R F B'` | F/B | U/D | 1 | 6c4e (12) | FL | 4 + 4 − 2 = 6 |
| 3 | `B R F' B` | F/B | U/D | 1 | 6c4e (11) | FL | 4 + 4 − 2 = 6 |
| 4 | `B R F' B'` | F/B | U/D | 1 | 6c4e (11) | FL | 4 + 4 − 2 = 6 |
| 5 | `B R' F B` | F/B | U/D | 1 | 6c4e (12) | FL | 4 + 4 − 2 = 6 |
| 6 | `B R' F B'` | F/B | U/D | 1 | 6c4e (12) | FL | 4 + 4 − 2 = 6 |
| 7 | `B R' F' B` | F/B | U/D | 1 | 6c4e (12) | FL | 4 + 4 − 2 = 6 |
| 8 | `B R' F' B'` | F/B | U/D | 1 | 6c4e (11) | FL | 4 + 4 − 2 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `B R F B` | 5c6e | 12 | 12 |
| 2 | `B R F B'` | 5c6e | 12 | 12 |
| 3 | `B R F' B` | 5c6e | 12 | 11 |
| 4 | `B R F' B'` | 5c6e | 13 | 11 |
| 5 | `B R' F B` | 5c6e | 12 | 12 |
| 6 | `B R' F B'` | 5c6e | **11** | 12 |
| 7 | `B R' F' B` | 5c6e | **11** | 12 |
| 8 | `B R' F' B'` | 5c6e | 12 | 11 |

Sub-12: 2 of 8 (#6, #7). Best: 11.

```
B R F B R D' R' F2 B2 U R (L')        // #1: DR on U/D, 1 + 4 + 7 = 12
B R F B' U' R2 D L B2 D R (L')        // #2: DR on U/D, 1 + 4 + 7 = 12
B R F' B R2 D L' D' L D2 R (L')       // #3: DR on U/D, 1 + 4 + 7 = 12
B R' F B R D L' D' B2 D2 R (L')       // #5: DR on U/D, 1 + 4 + 7 = 12
B R' F B' U' D2 L' U F2 R (L')        // #6: DR on U/D, 1 + 4 + 6 = 11
B R' F' B U2 D' R' D F2 L (L')        // #7: DR on U/D, 1 + 4 + 6 = 11
B R' F' B' U2 F2 D L' F2 U' R (L')    // #8: DR on U/D, 1 + 4 + 7 = 12
```

</details>

**23.**

```
D L2 B2 U B2 D' B2 L2 D' B2 R2 D' B2 U' F' D' R F L' R2 D' U2 B U2  // scramble
(D) F2 B R U  // NISS EO on U/D, 1 + 4: switch, so D' goes in front of the scramble
```

After the switch the U/D axis has 4 bad edges (the ones `F2 B R U` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of U/D in the EO | Linear case on the DR axis (turns in all) | Bad yellow edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `D' R B' L` | R/L | F/B | 1 | 6c6e (12) | DL, DR | 6 + 4 − 4 = 6 |
| 2 | `D' R B' L'` | R/L | F/B | 1 | 6c6e (12) | DL, DR | 6 + 4 − 4 = 6 |
| 3 | `D' R' B' L` | R/L | F/B | 1 | 6c6e (12) | DL, DR | 6 + 4 − 4 = 6 |
| 4 | `D' R' B' L'` | R/L | F/B | 1 | 6c6e (12) | DL, DR | 6 + 4 − 4 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `D' R B' L` | 5c6e | 12 | 12 |
| 2 | `D' R B' L'` | 5c6e | **11** | 12 |
| 3 | `D' R' B' L` | 5c6e | 12 | 12 |
| 4 | `D' R' B' L'` | 5c6e | **11** | 12 |

Sub-12: 2 of 4 (#2, #4). Best: 11.

```
D' R B' L L2 D B' U' F' L2 U (D)      // #1: DR on F/B, 1 + 4 + 7 = 12
= D' R B' L' D B' U' F' L2 U (D)      // merges into the EO: 11, the line of #2
D' R B' L' D B' U' F' L2 U (D)        // #2: DR on F/B, 1 + 4 + 6 = 11
D' R' B' L U2 D' F' R2 B' L2 D (D)    // #3: DR on F/B, 1 + 4 + 7 = 12
D' R' B' L' D B' L2 F L2 U (D)        // #4: DR on F/B, 1 + 4 + 6 = 11
```

</details>

**24.**

```
B2 F2 D L2 U' B2 U' B2 U2 R2 U R2 U R2 U' B' L' B2 R' D' L2 R' F D' U2  // scramble
(D) R2 F D U  // NISS EO on U/D, 1 + 4: switch, so D' goes in front of the scramble
```

After the switch the U/D axis has 8 bad edges (the ones `R2 F D U` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of U/D in the EO | Linear case on the DR axis (turns in all) | Bad yellow edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `B' D F B` | F/B | R/L | 1 | 5c4e (11) | DF | 4 + 4 − 2 = 6 |
| 2 | `B' D F B'` | F/B | R/L | 1 | 5c4e (10) | DF | 4 + 4 − 2 = 6 |
| 3 | `B' D F' B` | F/B | R/L | 1 | 5c4e (12) | DF | 4 + 4 − 2 = 6 |
| 4 | `B' D F' B'` | F/B | R/L | 1 | 5c4e (11) | DF | 4 + 4 − 2 = 6 |
| 5 | `B' D' F B` | F/B | R/L | 1 | 5c4e (12) | DF | 4 + 4 − 2 = 6 |
| 6 | `B' D' F B'` | F/B | R/L | 1 | 5c4e (11) | DF | 4 + 4 − 2 = 6 |
| 7 | `B' D' F' B` | F/B | R/L | 1 | 5c4e (11) | DF | 4 + 4 − 2 = 6 |
| 8 | `B' D' F' B'` | F/B | R/L | 1 | 5c4e (12) | DF | 4 + 4 − 2 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `B' D F B` | 6c6e | 13 | 11 |
| 2 | `B' D F B'` | 6c6e | 12 | 10 |
| 3 | `B' D F' B` | 6c6e | 13 | 12 |
| 4 | `B' D F' B'` | 6c6e | 13 | 11 |
| 5 | `B' D' F B` | 6c6e | 13 | 12 |
| 6 | `B' D' F B'` | 6c6e | 13 | 11 |
| 7 | `B' D' F' B` | 6c6e | 12 | 11 |
| 8 | `B' D' F' B'` | 6c6e | 13 | 12 |

Sub-12: 0 of 8. Best: 12.

```
B' D F B' L' U R2 D2 L F2 U (D)     // #2: DR on R/L, 1 + 4 + 7 = 12
B' D' F' B R B2 D' U' L F2 U (D)    // #7: DR on R/L, 1 + 4 + 7 = 12
```

</details>

**25.**

```
D' B2 R2 U' F2 L2 D U2 L2 B2 D2 U' B' R D R2 F' D' F U B' U'  // scramble
(F') B' D' B  // NISS EO on F/B, 1 + 3: switch, so F goes in front of the scramble
```

After the switch the F/B axis has 2 bad edges (the ones `B' D' B` fixes). On the other two axes: 6 4-movers, a count of 6. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad green edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `L2 B2 U R` | R/L | U/D | 0 | 4c6e (13) | DF, FL, FR, UF | 6 + 4 − 8 = 2 |
| 2 | `L2 B2 U R'` | R/L | U/D | 0 | 4c6e (12) | DF, FL, FR, UF | 6 + 4 − 8 = 2 |
| 3 | `R2 D' F2 R` | R/L | U/D | 0 | 6c6e (12) | DF, FL, FR, UF | 6 + 4 − 8 = 2 |
| 4 | `R2 D' F2 R'` | R/L | U/D | 0 | 6c6e (11) | DF, FL, FR, UF | 6 + 4 − 8 = 2 |
| 5 | `R2 F2 D' R` | R/L | U/D | 0 | 6c6e (12) | DF, FL, FR, UF | 6 + 4 − 8 = 2 |
| 6 | `R2 F2 D' R'` | R/L | U/D | 0 | 6c6e (11) | DF, FL, FR, UF | 6 + 4 − 8 = 2 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `L2 B2 U R` | 6c2e | 13 | 13 |
| 2 | `L2 B2 U R'` | 6c2e | 13 | 12 |
| 3 | `R2 D' F2 R` | 7c2e | 14 | 12 |
| 4 | `R2 D' F2 R'` | 7c2e | 14 | 11 |
| 5 | `R2 F2 D' R` | 7c2e | 13 | 12 |
| 6 | `R2 F2 D' R'` | 7c2e | 14 | 11 |

Sub-12: 0 of 6. Best: 13.


</details>

**26.**

```
B2 F2 D' F2 U' F2 U B2 D' L2 R2 D2 R2 L' F' U R2 D' F D2 L' F2 D'  // scramble
(R') L' U B' R  // NISS EO on R/L, 1 + 4: switch, so R goes in front of the scramble
```

After the switch the R/L axis has 6 bad edges (the ones `L' U B' R` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad red edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `U F L' D` | U/D | F/B | 1 | 5c4e (12) | DR | 4 + 4 − 2 = 6 |
| 2 | `U F L' D'` | U/D | F/B | 1 | 5c4e (11) | DR | 4 + 4 − 2 = 6 |
| 3 | `U L' F D` | U/D | F/B | 1 | 4c6e (11) | DR, UR | 6 + 4 − 4 = 6 |
| 4 | `U L' F D'` | U/D | F/B | 1 | 4c6e (12) | DR, UR | 6 + 4 − 4 = 6 |
| 5 | `U' F L' D` | U/D | F/B | 1 | 5c4e (12) | DR, FR | 4 + 4 − 4 = 4 |
| 6 | `U' F L' D'` | U/D | F/B | 1 | 5c4e (12) | DR, FR | 4 + 4 − 4 = 4 |
| 7 | `U' L' F D` | U/D | F/B | 1 | 4c6e (12) | DR, FR, UR | 6 + 4 − 6 = 4 |
| 8 | `U' L' F D'` | U/D | F/B | 1 | 4c6e (13) | DR, FR, UR | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `U F L' D` | 7c6e | 13 | 12 |
| 2 | `U F L' D'` | 7c6e | 13 | 11 |
| 3 | `U L' F D` | 7c6e | 12 | 11 |
| 4 | `U L' F D'` | 7c6e | 13 | 12 |
| 5 | `U' F L' D` | 5c4e | 12 | 12 |
| 6 | `U' F L' D'` | 5c4e | **11** | 12 |
| 7 | `U' L' F D` | 5c4e | 12 | 12 |
| 8 | `U' L' F D'` | 5c4e | 13 | 13 |

Sub-12: 1 of 8 (#6). Best: 11.

```
U L' F D F R L' B L' F2 R (R')        // #3: DR on F/B, 1 + 4 + 7 = 12
U' F L' D D2 F2 R U2 R' B L (R')      // #5: DR on F/B, 1 + 4 + 7 = 12
= U' F L' D' F2 R U2 R' B L (R')      // merges into the EO: 11, the line of #6
U' F L' D' F2 R U2 R' B L (R')        // #6: DR on F/B, 1 + 4 + 6 = 11
U' L' F D R2 B' R2 L' B' D2 L (R')    // #7: DR on F/B, 1 + 4 + 7 = 12
```

</details>

**27.**

```
B2 L2 D2 L2 U L2 B2 D R2 U L2 R2 B2 U L' B2 D' F U2 L' B D L' U'  // scramble
(F) L D F  // NISS EO on F/B, 1 + 3: switch, so F' goes in front of the scramble
```

After the switch the F/B axis has 4 bad edges (the ones `L D F` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad green edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `F B2 D L` | R/L | U/D | 1 | 7c6e (12) | DF, FL, FR, UF | 6 + 4 − 8 = 2 |
| 2 | `F B2 D L'` | R/L | U/D | 1 | 7c6e (13) | DF, FL, FR, UF | 6 + 4 − 8 = 2 |
| 3 | `U2 D F R` | R/L | U/D | 1 | 5c6e (11) | DF, FL, FR | 6 + 4 − 6 = 4 |
| 4 | `U2 D F R'` | R/L | U/D | 1 | 5c6e (11) | DF, FL, FR | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `F B2 D L` | 5c2e | 12 | 12 |
| 2 | `F B2 D L'` | 5c2e | 13 | 13 |
| 3 | `U2 D F R` | 6c4e | 12 | 11 |
| 4 | `U2 D F R'` | 6c4e | 13 | 11 |

Sub-12: 0 of 4. Best: 12.

```
F B2 D L U F' L2 D' L2 D F (F)    // #1: DR on U/D, 1 + 4 + 7 = 12
U2 D F R U F' D' F R2 D' F (F)    // #3: DR on U/D, 1 + 4 + 7 = 12
```

</details>

**28.**

```
F2 D' B2 U F2 U B2 R2 U' F2 U R2 D2 B' D' U2 L F L D' L' R2 U'  // scramble
(U) B L F D  // NISS EO on U/D, 1 + 4: switch, so U' goes in front of the scramble
```

After the switch the U/D axis has 4 bad edges (the ones `B L F D` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of U/D in the EO | Linear case on the DR axis (turns in all) | Bad white edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `F B R B` | F/B | R/L | 0 | 5c4e (11) | UF, UL | 4 + 4 − 4 = 4 |
| 2 | `F B R B'` | F/B | R/L | 0 | 5c4e (10) | UF, UL | 4 + 4 − 4 = 4 |
| 3 | `F' B R B` | F/B | R/L | 0 | 3c4e (11) | UF, UL | 4 + 4 − 4 = 4 |
| 4 | `F' B R B'` | F/B | R/L | 0 | 3c4e (12) | UF, UL | 4 + 4 − 4 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `F B R B` | 6c4e | 12 | 11 |
| 2 | `F B R B'` | 6c4e | 13 | 10 |
| 3 | `F' B R B` | 5c4e | 14 | 11 |
| 4 | `F' B R B'` | 5c4e | 13 | 12 |

Sub-12: 0 of 4. Best: 12.

```
F B R B R2 U2 F2 U R' L' U (U)    // #1: DR on R/L, 1 + 4 + 7 = 12
```

</details>

**29.**

```
B2 U F2 L2 R2 U2 B2 D' L2 R2 F2 U' L2 R' U B D' F2 L2 R2 B U2  // scramble
(L') R B R  // NISS EO on R/L, 1 + 3: switch, so L goes in front of the scramble
```

After the switch the R/L axis has 2 bad edges (the ones `R B R` fixes). On the other two axes: 6 4-movers, a count of 6. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad orange edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `F L' U B` | F/B | U/D | 1 | 6c4e (10) | FL | 4 + 4 − 2 = 6 |
| 2 | `F L' U B'` | F/B | U/D | 1 | 6c4e (11) | FL | 4 + 4 − 2 = 6 |
| 3 | `F U L2 B` | F/B | U/D | 0 | 4c4e (11) | BL, DL, FL | 4 + 4 − 6 = 2 |
| 4 | `F U L2 B'` | F/B | U/D | 0 | 4c4e (10) | BL, DL, FL | 4 + 4 − 6 = 2 |
| 5 | `D F2 R U` | U/D | F/B | 1 | 3c6e (13) | DL, FL, UL | 6 + 4 − 6 = 4 |
| 6 | `D F2 R U'` | U/D | F/B | 1 | 3c6e (12) | DL, FL, UL | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `F L' U B` | 5c6e | 14 | 10 |
| 2 | `F L' U B'` | 5c6e | 13 | 11 |
| 3 | `F U L2 B` | 6c2e | 13 | 11 |
| 4 | `F U L2 B'` | 6c2e | 13 | 10 |
| 5 | `D F2 R U` | 4c4e | 12 | 13 |
| 6 | `D F2 R U'` | 4c4e | 12 | 12 |

Sub-12: 0 of 6. Best: 12.

```
D F2 R U D2 L D2 L U2 B' R (L')     // #5: DR on F/B, 1 + 4 + 7 = 12
D F2 R U' R B2 U2 L' D2 F L (L')    // #6: DR on F/B, 1 + 4 + 7 = 12
```

</details>

**30.**

```
U2 L2 D' L2 F2 D B2 U L2 F2 D2 B2 D R2 L' B D F' U L' D' L' F'  // scramble
(L) U L U' L  // NISS EO on R/L, 1 + 4: switch, so L' goes in front of the scramble
```

After the switch the R/L axis has 2 bad edges (the ones `U L U' L` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad orange edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `U B D F` | F/B | U/D | 0 | 5c4e (12) | BL, FL, UL | 4 + 4 − 6 = 2 |
| 2 | `U B D F'` | F/B | U/D | 0 | 5c4e (12) | BL, FL, UL | 4 + 4 − 6 = 2 |
| 3 | `U B' D F` | F/B | U/D | 0 | 4c4e (11) | BL, FL, UL | 4 + 4 − 6 = 2 |
| 4 | `U B' D F'` | F/B | U/D | 0 | 4c4e (12) | BL, FL, UL | 4 + 4 − 6 = 2 |
| 5 | `U' B D F` | F/B | U/D | 0 | 5c4e (12) | BL, FL, UL | 4 + 4 − 6 = 2 |
| 6 | `U' B D F'` | F/B | U/D | 0 | 5c4e (12) | BL, FL, UL | 4 + 4 − 6 = 2 |
| 7 | `U' B' D F` | F/B | U/D | 0 | 4c4e (12) | BL, FL, UL | 4 + 4 − 6 = 2 |
| 8 | `U' B' D F'` | F/B | U/D | 0 | 4c4e (12) | BL, FL, UL | 4 + 4 − 6 = 2 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `U B D F` | 5c2e | 13 | 12 |
| 2 | `U B D F'` | 5c2e | 13 | 12 |
| 3 | `U B' D F` | 3c2e | 12 | 11 |
| 4 | `U B' D F'` | 3c2e | **11** | 12 |
| 5 | `U' B D F` | 5c2e | 12 | 12 |
| 6 | `U' B D F'` | 5c2e | 13 | 12 |
| 7 | `U' B' D F` | 3c2e | **11** | 12 |
| 8 | `U' B' D F'` | 3c2e | 12 | 12 |

Sub-12: 2 of 8 (#4, #7). Best: 11.

```
U B' D F U R' U' D2 R D2 R (L)     // #3: DR on U/D, 1 + 4 + 7 = 12
U B' D F' U' B2 U L U' L (L)       // #4: DR on U/D, 1 + 4 + 6 = 11
U' B D F L U2 D R' D F2 R (L)      // #5: DR on U/D, 1 + 4 + 7 = 12
U' B' D F U2 D R L2 U' R (L)       // #7: DR on U/D, 1 + 4 + 6 = 11
U' B' D F' U D2 F2 U R U' R (L)    // #8: DR on U/D, 1 + 4 + 7 = 12
```

</details>

**31.**

```
L2 D F2 D' B2 D L2 U' L2 U R2 B2 U2 R2 L' B' F2 L2 D' R U' B' R2 U2  // scramble
(L') U2 D L  // NISS EO on R/L, 1 + 3: switch, so L goes in front of the scramble
```

After the switch the R/L axis has 4 bad edges (the ones `U2 D L` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad orange edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `F2 U F B` | F/B | U/D | 0 | 7c6e (12) | BL, FL, UL | 6 + 4 − 6 = 4 |
| 2 | `F2 U F B'` | F/B | U/D | 0 | 7c6e (12) | BL, FL, UL | 6 + 4 − 6 = 4 |
| 3 | `F2 U F' B` | F/B | U/D | 0 | 7c6e (12) | BL, FL, UL | 6 + 4 − 6 = 4 |
| 4 | `F2 U F' B'` | F/B | U/D | 0 | 7c6e (11) | BL, FL, UL | 6 + 4 − 6 = 4 |
| 5 | `F2 U' F B` | F/B | U/D | 0 | 7c6e (12) | BL, FL, UL | 6 + 4 − 6 = 4 |
| 6 | `F2 U' F B'` | F/B | U/D | 0 | 7c6e (13) | BL, FL, UL | 6 + 4 − 6 = 4 |
| 7 | `F2 U' F' B` | F/B | U/D | 0 | 7c6e (13) | BL, FL, UL | 6 + 4 − 6 = 4 |
| 8 | `F2 U' F' B'` | F/B | U/D | 0 | 7c6e (12) | BL, FL, UL | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `F2 U F B` | 7c4e | 12 | 12 |
| 2 | `F2 U F B'` | 7c4e | 13 | 12 |
| 3 | `F2 U F' B` | 7c4e | 13 | 12 |
| 4 | `F2 U F' B'` | 7c4e | 12 | 11 |
| 5 | `F2 U' F B` | 7c4e | 14 | 12 |
| 6 | `F2 U' F B'` | 7c4e | 14 | 13 |
| 7 | `F2 U' F' B` | 7c4e | 14 | 13 |
| 8 | `F2 U' F' B'` | 7c4e | 14 | 12 |

Sub-12: 0 of 8. Best: 12.

```
F2 U F B R U2 R D R2 D2 R (L')      // #1: DR on U/D, 1 + 4 + 7 = 12
F2 U F' B' L D2 L U R2 D2 L (L')    // #4: DR on U/D, 1 + 4 + 7 = 12
```

</details>

**32.**

```
U' B2 D' B2 R2 U L2 D' F2 U B2 U R2 F2 R' U2 F D' L2 F D' B R2 U2  // scramble
(B') U R U B  // NISS EO on F/B, 1 + 4: switch, so B goes in front of the scramble
```

After the switch the F/B axis has 4 bad edges (the ones `U R U B` fixes). On the other two axes: 10 4-movers, a count of 10. A switch with a count of 10–12 gives a sub-12 40% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `R' F2 D R` | R/L | U/D | 0 | 6c6e (12) | BL, BR, DB | 6 + 4 − 6 = 4 |
| 2 | `R' F2 D R'` | R/L | U/D | 0 | 6c6e (12) | BL, BR, DB | 6 + 4 − 6 = 4 |
| 3 | `R2 F U' R` | R/L | U/D | 1 | 7c6e (11) | BL, DB | 6 + 4 − 4 = 6 |
| 4 | `R2 F U' R'` | R/L | U/D | 1 | 7c6e (12) | BL, DB | 6 + 4 − 4 = 6 |
| 5 | `R2 U' F2 R` | R/L | U/D | 0 | 6c6e (12) | BL, BR, DB | 6 + 4 − 6 = 4 |
| 6 | `R2 U' F2 R'` | R/L | U/D | 0 | 6c6e (12) | BL, BR, DB | 6 + 4 − 6 = 4 |
| 7 | `B R' F' D` | U/D | R/L | 2 | 2c4e (11) | BL, UB | 4 + 4 − 4 = 4 |
| 8 | `B R' F' D'` | U/D | R/L | 2 | 2c4e (12) | BL, UB | 4 + 4 − 4 = 4 |
| 9 | `R' F' B D` | U/D | R/L | 2 | 4c4e (12) | BL, UB | 4 + 4 − 4 = 4 |
| 10 | `R' F' B D'` | U/D | R/L | 2 | 4c4e (12) | BL, UB | 4 + 4 − 4 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `R' F2 D R` | 5c4e | **11** | 12 |
| 2 | `R' F2 D R'` | 5c4e | **10** | 12 |
| 3 | `R2 F U' R` | 5c6e | 12 | 11 |
| 4 | `R2 F U' R'` | 5c6e | 12 | 12 |
| 5 | `R2 U' F2 R` | 3c4e | 12 | 12 |
| 6 | `R2 U' F2 R'` | 3c4e | 12 | 12 |
| 7 | `B R' F' D` | 6c4e | 13 | 11 |
| 8 | `B R' F' D'` | 6c4e | 12 | 12 |
| 9 | `R' F' B D` | 6c4e | 13 | 12 |
| 10 | `R' F' B D'` | 6c4e | 13 | 12 |

Sub-12: 2 of 10 (#1, #2). Best: 10.

```
R' F2 D R R2 L2 B U L2 B (B')          // #1: DR on U/D, 1 + 4 + 6 = 11
= R' F2 D R' L2 B U L2 B (B')          // merges into the EO: 10, the line of #2
R' F2 D R' L2 B U L2 B (B')            // #2: DR on U/D, 1 + 4 + 5 = 10
R2 F U' R L2 B U F2 D L2 F (B')        // #3: DR on U/D, 1 + 4 + 7 = 12
R2 F U' R' U' R2 U B' U' R2 F (B')     // #4: DR on U/D, 1 + 4 + 7 = 12
R2 U' F2 R L2 B2 F' D' B' D2 F (B')    // #5: DR on U/D, 1 + 4 + 7 = 12
R2 U' F2 R' B' U F2 D' L2 D B (B')     // #6: DR on U/D, 1 + 4 + 7 = 12
B R' F' D' F' D2 B2 R2 B2 R B (B')     // #8: DR on R/L, 1 + 4 + 7 = 12
```

</details>

**33.**

```
L2 R2 U B2 D F2 L2 U2 F2 D' R2 U2 F' L2 U' F' L D R D' B U2  // scramble
(B') L' U' B  // NISS EO on F/B, 1 + 3: switch, so B goes in front of the scramble
```

After the switch the F/B axis has 4 bad edges (the ones `L' U' B` fixes). On the other two axes: 6 4-movers, a count of 6. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `U F2 L' U` | U/D | R/L | 0 | 8c6e (12) | BR, DB, UB | 6 + 4 − 6 = 4 |
| 2 | `U F2 L' U'` | U/D | R/L | 0 | 8c6e (12) | BR, DB, UB | 6 + 4 − 6 = 4 |
| 3 | `U2 F' R U` | U/D | R/L | 1 | 5c8e (11) | DB, UB | 8 + 4 − 4 = 8 |
| 4 | `U2 F' R U'` | U/D | R/L | 1 | 5c8e (12) | DB, UB | 8 + 4 − 4 = 8 |
| 5 | `U2 R F2 U` | U/D | R/L | 0 | 5c6e (12) | BR, DB, UB | 6 + 4 − 6 = 4 |
| 6 | `U2 R F2 U'` | U/D | R/L | 0 | 5c6e (11) | BR, DB, UB | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `U F2 L' U` | 6c4e | 14 | 12 |
| 2 | `U F2 L' U'` | 6c4e | 13 | 12 |
| 3 | `U2 F' R U` | 6c8e | 13 | 11 |
| 4 | `U2 F' R U'` | 6c8e | 13 | 12 |
| 5 | `U2 R F2 U` | 8c4e | 14 | 12 |
| 6 | `U2 R F2 U'` | 8c4e | 14 | 11 |

Sub-12: 0 of 6. Best: 13.


</details>

**34.**

```
U R2 B2 R2 F2 U B2 U2 R2 U' L2 U F2 R2 U2 R' D B' F U' L2 U' L R2 D'  // scramble
(R') R L U R  // NISS EO on R/L, 1 + 4: switch, so R goes in front of the scramble
```

After the switch the R/L axis has 6 bad edges (the ones `R L U R` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad red edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `F L' B' D` | U/D | F/B | 1 | 5c2e (12) | DR | 2 + 4 − 2 = 4 |
| 2 | `F L' B' D'` | U/D | F/B | 1 | 5c2e (11) | DR | 2 + 4 − 2 = 4 |
| 3 | `L' F B' D` | U/D | F/B | 1 | 5c2e (13) | BR, DR | 2 + 4 − 4 = 2 |
| 4 | `L' F B' D'` | U/D | F/B | 1 | 5c2e (12) | BR, DR | 2 + 4 − 4 = 2 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `F L' B' D` | 4c4e | 13 | 12 |
| 2 | `F L' B' D'` | 4c4e | 13 | 11 |
| 3 | `L' F B' D` | 4c2e | 12 | 13 |
| 4 | `L' F B' D'` | 4c2e | 12 | 12 |

Sub-12: 0 of 4. Best: 12.

```
L' F B' D B' L' F2 L' U2 B R (R')    // #3: DR on F/B, 1 + 4 + 7 = 12
L' F B' D' F2 B R2 B' R D2 R (R')    // #4: DR on F/B, 1 + 4 + 7 = 12
```

</details>

**35.**

```
F2 L2 F2 L2 D' R2 F2 U' L2 U B2 D' R2 U' L' D' U2 L B U' R2 F' L' U2  // scramble
(L) D R2 U2 L  // NISS EO on R/L, 1 + 4: switch, so L' goes in front of the scramble
```

After the switch the R/L axis has 4 bad edges (the ones `D R2 U2 L` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad orange edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `U F' B D` | U/D | F/B | 0 | 5c8e (11) | BL, DL, FL, UL | 8 + 4 − 8 = 4 |
| 2 | `U F' B D'` | U/D | F/B | 0 | 5c8e (12) | BL, DL, FL, UL | 8 + 4 − 8 = 4 |
| 3 | `U' F' B D` | U/D | F/B | 0 | 6c8e (11) | BL, DL, FL, UL | 8 + 4 − 8 = 4 |
| 4 | `U' F' B D'` | U/D | F/B | 0 | 6c8e (12) | BL, DL, FL, UL | 8 + 4 − 8 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `U F' B D` | 2c4e | 12 | 11 |
| 2 | `U F' B D'` | 2c4e | 13 | 12 |
| 3 | `U' F' B D` | 4c4e | 12 | 11 |
| 4 | `U' F' B D'` | 4c4e | 12 | 12 |

Sub-12: 0 of 4. Best: 12.

```
U F' B D R F2 R2 B R' D2 R (L)       // #1: DR on F/B, 1 + 4 + 7 = 12
U' F' B D R2 B L2 B' R2 U2 R (L)     // #3: DR on F/B, 1 + 4 + 7 = 12
U' F' B D' R2 B' U2 B D2 U2 R (L)    // #4: DR on F/B, 1 + 4 + 7 = 12
```

</details>

**36.**

```
B2 R2 B2 D' R2 U B2 R2 D' B2 D' L2 U' B' U B L' U2 F' D' L' U  // scramble
(F) F' U2 F  // NISS EO on F/B, 1 + 3: switch, so F' goes in front of the scramble
```

After the switch the F/B axis has 2 bad edges (the ones `F' U2 F` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad green edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `D F' U' L` | R/L | U/D | 1 | 4c6e (12) | DF, FL, FR | 6 + 4 − 6 = 4 |
| 2 | `D F' U' L'` | R/L | U/D | 1 | 4c6e (13) | DF, FL, FR | 6 + 4 − 6 = 4 |
| 3 | `F' U' D L` | R/L | U/D | 1 | 6c6e (12) | DF, FL, FR | 6 + 4 − 6 = 4 |
| 4 | `F' U' D L'` | R/L | U/D | 1 | 6c6e (12) | DF, FL, FR | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `D F' U' L` | 4c4e | 12 | 12 |
| 2 | `D F' U' L'` | 4c4e | 12 | 13 |
| 3 | `F' U' D L` | 7c4e | 14 | 12 |
| 4 | `F' U' D L'` | 7c4e | 14 | 12 |

Sub-12: 0 of 4. Best: 12.

```
D F' U' L D L2 D R2 F2 U' B (F)     // #1: DR on U/D, 1 + 4 + 7 = 12
D F' U' L' F' U' F U2 F L2 F (F)    // #2: DR on U/D, 1 + 4 + 7 = 12
```

</details>

**37.**

```
B2 F2 D2 B2 U' R2 F2 D' R2 U R2 U R2 U2 R2 B' R2 U' B2 R' F U' F' L  // scramble
(R') R U L  // NISS EO on R/L, 1 + 3: switch, so R goes in front of the scramble
```

After the switch the R/L axis has 8 bad edges (the ones `R U L` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad red edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `D R L2 B` | F/B | U/D | 1 | 4c8e (13) | BR, DR, FR | 8 + 4 − 6 = 6 |
| 2 | `D R L2 B'` | F/B | U/D | 1 | 4c8e (13) | BR, DR, FR | 8 + 4 − 6 = 6 |
| 3 | `D' R' U2 F` | F/B | U/D | 1 | 4c8e (12) | BR, DR, FR | 8 + 4 − 6 = 6 |
| 4 | `D' R' U2 F'` | F/B | U/D | 1 | 4c8e (13) | BR, DR, FR | 8 + 4 − 6 = 6 |
| 5 | `L2 D R B` | F/B | U/D | 1 | 6c8e (13) | BR, DR, FR | 8 + 4 − 6 = 6 |
| 6 | `L2 D R B'` | F/B | U/D | 1 | 6c8e (12) | BR, DR, FR | 8 + 4 − 6 = 6 |
| 7 | `U D' R' F` | F/B | U/D | 1 | 4c6e (13) | FR | 6 + 4 − 2 = 8 |
| 8 | `U D' R' F'` | F/B | U/D | 1 | 4c6e (13) | FR | 6 + 4 − 2 = 8 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `D R L2 B` | 5c6e | 12 | 13 |
| 2 | `D R L2 B'` | 5c6e | 13 | 13 |
| 3 | `D' R' U2 F` | 5c6e | 12 | 12 |
| 4 | `D' R' U2 F'` | 5c6e | 13 | 13 |
| 5 | `L2 D R B` | 5c6e | 14 | 13 |
| 6 | `L2 D R B'` | 5c6e | 13 | 12 |
| 7 | `U D' R' F` | 6c8e | 14 | 13 |
| 8 | `U D' R' F'` | 6c8e | 13 | 13 |

Sub-12: 0 of 8. Best: 12.

```
D R L2 B R' L2 U' L' D R L (R')      // #1: DR on U/D, 1 + 4 + 7 = 12
D' R' U2 F U2 R' B2 U' R D L (R')    // #3: DR on U/D, 1 + 4 + 7 = 12
```

</details>

**38.**

```
F2 D2 L2 F2 U' L2 D' L2 U F2 D' R2 U F2 B' U' R F U' R2 B' L' D2 U  // scramble
(F') D B L' F  // NISS EO on F/B, 1 + 4: switch, so F goes in front of the scramble
```

After the switch the F/B axis has 8 bad edges (the ones `D B L' F` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad green edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `U R D L` | R/L | U/D | 0 | 5c6e (11) | FR | 6 + 4 − 2 = 8 |
| 2 | `U R D L'` | R/L | U/D | 0 | 5c6e (11) | FR | 6 + 4 − 2 = 8 |
| 3 | `U R' D L` | R/L | U/D | 0 | 5c6e (11) | FR | 6 + 4 − 2 = 8 |
| 4 | `U R' D L'` | R/L | U/D | 0 | 5c6e (11) | FR | 6 + 4 − 2 = 8 |
| 5 | `U' R D L` | R/L | U/D | 0 | 4c6e (11) | FR | 6 + 4 − 2 = 8 |
| 6 | `U' R D L'` | R/L | U/D | 0 | 4c6e (11) | FR | 6 + 4 − 2 = 8 |
| 7 | `U' R' D L` | R/L | U/D | 0 | 5c6e (10) | FR | 6 + 4 − 2 = 8 |
| 8 | `U' R' D L'` | R/L | U/D | 0 | 5c6e (11) | FR | 6 + 4 − 2 = 8 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `U R D L` | 5c8e | 13 | 11 |
| 2 | `U R D L'` | 5c8e | 14 | 11 |
| 3 | `U R' D L` | 3c8e | 13 | 11 |
| 4 | `U R' D L'` | 3c8e | 13 | 11 |
| 5 | `U' R D L` | 3c8e | 13 | 11 |
| 6 | `U' R D L'` | 3c8e | 14 | 11 |
| 7 | `U' R' D L` | 3c8e | 14 | 10 |
| 8 | `U' R' D L'` | 3c8e | 13 | 11 |

Sub-12: 0 of 8. Best: 13.


</details>

**39.**

```
U' R2 B2 L2 R2 D' R2 B2 U2 B2 U' F2 U' F' U2 F' R' F' U B2 R U2  // scramble
(L') R2 F2 D' L  // NISS EO on R/L, 1 + 4: switch, so L goes in front of the scramble
```

After the switch the R/L axis has 4 bad edges (the ones `R2 F2 D' L` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad orange edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `L2 U' D' B` | F/B | U/D | 0 | 5c6e (12) | BL, DL, FL | 6 + 4 − 6 = 4 |
| 2 | `L2 U' D' B'` | F/B | U/D | 0 | 5c6e (11) | BL, DL, FL | 6 + 4 − 6 = 4 |
| 3 | `R2 U' D' F` | F/B | U/D | 0 | 5c6e (11) | BL, DL, FL | 6 + 4 − 6 = 4 |
| 4 | `R2 U' D' F'` | F/B | U/D | 0 | 5c6e (12) | BL, DL, FL | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `L2 U' D' B` | 4c4e | 12 | 12 |
| 2 | `L2 U' D' B'` | 4c4e | 13 | 11 |
| 3 | `R2 U' D' F` | 4c4e | 12 | 11 |
| 4 | `R2 U' D' F'` | 4c4e | 12 | 12 |

Sub-12: 0 of 4. Best: 12.

```
L2 U' D' B L2 U R2 B2 L2 U' R (L')      // #1: DR on U/D, 1 + 4 + 7 = 12
R2 U' D' F R2 U B2 L2 F2 U' R (L')      // #3: DR on U/D, 1 + 4 + 7 = 12
R2 U' D' F' U' R2 F2 B2 R2 D' R (L')    // #4: DR on U/D, 1 + 4 + 7 = 12
```

</details>

**40.**

```
U L2 B2 D' L2 U' L2 R2 U' F2 U2 L2 B' D' U' L F' R' D2 R2 B' R2  // scramble
(F) F R L B  // NISS EO on F/B, 1 + 4: switch, so F' goes in front of the scramble
```

After the switch the F/B axis has 8 bad edges (the ones `F R L B` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad green edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `L2 F B U` | U/D | R/L | 2 | 7c4e (12) | DF, UF | 4 + 4 − 4 = 4 |
| 2 | `L2 F B U'` | U/D | R/L | 2 | 7c4e (12) | DF, UF | 4 + 4 − 4 = 4 |
| 3 | `R2 F B D` | U/D | R/L | 2 | 7c4e (13) | DF, UF | 4 + 4 − 4 = 4 |
| 4 | `R2 F B D'` | U/D | R/L | 2 | 7c4e (13) | DF, UF | 4 + 4 − 4 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `L2 F B U` | 6c4e | 13 | 12 |
| 2 | `L2 F B U'` | 6c4e | 13 | 12 |
| 3 | `R2 F B D` | 6c4e | 13 | 13 |
| 4 | `R2 F B D'` | 6c4e | 13 | 13 |

Sub-12: 0 of 4. Best: 13.


</details>

**41.**

```
D U L2 F2 U' R2 B2 L2 B2 U B2 L2 U B' R' D B' R2 D R' U' R2 U2  // scramble
(D) D2 L2 F U  // NISS EO on U/D, 1 + 4: switch, so D' goes in front of the scramble
```

After the switch the U/D axis has 4 bad edges (the ones `D2 L2 F U` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of U/D in the EO | Linear case on the DR axis (turns in all) | Bad yellow edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `B D2 R' B` | F/B | R/L | 0 | 5c6e (11) | DB, DL, DR | 6 + 4 − 6 = 4 |
| 2 | `B D2 R' B'` | F/B | R/L | 0 | 5c6e (12) | DB, DL, DR | 6 + 4 − 6 = 4 |
| 3 | `B2 D' L B` | F/B | R/L | 1 | 5c6e (12) | DB, DF, DR | 6 + 4 − 6 = 4 |
| 4 | `B2 D' L B'` | F/B | R/L | 1 | 5c6e (13) | DB, DF, DR | 6 + 4 − 6 = 4 |
| 5 | `B2 L D2 B` | F/B | R/L | 0 | 7c6e (11) | DB, DL, DR | 6 + 4 − 6 = 4 |
| 6 | `B2 L D2 B'` | F/B | R/L | 0 | 7c6e (12) | DB, DL, DR | 6 + 4 − 6 = 4 |
| 7 | `L' U2 D' R` | R/L | F/B | 1 | 5c6e (12) | DB, DL, DR | 6 + 4 − 6 = 4 |
| 8 | `L' U2 D' R'` | R/L | F/B | 1 | 5c6e (12) | DB, DL, DR | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `B D2 R' B` | 7c4e | 14 | 11 |
| 2 | `B D2 R' B'` | 7c4e | 13 | 12 |
| 3 | `B2 D' L B` | 6c4e | 12 | 12 |
| 4 | `B2 D' L B'` | 6c4e | 13 | 13 |
| 5 | `B2 L D2 B` | 6c4e | 13 | 11 |
| 6 | `B2 L D2 B'` | 6c4e | 13 | 12 |
| 7 | `L' U2 D' R` | 5c4e | 12 | 12 |
| 8 | `L' U2 D' R'` | 5c4e | 13 | 12 |

Sub-12: 0 of 8. Best: 12.

```
B2 D' L B L2 U' L B2 D2 L U (D)      // #3: DR on R/L, 1 + 4 + 7 = 12
L' U2 D' R F R2 L2 D' B' L2 D (D)    // #7: DR on F/B, 1 + 4 + 7 = 12
```

</details>

**42.**

```
L2 U B2 L2 D F2 D' F2 U' R2 U2 B2 L2 R2 U' R' B L2 D' F' L2 D R' B U2  // scramble
(U') L' D2 F2 D  // NISS EO on U/D, 1 + 4: switch, so U goes in front of the scramble
```

After the switch the U/D axis has 4 bad edges (the ones `L' D2 F2 D` fixes). On the other two axes: 10 4-movers, a count of 10. A switch with a count of 10–12 gives a sub-12 40% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of U/D in the EO | Linear case on the DR axis (turns in all) | Bad white edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `B D F' L` | R/L | F/B | 1 | 5c6e (11) | UB, UF, UL, UR | 6 + 4 − 8 = 2 |
| 2 | `B D F' L'` | R/L | F/B | 1 | 5c6e (12) | UB, UF, UL, UR | 6 + 4 − 8 = 2 |
| 3 | `F' B D L` | R/L | F/B | 1 | 6c8e (13) | UB, UF, UL, UR | 8 + 4 − 8 = 4 |
| 4 | `F' B D L'` | R/L | F/B | 1 | 6c8e (12) | UB, UF, UL, UR | 8 + 4 − 8 = 4 |
| 5 | `F' L2 U' L` | R/L | F/B | 1 | 4c8e (12) | UL, UR | 8 + 4 − 4 = 8 |
| 6 | `F' L2 U' L'` | R/L | F/B | 1 | 4c8e (13) | UL, UR | 8 + 4 − 4 = 8 |
| 7 | `L F' U' L` | R/L | F/B | 1 | 4c6e (11) | UL, UR | 6 + 4 − 4 = 6 |
| 8 | `L F' U' L'` | R/L | F/B | 1 | 4c6e (11) | UL, UR | 6 + 4 − 4 = 6 |
| 9 | `L2 B U L` | R/L | F/B | 1 | 6c8e (10) | UB, UL, UR | 8 + 4 − 6 = 6 |
| 10 | `L2 B U L'` | R/L | F/B | 1 | 6c8e (11) | UB, UL, UR | 8 + 4 − 6 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `B D F' L` | 5c2e | 13 | 11 |
| 2 | `B D F' L'` | 5c2e | 13 | 12 |
| 3 | `F' B D L` | 7c4e | 12 | 13 |
| 4 | `F' B D L'` | 7c4e | 13 | 12 |
| 5 | `F' L2 U' L` | 5c8e | 13 | 12 |
| 6 | `F' L2 U' L'` | 5c8e | 13 | 13 |
| 7 | `L F' U' L` | 4c6e | 13 | 11 |
| 8 | `L F' U' L'` | 4c6e | 14 | 11 |
| 9 | `L2 B U L` | 7c6e | 13 | 10 |
| 10 | `L2 B U L'` | 7c6e | 13 | 11 |

Sub-12: 0 of 10. Best: 12.

```
F' B D L U' R2 L2 B' D B U (U')    // #3: DR on F/B, 1 + 4 + 7 = 12
```

</details>

**43.**

```
U' B2 L2 D' F2 L2 D' R2 U B2 D L2 U L' B2 F' U' F2 D' L' U B D' U'  // scramble
(B') D' R2 F  // NISS EO on F/B, 1 + 3: switch, so B goes in front of the scramble
```

After the switch the F/B axis has 4 bad edges (the ones `D' R2 F` fixes). On the other two axes: 6 4-movers, a count of 6. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `U' B2 L U` | U/D | R/L | 0 | 8c6e (12) | BL, DB, UB | 6 + 4 − 6 = 4 |
| 2 | `U' B2 L U'` | U/D | R/L | 0 | 8c6e (12) | BL, DB, UB | 6 + 4 − 6 = 4 |
| 3 | `U2 B R' U` | U/D | R/L | 1 | 6c6e (12) | BL, DB, UB | 6 + 4 − 6 = 4 |
| 4 | `U2 B R' U'` | U/D | R/L | 1 | 6c6e (11) | BL, DB, UB | 6 + 4 − 6 = 4 |
| 5 | `U2 R' B2 U` | U/D | R/L | 0 | 5c6e (12) | BL, DB, UB | 6 + 4 − 6 = 4 |
| 6 | `U2 R' B2 U'` | U/D | R/L | 0 | 5c6e (12) | BL, DB, UB | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `U' B2 L U` | 7c4e | 14 | 12 |
| 2 | `U' B2 L U'` | 7c4e | 13 | 12 |
| 3 | `U2 B R' U` | 5c4e | 13 | 12 |
| 4 | `U2 B R' U'` | 5c4e | 13 | 11 |
| 5 | `U2 R' B2 U` | 5c4e | 13 | 12 |
| 6 | `U2 R' B2 U'` | 5c4e | 14 | 12 |

Sub-12: 0 of 6. Best: 13.


</details>

**44.**

```
B2 F2 D' B2 L2 B2 U2 L2 U' R2 F2 U B' R2 D' R U' B D L U  // scramble
(B') U2 F2 L2 B  // NISS EO on F/B, 1 + 4: switch, so B goes in front of the scramble
```

After the switch the F/B axis has 4 bad edges (the ones `U2 F2 L2 B` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `L' B D' R` | R/L | U/D | 1 | 8c6e (12) | BL, BR, DB | 6 + 4 − 6 = 4 |
| 2 | `L' B D' R'` | R/L | U/D | 1 | 8c6e (12) | BL, BR, DB | 6 + 4 − 6 = 4 |
| 3 | `L' D' B2 R` | R/L | U/D | 0 | 5c4e (11) | BL, DB | 4 + 4 − 4 = 4 |
| 4 | `L' D' B2 R'` | R/L | U/D | 0 | 5c4e (11) | BL, DB | 4 + 4 − 4 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `L' B D' R` | 5c4e | 13 | 12 |
| 2 | `L' B D' R'` | 5c4e | 12 | 12 |
| 3 | `L' D' B2 R` | 4c4e | 12 | 11 |
| 4 | `L' D' B2 R'` | 4c4e | 12 | 11 |

Sub-12: 0 of 4. Best: 12.

```
L' B D' R' D B U D B' U B (B')         // #2: DR on U/D, 1 + 4 + 7 = 12
L' D' B2 R D L2 U D2 F2 U' F (B')      // #3: DR on U/D, 1 + 4 + 7 = 12
L' D' B2 R' U' B2 U L2 D' R2 F (B')    // #4: DR on U/D, 1 + 4 + 7 = 12
```

</details>

**45.**

```
R2 D F2 D2 L2 B2 D R2 D' B2 U2 L2 F' U' R2 U' L R F' U2 B' U'  // scramble
(R) U' B' F L  // NISS EO on R/L, 1 + 4: switch, so R' goes in front of the scramble
```

After the switch the R/L axis has 4 bad edges (the ones `U' B' F L` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad red edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `U B' L D` | U/D | F/B | 1 | 5c6e (13) | BR, DR, UR | 6 + 4 − 6 = 4 |
| 2 | `U B' L D'` | U/D | F/B | 1 | 5c6e (12) | BR, DR, UR | 6 + 4 − 6 = 4 |
| 3 | `U L B' D` | U/D | F/B | 1 | 5c8e (13) | BR, DR, UR | 8 + 4 − 6 = 6 |
| 4 | `U L B' D'` | U/D | F/B | 1 | 5c8e (12) | BR, DR, UR | 8 + 4 − 6 = 6 |
| 5 | `U' B' L D` | U/D | F/B | 1 | 4c6e (10) | BR, DR, FR, UR | 6 + 4 − 8 = 2 |
| 6 | `U' B' L D'` | U/D | F/B | 1 | 4c6e (11) | BR, DR, FR, UR | 6 + 4 − 8 = 2 |
| 7 | `U' L B' D` | U/D | F/B | 1 | 2c8e (14) | BR, DR, FR, UR | 8 + 4 − 8 = 4 |
| 8 | `U' L B' D'` | U/D | F/B | 1 | 2c8e (14) | BR, DR, FR, UR | 8 + 4 − 8 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `U B' L D` | 2c4e | 12 | 13 |
| 2 | `U B' L D'` | 2c4e | 12 | 12 |
| 3 | `U L B' D` | 5c6e | 12 | 13 |
| 4 | `U L B' D'` | 5c6e | 13 | 12 |
| 5 | `U' B' L D` | 2c2e | **11** | 10 |
| 6 | `U' B' L D'` | 2c2e | 12 | 11 |
| 7 | `U' L B' D` | 5c4e | 13 | 14 |
| 8 | `U' L B' D'` | 5c4e | 12 | 14 |

Sub-12: 1 of 8 (#5). Best: 11.

```
U B' L D L B2 L2 F L F2 R (R)        // #1: DR on F/B, 1 + 4 + 7 = 12
U B' L D' L B' L F R B2 R (R)        // #2: DR on F/B, 1 + 4 + 7 = 12
U L B' D L' U2 L B2 U2 F' R (R)      // #3: DR on F/B, 1 + 4 + 7 = 12
U' B' L D F2 R' B' R2 F R (R)        // #5: DR on F/B, 1 + 4 + 6 = 11
U' B' L D' U2 B R B D2 B' R (R)      // #6: DR on F/B, 1 + 4 + 7 = 12
U' L B' D' L2 B2 L' B2 L B' L (R)    // #8: DR on F/B, 1 + 4 + 7 = 12
```

</details>

**46.**

```
L2 U2 B2 D' R2 F2 L2 B2 U2 R2 U F2 R2 D' R' U2 R2 F2 U B L U2 F D'  // scramble
(U) F D L2 U  // NISS EO on U/D, 1 + 4: switch, so U' goes in front of the scramble
```

After the switch the U/D axis has 6 bad edges (the ones `F D L2 U` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of U/D in the EO | Linear case on the DR axis (turns in all) | Bad white edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `B2 U' D' R` | R/L | F/B | 2 | 6c4e (12) | UR | 4 + 4 − 2 = 6 |
| 2 | `B2 U' D' R'` | R/L | F/B | 2 | 6c4e (11) | UR | 4 + 4 − 2 = 6 |
| 3 | `F2 U' D' L` | R/L | F/B | 2 | 6c4e (12) | UR | 4 + 4 − 2 = 6 |
| 4 | `F2 U' D' L'` | R/L | F/B | 2 | 6c4e (11) | UR | 4 + 4 − 2 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `B2 U' D' R` | 6c6e | 13 | 12 |
| 2 | `B2 U' D' R'` | 6c6e | 12 | 11 |
| 3 | `F2 U' D' L` | 6c6e | 13 | 12 |
| 4 | `F2 U' D' L'` | 6c6e | 13 | 11 |

Sub-12: 0 of 4. Best: 12.

```
B2 U' D' R' U2 B' U F U B' D (U)    // #2: DR on F/B, 1 + 4 + 7 = 12
```

</details>

**47.**

```
R2 F2 U' L2 F2 D F2 R2 U2 B2 L2 U' R2 U F' L' B' L' F L2 R' F2 D L U'  // scramble
(R) L F' L  // NISS EO on R/L, 1 + 3: switch, so R' goes in front of the scramble
```

After the switch the R/L axis has 2 bad edges (the ones `L F' L` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad red edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `D' B' L U` | U/D | F/B | 1 | 6c8e (12) | BR, DR, FR, UR | 8 + 4 − 8 = 4 |
| 2 | `D' B' L U'` | U/D | F/B | 1 | 6c8e (11) | BR, DR, FR, UR | 8 + 4 − 8 = 4 |
| 3 | `D' L B2 U` | U/D | F/B | 1 | 4c6e (12) | BR, DR, UR | 6 + 4 − 6 = 4 |
| 4 | `D' L B2 U'` | U/D | F/B | 1 | 4c6e (11) | BR, DR, UR | 6 + 4 − 6 = 4 |
| 5 | `L D' B2 U` | U/D | F/B | 1 | 5c6e (12) | BR, DR, UR | 6 + 4 − 6 = 4 |
| 6 | `L D' B2 U'` | U/D | F/B | 1 | 5c6e (12) | BR, DR, UR | 6 + 4 − 6 = 4 |
| 7 | `L U' L2 D` | U/D | F/B | 1 | 5c6e (11) | BR, DR, UR | 6 + 4 − 6 = 4 |
| 8 | `L U' L2 D'` | U/D | F/B | 1 | 5c6e (11) | BR, DR, UR | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `D' B' L U` | 8c4e | 13 | 12 |
| 2 | `D' B' L U'` | 8c4e | 14 | 11 |
| 3 | `D' L B2 U` | 6c4e | 13 | 12 |
| 4 | `D' L B2 U'` | 6c4e | 12 | 11 |
| 5 | `L D' B2 U` | 8c4e | 12 | 12 |
| 6 | `L D' B2 U'` | 8c4e | 12 | 12 |
| 7 | `L U' L2 D` | 8c4e | 12 | 11 |
| 8 | `L U' L2 D'` | 8c4e | 13 | 11 |

Sub-12: 0 of 8. Best: 12.

```
D' L B2 U' D2 R F2 B2 R' F' R (R)    // #4: DR on F/B, 1 + 4 + 7 = 12
L D' B2 U R U2 B' R2 F U2 R (R)      // #5: DR on F/B, 1 + 4 + 7 = 12
L D' B2 U' R' U2 B U2 F' D2 L (R)    // #6: DR on F/B, 1 + 4 + 7 = 12
L U' L2 D L U2 F' L2 B U2 L (R)      // #7: DR on F/B, 1 + 4 + 7 = 12
```

</details>

**48.**

```
D' R2 B2 L2 F2 D' R2 D R2 U' F2 D2 L2 R2 U' F' D' L U L F D2 B' L  // scramble
(F) U D' R' B  // NISS EO on F/B, 1 + 4: switch, so F' goes in front of the scramble
```

After the switch the F/B axis has 4 bad edges (the ones `U D' R' B` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad green edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `R' L U' R` | R/L | U/D | 0 | 5c6e (12) | FL, FR, UF | 6 + 4 − 6 = 4 |
| 2 | `R' L U' R'` | R/L | U/D | 0 | 5c6e (12) | FL, FR, UF | 6 + 4 − 6 = 4 |
| 3 | `R' L' U' R` | R/L | U/D | 0 | 3c6e (13) | FL, FR, UF | 6 + 4 − 6 = 4 |
| 4 | `R' L' U' R'` | R/L | U/D | 0 | 3c6e (12) | FL, FR, UF | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `R' L U' R` | 5c4e | 14 | 12 |
| 2 | `R' L U' R'` | 5c4e | 14 | 12 |
| 3 | `R' L' U' R` | 5c4e | 14 | 13 |
| 4 | `R' L' U' R'` | 5c4e | 13 | 12 |

Sub-12: 0 of 4. Best: 13.


</details>

**49.**

```
U2 L2 R2 D' R2 B2 D' U2 B2 L2 U2 R2 F2 L' U' B R' F D B D R2 D2  // scramble
(B) F' R L2 B  // NISS EO on F/B, 1 + 4: switch, so B' goes in front of the scramble
```

After the switch the F/B axis has 6 bad edges (the ones `F' R L2 B` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `F2 B' L D` | U/D | R/L | 1 | 8c6e (13) | DB, UB | 6 + 4 − 4 = 6 |
| 2 | `F2 B' L D'` | U/D | R/L | 1 | 8c6e (13) | DB, UB | 6 + 4 − 4 = 6 |
| 3 | `F2 L B' D` | U/D | R/L | 1 | 6c4e (12) | DB | 4 + 4 − 2 = 6 |
| 4 | `F2 L B' D'` | U/D | R/L | 1 | 6c4e (12) | DB | 4 + 4 − 2 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `F2 B' L D` | 6c6e | 13 | 13 |
| 2 | `F2 B' L D'` | 6c6e | 13 | 13 |
| 3 | `F2 L B' D` | 6c6e | 12 | 12 |
| 4 | `F2 L B' D'` | 6c6e | 12 | 12 |

Sub-12: 0 of 4. Best: 12.

```
F2 L B' D L2 B2 L B F' R B (B)     // #3: DR on R/L, 1 + 4 + 7 = 12
F2 L B' D' B R' B L D2 L' F (B)    // #4: DR on R/L, 1 + 4 + 7 = 12
```

</details>

**50.**

```
U F2 U B2 R2 U2 B2 L2 U' B2 F2 R2 U' F2 U' F' D2 U2 R' F' U' L' B2 F  // scramble
(F') U F L' B  // NISS EO on F/B, 1 + 4: switch, so F goes in front of the scramble
```

After the switch the F/B axis has 8 bad edges (the ones `U F L' B` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad green edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `D2 F R L` | R/L | U/D | 1 | 7c6e (11) | FL, FR, UF | 6 + 4 − 6 = 4 |
| 2 | `D2 F R L'` | R/L | U/D | 1 | 7c6e (11) | FL, FR, UF | 6 + 4 − 6 = 4 |
| 3 | `D2 F R' L` | R/L | U/D | 1 | 7c6e (11) | FL, FR, UF | 6 + 4 − 6 = 4 |
| 4 | `D2 F R' L'` | R/L | U/D | 1 | 7c6e (12) | FL, FR, UF | 6 + 4 − 6 = 4 |
| 5 | `D2 F' R L` | R/L | U/D | 1 | 7c6e (12) | FL, FR, UF | 6 + 4 − 6 = 4 |
| 6 | `D2 F' R L'` | R/L | U/D | 1 | 7c6e (11) | FL, FR, UF | 6 + 4 − 6 = 4 |
| 7 | `D2 F' R' L` | R/L | U/D | 1 | 7c6e (11) | FL, FR, UF | 6 + 4 − 6 = 4 |
| 8 | `D2 F' R' L'` | R/L | U/D | 1 | 7c6e (12) | FL, FR, UF | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `D2 F R L` | 5c4e | 12 | 11 |
| 2 | `D2 F R L'` | 5c4e | 12 | 11 |
| 3 | `D2 F R' L` | 5c4e | 13 | 11 |
| 4 | `D2 F R' L'` | 5c4e | 12 | 12 |
| 5 | `D2 F' R L` | 5c4e | 12 | 12 |
| 6 | `D2 F' R L'` | 5c4e | 12 | 11 |
| 7 | `D2 F' R' L` | 5c4e | 13 | 11 |
| 8 | `D2 F' R' L'` | 5c4e | 13 | 12 |

Sub-12: 0 of 8. Best: 12.

```
D2 F R L D' F R2 U F2 R2 F (F')      // #1: DR on U/D, 1 + 4 + 7 = 12
D2 F R L' D2 R2 D F L2 D' F (F')     // #2: DR on U/D, 1 + 4 + 7 = 12
D2 F R' L' D F2 D F U L2 F (F')      // #4: DR on U/D, 1 + 4 + 7 = 12
D2 F' R L B2 D' B D L2 D B (F')      // #5: DR on U/D, 1 + 4 + 7 = 12
D2 F' R L' U' L2 U B' D L2 B (F')    // #6: DR on U/D, 1 + 4 + 7 = 12
```

</details>

**51.**

```
U B2 D U2 R2 U' R2 U' B2 D2 B2 L2 F2 B' U L D' L' D L F' R'  // scramble
(D') F B2 L D  // NISS EO on U/D, 1 + 4: switch, so D goes in front of the scramble
```

After the switch the U/D axis has 4 bad edges (the ones `F B2 L D` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of U/D in the EO | Linear case on the DR axis (turns in all) | Bad yellow edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `R L F L` | R/L | F/B | 0 | 6c4e (11) | DL, DR | 4 + 4 − 4 = 4 |
| 2 | `R L F L'` | R/L | F/B | 0 | 6c4e (10) | DL, DR | 4 + 4 − 4 = 4 |
| 3 | `R' L F L` | R/L | F/B | 0 | 6c4e (13) | DL, DR | 4 + 4 − 4 = 4 |
| 4 | `R' L F L'` | R/L | F/B | 0 | 6c4e (12) | DL, DR | 4 + 4 − 4 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `R L F L` | 8c4e | 14 | 11 |
| 2 | `R L F L'` | 8c4e | 14 | 10 |
| 3 | `R' L F L` | 7c4e | 14 | 13 |
| 4 | `R' L F L'` | 7c4e | 14 | 12 |

Sub-12: 0 of 4. Best: 14.


</details>

**52.**

```
B2 L2 D' F2 L2 D B2 D2 R2 D2 L2 F2 U F2 F' D2 R U2 L D' F D' B'  // scramble
(F) R2 U F B  // NISS EO on F/B, 1 + 4: switch, so F' goes in front of the scramble
```

After the switch the F/B axis has 8 bad edges (the ones `R2 U F B` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad green edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `R' B R L` | R/L | U/D | 1 | 4c4e (11) | DF | 4 + 4 − 2 = 6 |
| 2 | `R' B R L'` | R/L | U/D | 1 | 4c4e (10) | DF | 4 + 4 − 2 = 6 |
| 3 | `R' B R' L` | R/L | U/D | 1 | 4c4e (12) | DF | 4 + 4 − 2 = 6 |
| 4 | `R' B R' L'` | R/L | U/D | 1 | 4c4e (11) | DF | 4 + 4 − 2 = 6 |
| 5 | `R' B' R L` | R/L | U/D | 1 | 4c4e (13) | DF | 4 + 4 − 2 = 6 |
| 6 | `R' B' R L'` | R/L | U/D | 1 | 4c4e (12) | DF | 4 + 4 − 2 = 6 |
| 7 | `R' B' R' L` | R/L | U/D | 1 | 4c4e (12) | DF | 4 + 4 − 2 = 6 |
| 8 | `R' B' R' L'` | R/L | U/D | 1 | 4c4e (11) | DF | 4 + 4 − 2 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `R' B R L` | 6c6e | 13 | 11 |
| 2 | `R' B R L'` | 6c6e | 13 | 10 |
| 3 | `R' B R' L` | 6c6e | 13 | 12 |
| 4 | `R' B R' L'` | 6c6e | 13 | 11 |
| 5 | `R' B' R L` | 6c6e | 13 | 13 |
| 6 | `R' B' R L'` | 6c6e | 13 | 12 |
| 7 | `R' B' R' L` | 6c6e | 13 | 12 |
| 8 | `R' B' R' L'` | 6c6e | 14 | 11 |

Sub-12: 0 of 8. Best: 13.


</details>

**53.**

```
F2 U' L2 D2 R2 U B2 R2 U R2 D2 F2 L2 B' F' R' U' L B' D F' R U2  // scramble
(L) B F R L  // NISS EO on R/L, 1 + 4: switch, so L' goes in front of the scramble
```

After the switch the R/L axis has 8 bad edges (the ones `B F R L` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad orange edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `U' R U D` | U/D | F/B | 1 | 5c6e (11) | UL | 6 + 4 − 2 = 8 |
| 2 | `U' R U D'` | U/D | F/B | 1 | 5c6e (10) | UL | 6 + 4 − 2 = 8 |
| 3 | `U' R U' D` | U/D | F/B | 1 | 5c6e (12) | UL | 6 + 4 − 2 = 8 |
| 4 | `U' R U' D'` | U/D | F/B | 1 | 5c6e (11) | UL | 6 + 4 − 2 = 8 |
| 5 | `U' R' U D` | U/D | F/B | 1 | 5c6e (11) | UL | 6 + 4 − 2 = 8 |
| 6 | `U' R' U D'` | U/D | F/B | 1 | 5c6e (11) | UL | 6 + 4 − 2 = 8 |
| 7 | `U' R' U' D` | U/D | F/B | 1 | 5c6e (10) | UL | 6 + 4 − 2 = 8 |
| 8 | `U' R' U' D'` | U/D | F/B | 1 | 5c6e (11) | UL | 6 + 4 − 2 = 8 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `U' R U D` | 2c8e | 14 | 11 |
| 2 | `U' R U D'` | 2c8e | 15 | 10 |
| 3 | `U' R U' D` | 2c8e | 15 | 12 |
| 4 | `U' R U' D'` | 2c8e | 14 | 11 |
| 5 | `U' R' U D` | 2c8e | 14 | 11 |
| 6 | `U' R' U D'` | 2c8e | 15 | 11 |
| 7 | `U' R' U' D` | 2c8e | 15 | 10 |
| 8 | `U' R' U' D'` | 2c8e | 14 | 11 |

Sub-12: 0 of 8. Best: 14.


</details>

**54.**

```
B2 F2 L2 U' R2 F2 D' B2 D B2 R2 B2 R2 U B' R2 D B' F2 D2 L' U' B' U  // scramble
(U') D2 L2 F U  // NISS EO on U/D, 1 + 4: switch, so U goes in front of the scramble
```

After the switch the U/D axis has 4 bad edges (the ones `D2 L2 F U` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of U/D in the EO | Linear case on the DR axis (turns in all) | Bad white edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `U B U L` | R/L | F/B | 2 | 5c6e (13) | UL, UR | 6 + 4 − 4 = 6 |
| 2 | `U B U L'` | R/L | F/B | 2 | 5c6e (12) | UL, UR | 6 + 4 − 4 = 6 |
| 3 | `U' B U L` | R/L | F/B | 2 | 5c6e (13) | UF, UL, UR | 6 + 4 − 6 = 4 |
| 4 | `U' B U L'` | R/L | F/B | 2 | 5c6e (12) | UF, UL, UR | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `U B U L` | 7c6e | 13 | 13 |
| 2 | `U B U L'` | 7c6e | 13 | 12 |
| 3 | `U' B U L` | 5c4e | 14 | 13 |
| 4 | `U' B U L'` | 5c4e | 14 | 12 |

Sub-12: 0 of 4. Best: 13.


</details>

**55.**

```
B2 U' L2 D F2 R2 U R2 D2 F2 L2 R' D' R' F' U' B' L' R2 B R2  // scramble
(B') F2 U2 R B  // NISS EO on F/B, 1 + 4: switch, so B goes in front of the scramble
```

After the switch the F/B axis has 4 bad edges (the ones `F2 U2 R B` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `U D' F' D` | U/D | R/L | 1 | 5c8e (12) | DB, UB | 8 + 4 − 4 = 8 |
| 2 | `U D' F' D'` | U/D | R/L | 1 | 5c8e (13) | DB, UB | 8 + 4 − 4 = 8 |
| 3 | `U' D' F' D` | U/D | R/L | 1 | 2c8e (12) | BL, DB, UB | 8 + 4 − 6 = 6 |
| 4 | `U' D' F' D'` | U/D | R/L | 1 | 2c8e (13) | BL, DB, UB | 8 + 4 − 6 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `U D' F' D` | 5c8e | 13 | 12 |
| 2 | `U D' F' D'` | 5c8e | 13 | 13 |
| 3 | `U' D' F' D` | 4c6e | 13 | 12 |
| 4 | `U' D' F' D'` | 4c6e | 13 | 13 |

Sub-12: 0 of 4. Best: 13.


</details>

**56.**

```
L2 D R2 B2 U' F2 D' F2 L2 U2 F2 D' L2 L' D R' U' B' D2 U' B' L2 U2  // scramble
(B') U D' L' B  // NISS EO on F/B, 1 + 4: switch, so B goes in front of the scramble
```

After the switch the F/B axis has 4 bad edges (the ones `U D' L' B` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `D' L B R` | R/L | U/D | 1 | 5c2e (12) | BR | 2 + 4 − 2 = 4 |
| 2 | `D' L B R'` | R/L | U/D | 1 | 5c2e (11) | BR | 2 + 4 − 2 = 4 |
| 3 | `D' L' B R` | R/L | U/D | 1 | 7c4e (13) | BL, BR, UB | 4 + 4 − 6 = 2 |
| 4 | `D' L' B R'` | R/L | U/D | 1 | 7c4e (12) | BL, BR, UB | 4 + 4 − 6 = 2 |
| 5 | `L B D R` | R/L | U/D | 1 | 5c4e (12) | BR, UB | 4 + 4 − 4 = 4 |
| 6 | `L B D R'` | R/L | U/D | 1 | 5c4e (11) | BR, UB | 4 + 4 − 4 = 4 |
| 7 | `L' B D R` | R/L | U/D | 1 | 5c6e (11) | BL, BR, UB | 6 + 4 − 6 = 4 |
| 8 | `L' B D R'` | R/L | U/D | 1 | 5c6e (11) | BL, BR, UB | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `D' L B R` | 6c4e | 13 | 12 |
| 2 | `D' L B R'` | 6c4e | 14 | 11 |
| 3 | `D' L' B R` | 6c2e | 13 | 13 |
| 4 | `D' L' B R'` | 6c2e | 14 | 12 |
| 5 | `L B D R` | 4c4e | 12 | 12 |
| 6 | `L B D R'` | 4c4e | 13 | 11 |
| 7 | `L' B D R` | 5c4e | 13 | 11 |
| 8 | `L' B D R'` | 5c4e | 13 | 11 |

Sub-12: 0 of 8. Best: 12.

```
L B D R U' F2 L2 U B2 D' F (B')    // #5: DR on U/D, 1 + 4 + 7 = 12
```

</details>

**57.**

```
L2 D F2 R2 D2 U' F2 D2 F2 R2 U R2 B2 B' L2 D' L' D2 B' U' R F2  // scramble
(B') U' R' D' B  // NISS EO on F/B, 1 + 4: switch, so B goes in front of the scramble
```

After the switch the F/B axis has 4 bad edges (the ones `U' R' D' B` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `R L F L` | R/L | U/D | 1 | 6c4e (13) | BL | 4 + 4 − 2 = 6 |
| 2 | `R L F L'` | R/L | U/D | 1 | 6c4e (12) | BL | 4 + 4 − 2 = 6 |
| 3 | `R' L F L` | R/L | U/D | 1 | 4c4e (10) | BR | 4 + 4 − 2 = 6 |
| 4 | `R' L F L'` | R/L | U/D | 1 | 4c4e (11) | BR | 4 + 4 − 2 = 6 |
| 5 | `B R B D` | U/D | R/L | 2 | 4c6e (12) | BR, DB, UB | 6 + 4 − 6 = 4 |
| 6 | `B R B D'` | U/D | R/L | 2 | 4c6e (12) | BR, DB, UB | 6 + 4 − 6 = 4 |
| 7 | `B' R B D` | U/D | R/L | 2 | 4c6e (11) | BR, DB, UB | 6 + 4 − 6 = 4 |
| 8 | `B' R B D'` | U/D | R/L | 2 | 4c6e (12) | BR, DB, UB | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `R L F L` | 5c6e | 12 | 13 |
| 2 | `R L F L'` | 5c6e | 13 | 12 |
| 3 | `R' L F L` | 6c6e | 13 | 10 |
| 4 | `R' L F L'` | 6c6e | 13 | 11 |
| 5 | `B R B D` | 7c4e | 14 | 12 |
| 6 | `B R B D'` | 7c4e | 13 | 12 |
| 7 | `B' R B D` | 5c4e | 13 | 11 |
| 8 | `B' R B D'` | 5c4e | 14 | 12 |

Sub-12: 0 of 8. Best: 12.

```
R L F L D B' F D' B2 U B (B')    // #1: DR on U/D, 1 + 4 + 7 = 12
```

</details>

**58.**

```
U' R2 U L2 B2 D2 L2 B2 U' L2 D L2 D L' D' F R D2 F' L U' F' U'  // scramble
(L) L' U2 F R  // NISS EO on R/L, 1 + 4: switch, so L' goes in front of the scramble
```

After the switch the R/L axis has 6 bad edges (the ones `L' U2 F R` fixes). On the other two axes: 10 4-movers, a count of 10. A switch with a count of 10–12 gives a sub-12 40% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad orange edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `F R2 L' B` | F/B | U/D | 1 | 5c6e (12) | BL, FL, UL | 6 + 4 − 6 = 4 |
| 2 | `F R2 L' B'` | F/B | U/D | 1 | 5c6e (12) | BL, FL, UL | 6 + 4 − 6 = 4 |
| 3 | `B U L U` | U/D | F/B | 1 | 7c6e (13) | FL, UL | 6 + 4 − 4 = 6 |
| 4 | `B U L U'` | U/D | F/B | 1 | 7c6e (12) | FL, UL | 6 + 4 − 4 = 6 |
| 5 | `B' U' R' U` | U/D | F/B | 1 | 5c6e (12) | DL, FL | 6 + 4 − 4 = 6 |
| 6 | `B' U' R' U'` | U/D | F/B | 1 | 5c6e (12) | DL, FL | 6 + 4 − 4 = 6 |
| 7 | `F U R U` | U/D | F/B | 1 | 8c4e (12) | DL, FL | 4 + 4 − 4 = 4 |
| 8 | `F U R U'` | U/D | F/B | 1 | 8c4e (12) | DL, FL | 4 + 4 − 4 = 4 |
| 9 | `F' U' L' U` | U/D | F/B | 1 | 6c6e (11) | BL, FL, UL | 6 + 4 − 6 = 4 |
| 10 | `F' U' L' U'` | U/D | F/B | 1 | 6c6e (12) | BL, FL, UL | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `F R2 L' B` | 6c4e | 13 | 12 |
| 2 | `F R2 L' B'` | 6c4e | 12 | 12 |
| 3 | `B U L U` | 7c6e | 13 | 13 |
| 4 | `B U L U'` | 7c6e | 14 | 12 |
| 5 | `B' U' R' U` | 3c6e | 12 | 12 |
| 6 | `B' U' R' U'` | 3c6e | 13 | 12 |
| 7 | `F U R U` | 6c4e | 13 | 12 |
| 8 | `F U R U'` | 6c4e | 13 | 12 |
| 9 | `F' U' L' U` | 5c4e | 12 | 11 |
| 10 | `F' U' L' U'` | 5c4e | 12 | 12 |

Sub-12: 0 of 10. Best: 12.

```
F R2 L' B' D' R' D2 F2 R' U2 R (L)    // #2: DR on U/D, 1 + 4 + 7 = 12
B' U' R' U D2 B' R L2 F B2 L (L)      // #5: DR on F/B, 1 + 4 + 7 = 12
F' U' L' U F R' U2 F R2 F' R (L)      // #9: DR on F/B, 1 + 4 + 7 = 12
F' U' L' U' F B' D2 R' F' D2 R (L)    // #10: DR on F/B, 1 + 4 + 7 = 12
```

</details>

**59.**

```
U' R2 U L2 R2 B2 D' F2 D' F2 U2 R2 U' R2 F' L D' B2 U' R' D B D L'  // scramble
(R') U' B L  // NISS EO on R/L, 1 + 3: switch, so R goes in front of the scramble
```

After the switch the R/L axis has 4 bad edges (the ones `U' B L` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad red edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `D B U2 F` | F/B | U/D | 0 | 3c6e (13) | BR, FR, UR | 6 + 4 − 6 = 4 |
| 2 | `D B U2 F'` | F/B | U/D | 0 | 3c6e (13) | BR, FR, UR | 6 + 4 − 6 = 4 |
| 3 | `D F R2 B` | F/B | U/D | 0 | 3c6e (13) | BR, FR, UR | 6 + 4 − 6 = 4 |
| 4 | `D F R2 B'` | F/B | U/D | 0 | 3c6e (13) | BR, FR, UR | 6 + 4 − 6 = 4 |
| 5 | `D' B U2 F` | F/B | U/D | 0 | 4c6e (13) | BR, FR, UR | 6 + 4 − 6 = 4 |
| 6 | `D' B U2 F'` | F/B | U/D | 0 | 4c6e (12) | BR, FR, UR | 6 + 4 − 6 = 4 |
| 7 | `D' F R2 B` | F/B | U/D | 0 | 4c6e (13) | BR, FR, UR | 6 + 4 − 6 = 4 |
| 8 | `D' F R2 B'` | F/B | U/D | 0 | 4c6e (12) | BR, FR, UR | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `D B U2 F` | 6c4e | 14 | 13 |
| 2 | `D B U2 F'` | 6c4e | 13 | 13 |
| 3 | `D F R2 B` | 6c4e | 13 | 13 |
| 4 | `D F R2 B'` | 6c4e | 13 | 13 |
| 5 | `D' B U2 F` | 6c4e | 13 | 13 |
| 6 | `D' B U2 F'` | 6c4e | 13 | 12 |
| 7 | `D' F R2 B` | 6c4e | 13 | 13 |
| 8 | `D' F R2 B'` | 6c4e | 13 | 12 |

Sub-12: 0 of 8. Best: 13.


</details>

**60.**

```
D F2 U F2 U F2 R2 D' B2 R2 D2 F2 U' L' F R2 U' R2 B D R' D'  // scramble
(U) F2 R L' D  // NISS EO on U/D, 1 + 4: switch, so U' goes in front of the scramble
```

After the switch the U/D axis has 4 bad edges (the ones `F2 R L' D` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of U/D in the EO | Linear case on the DR axis (turns in all) | Bad white edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `B U R F` | F/B | R/L | 1 | 6c4e (12) | UF, UR | 4 + 4 − 4 = 4 |
| 2 | `B U R F'` | F/B | R/L | 1 | 6c4e (11) | UF, UR | 4 + 4 − 4 = 4 |
| 3 | `B' U R F` | F/B | R/L | 1 | 7c6e (12) | UB, UF, UR | 6 + 4 − 6 = 4 |
| 4 | `B' U R F'` | F/B | R/L | 1 | 7c6e (12) | UB, UF, UR | 6 + 4 − 6 = 4 |
| 5 | `R' B U F` | F/B | R/L | 1 | 6c6e (11) | UF, UL, UR | 6 + 4 − 6 = 4 |
| 6 | `R' B U F'` | F/B | R/L | 1 | 6c6e (11) | UF, UL, UR | 6 + 4 − 6 = 4 |
| 7 | `R' B' U F` | F/B | R/L | 1 | 8c6e (12) | UB, UF, UL, UR | 6 + 4 − 8 = 2 |
| 8 | `R' B' U F'` | F/B | R/L | 1 | 8c6e (13) | UB, UF, UL, UR | 6 + 4 − 8 = 2 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `B U R F` | 7c4e | 13 | 12 |
| 2 | `B U R F'` | 7c4e | 13 | 11 |
| 3 | `B' U R F` | 7c4e | 13 | 12 |
| 4 | `B' U R F'` | 7c4e | 14 | 12 |
| 5 | `R' B U F` | 4c4e | 12 | 11 |
| 6 | `R' B U F'` | 4c4e | 13 | 11 |
| 7 | `R' B' U F` | 8c2e | 13 | 12 |
| 8 | `R' B' U F'` | 8c2e | 14 | 13 |

Sub-12: 0 of 8. Best: 12.

```
R' B U F R2 U2 L' F2 U2 L D (U)    // #5: DR on R/L, 1 + 4 + 7 = 12
```

</details>

**61.**

```
U' R2 B2 D F2 D' L2 F2 U' L2 B2 U B2 D L' F R2 F D F' D2 F2 L U'  // scramble
(L') B U F L  // NISS EO on R/L, 1 + 4: switch, so L goes in front of the scramble
```

After the switch the R/L axis has 4 bad edges (the ones `B U F L` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad orange edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `B L2 U' F` | F/B | U/D | 0 | 5c2e (12) | BL | 2 + 4 − 2 = 4 |
| 2 | `B L2 U' F'` | F/B | U/D | 0 | 5c2e (11) | BL | 2 + 4 − 2 = 4 |
| 3 | `D' R2 L U` | U/D | F/B | 1 | 0c2e (10) | none | 2 + 4 − 0 = 6 |
| 4 | `D' R2 L U'` | U/D | F/B | 1 | 0c2e (10) | none | 2 + 4 − 0 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `B L2 U' F` | 7c4e | 13 | 12 |
| 2 | `B L2 U' F'` | 7c4e | 14 | 11 |
| 3 | `D' R2 L U` | 4c6e | 13 | 10 |
| 4 | `D' R2 L U'` | 4c6e | 13 | 10 |

Sub-12: 0 of 4. Best: 13.


</details>

**62.**

```
L2 F2 L2 B2 U' F2 U' L2 D R2 U' B2 U' B2 R' D U2 B2 R F' L R' B'  // scramble
(B) U2 D' B  // NISS EO on F/B, 1 + 3: switch, so B' goes in front of the scramble
```

After the switch the F/B axis has 4 bad edges (the ones `U2 D' B` fixes). On the other two axes: 6 4-movers, a count of 6. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `D2 R2 F' U` | U/D | R/L | 1 | 5c6e (12) | BR, DB, UB | 6 + 4 − 6 = 4 |
| 2 | `D2 R2 F' U'` | U/D | R/L | 1 | 5c6e (11) | BR, DB, UB | 6 + 4 − 6 = 4 |
| 3 | `U2 B L2 U` | U/D | R/L | 1 | 6c4e (12) | BR, DB, UB | 4 + 4 − 6 = 2 |
| 4 | `U2 B L2 U'` | U/D | R/L | 1 | 6c4e (13) | BR, DB, UB | 4 + 4 − 6 = 2 |
| 5 | `U2 L2 B U` | U/D | R/L | 1 | 4c6e (13) | BR, DB, UB | 6 + 4 − 6 = 4 |
| 6 | `U2 L2 B U'` | U/D | R/L | 1 | 4c6e (13) | BR, DB, UB | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `D2 R2 F' U` | 4c4e | 12 | 12 |
| 2 | `D2 R2 F' U'` | 4c4e | 12 | 11 |
| 3 | `U2 B L2 U` | 4c2e | 12 | 12 |
| 4 | `U2 B L2 U'` | 4c2e | 13 | 13 |
| 5 | `U2 L2 B U` | 5c4e | 13 | 13 |
| 6 | `U2 L2 B U'` | 5c4e | 13 | 13 |

Sub-12: 0 of 6. Best: 12.

```
D2 R2 F' U L2 D2 L' D2 B2 L F (B)    // #1: DR on R/L, 1 + 4 + 7 = 12
D2 R2 F' U' R D2 B R' F' U2 F (B)    // #2: DR on R/L, 1 + 4 + 7 = 12
U2 B L2 U R2 L' B' L2 D2 U2 F (B)    // #3: DR on R/L, 1 + 4 + 7 = 12
```

</details>

**63.**

```
B2 D2 B2 L2 F2 U' F2 R2 U B2 U2 F2 L2 L' B' U' L D' B2 U' R2  // scramble
(R') B F2 D' L  // NISS EO on R/L, 1 + 4: switch, so R goes in front of the scramble
```

After the switch the R/L axis has 4 bad edges (the ones `B F2 D' L` fixes). On the other two axes: 6 4-movers, a count of 6. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad red edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `B2 R2 D' F` | F/B | U/D | 0 | 6c2e (13) | FR | 2 + 4 − 2 = 4 |
| 2 | `B2 R2 D' F'` | F/B | U/D | 0 | 6c2e (12) | FR | 2 + 4 − 2 = 4 |
| 3 | `F2 L2 U F` | F/B | U/D | 0 | 5c2e (12) | FR | 2 + 4 − 2 = 4 |
| 4 | `F2 L2 U F'` | F/B | U/D | 0 | 5c2e (12) | FR | 2 + 4 − 2 = 4 |
| 5 | `F2 U L2 F` | F/B | U/D | 0 | 5c2e (12) | FR | 2 + 4 − 2 = 4 |
| 6 | `F2 U L2 F'` | F/B | U/D | 0 | 5c2e (12) | FR | 2 + 4 − 2 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `B2 R2 D' F` | 4c4e | 13 | 13 |
| 2 | `B2 R2 D' F'` | 4c4e | 12 | 12 |
| 3 | `F2 L2 U F` | 7c4e | 14 | 12 |
| 4 | `F2 L2 U F'` | 7c4e | 14 | 12 |
| 5 | `F2 U L2 F` | 4c4e | 12 | 12 |
| 6 | `F2 U L2 F'` | 4c4e | 13 | 12 |

Sub-12: 0 of 6. Best: 12.

```
B2 R2 D' F' R' U' D2 R2 U B2 L (R')    // #2: DR on U/D, 1 + 4 + 7 = 12
F2 U L2 F R2 D2 B2 U B2 U' L (R')      // #5: DR on U/D, 1 + 4 + 7 = 12
```

</details>

**64.**

```
R2 F2 U' L2 D U R2 F2 D2 B2 U' B2 R' D B L' F R U' F' D  // scramble
(L') F2 D R L  // NISS EO on R/L, 1 + 4: switch, so L goes in front of the scramble
```

After the switch the R/L axis has 8 bad edges (the ones `F2 D R L` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad orange edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `B R' F' D` | U/D | F/B | 1 | 6c8e (11) | BL, DL, UL | 8 + 4 − 6 = 6 |
| 2 | `B R' F' D'` | U/D | F/B | 1 | 6c8e (12) | BL, DL, UL | 8 + 4 − 6 = 6 |
| 3 | `R' F' B D` | U/D | F/B | 1 | 7c8e (12) | DL, FL, UL | 8 + 4 − 6 = 6 |
| 4 | `R' F' B D'` | U/D | F/B | 1 | 7c8e (11) | DL, FL, UL | 8 + 4 − 6 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `B R' F' D` | 6c6e | 12 | 11 |
| 2 | `B R' F' D'` | 6c6e | 13 | 12 |
| 3 | `R' F' B D` | 5c6e | 13 | 12 |
| 4 | `R' F' B D'` | 5c6e | 13 | 11 |

Sub-12: 0 of 4. Best: 12.

```
B R' F' D F2 L B L' B' U2 R (L')    // #1: DR on F/B, 1 + 4 + 7 = 12
```

</details>

**65.**

```
D' B2 R2 U B2 D2 L2 B2 F2 U' F2 D' F2 U' R' U2 R2 B D' F2 L' B' D' U'  // scramble
(L) B' L D' R  // NISS EO on R/L, 1 + 4: switch, so L' goes in front of the scramble
```

After the switch the R/L axis has 8 bad edges (the ones `B' L D' R` fixes). On the other two axes: 6 4-movers, a count of 6. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad orange edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `B2 D2 L' B` | F/B | U/D | 1 | 3c4e (12) | FL | 4 + 4 − 2 = 6 |
| 2 | `B2 D2 L' B'` | F/B | U/D | 1 | 3c4e (11) | FL | 4 + 4 − 2 = 6 |
| 3 | `B2 L' D2 B` | F/B | U/D | 1 | 6c4e (12) | FL, UL | 4 + 4 − 4 = 4 |
| 4 | `B2 L' D2 B'` | F/B | U/D | 1 | 6c4e (12) | FL, UL | 4 + 4 − 4 = 4 |
| 5 | `F2 U2 R B` | F/B | U/D | 1 | 3c4e (12) | FL | 4 + 4 − 2 = 6 |
| 6 | `F2 U2 R B'` | F/B | U/D | 1 | 3c4e (11) | FL | 4 + 4 − 2 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `B2 D2 L' B` | 5c6e | **10** | 12 |
| 2 | `B2 D2 L' B'` | 5c6e | **11** | 11 |
| 3 | `B2 L' D2 B` | 4c4e | 12 | 12 |
| 4 | `B2 L' D2 B'` | 4c4e | 12 | 12 |
| 5 | `F2 U2 R B` | 6c6e | **11** | 12 |
| 6 | `F2 U2 R B'` | 6c6e | 12 | 11 |

Sub-12: 3 of 6 (#1, #2, #5). Best: 10.

```
B2 D2 L' B D' L' B2 D R (L)           // #1: DR on U/D, 1 + 4 + 5 = 10
B2 D2 L' B' B2 D' L' B2 D R (L)       // #2: DR on U/D, 1 + 4 + 6 = 11
= B2 D2 L' B D' L' B2 D R (L)         // merges into the EO: 10, the line of #1
B2 L' D2 B D2 L2 D2 L2 B2 D R (L)     // #3: DR on U/D, 1 + 4 + 7 = 12
B2 L' D2 B' R' L2 D' F2 R D2 R (L)    // #4: DR on U/D, 1 + 4 + 7 = 12
F2 U2 R B U' R' B2 R2 U L (L)         // #5: DR on U/D, 1 + 4 + 6 = 11
F2 U2 R B' B2 U' R' B2 R2 U L (L)     // #6: DR on U/D, 1 + 4 + 7 = 12
= F2 U2 R B U' R' B2 R2 U L (L)       // merges into the EO: 11, the line of #5
```

</details>

**66.**

```
B2 U' B2 U' B2 L2 B2 U' B2 L2 F2 U' R' B' L B' F' L' D F' L' D'  // scramble
(D') D' B2 D  // NISS EO on U/D, 1 + 3: switch, so D goes in front of the scramble
```

After the switch the U/D axis has 2 bad edges (the ones `D' B2 D` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of U/D in the EO | Linear case on the DR axis (turns in all) | Bad yellow edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `B L' U2 F` | F/B | R/L | 0 | 3c6e (12) | DB, DF, DL, DR | 6 + 4 − 8 = 2 |
| 2 | `B L' U2 F'` | F/B | R/L | 0 | 3c6e (11) | DB, DF, DL, DR | 6 + 4 − 8 = 2 |
| 3 | `B U2 L' F` | F/B | R/L | 0 | 4c6e (12) | DB, DF, DL, DR | 6 + 4 − 8 = 2 |
| 4 | `B U2 L' F'` | F/B | R/L | 0 | 4c6e (13) | DB, DF, DL, DR | 6 + 4 − 8 = 2 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `B L' U2 F` | 6c2e | 14 | 12 |
| 2 | `B L' U2 F'` | 6c2e | 14 | 11 |
| 3 | `B U2 L' F` | 5c2e | 13 | 12 |
| 4 | `B U2 L' F'` | 5c2e | 13 | 13 |

Sub-12: 0 of 4. Best: 13.


</details>

**67.**

```
U R2 D' F2 U' F2 U B2 D' F2 U2 L2 U' R2 B' L D R D F' D' F U R'  // scramble
(B') F D2 L B  // NISS EO on F/B, 1 + 4: switch, so B goes in front of the scramble
```

After the switch the F/B axis has 6 bad edges (the ones `F D2 L B` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `R U R L` | R/L | U/D | 0 | 5c6e (13) | BR, DB | 6 + 4 − 4 = 6 |
| 2 | `R U R L'` | R/L | U/D | 0 | 5c6e (12) | BR, DB | 6 + 4 − 4 = 6 |
| 3 | `R U R' L` | R/L | U/D | 0 | 5c6e (12) | BR, DB | 6 + 4 − 4 = 6 |
| 4 | `R U R' L'` | R/L | U/D | 0 | 5c6e (12) | BR, DB | 6 + 4 − 4 = 6 |
| 5 | `R U' R L` | R/L | U/D | 0 | 5c6e (11) | BR, DB | 6 + 4 − 4 = 6 |
| 6 | `R U' R L'` | R/L | U/D | 0 | 5c6e (11) | BR, DB | 6 + 4 − 4 = 6 |
| 7 | `R U' R' L` | R/L | U/D | 0 | 5c6e (11) | BR, DB | 6 + 4 − 4 = 6 |
| 8 | `R U' R' L'` | R/L | U/D | 0 | 5c6e (11) | BR, DB | 6 + 4 − 4 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `R U R L` | 5c6e | 13 | 13 |
| 2 | `R U R L'` | 5c6e | 14 | 12 |
| 3 | `R U R' L` | 5c6e | 14 | 12 |
| 4 | `R U R' L'` | 5c6e | 13 | 12 |
| 5 | `R U' R L` | 5c6e | 12 | 11 |
| 6 | `R U' R L'` | 5c6e | 13 | 11 |
| 7 | `R U' R' L` | 5c6e | 13 | 11 |
| 8 | `R U' R' L'` | 5c6e | 13 | 11 |

Sub-12: 0 of 8. Best: 12.

```
R U' R L U' L2 U B' U L2 F (B')    // #5: DR on U/D, 1 + 4 + 7 = 12
```

</details>

**68.**

```
D F2 R2 D2 L2 D R2 U B2 U R2 U2 B2 L' D U B' L' U' B2 F2 R2 U2  // scramble
(B') B U' B  // NISS EO on F/B, 1 + 3: switch, so B goes in front of the scramble
```

After the switch the F/B axis has 2 bad edges (the ones `B U' B` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `R F2 U' L` | R/L | U/D | 0 | 8c4e (12) | BL, BR, DB | 4 + 4 − 6 = 2 |
| 2 | `R F2 U' L'` | R/L | U/D | 0 | 8c4e (12) | BL, BR, DB | 4 + 4 − 6 = 2 |
| 3 | `R U' F2 L` | R/L | U/D | 0 | 6c4e (12) | BL, BR, DB | 4 + 4 − 6 = 2 |
| 4 | `R U' F2 L'` | R/L | U/D | 0 | 6c4e (11) | BL, BR, DB | 4 + 4 − 6 = 2 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `R F2 U' L` | 7c2e | 13 | 12 |
| 2 | `R F2 U' L'` | 7c2e | 13 | 12 |
| 3 | `R U' F2 L` | 6c2e | 13 | 12 |
| 4 | `R U' F2 L'` | 6c2e | 13 | 11 |

Sub-12: 0 of 4. Best: 13.


</details>

**69.**

```
F2 U' F2 U L2 F2 U' L2 D R2 D2 L2 R2 F' R' F' D2 R' F' U2 B R2  // scramble
(R') U R2 D2 L  // NISS EO on R/L, 1 + 4: switch, so R goes in front of the scramble
```

After the switch the R/L axis has 4 bad edges (the ones `U R2 D2 L` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad red edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `B' L' U2 F` | F/B | U/D | 1 | 4c4e (11) | FR | 4 + 4 − 2 = 6 |
| 2 | `B' L' U2 F'` | F/B | U/D | 1 | 4c4e (11) | FR | 4 + 4 − 2 = 6 |
| 3 | `B' U2 L' F` | F/B | U/D | 1 | 7c2e (13) | none | 2 + 4 − 0 = 6 |
| 4 | `B' U2 L' F'` | F/B | U/D | 1 | 7c2e (12) | none | 2 + 4 − 0 = 6 |
| 5 | `L' B' U2 F` | F/B | U/D | 1 | 6c4e (12) | BR, FR | 4 + 4 − 4 = 4 |
| 6 | `L' B' U2 F'` | F/B | U/D | 1 | 6c4e (13) | BR, FR | 4 + 4 − 4 = 4 |
| 7 | `L' F' L2 B` | F/B | U/D | 1 | 6c4e (12) | BR, FR | 4 + 4 − 4 = 4 |
| 8 | `L' F' L2 B'` | F/B | U/D | 1 | 6c4e (11) | BR, FR | 4 + 4 − 4 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `B' L' U2 F` | 5c6e | 13 | 11 |
| 2 | `B' L' U2 F'` | 5c6e | 13 | 11 |
| 3 | `B' U2 L' F` | 6c6e | 13 | 13 |
| 4 | `B' U2 L' F'` | 6c6e | 13 | 12 |
| 5 | `L' B' U2 F` | 7c4e | 12 | 12 |
| 6 | `L' B' U2 F'` | 7c4e | 13 | 13 |
| 7 | `L' F' L2 B` | 7c4e | 12 | 12 |
| 8 | `L' F' L2 B'` | 7c4e | 13 | 11 |

Sub-12: 0 of 8. Best: 12.

```
L' B' U2 F R' L U R2 L U R (R')    // #5: DR on U/D, 1 + 4 + 7 = 12
L' F' L2 B R L' D R L2 D L (R')    // #7: DR on U/D, 1 + 4 + 7 = 12
```

</details>

**70.**

```
F2 U' R2 F2 U F2 L2 B2 D2 R2 U' L2 U2 L' B' L B2 F' L' U B R2 U  // scramble
(U) F D B U  // NISS EO on U/D, 1 + 4: switch, so U' goes in front of the scramble
```

After the switch the U/D axis has 8 bad edges (the ones `F D B U` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of U/D in the EO | Linear case on the DR axis (turns in all) | Bad white edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `F U F L` | R/L | F/B | 1 | 7c6e (11) | UF, UR | 6 + 4 − 4 = 6 |
| 2 | `F U F L'` | R/L | F/B | 1 | 7c6e (11) | UF, UR | 6 + 4 − 4 = 6 |
| 3 | `F' U F L` | R/L | F/B | 1 | 8c8e (12) | UF, UL, UR | 8 + 4 − 6 = 6 |
| 4 | `F' U F L'` | R/L | F/B | 1 | 8c8e (12) | UF, UL, UR | 8 + 4 − 6 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `F U F L` | 8c6e | 14 | 11 |
| 2 | `F U F L'` | 8c6e | 13 | 11 |
| 3 | `F' U F L` | 7c6e | 13 | 12 |
| 4 | `F' U F L'` | 7c6e | 13 | 12 |

Sub-12: 0 of 4. Best: 13.


</details>

**71.**

```
F2 D2 B2 L2 R2 U2 L2 U' L2 U' R2 F2 U F' U' F' D R B2 U R2 B U2  // scramble
(L) B F R  // NISS EO on R/L, 1 + 3: switch, so L' goes in front of the scramble
```

After the switch the R/L axis has 4 bad edges (the ones `B F R` fixes). On the other two axes: 6 4-movers, a count of 6. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad orange edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `D' B2 R D` | U/D | F/B | 1 | 6c6e (12) | BL, DL, FL | 6 + 4 − 6 = 4 |
| 2 | `D' B2 R D'` | U/D | F/B | 1 | 6c6e (12) | BL, DL, FL | 6 + 4 − 6 = 4 |
| 3 | `D2 B L' D` | U/D | F/B | 1 | 6c4e (12) | UL | 4 + 4 − 2 = 6 |
| 4 | `D2 B L' D'` | U/D | F/B | 1 | 6c4e (13) | UL | 4 + 4 − 2 = 6 |
| 5 | `D2 L' B2 D` | U/D | F/B | 1 | 6c6e (12) | FL, UL | 6 + 4 − 4 = 6 |
| 6 | `D2 L' B2 D'` | U/D | F/B | 1 | 6c6e (13) | FL, UL | 6 + 4 − 4 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `D' B2 R D` | 6c4e | 13 | 12 |
| 2 | `D' B2 R D'` | 6c4e | 13 | 12 |
| 3 | `D2 B L' D` | 6c6e | 12 | 12 |
| 4 | `D2 B L' D'` | 6c6e | 13 | 13 |
| 5 | `D2 L' B2 D` | 6c6e | 12 | 12 |
| 6 | `D2 L' B2 D'` | 6c6e | 12 | 13 |

Sub-12: 0 of 6. Best: 12.

```
D2 B L' D U2 R F L' F2 B' R (L)       // #3: DR on F/B, 1 + 4 + 7 = 12
D2 L' B2 D L' F' D2 B2 L' B' R (L)    // #5: DR on F/B, 1 + 4 + 7 = 12
D2 L' B2 D' B' R2 F' R' L B R (L)     // #6: DR on F/B, 1 + 4 + 7 = 12
```

</details>

**72.**

```
U' L2 U2 F2 L2 U' L2 D' L2 R2 B2 D R2 U2 L' F' D U2 B L' F U2 L U'  // scramble
(B) R' L' B  // NISS EO on F/B, 1 + 3: switch, so B' goes in front of the scramble
```

After the switch the F/B axis has 4 bad edges (the ones `R' L' B` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `D2 F B L` | R/L | U/D | 2 | 6c8e (12) | BL, BR | 8 + 4 − 4 = 8 |
| 2 | `D2 F B L'` | R/L | U/D | 2 | 6c8e (11) | BL, BR | 8 + 4 − 4 = 8 |
| 3 | `U2 F B R` | R/L | U/D | 2 | 6c8e (12) | BL, BR | 8 + 4 − 4 = 8 |
| 4 | `U2 F B R'` | R/L | U/D | 2 | 6c8e (12) | BL, BR | 8 + 4 − 4 = 8 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `D2 F B L` | 7c8e | 13 | 12 |
| 2 | `D2 F B L'` | 7c8e | 14 | 11 |
| 3 | `U2 F B R` | 7c8e | 13 | 12 |
| 4 | `U2 F B R'` | 7c8e | 14 | 12 |

Sub-12: 0 of 4. Best: 13.


</details>

**73.**

```
U L2 F2 R2 B2 U F2 L2 U2 R2 U F2 L2 B' L' F2 L' R2 D B D2 L2 U'  // scramble
(R) F R B2 L  // NISS EO on R/L, 1 + 4: switch, so R' goes in front of the scramble
```

After the switch the R/L axis has 6 bad edges (the ones `F R B2 L` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad red edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `D B U D` | U/D | F/B | 0 | 6c2e (11) | none | 2 + 4 − 0 = 6 |
| 2 | `D B U D'` | U/D | F/B | 0 | 6c2e (12) | none | 2 + 4 − 0 = 6 |
| 3 | `D B U' D` | U/D | F/B | 0 | 6c2e (12) | none | 2 + 4 − 0 = 6 |
| 4 | `D B U' D'` | U/D | F/B | 0 | 6c2e (11) | none | 2 + 4 − 0 = 6 |
| 5 | `D B' U D` | U/D | F/B | 0 | 6c2e (11) | none | 2 + 4 − 0 = 6 |
| 6 | `D B' U D'` | U/D | F/B | 0 | 6c2e (12) | none | 2 + 4 − 0 = 6 |
| 7 | `D B' U' D` | U/D | F/B | 0 | 6c2e (12) | none | 2 + 4 − 0 = 6 |
| 8 | `D B' U' D'` | U/D | F/B | 0 | 6c2e (11) | none | 2 + 4 − 0 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `D B U D` | 5c6e | 13 | 11 |
| 2 | `D B U D'` | 5c6e | 13 | 12 |
| 3 | `D B U' D` | 5c6e | 12 | 12 |
| 4 | `D B U' D'` | 5c6e | 13 | 11 |
| 5 | `D B' U D` | 5c6e | 14 | 11 |
| 6 | `D B' U D'` | 5c6e | 14 | 12 |
| 7 | `D B' U' D` | 5c6e | 13 | 12 |
| 8 | `D B' U' D'` | 5c6e | 14 | 11 |

Sub-12: 0 of 8. Best: 12.

```
D B U' D F L2 F2 R U2 B' L (R)    // #3: DR on F/B, 1 + 4 + 7 = 12
```

</details>

**74.**

```
F2 U' L2 U B2 F2 R2 B2 D2 L2 R2 D F2 U F' L B U F2 D F' D2 R U  // scramble
(B') F U D B  // NISS EO on F/B, 1 + 4: switch, so B goes in front of the scramble
```

After the switch the F/B axis has 8 bad edges (the ones `F U D B` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `U F U R` | R/L | U/D | 1 | 6c8e (11) | BL, BR, DB | 8 + 4 − 6 = 6 |
| 2 | `U F U R'` | R/L | U/D | 1 | 6c8e (12) | BL, BR, DB | 8 + 4 − 6 = 6 |
| 3 | `U' F U R` | R/L | U/D | 1 | 4c6e (10) | BL, BR, DB | 6 + 4 − 6 = 4 |
| 4 | `U' F U R'` | R/L | U/D | 1 | 4c6e (11) | BL, BR, DB | 6 + 4 − 6 = 4 |
| 5 | `L2 F' B' D` | U/D | R/L | 2 | 7c6e (12) | BR, DB, UB | 6 + 4 − 6 = 4 |
| 6 | `L2 F' B' D'` | U/D | R/L | 2 | 7c6e (11) | BR, DB, UB | 6 + 4 − 6 = 4 |
| 7 | `R2 F' B' U` | U/D | R/L | 2 | 7c6e (13) | BR, DB, UB | 6 + 4 − 6 = 4 |
| 8 | `R2 F' B' U'` | U/D | R/L | 2 | 7c6e (12) | BR, DB, UB | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `U F U R` | 8c6e | 13 | 11 |
| 2 | `U F U R'` | 8c6e | 12 | 12 |
| 3 | `U' F U R` | 7c4e | 13 | 10 |
| 4 | `U' F U R'` | 7c4e | 13 | 11 |
| 5 | `L2 F' B' D` | 6c4e | 14 | 12 |
| 6 | `L2 F' B' D'` | 6c4e | 14 | 11 |
| 7 | `R2 F' B' U` | 6c4e | 14 | 13 |
| 8 | `R2 F' B' U'` | 6c4e | 14 | 12 |

Sub-12: 0 of 8. Best: 12.

```
U F U R' B R2 U B2 D' L2 F (B')    // #2: DR on U/D, 1 + 4 + 7 = 12
```

</details>

**75.**

```
B2 F2 U F2 L2 D' R2 D B2 F2 L2 U' R2 R' U R2 U' B L R2 F L'  // scramble
(U) R' B' U  // NISS EO on U/D, 1 + 3: switch, so U' goes in front of the scramble
```

After the switch the U/D axis has 4 bad edges (the ones `R' B' U` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of U/D in the EO | Linear case on the DR axis (turns in all) | Bad white edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `B' D2 L F` | F/B | R/L | 0 | 6c4e (12) | UB, UL | 4 + 4 − 4 = 4 |
| 2 | `B' D2 L F'` | F/B | R/L | 0 | 6c4e (13) | UB, UL | 4 + 4 − 4 = 4 |
| 3 | `B' L D2 F` | F/B | R/L | 0 | 8c4e (11) | UB, UL | 4 + 4 − 4 = 4 |
| 4 | `B' L D2 F'` | F/B | R/L | 0 | 8c4e (12) | UB, UL | 4 + 4 − 4 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `B' D2 L F` | 6c4e | 13 | 12 |
| 2 | `B' D2 L F'` | 6c4e | 12 | 13 |
| 3 | `B' L D2 F` | 6c4e | 13 | 11 |
| 4 | `B' L D2 F'` | 6c4e | 13 | 12 |

Sub-12: 0 of 4. Best: 12.

```
B' D2 L F' R' D F2 U2 R L2 U (U)    // #2: DR on R/L, 1 + 4 + 7 = 12
```

</details>

**76.**

```
R2 B2 U' B2 F2 D' R2 U2 B2 U F2 R2 U' F' R' B' R U L2 F' U L'  // scramble
(U) F' B D  // NISS EO on U/D, 1 + 3: switch, so U' goes in front of the scramble
```

After the switch the U/D axis has 4 bad edges (the ones `F' B D` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of U/D in the EO | Linear case on the DR axis (turns in all) | Bad white edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `R' L B R` | R/L | F/B | 0 | 4c4e (12) | UL, UR | 4 + 4 − 4 = 4 |
| 2 | `R' L B R'` | R/L | F/B | 0 | 4c4e (12) | UL, UR | 4 + 4 − 4 = 4 |
| 3 | `R' L' B R` | R/L | F/B | 0 | 4c4e (12) | UL, UR | 4 + 4 − 4 = 4 |
| 4 | `R' L' B R'` | R/L | F/B | 0 | 4c4e (12) | UL, UR | 4 + 4 − 4 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `R' L B R` | 7c4e | 13 | 12 |
| 2 | `R' L B R'` | 7c4e | 13 | 12 |
| 3 | `R' L' B R` | 6c4e | 12 | 12 |
| 4 | `R' L' B R'` | 6c4e | **11** | 12 |

Sub-12: 1 of 4 (#4). Best: 11.

```
R' L' B R U F U' F' U2 L2 U (U)    // #3: DR on F/B, 1 + 4 + 7 = 12
R' L' B R' D' F2 U' F B2 D (U)     // #4: DR on F/B, 1 + 4 + 6 = 11
```

</details>

**77.**

```
L2 D' L2 B2 D B2 L2 U2 L2 U' R2 U' L2 F' L D F' R' F' L2 D' L  // scramble
(B') R D L F  // NISS EO on F/B, 1 + 4: switch, so B goes in front of the scramble
```

After the switch the F/B axis has 4 bad edges (the ones `R D L F` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `F2 D R L` | R/L | U/D | 0 | 3c4e (11) | BL, BR | 4 + 4 − 4 = 4 |
| 2 | `F2 D R L'` | R/L | U/D | 0 | 3c4e (12) | BL, BR | 4 + 4 − 4 = 4 |
| 3 | `F2 D R' L` | R/L | U/D | 0 | 3c4e (12) | BL, BR | 4 + 4 − 4 = 4 |
| 4 | `F2 D R' L'` | R/L | U/D | 0 | 3c4e (11) | BL, BR | 4 + 4 − 4 = 4 |
| 5 | `F2 D' R L` | R/L | U/D | 0 | 3c4e (11) | BL, BR | 4 + 4 − 4 = 4 |
| 6 | `F2 D' R L'` | R/L | U/D | 0 | 3c4e (12) | BL, BR | 4 + 4 − 4 = 4 |
| 7 | `F2 D' R' L` | R/L | U/D | 0 | 3c4e (12) | BL, BR | 4 + 4 − 4 = 4 |
| 8 | `F2 D' R' L'` | R/L | U/D | 0 | 3c4e (11) | BL, BR | 4 + 4 − 4 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `F2 D R L` | 6c4e | 13 | 11 |
| 2 | `F2 D R L'` | 6c4e | 13 | 12 |
| 3 | `F2 D R' L` | 6c4e | 13 | 12 |
| 4 | `F2 D R' L'` | 6c4e | 13 | 11 |
| 5 | `F2 D' R L` | 6c4e | 14 | 11 |
| 6 | `F2 D' R L'` | 6c4e | 13 | 12 |
| 7 | `F2 D' R' L` | 6c4e | 13 | 12 |
| 8 | `F2 D' R' L'` | 6c4e | 14 | 11 |

Sub-12: 0 of 8. Best: 13.


</details>

**78.**

```
R2 B2 L2 U B2 R2 U R2 D' L2 B2 U2 F2 U R' D2 R F L2 F U' R D U'  // scramble
(F') B R' B  // NISS EO on F/B, 1 + 3: switch, so F goes in front of the scramble
```

After the switch the F/B axis has 2 bad edges (the ones `B R' B` fixes). On the other two axes: 6 4-movers, a count of 6. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad green edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `D B2 L' D` | U/D | R/L | 0 | 4c2e (11) | FL, UF | 2 + 4 − 4 = 2 |
| 2 | `D B2 L' D'` | U/D | R/L | 0 | 4c2e (11) | FL, UF | 2 + 4 − 4 = 2 |
| 3 | `D2 B' R D` | U/D | R/L | 1 | 5c2e (12) | none | 2 + 4 − 0 = 6 |
| 4 | `D2 B' R D'` | U/D | R/L | 1 | 5c2e (12) | none | 2 + 4 − 0 = 6 |
| 5 | `D2 R B2 D` | U/D | R/L | 0 | 2c2e (11) | FL, UF | 2 + 4 − 4 = 2 |
| 6 | `D2 R B2 D'` | U/D | R/L | 0 | 2c2e (11) | FL, UF | 2 + 4 − 4 = 2 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `D B2 L' D` | 2c2e | **11** | 11 |
| 2 | `D B2 L' D'` | 2c2e | 12 | 11 |
| 3 | `D2 B' R D` | 6c6e | 13 | 12 |
| 4 | `D2 B' R D'` | 6c6e | 13 | 12 |
| 5 | `D2 R B2 D` | 4c2e | **10** | 11 |
| 6 | `D2 R B2 D'` | 4c2e | **11** | 11 |

Sub-12: 3 of 6 (#1, #5, #6). Best: 10.

```
D B2 L' D R2 F R' U2 R F (F')       // #1: DR on R/L, 1 + 4 + 6 = 11
D B2 L' D' F' R2 F R U2 R F (F')    // #2: DR on R/L, 1 + 4 + 7 = 12
D2 R B2 D F D2 L' D2 F (F')         // #5: DR on R/L, 1 + 4 + 5 = 10
D2 R B2 D' U2 B D2 R' D2 B (F')     // #6: DR on R/L, 1 + 4 + 6 = 11
```

</details>

**79.**

```
U' R2 F2 U B2 D U R2 B2 R2 U' R2 R' U B' R2 F R' F2 D2 L'  // scramble
(F') D L' D' F  // NISS EO on F/B, 1 + 4: switch, so F goes in front of the scramble
```

After the switch the F/B axis has 4 bad edges (the ones `D L' D' F` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad green edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `R L D R` | R/L | U/D | 0 | 7c6e (11) | DF, FL, FR | 6 + 4 − 6 = 4 |
| 2 | `R L D R'` | R/L | U/D | 0 | 7c6e (11) | DF, FL, FR | 6 + 4 − 6 = 4 |
| 3 | `R L' D R` | R/L | U/D | 0 | 6c6e (12) | DF, FL, FR | 6 + 4 − 6 = 4 |
| 4 | `R L' D R'` | R/L | U/D | 0 | 6c6e (11) | DF, FL, FR | 6 + 4 − 6 = 4 |
| 5 | `B' L F D` | U/D | R/L | 2 | 5c6e (12) | DF, FR, UF | 6 + 4 − 6 = 4 |
| 6 | `B' L F D'` | U/D | R/L | 2 | 5c6e (12) | DF, FR, UF | 6 + 4 − 6 = 4 |
| 7 | `L F B' D` | U/D | R/L | 2 | 6c4e (11) | FR, UF | 4 + 4 − 4 = 4 |
| 8 | `L F B' D'` | U/D | R/L | 2 | 6c4e (12) | FR, UF | 4 + 4 − 4 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `R L D R` | 5c4e | 13 | 11 |
| 2 | `R L D R'` | 5c4e | 13 | 11 |
| 3 | `R L' D R` | 5c4e | 13 | 12 |
| 4 | `R L' D R'` | 5c4e | 13 | 11 |
| 5 | `B' L F D` | 4c4e | 13 | 12 |
| 6 | `B' L F D'` | 4c4e | 13 | 12 |
| 7 | `L F B' D` | 6c4e | 13 | 11 |
| 8 | `L F B' D'` | 6c4e | 13 | 12 |

Sub-12: 0 of 8. Best: 13.


</details>

**80.**

```
L2 B2 R2 D' B2 D F2 U' B2 R2 U R2 U2 F' L R U' B D L B2 U'  // scramble
(D) F B' L' D  // NISS EO on U/D, 1 + 4: switch, so D' goes in front of the scramble
```

After the switch the U/D axis has 4 bad edges (the ones `F B' L' D` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of U/D in the EO | Linear case on the DR axis (turns in all) | Bad yellow edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `F' B R F` | F/B | R/L | 0 | 3c4e (11) | DF, DR | 4 + 4 − 4 = 4 |
| 2 | `F' B R F'` | F/B | R/L | 0 | 3c4e (11) | DF, DR | 4 + 4 − 4 = 4 |
| 3 | `F' B' R F` | F/B | R/L | 0 | 4c4e (11) | DF, DR | 4 + 4 − 4 = 4 |
| 4 | `F' B' R F'` | F/B | R/L | 0 | 4c4e (11) | DF, DR | 4 + 4 − 4 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `F' B R F` | 3c4e | **11** | 11 |
| 2 | `F' B R F'` | 3c4e | 12 | 11 |
| 3 | `F' B' R F` | 4c4e | **11** | 11 |
| 4 | `F' B' R F'` | 4c4e | 12 | 11 |

Sub-12: 2 of 4 (#1, #3). Best: 11.

```
F' B R F R' D R' F2 L2 U (D)        // #1: DR on R/L, 1 + 4 + 6 = 11
F' B R F' D F2 R' D R' L2 U (D)     // #2: DR on R/L, 1 + 4 + 7 = 12
F' B' R F R2 D' L' U2 R D (D)       // #3: DR on R/L, 1 + 4 + 6 = 11
F' B' R F' D R' L' D R' B2 U (D)    // #4: DR on R/L, 1 + 4 + 7 = 12
```

</details>

**81.**

```
F2 U F2 R2 U2 R2 D R2 U R2 U' L2 F2 F' U B' F2 R' D2 U B R U2  // scramble
(L') U R D2 L  // NISS EO on R/L, 1 + 4: switch, so L goes in front of the scramble
```

After the switch the R/L axis has 6 bad edges (the ones `U R D2 L` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad orange edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `U F' B' D` | U/D | F/B | 0 | 6c6e (13) | DL, FL | 6 + 4 − 4 = 6 |
| 2 | `U F' B' D'` | U/D | F/B | 0 | 6c6e (13) | DL, FL | 6 + 4 − 4 = 6 |
| 3 | `U' F' B' D` | U/D | F/B | 0 | 6c6e (13) | DL, FL | 6 + 4 − 4 = 6 |
| 4 | `U' F' B' D'` | U/D | F/B | 0 | 6c6e (13) | DL, FL | 6 + 4 − 4 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `U F' B' D` | 6c6e | 12 | 13 |
| 2 | `U F' B' D'` | 6c6e | 12 | 13 |
| 3 | `U' F' B' D` | 6c6e | 12 | 13 |
| 4 | `U' F' B' D'` | 6c6e | 12 | 13 |

Sub-12: 0 of 4. Best: 12.

```
U F' B' D B2 R B' R' D2 F' L (L')       // #1: DR on F/B, 1 + 4 + 7 = 12
U F' B' D' F2 L' F' L' D2 B' R (L')     // #2: DR on F/B, 1 + 4 + 7 = 12
U' F' B' D B2 R B' R' D2 F' L (L')      // #3: DR on F/B, 1 + 4 + 7 = 12
U' F' B' D' F2 L' F' L' D2 B' R (L')    // #4: DR on F/B, 1 + 4 + 7 = 12
```

</details>

**82.**

```
U' L2 U2 F2 D2 B2 D R2 D F2 L2 R2 F2 U' B' F' R' D' L2 B U2 F2 D2  // scramble
(L) D' R D2 L  // NISS EO on R/L, 1 + 4: switch, so L' goes in front of the scramble
```

After the switch the R/L axis has 6 bad edges (the ones `D' R D2 L` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad orange edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `F D B2 U` | U/D | F/B | 0 | 3c4e (11) | UL | 4 + 4 − 2 = 6 |
| 2 | `F D B2 U'` | U/D | F/B | 0 | 3c4e (11) | UL | 4 + 4 − 2 = 6 |
| 3 | `F U R2 D` | U/D | F/B | 0 | 3c4e (11) | UL | 4 + 4 − 2 = 6 |
| 4 | `F U R2 D'` | U/D | F/B | 0 | 3c4e (12) | UL | 4 + 4 − 2 = 6 |
| 5 | `F' D B2 U` | U/D | F/B | 0 | 3c4e (12) | UL | 4 + 4 − 2 = 6 |
| 6 | `F' D B2 U'` | U/D | F/B | 0 | 3c4e (12) | UL | 4 + 4 − 2 = 6 |
| 7 | `F' U R2 D` | U/D | F/B | 0 | 3c4e (12) | UL | 4 + 4 − 2 = 6 |
| 8 | `F' U R2 D'` | U/D | F/B | 0 | 3c4e (11) | UL | 4 + 4 − 2 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `F D B2 U` | 5c6e | 13 | 11 |
| 2 | `F D B2 U'` | 5c6e | 14 | 11 |
| 3 | `F U R2 D` | 5c6e | 14 | 11 |
| 4 | `F U R2 D'` | 5c6e | 14 | 12 |
| 5 | `F' D B2 U` | 4c6e | 13 | 12 |
| 6 | `F' D B2 U'` | 4c6e | 13 | 12 |
| 7 | `F' U R2 D` | 4c6e | 12 | 12 |
| 8 | `F' U R2 D'` | 4c6e | 13 | 11 |

Sub-12: 0 of 8. Best: 12.

```
F' U R2 D F' D2 R' D2 L' B' R (L)    // #7: DR on F/B, 1 + 4 + 7 = 12
```

</details>

**83.**

```
R2 U2 B2 R2 U' L2 D B2 D' B2 U' L2 U2 R2 U' R' U L2 B2 R2 B' L F' R' U'  // scramble
(U') F B L U  // NISS EO on U/D, 1 + 4: switch, so U goes in front of the scramble
```

After the switch the U/D axis has 4 bad edges (the ones `F B L U` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of U/D in the EO | Linear case on the DR axis (turns in all) | Bad white edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `R F L' B` | F/B | R/L | 0 | 6c4e (12) | UB, UF | 4 + 4 − 4 = 4 |
| 2 | `R F L' B'` | F/B | R/L | 0 | 6c4e (12) | UB, UF | 4 + 4 − 4 = 4 |
| 3 | `R F' L' B` | F/B | R/L | 0 | 5c4e (12) | UB, UF | 4 + 4 − 4 = 4 |
| 4 | `R F' L' B'` | F/B | R/L | 0 | 5c4e (11) | UB, UF | 4 + 4 − 4 = 4 |
| 5 | `R' F L' B` | F/B | R/L | 0 | 6c4e (12) | UB, UF | 4 + 4 − 4 = 4 |
| 6 | `R' F L' B'` | F/B | R/L | 0 | 6c4e (13) | UB, UF | 4 + 4 − 4 = 4 |
| 7 | `R' F' L' B` | F/B | R/L | 0 | 7c4e (13) | UB, UF | 4 + 4 − 4 = 4 |
| 8 | `R' F' L' B'` | F/B | R/L | 0 | 7c4e (12) | UB, UF | 4 + 4 − 4 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `R F L' B` | 5c4e | 12 | 12 |
| 2 | `R F L' B'` | 5c4e | **11** | 12 |
| 3 | `R F' L' B` | 4c4e | 13 | 12 |
| 4 | `R F' L' B'` | 4c4e | 13 | 11 |
| 5 | `R' F L' B` | 5c4e | 13 | 12 |
| 6 | `R' F L' B'` | 5c4e | 12 | 13 |
| 7 | `R' F' L' B` | 5c4e | 12 | 13 |
| 8 | `R' F' L' B'` | 5c4e | 12 | 12 |

Sub-12: 1 of 8 (#2). Best: 11.

```
R F L' B B2 D2 R2 D R' F2 D (U')      // #1: DR on R/L, 1 + 4 + 7 = 12
= R F L' B' D2 R2 D R' F2 D (U')      // merges into the EO: 11, the line of #2
R F L' B' D2 R2 D R' F2 D (U')        // #2: DR on R/L, 1 + 4 + 6 = 11
R' F L' B' R U L U B2 L' D (U')       // #6: DR on R/L, 1 + 4 + 7 = 12
R' F' L' B L2 U F2 R U2 R' U (U')     // #7: DR on R/L, 1 + 4 + 7 = 12
R' F' L' B' L2 U L F2 U2 R' U (U')    // #8: DR on R/L, 1 + 4 + 7 = 12
```

</details>

**84.**

```
D2 R2 F2 L2 R2 U' B2 L2 U2 L2 D' L2 U B2 L' U F' R D' B R F R' D2  // scramble
(B') R F2 U2 B  // NISS EO on F/B, 1 + 4: switch, so B goes in front of the scramble
```

After the switch the F/B axis has 4 bad edges (the ones `R F2 U2 B` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `L U R D` | U/D | R/L | 0 | 7c8e (10) | BL, BR, DB, UB | 8 + 4 − 8 = 4 |
| 2 | `L U R D'` | U/D | R/L | 0 | 7c8e (9) | BL, BR, DB, UB | 8 + 4 − 8 = 4 |
| 3 | `L U' R D` | U/D | R/L | 0 | 8c8e (10) | BL, BR, DB, UB | 8 + 4 − 8 = 4 |
| 4 | `L U' R D'` | U/D | R/L | 0 | 8c8e (10) | BL, BR, DB, UB | 8 + 4 − 8 = 4 |
| 5 | `L' U R D` | U/D | R/L | 0 | 7c8e (10) | BL, BR, DB, UB | 8 + 4 − 8 = 4 |
| 6 | `L' U R D'` | U/D | R/L | 0 | 7c8e (9) | BL, BR, DB, UB | 8 + 4 − 8 = 4 |
| 7 | `L' U' R D` | U/D | R/L | 0 | 8c8e (10) | BL, BR, DB, UB | 8 + 4 − 8 = 4 |
| 8 | `L' U' R D'` | U/D | R/L | 0 | 8c8e (10) | BL, BR, DB, UB | 8 + 4 − 8 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `L U R D` | 8c4e | 13 | 10 |
| 2 | `L U R D'` | 8c4e | 13 | 9 |
| 3 | `L U' R D` | 7c4e | 14 | 10 |
| 4 | `L U' R D'` | 7c4e | 14 | 10 |
| 5 | `L' U R D` | 8c4e | 13 | 10 |
| 6 | `L' U R D'` | 8c4e | 14 | 9 |
| 7 | `L' U' R D` | 7c4e | 13 | 10 |
| 8 | `L' U' R D'` | 7c4e | 12 | 10 |

Sub-12: 0 of 8. Best: 12.

```
L' U' R D' B F2 R B2 R2 L B (B')    // #8: DR on R/L, 1 + 4 + 7 = 12
```

</details>

**85.**

```
F2 U' F2 U R2 F2 U2 R2 U' L2 U2 F2 U2 B' R' B D F' R2 D' B L' D2  // scramble
(B) U' D2 R F  // NISS EO on F/B, 1 + 4: switch, so B' goes in front of the scramble
```

After the switch the F/B axis has 4 bad edges (the ones `U' D2 R F` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `U F' L D` | U/D | R/L | 1 | 4c6e (11) | DB, UB | 6 + 4 − 4 = 6 |
| 2 | `U F' L D'` | U/D | R/L | 1 | 4c6e (12) | DB, UB | 6 + 4 − 4 = 6 |
| 3 | `U L F2 D` | U/D | R/L | 0 | 5c6e (12) | BR, DB, UB | 6 + 4 − 6 = 4 |
| 4 | `U L F2 D'` | U/D | R/L | 0 | 5c6e (11) | BR, DB, UB | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `U F' L D` | 5c6e | 12 | 11 |
| 2 | `U F' L D'` | 5c6e | 13 | 12 |
| 3 | `U L F2 D` | 7c4e | 12 | 12 |
| 4 | `U L F2 D'` | 7c4e | 12 | 11 |

Sub-12: 0 of 4. Best: 12.

```
U F' L D R2 D2 B' R2 F R' F (B)      // #1: DR on R/L, 1 + 4 + 7 = 12
U L F2 D U2 F R' L' F2 L' F (B)      // #3: DR on R/L, 1 + 4 + 7 = 12
U L F2 D' U2 R2 D2 F' R' L2 F (B)    // #4: DR on R/L, 1 + 4 + 7 = 12
```

</details>

**86.**

```
F2 U F2 L2 B2 U' L2 D L2 R2 B2 U2 L2 U' B' D F' R U F' D' L' R U  // scramble
(B) F L2 F  // NISS EO on F/B, 1 + 3: switch, so B' goes in front of the scramble
```

After the switch the F/B axis has 2 bad edges (the ones `F L2 F` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `L U' D R` | R/L | U/D | 0 | 4c6e (11) | BL, BR, DB, UB | 6 + 4 − 8 = 2 |
| 2 | `L U' D R'` | R/L | U/D | 0 | 4c6e (12) | BL, BR, DB, UB | 6 + 4 − 8 = 2 |
| 3 | `L' U' D R` | R/L | U/D | 0 | 5c6e (13) | BL, BR, DB, UB | 6 + 4 − 8 = 2 |
| 4 | `L' U' D R'` | R/L | U/D | 0 | 5c6e (12) | BL, BR, DB, UB | 6 + 4 − 8 = 2 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `L U' D R` | 5c2e | 14 | 11 |
| 2 | `L U' D R'` | 5c2e | 13 | 12 |
| 3 | `L' U' D R` | 6c2e | 14 | 13 |
| 4 | `L' U' D R'` | 6c2e | 13 | 12 |

Sub-12: 0 of 4. Best: 13.


</details>

**87.**

```
R2 D R2 B2 R2 U F2 D2 U F2 D2 R2 F' R' D' F U F L' B' F'  // scramble
(F) U' B L F  // NISS EO on F/B, 1 + 4: switch, so F' goes in front of the scramble
```

After the switch the F/B axis has 8 bad edges (the ones `U' B L F` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad green edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `U D R D` | U/D | R/L | 0 | 4c4e (12) | none | 4 + 4 − 0 = 8 |
| 2 | `U D R D'` | U/D | R/L | 0 | 4c4e (12) | none | 4 + 4 − 0 = 8 |
| 3 | `U' D R D` | U/D | R/L | 0 | 2c4e (11) | none | 4 + 4 − 0 = 8 |
| 4 | `U' D R D'` | U/D | R/L | 0 | 2c4e (11) | none | 4 + 4 − 0 = 8 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `U D R D` | 4c8e | 14 | 12 |
| 2 | `U D R D'` | 4c8e | 14 | 12 |
| 3 | `U' D R D` | 4c8e | 14 | 11 |
| 4 | `U' D R D'` | 4c8e | 14 | 11 |

Sub-12: 0 of 4. Best: 14.


</details>

**88.**

```
U2 R2 U L2 D L2 D2 B2 U' L2 B2 D R2 F2 B' R' F U' R D' U2 B L U'  // scramble
(B) U2 L' D' B  // NISS EO on F/B, 1 + 4: switch, so B' goes in front of the scramble
```

After the switch the F/B axis has 4 bad edges (the ones `U2 L' D' B` fixes). On the other two axes: 10 4-movers, a count of 10. A switch with a count of 10–12 gives a sub-12 40% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `U F' B L` | R/L | U/D | 2 | 6c8e (12) | BL, BR, DB | 8 + 4 − 6 = 6 |
| 2 | `U F' B L'` | R/L | U/D | 2 | 6c8e (11) | BL, BR, DB | 8 + 4 − 6 = 6 |
| 3 | `D' B' L U` | U/D | R/L | 1 | 4c4e (12) | BR, UB | 4 + 4 − 4 = 4 |
| 4 | `D' B' L U'` | U/D | R/L | 1 | 4c4e (12) | BR, UB | 4 + 4 − 4 = 4 |
| 5 | `D' L B2 U` | U/D | R/L | 0 | 5c8e (11) | BL, BR, DB, UB | 8 + 4 − 8 = 4 |
| 6 | `D' L B2 U'` | U/D | R/L | 0 | 5c8e (12) | BL, BR, DB, UB | 8 + 4 − 8 = 4 |
| 7 | `L D' B2 U` | U/D | R/L | 0 | 3c8e (13) | BL, BR, DB, UB | 8 + 4 − 8 = 4 |
| 8 | `L D' B2 U'` | U/D | R/L | 0 | 3c8e (13) | BL, BR, DB, UB | 8 + 4 − 8 = 4 |
| 9 | `L U' L2 D` | U/D | R/L | 0 | 3c8e (13) | BL, BR, DB, UB | 8 + 4 − 8 = 4 |
| 10 | `L U' L2 D'` | U/D | R/L | 0 | 3c8e (13) | BL, BR, DB, UB | 8 + 4 − 8 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `U F' B L` | 7c6e | 14 | 12 |
| 2 | `U F' B L'` | 7c6e | 13 | 11 |
| 3 | `D' B' L U` | 4c4e | 12 | 12 |
| 4 | `D' B' L U'` | 4c4e | **11** | 12 |
| 5 | `D' L B2 U` | 3c4e | 13 | 11 |
| 6 | `D' L B2 U'` | 3c4e | 12 | 12 |
| 7 | `L D' B2 U` | 3c4e | 12 | 13 |
| 8 | `L D' B2 U'` | 3c4e | **11** | 13 |
| 9 | `L U' L2 D` | 3c4e | 13 | 13 |
| 10 | `L U' L2 D'` | 3c4e | 13 | 13 |

Sub-12: 2 of 10 (#4, #8). Best: 11.

```
D' B' L U D2 B2 L' U2 B2 L B (B)    // #3: DR on R/L, 1 + 4 + 7 = 12
D' B' L U' F2 R' U2 B2 L F (B)      // #4: DR on R/L, 1 + 4 + 6 = 11
D' L B2 U' B2 L B R' D2 L2 F (B)    // #6: DR on R/L, 1 + 4 + 7 = 12
L D' B2 U L U2 B' R' B' D2 F (B)    // #7: DR on R/L, 1 + 4 + 7 = 12
L D' B2 U' R B' R' F' L2 F (B)      // #8: DR on R/L, 1 + 4 + 6 = 11
```

</details>

**89.**

```
L2 B2 U2 F2 U L2 D B2 R2 D' L2 D' U' F' L2 U' B' R' D' B L' D2  // scramble
(B) U B D' F  // NISS EO on F/B, 1 + 4: switch, so B' goes in front of the scramble
```

After the switch the F/B axis has 8 bad edges (the ones `U B D' F` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `B R D L` | R/L | U/D | 1 | 5c6e (12) | BL, DB | 6 + 4 − 4 = 6 |
| 2 | `B R D L'` | R/L | U/D | 1 | 5c6e (12) | BL, DB | 6 + 4 − 4 = 6 |
| 3 | `B R' D L` | R/L | U/D | 1 | 4c6e (12) | BL, DB | 6 + 4 − 4 = 6 |
| 4 | `B R' D L'` | R/L | U/D | 1 | 4c6e (12) | BL, DB | 6 + 4 − 4 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `B R D L` | 6c6e | 13 | 12 |
| 2 | `B R D L'` | 6c6e | 13 | 12 |
| 3 | `B R' D L` | 4c6e | 12 | 12 |
| 4 | `B R' D L'` | 4c6e | 13 | 12 |

Sub-12: 0 of 4. Best: 12.

```
B R' D L F U R2 B' U2 D F (B)    // #3: DR on U/D, 1 + 4 + 7 = 12
```

</details>

**90.**

```
L2 U L2 D2 L2 D' R2 U' B2 U F2 D B2 R2 R' D F2 R' F' D L' D B U  // scramble
(B') R2 L B  // NISS EO on F/B, 1 + 3: switch, so B goes in front of the scramble
```

After the switch the F/B axis has 4 bad edges (the ones `R2 L B` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `F R F U` | U/D | R/L | 2 | 6c8e (12) | BL, DB, UB | 8 + 4 − 6 = 6 |
| 2 | `F R F U'` | U/D | R/L | 2 | 6c8e (12) | BL, DB, UB | 8 + 4 − 6 = 6 |
| 3 | `F' R F U` | U/D | R/L | 2 | 4c8e (12) | BL, DB, UB | 8 + 4 − 6 = 6 |
| 4 | `F' R F U'` | U/D | R/L | 2 | 4c8e (12) | BL, DB, UB | 8 + 4 − 6 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `F R F U` | 5c6e | 12 | 12 |
| 2 | `F R F U'` | 5c6e | 13 | 12 |
| 3 | `F' R F U` | 5c6e | 13 | 12 |
| 4 | `F' R F U'` | 5c6e | 14 | 12 |

Sub-12: 0 of 4. Best: 12.

```
F R F U R2 F L' B2 U2 R F (B')    // #1: DR on R/L, 1 + 4 + 7 = 12
```

</details>

**91.**

```
B2 U F2 R2 D' R2 U' R2 B2 U2 R2 D' F2 U2 B' L2 R' B R U F L U  // scramble
(D') R' L' U  // NISS EO on U/D, 1 + 3: switch, so D goes in front of the scramble
```

After the switch the U/D axis has 4 bad edges (the ones `R' L' U` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of U/D in the EO | Linear case on the DR axis (turns in all) | Bad yellow edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `F L U2 B` | F/B | R/L | 0 | 5c8e (12) | DB, DF, DL, DR | 8 + 4 − 8 = 4 |
| 2 | `F L U2 B'` | F/B | R/L | 0 | 5c8e (13) | DB, DF, DL, DR | 8 + 4 − 8 = 4 |
| 3 | `F U2 L B` | F/B | R/L | 0 | 6c8e (11) | DB, DF, DL, DR | 8 + 4 − 8 = 4 |
| 4 | `F U2 L B'` | F/B | R/L | 0 | 6c8e (11) | DB, DF, DL, DR | 8 + 4 − 8 = 4 |
| 5 | `L B L2 F` | F/B | R/L | 0 | 4c8e (13) | DB, DF, DL, DR | 8 + 4 − 8 = 4 |
| 6 | `L B L2 F'` | F/B | R/L | 0 | 4c8e (12) | DB, DF, DL, DR | 8 + 4 − 8 = 4 |
| 7 | `L F U2 B` | F/B | R/L | 0 | 4c8e (13) | DB, DF, DL, DR | 8 + 4 − 8 = 4 |
| 8 | `L F U2 B'` | F/B | R/L | 0 | 4c8e (12) | DB, DF, DL, DR | 8 + 4 − 8 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `F L U2 B` | 7c4e | 14 | 12 |
| 2 | `F L U2 B'` | 7c4e | 13 | 13 |
| 3 | `F U2 L B` | 6c4e | 14 | 11 |
| 4 | `F U2 L B'` | 6c4e | 13 | 11 |
| 5 | `L B L2 F` | 5c4e | 13 | 13 |
| 6 | `L B L2 F'` | 5c4e | 12 | 12 |
| 7 | `L F U2 B` | 5c4e | 13 | 13 |
| 8 | `L F U2 B'` | 5c4e | 12 | 12 |

Sub-12: 0 of 8. Best: 12.

```
L B L2 F' L U2 R D F2 R' D (D')     // #6: DR on R/L, 1 + 4 + 7 = 12
L F U2 B' F2 R' D L' U B2 U (D')    // #8: DR on R/L, 1 + 4 + 7 = 12
```

</details>

**92.**

```
L2 D' L2 F2 D2 L2 F2 D' L2 U' L2 F2 L' D2 U' R2 F U2 R' U2 L  // scramble
(B) U B L B  // NISS EO on F/B, 1 + 4: switch, so B' goes in front of the scramble
```

After the switch the F/B axis has 2 bad edges (the ones `U B L B` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `R F' U L` | R/L | U/D | 1 | 5c2e (11) | none | 2 + 4 − 0 = 6 |
| 2 | `R F' U L'` | R/L | U/D | 1 | 5c2e (11) | none | 2 + 4 − 0 = 6 |
| 3 | `R U F2 L` | R/L | U/D | 0 | 4c4e (11) | BL, BR, UB | 4 + 4 − 6 = 2 |
| 4 | `R U F2 L'` | R/L | U/D | 0 | 4c4e (11) | BL, BR, UB | 4 + 4 − 6 = 2 |
| 5 | `U F2 L' D` | U/D | R/L | 0 | 6c4e (13) | BL, BR, UB | 4 + 4 − 6 = 2 |
| 6 | `U F2 L' D'` | U/D | R/L | 0 | 6c4e (12) | BL, BR, UB | 4 + 4 − 6 = 2 |
| 7 | `U L' F2 D` | U/D | R/L | 0 | 7c4e (12) | BL, BR, UB | 4 + 4 − 6 = 2 |
| 8 | `U L' F2 D'` | U/D | R/L | 0 | 7c4e (11) | BL, BR, UB | 4 + 4 − 6 = 2 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `R F' U L` | 4c6e | 13 | 11 |
| 2 | `R F' U L'` | 4c6e | 13 | 11 |
| 3 | `R U F2 L` | 5c2e | 13 | 11 |
| 4 | `R U F2 L'` | 5c2e | 13 | 11 |
| 5 | `U F2 L' D` | 6c2e | 14 | 13 |
| 6 | `U F2 L' D'` | 6c2e | 14 | 12 |
| 7 | `U L' F2 D` | 6c2e | 13 | 12 |
| 8 | `U L' F2 D'` | 6c2e | 13 | 11 |

Sub-12: 0 of 8. Best: 13.


</details>

**93.**

```
F2 D2 R2 D' R2 D L2 F2 U B2 U2 B2 U' F' L2 F R F2 D' U R U'  // scramble
(F) R2 F2 D2 B  // NISS EO on F/B, 1 + 4: switch, so F' goes in front of the scramble
```

After the switch the F/B axis has 4 bad edges (the ones `R2 F2 D2 B` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad green edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `U R U D` | U/D | R/L | 0 | 6c2e (12) | FR | 2 + 4 − 2 = 4 |
| 2 | `U R U D'` | U/D | R/L | 0 | 6c2e (12) | FR | 2 + 4 − 2 = 4 |
| 3 | `U R U' D` | U/D | R/L | 0 | 6c2e (12) | FR | 2 + 4 − 2 = 4 |
| 4 | `U R U' D'` | U/D | R/L | 0 | 6c2e (12) | FR | 2 + 4 − 2 = 4 |
| 5 | `U R' U D` | U/D | R/L | 0 | 6c2e (13) | FR | 2 + 4 − 2 = 4 |
| 6 | `U R' U D'` | U/D | R/L | 0 | 6c2e (12) | FR | 2 + 4 − 2 = 4 |
| 7 | `U R' U' D` | U/D | R/L | 0 | 6c2e (12) | FR | 2 + 4 − 2 = 4 |
| 8 | `U R' U' D'` | U/D | R/L | 0 | 6c2e (12) | FR | 2 + 4 − 2 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `U R U D` | 6c4e | 12 | 12 |
| 2 | `U R U D'` | 6c4e | 13 | 12 |
| 3 | `U R U' D` | 6c4e | 13 | 12 |
| 4 | `U R U' D'` | 6c4e | 13 | 12 |
| 5 | `U R' U D` | 6c4e | 13 | 13 |
| 6 | `U R' U D'` | 6c4e | 12 | 12 |
| 7 | `U R' U' D` | 6c4e | 12 | 12 |
| 8 | `U R' U' D'` | 6c4e | 13 | 12 |

Sub-12: 0 of 8. Best: 12.

```
U R U D B R B2 L' F R F (F)         // #1: DR on R/L, 1 + 4 + 7 = 12
U R' U D' B' R2 L' F2 L U2 B (F)    // #6: DR on R/L, 1 + 4 + 7 = 12
U R' U' D F' R' L2 B2 R U2 F (F)    // #7: DR on R/L, 1 + 4 + 7 = 12
```

</details>

**94.**

```
D' L2 U L2 F2 D2 B2 D F2 U F2 L2 F2 U' L' B F2 L' B' L' U L' D U  // scramble
(B') L' F' D2 B  // NISS EO on F/B, 1 + 4: switch, so B goes in front of the scramble
```

After the switch the F/B axis has 6 bad edges (the ones `L' F' D2 B` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `U' D F' U` | U/D | R/L | 1 | 3c6e (12) | DB, UB | 6 + 4 − 4 = 6 |
| 2 | `U' D F' U'` | U/D | R/L | 1 | 3c6e (12) | DB, UB | 6 + 4 − 4 = 6 |
| 3 | `U' D' F' U` | U/D | R/L | 1 | 4c6e (12) | DB, UB | 6 + 4 − 4 = 6 |
| 4 | `U' D' F' U'` | U/D | R/L | 1 | 4c6e (13) | DB, UB | 6 + 4 − 4 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `U' D F' U` | 6c6e | 12 | 12 |
| 2 | `U' D F' U'` | 6c6e | 12 | 12 |
| 3 | `U' D' F' U` | 6c6e | 13 | 12 |
| 4 | `U' D' F' U'` | 6c6e | 12 | 13 |

Sub-12: 0 of 4. Best: 12.

```
U' D F' U B' R2 B R' F2 R' F (B')    // #1: DR on R/L, 1 + 4 + 7 = 12
U' D F' U' F2 R B D2 F L B (B')      // #2: DR on R/L, 1 + 4 + 7 = 12
U' D' F' U' L D2 F D2 B R2 F (B')    // #4: DR on R/L, 1 + 4 + 7 = 12
```

</details>

**95.**

```
U2 L2 B2 F2 U B2 U B2 D2 F2 R2 U L2 B' R2 F L D2 U R' U F2 L'  // scramble
(B) F R F  // NISS EO on F/B, 1 + 3: switch, so B' goes in front of the scramble
```

After the switch the F/B axis has 2 bad edges (the ones `F R F` fixes). On the other two axes: 6 4-movers, a count of 6. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `R' U2 D' L` | R/L | U/D | 0 | 5c6e (12) | BL, BR, DB, UB | 6 + 4 − 8 = 2 |
| 2 | `R' U2 D' L'` | R/L | U/D | 0 | 5c6e (11) | BL, BR, DB, UB | 6 + 4 − 8 = 2 |
| 3 | `U D B' U` | U/D | R/L | 1 | 7c4e (12) | BR, UB | 4 + 4 − 4 = 4 |
| 4 | `U D B' U'` | U/D | R/L | 1 | 7c4e (13) | BR, UB | 4 + 4 − 4 = 4 |
| 5 | `U D' B' U` | U/D | R/L | 1 | 5c6e (12) | BR, UB | 6 + 4 − 4 = 6 |
| 6 | `U D' B' U'` | U/D | R/L | 1 | 5c6e (12) | BR, UB | 6 + 4 − 4 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `R' U2 D' L` | 5c2e | 13 | 12 |
| 2 | `R' U2 D' L'` | 5c2e | 13 | 11 |
| 3 | `U D B' U` | 6c4e | 13 | 12 |
| 4 | `U D B' U'` | 6c4e | 14 | 13 |
| 5 | `U D' B' U` | 3c6e | 13 | 12 |
| 6 | `U D' B' U'` | 3c6e | 13 | 12 |

Sub-12: 0 of 6. Best: 13.


</details>

**96.**

```
U B2 D' L2 U L2 R2 B2 L2 U L2 D' U2 L2 U2 F' U' B' F U2 R B2 L B2 D'  // scramble
(B) R' L' F  // NISS EO on F/B, 1 + 3: switch, so B' goes in front of the scramble
```

After the switch the F/B axis has 4 bad edges (the ones `R' L' F` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `L D R L` | R/L | U/D | 0 | 7c6e (12) | BL, BR, UB | 6 + 4 − 6 = 4 |
| 2 | `L D R L'` | R/L | U/D | 0 | 7c6e (12) | BL, BR, UB | 6 + 4 − 6 = 4 |
| 3 | `L D R' L` | R/L | U/D | 0 | 7c6e (12) | BL, BR, UB | 6 + 4 − 6 = 4 |
| 4 | `L D R' L'` | R/L | U/D | 0 | 7c6e (12) | BL, BR, UB | 6 + 4 − 6 = 4 |
| 5 | `L D' R L` | R/L | U/D | 0 | 7c6e (12) | BL, BR, UB | 6 + 4 − 6 = 4 |
| 6 | `L D' R L'` | R/L | U/D | 0 | 7c6e (12) | BL, BR, UB | 6 + 4 − 6 = 4 |
| 7 | `L D' R' L` | R/L | U/D | 0 | 7c6e (12) | BL, BR, UB | 6 + 4 − 6 = 4 |
| 8 | `L D' R' L'` | R/L | U/D | 0 | 7c6e (12) | BL, BR, UB | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `L D R L` | 6c4e | 12 | 12 |
| 2 | `L D R L'` | 6c4e | 13 | 12 |
| 3 | `L D R' L` | 6c4e | 13 | 12 |
| 4 | `L D R' L'` | 6c4e | 13 | 12 |
| 5 | `L D' R L` | 6c4e | 13 | 12 |
| 6 | `L D' R L'` | 6c4e | 12 | 12 |
| 7 | `L D' R' L` | 6c4e | 13 | 12 |
| 8 | `L D' R' L'` | 6c4e | 12 | 12 |

Sub-12: 0 of 8. Best: 12.

```
L D R L B2 F D F' L2 D F (B)       // #1: DR on U/D, 1 + 4 + 7 = 12
L D' R L' B2 F U' F L2 U' F (B)    // #6: DR on U/D, 1 + 4 + 7 = 12
L D' R' L' D2 B D R2 B' D F (B)    // #8: DR on U/D, 1 + 4 + 7 = 12
```

</details>

**97.**

```
U L2 U R2 D F2 R2 B2 L2 D2 R2 U R' U B2 U' L D2 B D U'  // scramble
(B') L2 U B  // NISS EO on F/B, 1 + 3: switch, so B goes in front of the scramble
```

After the switch the F/B axis has 4 bad edges (the ones `L2 U B` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `D F R' U` | U/D | R/L | 1 | 4c6e (13) | BR, DB, UB | 6 + 4 − 6 = 4 |
| 2 | `D F R' U'` | U/D | R/L | 1 | 4c6e (12) | BR, DB, UB | 6 + 4 − 6 = 4 |
| 3 | `D R' F U` | U/D | R/L | 1 | 8c6e (13) | BR, DB, UB | 6 + 4 − 6 = 4 |
| 4 | `D R' F U'` | U/D | R/L | 1 | 8c6e (13) | BR, DB, UB | 6 + 4 − 6 = 4 |
| 5 | `D' F R' U` | U/D | R/L | 1 | 4c8e (13) | BR, DB, UB | 8 + 4 − 6 = 6 |
| 6 | `D' F R' U'` | U/D | R/L | 1 | 4c8e (13) | BR, DB, UB | 8 + 4 − 6 = 6 |
| 7 | `D' R' F U` | U/D | R/L | 1 | 8c8e (12) | BR, DB, UB | 8 + 4 − 6 = 6 |
| 8 | `D' R' F U'` | U/D | R/L | 1 | 8c8e (12) | BR, DB, UB | 8 + 4 − 6 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `D F R' U` | 6c4e | 13 | 13 |
| 2 | `D F R' U'` | 6c4e | 14 | 12 |
| 3 | `D R' F U` | 8c4e | 14 | 13 |
| 4 | `D R' F U'` | 8c4e | 13 | 13 |
| 5 | `D' F R' U` | 6c6e | 14 | 13 |
| 6 | `D' F R' U'` | 6c6e | 14 | 13 |
| 7 | `D' R' F U` | 8c6e | 13 | 12 |
| 8 | `D' R' F U'` | 8c6e | 12 | 12 |

Sub-12: 0 of 8. Best: 12.

```
D' R' F U' L B L2 F D2 L F (B')    // #8: DR on R/L, 1 + 4 + 7 = 12
```

</details>

**98.**

```
R2 F2 R2 F2 U2 F2 U' R2 D' L2 U B2 U' B2 D' L' U2 B D2 L' U B' R D  // scramble
(B') D2 L F B  // NISS EO on F/B, 1 + 4: switch, so B goes in front of the scramble
```

After the switch the F/B axis has 8 bad edges (the ones `D2 L F B` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `D B R2 U` | U/D | R/L | 1 | 5c2e (12) | none | 2 + 4 − 0 = 6 |
| 2 | `D B R2 U'` | U/D | R/L | 1 | 5c2e (12) | none | 2 + 4 − 0 = 6 |
| 3 | `D R' B U` | U/D | R/L | 1 | 4c2e (11) | none | 2 + 4 − 0 = 6 |
| 4 | `D R' B U'` | U/D | R/L | 1 | 4c2e (11) | none | 2 + 4 − 0 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `D B R2 U` | 7c6e | 12 | 12 |
| 2 | `D B R2 U'` | 7c6e | 12 | 12 |
| 3 | `D R' B U` | 6c6e | 13 | 11 |
| 4 | `D R' B U'` | 6c6e | 12 | 11 |

Sub-12: 0 of 4. Best: 12.

```
D B R2 U R2 B F' L' B U2 F (B')     // #1: DR on R/L, 1 + 4 + 7 = 12
D B R2 U' B' R F' L B' L2 F (B')    // #2: DR on R/L, 1 + 4 + 7 = 12
D R' B U' R F2 L B F L' F (B')      // #4: DR on R/L, 1 + 4 + 7 = 12
```

</details>

**99.**

```
U R2 D B2 U F2 R2 U2 F2 D B2 D B2 B' F' D' B2 R F2 D' R2 F U2  // scramble
(D') F D' R2 U  // NISS EO on U/D, 1 + 4: switch, so D goes in front of the scramble
```

After the switch the U/D axis has 6 bad edges (the ones `F D' R2 U` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of U/D in the EO | Linear case on the DR axis (turns in all) | Bad yellow edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `F2 B' U' R` | R/L | F/B | 1 | 6c8e (12) | DL, DR | 8 + 4 − 4 = 8 |
| 2 | `F2 B' U' R'` | R/L | F/B | 1 | 6c8e (12) | DL, DR | 8 + 4 − 4 = 8 |
| 3 | `U' D2 B' L` | R/L | F/B | 1 | 3c4e (11) | DR | 4 + 4 − 2 = 6 |
| 4 | `U' D2 B' L'` | R/L | F/B | 1 | 3c4e (11) | DR | 4 + 4 − 2 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `F2 B' U' R` | 6c8e | 13 | 12 |
| 2 | `F2 B' U' R'` | 6c8e | 13 | 12 |
| 3 | `U' D2 B' L` | 4c6e | 13 | 11 |
| 4 | `U' D2 B' L'` | 4c6e | 14 | 11 |

Sub-12: 0 of 4. Best: 13.


</details>

**100.**

```
F2 D F2 R2 U B2 U L2 D F2 U2 L2 D' R2 U2 B' R' D2 B2 D' L' B' L' F U'  // scramble
(B') L' F' D2 B  // NISS EO on F/B, 1 + 4: switch, so B goes in front of the scramble
```

After the switch the F/B axis has 6 bad edges (the ones `L' F' D2 B` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `L F' L' D` | U/D | R/L | 1 | 4c6e (13) | BL, BR, DB, UB | 6 + 4 − 8 = 2 |
| 2 | `L F' L' D'` | U/D | R/L | 1 | 4c6e (13) | BL, BR, DB, UB | 6 + 4 − 8 = 2 |
| 3 | `L' F' L' D` | U/D | R/L | 1 | 6c6e (11) | BR, DB, UB | 6 + 4 − 6 = 4 |
| 4 | `L' F' L' D'` | U/D | R/L | 1 | 6c6e (11) | BR, DB, UB | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `L F' L' D` | 3c2e | 12 | 13 |
| 2 | `L F' L' D'` | 3c2e | **11** | 13 |
| 3 | `L' F' L' D` | 3c4e | 12 | 11 |
| 4 | `L' F' L' D'` | 3c4e | **11** | 11 |

Sub-12: 2 of 4 (#2, #4). Best: 11.

```
L F' L' D F2 R F2 L2 B' R' B (B')    // #1: DR on R/L, 1 + 4 + 7 = 12
L F' L' D' U2 R' L2 F R' F (B')      // #2: DR on R/L, 1 + 4 + 6 = 11
L' F' L' D D2 L' B L' B' L' B (B')   // #3: DR on R/L, 1 + 4 + 7 = 12
= L' F' L' D' L' B L' B' L' B (B')   // merges into the EO: 11, the line of #4
L' F' L' D' L' B L' B' L' B (B')     // #4: DR on R/L, 1 + 4 + 6 = 11
```

</details>


## Part 3. 40 switches that give a sub-12

**1.**

```
D R2 U F2 R2 F2 D2 R2 D B2 D' B2 F' D' L D' U' L F2 U R2 U'  // scramble
(D') B' D B2 U  // NISS EO on U/D, 1 + 4: switch, so D goes in front of the scramble
```

After the switch the U/D axis has 6 bad edges (the ones `B' D B2 U` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of U/D in the EO | Linear case on the DR axis (turns in all) | Bad yellow edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `D2 R' U' F` | F/B | R/L | 1 | 6c8e (13) | DB, DF, DL, DR | 8 + 4 − 8 = 4 |
| 2 | `D2 R' U' F'` | F/B | R/L | 1 | 6c8e (12) | DB, DF, DL, DR | 8 + 4 − 8 = 4 |
| 3 | `R L' U B` | F/B | R/L | 1 | 5c8e (12) | DB, DF | 8 + 4 − 4 = 8 |
| 4 | `R L' U B'` | F/B | R/L | 1 | 5c8e (13) | DB, DF | 8 + 4 − 4 = 8 |
| 5 | `R U L2 B` | F/B | R/L | 1 | 4c8e (13) | DB, DF, DR | 8 + 4 − 6 = 6 |
| 6 | `R U L2 B'` | F/B | R/L | 1 | 4c8e (12) | DB, DF, DR | 8 + 4 − 6 = 6 |
| 7 | `R' U' D2 F` | F/B | R/L | 1 | 4c8e (13) | DB, DF, DL, DR | 8 + 4 − 8 = 4 |
| 8 | `R' U' D2 F'` | F/B | R/L | 1 | 4c8e (13) | DB, DF, DL, DR | 8 + 4 − 8 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `D2 R' U' F` | 4c4e | 12 | 13 |
| 2 | `D2 R' U' F'` | 4c4e | **11** | 12 |
| 3 | `R L' U B` | 5c8e | 13 | 12 |
| 4 | `R L' U B'` | 5c8e | 13 | 13 |
| 5 | `R U L2 B` | 2c6e | 13 | 13 |
| 6 | `R U L2 B'` | 2c6e | 13 | 12 |
| 7 | `R' U' D2 F` | 5c4e | 13 | 13 |
| 8 | `R' U' D2 F'` | 5c4e | 13 | 13 |

Sub-12: 1 of 8 (#2). Best: 11.

```
D2 R' U' F U2 R' U2 R F2 B2 U (D')    // #1: DR on R/L, 1 + 4 + 7 = 12
D2 R' U' F' R' U' R' U B2 U (D')      // #2: DR on R/L, 1 + 4 + 6 = 11
```

</details>

**2.**

```
D2 F2 D F2 D R2 B2 D2 F2 D B2 D B2 U2 B' R D R' F U R2 F U'  // scramble
(U') U B D U  // NISS EO on U/D, 1 + 4: switch, so U goes in front of the scramble
```

After the switch the U/D axis has 6 bad edges (the ones `U B D U` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of U/D in the EO | Linear case on the DR axis (turns in all) | Bad white edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `B R D R` | R/L | F/B | 1 | 7c6e (11) | UF, UL, UR | 6 + 4 − 6 = 4 |
| 2 | `B R D R'` | R/L | F/B | 1 | 7c6e (12) | UF, UL, UR | 6 + 4 − 6 = 4 |
| 3 | `B' L' D' L` | R/L | F/B | 1 | 5c6e (13) | UF, UL, UR | 6 + 4 − 6 = 4 |
| 4 | `B' L' D' L'` | R/L | F/B | 1 | 5c6e (12) | UF, UL, UR | 6 + 4 − 6 = 4 |
| 5 | `F L D L` | R/L | F/B | 1 | 8c6e (11) | UF, UR | 6 + 4 − 4 = 6 |
| 6 | `F L D L'` | R/L | F/B | 1 | 8c6e (12) | UF, UR | 6 + 4 − 4 = 6 |
| 7 | `F' R' D' R` | R/L | F/B | 1 | 5c8e (11) | UF, UL, UR | 8 + 4 − 6 = 6 |
| 8 | `F' R' D' R'` | R/L | F/B | 1 | 5c8e (12) | UF, UL, UR | 8 + 4 − 6 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `B R D R` | 6c4e | 14 | 11 |
| 2 | `B R D R'` | 6c4e | 13 | 12 |
| 3 | `B' L' D' L` | 4c4e | **10** | 13 |
| 4 | `B' L' D' L'` | 4c4e | **9** | 12 |
| 5 | `F L D L` | 8c6e | 13 | 11 |
| 6 | `F L D L'` | 8c6e | 13 | 12 |
| 7 | `F' R' D' R` | 5c6e | 12 | 11 |
| 8 | `F' R' D' R'` | 5c6e | 12 | 12 |

Sub-12: 2 of 8 (#3, #4). Best: 9.

```
B' L' D' L U B2 U2 L2 U (U')         // #3: DR on F/B, 1 + 4 + 5 = 10
B' L' D' L' U2 L2 B2 U (U')          // #4: DR on F/B, 1 + 4 + 4 = 9
F' R' D' R F D2 B D R2 F' U (U')     // #7: DR on F/B, 1 + 4 + 7 = 12
F' R' D' R' F B' D' F D2 F U (U')    // #8: DR on F/B, 1 + 4 + 7 = 12
```

</details>

**3.**

```
L2 D F2 D B2 F2 R2 B2 U L2 U' F2 D2 B' L2 F L' B F' U' B R D2  // scramble
(B') F' U R2 B  // NISS EO on F/B, 1 + 4: switch, so B goes in front of the scramble
```

After the switch the F/B axis has 6 bad edges (the ones `F' U R2 B` fixes). On the other two axes: 10 4-movers, a count of 10. A switch with a count of 10–12 gives a sub-12 40% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `L' B' R U` | U/D | R/L | 1 | 6c6e (13) | BL, UB | 6 + 4 − 4 = 6 |
| 2 | `L' B' R U'` | U/D | R/L | 1 | 6c6e (13) | BL, UB | 6 + 4 − 4 = 6 |
| 3 | `R L' B' U` | U/D | R/L | 1 | 4c6e (13) | BL, UB | 6 + 4 − 4 = 6 |
| 4 | `R L' B' U'` | U/D | R/L | 1 | 4c6e (13) | BL, UB | 6 + 4 − 4 = 6 |
| 5 | `R U2 F U` | U/D | R/L | 1 | 5c4e (12) | none | 4 + 4 − 0 = 8 |
| 6 | `R U2 F U'` | U/D | R/L | 1 | 5c4e (12) | none | 4 + 4 − 0 = 8 |
| 7 | `U' R F U` | U/D | R/L | 1 | 4c6e (13) | BR, UB | 6 + 4 − 4 = 6 |
| 8 | `U' R F U'` | U/D | R/L | 1 | 4c6e (13) | BR, UB | 6 + 4 − 4 = 6 |
| 9 | `U2 L' F' U` | U/D | R/L | 1 | 3c6e (13) | DB | 6 + 4 − 2 = 8 |
| 10 | `U2 L' F' U'` | U/D | R/L | 1 | 3c6e (13) | DB | 6 + 4 − 2 = 8 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `L' B' R U` | 5c6e | 13 | 13 |
| 2 | `L' B' R U'` | 5c6e | 13 | 13 |
| 3 | `R L' B' U` | 3c6e | **11** | 13 |
| 4 | `R L' B' U'` | 3c6e | 12 | 13 |
| 5 | `R U2 F U` | 7c8e | 13 | 12 |
| 6 | `R U2 F U'` | 7c8e | 13 | 12 |
| 7 | `U' R F U` | 5c6e | 12 | 13 |
| 8 | `U' R F U'` | 5c6e | 12 | 13 |
| 9 | `U2 L' F' U` | 5c8e | 13 | 13 |
| 10 | `U2 L' F' U'` | 5c8e | 13 | 13 |

Sub-12: 1 of 10 (#3). Best: 11.

```
R L' B' U D2 L' B' R L2 F (B')      // #3: DR on R/L, 1 + 4 + 6 = 11
R L' B' U' L' F R B' R U2 F (B')    // #4: DR on R/L, 1 + 4 + 7 = 12
U' R F U R' L B' L' B' R' F (B')    // #7: DR on R/L, 1 + 4 + 7 = 12
U' R F U' D2 B R' L' F L F (B')     // #8: DR on R/L, 1 + 4 + 7 = 12
```

</details>

**4.**

```
F2 D2 R2 B2 U' F2 L2 U F2 D2 L2 D' L2 U' R2 F' L B' D' L2 F R' B2 L U'  // scramble
(F) L F R2 B  // NISS EO on F/B, 1 + 4: switch, so F' goes in front of the scramble
```

After the switch the F/B axis has 6 bad edges (the ones `L F R2 B` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad green edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `B L U R` | R/L | U/D | 1 | 7c6e (13) | FL, FR | 6 + 4 − 4 = 6 |
| 2 | `B L U R'` | R/L | U/D | 1 | 7c6e (12) | FL, FR | 6 + 4 − 4 = 6 |
| 3 | `B L' U R` | R/L | U/D | 1 | 6c6e (10) | FL, FR | 6 + 4 − 4 = 6 |
| 4 | `B L' U R'` | R/L | U/D | 1 | 6c6e (11) | FL, FR | 6 + 4 − 4 = 6 |
| 5 | `L2 F' B' U` | U/D | R/L | 2 | 3c6e (12) | DF, UF | 6 + 4 − 4 = 6 |
| 6 | `L2 F' B' U'` | U/D | R/L | 2 | 3c6e (12) | DF, UF | 6 + 4 − 4 = 6 |
| 7 | `R2 F' B' D` | U/D | R/L | 2 | 3c6e (12) | DF, UF | 6 + 4 − 4 = 6 |
| 8 | `R2 F' B' D'` | U/D | R/L | 2 | 3c6e (11) | DF, UF | 6 + 4 − 4 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `B L U R` | 5c6e | 12 | 13 |
| 2 | `B L U R'` | 5c6e | **11** | 12 |
| 3 | `B L' U R` | 5c6e | 12 | 10 |
| 4 | `B L' U R'` | 5c6e | **11** | 11 |
| 5 | `L2 F' B' U` | 5c6e | 14 | 12 |
| 6 | `L2 F' B' U'` | 5c6e | 13 | 12 |
| 7 | `R2 F' B' D` | 5c6e | 13 | 12 |
| 8 | `R2 F' B' D'` | 5c6e | 13 | 11 |

Sub-12: 2 of 8 (#2, #4). Best: 11.

```
B L U R B' F' U L2 U2 D' B (F)     // #1: DR on U/D, 1 + 4 + 7 = 12
B L U R' B2 D' F' D' L2 B (F)      // #2: DR on U/D, 1 + 4 + 6 = 11
B L' U R B' F' U L2 U2 D' B (F)    // #3: DR on U/D, 1 + 4 + 7 = 12
B L' U R' B2 D' F' D' L2 B (F)     // #4: DR on U/D, 1 + 4 + 6 = 11
```

</details>

**5.**

```
R2 B2 D' F2 L2 D' B2 F2 L2 U L2 D R2 D2 R2 B' D U2 L D' R D2 B' U'  // scramble
(F') B' R' L2 F  // NISS EO on F/B, 1 + 4: switch, so F goes in front of the scramble
```

After the switch the F/B axis has 6 bad edges (the ones `B' R' L2 F` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad green edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `L U R D` | U/D | R/L | 0 | 4c6e (12) | DF, UF | 6 + 4 − 4 = 6 |
| 2 | `L U R D'` | U/D | R/L | 0 | 4c6e (12) | DF, UF | 6 + 4 − 4 = 6 |
| 3 | `L U' R D` | U/D | R/L | 0 | 2c6e (12) | DF, UF | 6 + 4 − 4 = 6 |
| 4 | `L U' R D'` | U/D | R/L | 0 | 2c6e (12) | DF, UF | 6 + 4 − 4 = 6 |
| 5 | `L' U R D` | U/D | R/L | 0 | 4c6e (11) | DF, UF | 6 + 4 − 4 = 6 |
| 6 | `L' U R D'` | U/D | R/L | 0 | 4c6e (10) | DF, UF | 6 + 4 − 4 = 6 |
| 7 | `L' U' R D` | U/D | R/L | 0 | 2c6e (12) | DF, UF | 6 + 4 − 4 = 6 |
| 8 | `L' U' R D'` | U/D | R/L | 0 | 2c6e (11) | DF, UF | 6 + 4 − 4 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `L U R D` | 5c6e | 13 | 12 |
| 2 | `L U R D'` | 5c6e | 12 | 12 |
| 3 | `L U' R D` | 5c6e | 13 | 12 |
| 4 | `L U' R D'` | 5c6e | 12 | 12 |
| 5 | `L' U R D` | 5c6e | 13 | 11 |
| 6 | `L' U R D'` | 5c6e | 13 | 10 |
| 7 | `L' U' R D` | 5c6e | **10** | 12 |
| 8 | `L' U' R D'` | 5c6e | **11** | 11 |

Sub-12: 2 of 8 (#7, #8). Best: 10.

```
L U R D' L' F R' D2 F2 R B (F')     // #2: DR on R/L, 1 + 4 + 7 = 12
L U' R D' L' F R' D2 F2 R B (F')    // #4: DR on R/L, 1 + 4 + 7 = 12
L' U' R D B' L U2 R F (F')          // #7: DR on R/L, 1 + 4 + 5 = 10
L' U' R D' R L B R U2 F (F')        // #8: DR on R/L, 1 + 4 + 6 = 11
```

</details>

**6.**

```
U R2 U' F2 D L2 B2 U B2 U' R2 B2 D B2 U2 L' D B' F2 R F2 L2 F L2  // scramble
(F') R B' U' B  // NISS EO on F/B, 1 + 4: switch, so F goes in front of the scramble
```

After the switch the F/B axis has 2 bad edges (the ones `R B' U' B` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad green edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `L' F2 U R` | R/L | U/D | 0 | 4c6e (12) | DF, FL, FR, UF | 6 + 4 − 8 = 2 |
| 2 | `L' F2 U R'` | R/L | U/D | 0 | 4c6e (11) | DF, FL, FR, UF | 6 + 4 − 8 = 2 |
| 3 | `L' U F2 R` | R/L | U/D | 0 | 6c6e (11) | DF, FL, FR, UF | 6 + 4 − 8 = 2 |
| 4 | `L' U F2 R'` | R/L | U/D | 0 | 6c6e (12) | DF, FL, FR, UF | 6 + 4 − 8 = 2 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `L' F2 U R` | 4c2e | **11** | 12 |
| 2 | `L' F2 U R'` | 4c2e | 12 | 11 |
| 3 | `L' U F2 R` | 6c2e | 13 | 11 |
| 4 | `L' U F2 R'` | 6c2e | 14 | 12 |

Sub-12: 1 of 4 (#1). Best: 11.

```
L' F2 U R U' B2 D' F' D2 F (F')      // #1: DR on U/D, 1 + 4 + 6 = 11
L' F2 U R' U2 D2 F D' F2 D F (F')    // #2: DR on U/D, 1 + 4 + 7 = 12
```

</details>

**7.**

```
F2 U L2 B2 R2 D' B2 D' R2 D2 B2 U' R2 B' U L U2 F' R D' R2 F2  // scramble
(F) U D L F  // NISS EO on F/B, 1 + 4: switch, so F' goes in front of the scramble
```

After the switch the F/B axis has 4 bad edges (the ones `U D L F` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad green edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `U F R2 D` | U/D | R/L | 1 | 5c4e (11) | FR, UF | 4 + 4 − 4 = 4 |
| 2 | `U F R2 D'` | U/D | R/L | 1 | 5c4e (11) | FR, UF | 4 + 4 − 4 = 4 |
| 3 | `U R' F D` | U/D | R/L | 1 | 5c6e (11) | FR, UF | 6 + 4 − 4 = 6 |
| 4 | `U R' F D'` | U/D | R/L | 1 | 5c6e (10) | FR, UF | 6 + 4 − 4 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `U F R2 D` | 7c4e | 13 | 11 |
| 2 | `U F R2 D'` | 7c4e | 14 | 11 |
| 3 | `U R' F D` | 7c6e | **11** | 11 |
| 4 | `U R' F D'` | 7c6e | 12 | 10 |

Sub-12: 1 of 4 (#3). Best: 11.

```
U R' F D U2 B R' B' U2 F (F)      // #3: DR on R/L, 1 + 4 + 6 = 11
U R' F D' D2 U2 B R' B' U2 F (F)  // #4: DR on R/L, 1 + 4 + 7 = 12
= U R' F U2 D B R' B' U2 F (F)    // merges into the EO: 11, the line of #3
```

</details>

**8.**

```
U2 L2 R2 F2 D' F2 U B2 L2 U R2 U2 B2 B' L' R2 B' D R U L2 F  // scramble
(F) R' F2 U2 F  // NISS EO on F/B, 1 + 4: switch, so F' goes in front of the scramble
```

After the switch the F/B axis has 4 bad edges (the ones `R' F2 U2 F` fixes). On the other two axes: 6 4-movers, a count of 6. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad green edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `R U' D' L` | R/L | U/D | 0 | 4c4e (12) | DF, FL | 4 + 4 − 4 = 4 |
| 2 | `R U' D' L'` | R/L | U/D | 0 | 4c4e (11) | DF, FL | 4 + 4 − 4 = 4 |
| 3 | `R' U' D' L` | R/L | U/D | 0 | 4c4e (12) | DF, FL | 4 + 4 − 4 = 4 |
| 4 | `R' U' D' L'` | R/L | U/D | 0 | 4c4e (12) | DF, FL | 4 + 4 − 4 = 4 |
| 5 | `D' F2 R U` | U/D | R/L | 0 | 4c4e (9) | DF, FL | 4 + 4 − 4 = 4 |
| 6 | `D' F2 R U'` | U/D | R/L | 0 | 4c4e (10) | DF, FL | 4 + 4 − 4 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `R U' D' L` | 4c4e | 12 | 12 |
| 2 | `R U' D' L'` | 4c4e | 13 | 11 |
| 3 | `R' U' D' L` | 4c4e | **11** | 12 |
| 4 | `R' U' D' L'` | 4c4e | 12 | 12 |
| 5 | `D' F2 R U` | 4c4e | 13 | 9 |
| 6 | `D' F2 R U'` | 4c4e | 13 | 10 |

Sub-12: 1 of 6 (#3). Best: 11.

```
R U' D' L F2 U' F D' B D2 F (F)      // #1: DR on U/D, 1 + 4 + 7 = 12
R' U' D' L D F U' F' U2 F (F)        // #3: DR on U/D, 1 + 4 + 6 = 11
R' U' D' L' U B D' F2 U2 R2 F (F)    // #4: DR on U/D, 1 + 4 + 7 = 12
```

</details>

**9.**

```
D2 R2 U' L2 U L2 B2 D2 F2 R2 D' L2 U' R2 F' L R U' F D2 L F2 L2 U  // scramble
(R) R L F L  // NISS EO on R/L, 1 + 4: switch, so R' goes in front of the scramble
```

After the switch the R/L axis has 6 bad edges (the ones `R L F L` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad red edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `R B L2 F` | F/B | U/D | 1 | 6c4e (12) | BR, DR, FR | 4 + 4 − 6 = 2 |
| 2 | `R B L2 F'` | F/B | U/D | 1 | 6c4e (12) | BR, DR, FR | 4 + 4 − 6 = 2 |
| 3 | `R F U2 B` | F/B | U/D | 1 | 6c4e (12) | BR, DR, FR | 4 + 4 − 6 = 2 |
| 4 | `R F U2 B'` | F/B | U/D | 1 | 6c4e (12) | BR, DR, FR | 4 + 4 − 6 = 2 |
| 5 | `R' B L2 F` | F/B | U/D | 1 | 4c4e (12) | BR, DR, FR | 4 + 4 − 6 = 2 |
| 6 | `R' B L2 F'` | F/B | U/D | 1 | 4c4e (12) | BR, DR, FR | 4 + 4 − 6 = 2 |
| 7 | `R' F U2 B` | F/B | U/D | 1 | 4c4e (12) | BR, DR, FR | 4 + 4 − 6 = 2 |
| 8 | `R' F U2 B'` | F/B | U/D | 1 | 4c4e (12) | BR, DR, FR | 4 + 4 − 6 = 2 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `R B L2 F` | 4c2e | 12 | 12 |
| 2 | `R B L2 F'` | 4c2e | **11** | 12 |
| 3 | `R F U2 B` | 4c2e | 12 | 12 |
| 4 | `R F U2 B'` | 4c2e | **11** | 12 |
| 5 | `R' B L2 F` | 3c2e | 12 | 12 |
| 6 | `R' B L2 F'` | 3c2e | **11** | 12 |
| 7 | `R' F U2 B` | 3c2e | 12 | 12 |
| 8 | `R' F U2 B'` | 3c2e | **11** | 12 |

Sub-12: 4 of 8 (#2, #4, #6, #8). Best: 11.

```
R B L2 F L F2 U' D2 R U' R (R)       // #1: DR on U/D, 1 + 4 + 7 = 12
R B L2 F' L U L' U' F2 L (R)         // #2: DR on U/D, 1 + 4 + 6 = 11
R F U2 B D' R' B2 R F2 B2 R (R)      // #3: DR on U/D, 1 + 4 + 7 = 12
R F U2 B' R D R' D' F2 R (R)         // #4: DR on U/D, 1 + 4 + 6 = 11
R' B L2 F U' D' F2 U2 R' D' R (R)    // #5: DR on U/D, 1 + 4 + 7 = 12
R' B L2 F' L U L' F2 U' L (R)        // #6: DR on U/D, 1 + 4 + 6 = 11
R' F U2 B U2 L U2 D' R B2 R (R)      // #7: DR on U/D, 1 + 4 + 7 = 12
R' F U2 B' R D R' F2 D' R (R)        // #8: DR on U/D, 1 + 4 + 6 = 11
```

</details>

**10.**

```
D2 U R2 U' B2 R2 F2 R2 U2 L2 U' R2 D' R2 U F' D' U2 R F2 D' F' U L U2  // scramble
(R) B L D' R  // NISS EO on R/L, 1 + 4: switch, so R' goes in front of the scramble
```

After the switch the R/L axis has 8 bad edges (the ones `B L D' R` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad red edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `L B U2 F` | F/B | U/D | 1 | 6c6e (12) | BR, DR, UR | 6 + 4 − 6 = 4 |
| 2 | `L B U2 F'` | F/B | U/D | 1 | 6c6e (12) | BR, DR, UR | 6 + 4 − 6 = 4 |
| 3 | `L F R2 B` | F/B | U/D | 1 | 6c6e (12) | BR, DR, UR | 6 + 4 − 6 = 4 |
| 4 | `L F R2 B'` | F/B | U/D | 1 | 6c6e (12) | BR, DR, UR | 6 + 4 − 6 = 4 |
| 5 | `L' B U2 F` | F/B | U/D | 1 | 6c6e (11) | BR, DR, UR | 6 + 4 − 6 = 4 |
| 6 | `L' B U2 F'` | F/B | U/D | 1 | 6c6e (12) | BR, DR, UR | 6 + 4 − 6 = 4 |
| 7 | `L' F R2 B` | F/B | U/D | 1 | 6c6e (12) | BR, DR, UR | 6 + 4 − 6 = 4 |
| 8 | `L' F R2 B'` | F/B | U/D | 1 | 6c6e (12) | BR, DR, UR | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `L B U2 F` | 4c4e | 13 | 12 |
| 2 | `L B U2 F'` | 4c4e | 12 | 12 |
| 3 | `L F R2 B` | 4c4e | 12 | 12 |
| 4 | `L F R2 B'` | 4c4e | 12 | 12 |
| 5 | `L' B U2 F` | 4c4e | 12 | 11 |
| 6 | `L' B U2 F'` | 4c4e | **11** | 12 |
| 7 | `L' F R2 B` | 4c4e | **11** | 12 |
| 8 | `L' F R2 B'` | 4c4e | **11** | 12 |

Sub-12: 3 of 8 (#6, #7, #8). Best: 11.

```
L B U2 F' D B2 D' L2 U B2 L (R)    // #2: DR on U/D, 1 + 4 + 7 = 12
L F R2 B U' B2 U' R2 B2 D R (R)    // #3: DR on U/D, 1 + 4 + 7 = 12
L F R2 B' U B2 U' R2 D B2 R (R)    // #4: DR on U/D, 1 + 4 + 7 = 12
L' B U2 F F2 U' L2 F2 L2 D R (R)   // #5: DR on U/D, 1 + 4 + 7 = 12
= L' B U2 F' U' L2 F2 L2 D R (R)   // merges into the EO: 11, the line of #6
L' B U2 F' U' L2 F2 L2 D R (R)     // #6: DR on U/D, 1 + 4 + 6 = 11
L' F R2 B U' B2 R2 B2 D R (R)      // #7: DR on U/D, 1 + 4 + 6 = 11
L' F R2 B' U' B2 R2 B2 D R (R)     // #8: DR on U/D, 1 + 4 + 6 = 11
```

</details>

**11.**

```
D' R2 D F2 D2 F2 R2 F2 D L2 B2 D' F2 U F' R U R D U' B L' B' U  // scramble
(B) F R F B  // NISS EO on F/B, 1 + 4: switch, so B' goes in front of the scramble
```

After the switch the F/B axis has 6 bad edges (the ones `F R F B` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `B' D' B2 U` | U/D | R/L | 1 | 8c8e (10) | BL, BR, DB, UB | 8 + 4 − 8 = 4 |
| 2 | `B' D' B2 U'` | U/D | R/L | 1 | 8c8e (11) | BL, BR, DB, UB | 8 + 4 − 8 = 4 |
| 3 | `B' U' L2 D` | U/D | R/L | 1 | 8c8e (10) | BL, BR, DB, UB | 8 + 4 − 8 = 4 |
| 4 | `B' U' L2 D'` | U/D | R/L | 1 | 8c8e (9) | BL, BR, DB, UB | 8 + 4 − 8 = 4 |
| 5 | `U' B' L2 D` | U/D | R/L | 1 | 6c8e (12) | BL, BR, DB, UB | 8 + 4 − 8 = 4 |
| 6 | `U' B' L2 D'` | U/D | R/L | 1 | 6c8e (11) | BL, BR, DB, UB | 8 + 4 − 8 = 4 |
| 7 | `U' L2 B' D` | U/D | R/L | 1 | 5c8e (12) | BL, DB, UB | 8 + 4 − 6 = 6 |
| 8 | `U' L2 B' D'` | U/D | R/L | 1 | 5c8e (12) | BL, DB, UB | 8 + 4 − 6 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `B' D' B2 U` | 6c4e | 12 | 10 |
| 2 | `B' D' B2 U'` | 6c4e | **11** | 11 |
| 3 | `B' U' L2 D` | 6c4e | 12 | 10 |
| 4 | `B' U' L2 D'` | 6c4e | **11** | 9 |
| 5 | `U' B' L2 D` | 4c4e | 12 | 12 |
| 6 | `U' B' L2 D'` | 4c4e | 12 | 11 |
| 7 | `U' L2 B' D` | 6c6e | 12 | 12 |
| 8 | `U' L2 B' D'` | 6c6e | 13 | 12 |

Sub-12: 2 of 8 (#2, #4). Best: 11.

```
B' D' B2 U D2 R D2 F R L F (B)        // #1: DR on R/L, 1 + 4 + 7 = 12
B' D' B2 U' L U2 F R L F (B)          // #2: DR on R/L, 1 + 4 + 6 = 11
B' U' L2 D U2 R D2 F R L F (B)        // #3: DR on R/L, 1 + 4 + 7 = 12
B' U' L2 D' L U2 F R L F (B)          // #4: DR on R/L, 1 + 4 + 6 = 11
U' B' L2 D R L2 B2 L U2 R' F (B)      // #5: DR on R/L, 1 + 4 + 7 = 12
U' B' L2 D' R F' D2 R2 F2 D2 F (B)    // #6: DR on R/L, 1 + 4 + 7 = 12
U' L2 B' D R B R F' D2 R F (B)        // #7: DR on R/L, 1 + 4 + 7 = 12
```

</details>

**12.**

```
B2 U R2 F2 U' B2 U R2 D2 B2 U' R2 F2 U R' U' F R2 F' D L U F'  // scramble
(D) F R2 U  // NISS EO on U/D, 1 + 3: switch, so D' goes in front of the scramble
```

After the switch the U/D axis has 4 bad edges (the ones `F R2 U` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of U/D in the EO | Linear case on the DR axis (turns in all) | Bad yellow edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `F B U B` | F/B | R/L | 1 | 3c6e (12) | DB, DF, DL | 6 + 4 − 6 = 4 |
| 2 | `F B U B'` | F/B | R/L | 1 | 3c6e (13) | DB, DF, DL | 6 + 4 − 6 = 4 |
| 3 | `F' B U B` | F/B | R/L | 1 | 3c8e (13) | DB, DF, DL | 8 + 4 − 6 = 6 |
| 4 | `F' B U B'` | F/B | R/L | 1 | 3c8e (13) | DB, DF, DL | 8 + 4 − 6 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `F B U B` | 4c4e | 13 | 12 |
| 2 | `F B U B'` | 4c4e | 12 | 13 |
| 3 | `F' B U B` | 5c6e | 12 | 13 |
| 4 | `F' B U B'` | 5c6e | **11** | 13 |

Sub-12: 1 of 4 (#4). Best: 11.

```
F B U B' U' F2 R L2 D R' D (D)    // #2: DR on R/L, 1 + 4 + 7 = 12
F' B U B U B2 L' U R2 F2 U (D)    // #3: DR on R/L, 1 + 4 + 7 = 12
F' B U B' U' R L D R' D (D)       // #4: DR on R/L, 1 + 4 + 6 = 11
```

</details>

**13.**

```
F2 R2 D L2 D F2 L2 R2 U' F2 L2 R2 U2 R' U2 R' B R' B' U' F L D'  // scramble
(B) F B D F  // NISS EO on F/B, 1 + 4: switch, so B' goes in front of the scramble
```

After the switch the F/B axis has 6 bad edges (the ones `F B D F` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `B' L U R` | R/L | U/D | 1 | 4c6e (11) | BL, BR, DB, UB | 6 + 4 − 8 = 2 |
| 2 | `B' L U R'` | R/L | U/D | 1 | 4c6e (12) | BL, BR, DB, UB | 6 + 4 − 8 = 2 |
| 3 | `B' L' U R` | R/L | U/D | 1 | 4c6e (12) | BL, BR, DB, UB | 6 + 4 − 8 = 2 |
| 4 | `B' L' U R'` | R/L | U/D | 1 | 4c6e (12) | BL, BR, DB, UB | 6 + 4 − 8 = 2 |
| 5 | `L U B R` | R/L | U/D | 1 | 4c6e (12) | BL, BR, DB, UB | 6 + 4 − 8 = 2 |
| 6 | `L U B R'` | R/L | U/D | 1 | 4c6e (12) | BL, BR, DB, UB | 6 + 4 − 8 = 2 |
| 7 | `L' U B R` | R/L | U/D | 1 | 4c8e (13) | BL, BR, DB | 8 + 4 − 6 = 6 |
| 8 | `L' U B R'` | R/L | U/D | 1 | 4c8e (13) | BL, BR, DB | 8 + 4 − 6 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `B' L U R` | 4c2e | **10** | 11 |
| 2 | `B' L U R'` | 4c2e | **11** | 12 |
| 3 | `B' L' U R` | 6c2e | 13 | 12 |
| 4 | `B' L' U R'` | 6c2e | 13 | 12 |
| 5 | `L U B R` | 7c2e | 14 | 12 |
| 6 | `L U B R'` | 7c2e | 13 | 12 |
| 7 | `L' U B R` | 7c6e | 12 | 13 |
| 8 | `L' U B R'` | 7c6e | 13 | 13 |

Sub-12: 2 of 8 (#1, #2). Best: 10.

```
B' L U R U D2 F' L2 F (B)         // #1: DR on U/D, 1 + 4 + 5 = 10
B' L U R' L2 U2 D F' D2 F (B)     // #2: DR on U/D, 1 + 4 + 6 = 11
L' U B R U' F' U2 R2 B D F (B)    // #7: DR on U/D, 1 + 4 + 7 = 12
```

</details>

**14.**

```
R2 D' R2 U' B2 L2 R2 U' R2 D2 F2 U L2 L' B' R2 U' F D B' U' F' U2  // scramble
(D') D' F' R2 U  // NISS EO on U/D, 1 + 4: switch, so D goes in front of the scramble
```

After the switch the U/D axis has 6 bad edges (the ones `D' F' R2 U` fixes). On the other two axes: 6 4-movers, a count of 6. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of U/D in the EO | Linear case on the DR axis (turns in all) | Bad yellow edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `L2 F2 U' L` | R/L | F/B | 1 | 6c4e (11) | DF, DR | 4 + 4 − 4 = 4 |
| 2 | `L2 F2 U' L'` | R/L | F/B | 1 | 6c4e (11) | DF, DR | 4 + 4 − 4 = 4 |
| 3 | `L2 U' F2 L` | R/L | F/B | 1 | 5c4e (13) | DR | 4 + 4 − 2 = 6 |
| 4 | `L2 U' F2 L'` | R/L | F/B | 1 | 5c4e (13) | DR | 4 + 4 − 2 = 6 |
| 5 | `R2 B2 D L` | R/L | F/B | 1 | 4c4e (9) | DF, DR | 4 + 4 − 4 = 4 |
| 6 | `R2 B2 D L'` | R/L | F/B | 1 | 4c4e (10) | DF, DR | 4 + 4 − 4 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `L2 F2 U' L` | 4c4e | 12 | 11 |
| 2 | `L2 F2 U' L'` | 4c4e | **11** | 11 |
| 3 | `L2 U' F2 L` | 7c6e | 14 | 13 |
| 4 | `L2 U' F2 L'` | 7c6e | 13 | 13 |
| 5 | `R2 B2 D L` | 5c4e | 13 | 9 |
| 6 | `R2 B2 D L'` | 5c4e | 13 | 10 |

Sub-12: 1 of 6 (#2). Best: 11.

```
L2 F2 U' L D2 L2 F B R2 B' U (D')    // #1: DR on F/B, 1 + 4 + 7 = 12
L2 F2 U' L' F B R2 D2 B' U (D')      // #2: DR on F/B, 1 + 4 + 6 = 11
```

</details>

**15.**

```
R2 B2 F2 U L2 F2 D2 U L2 U' F2 D R' D2 F' R B' U F' U' R' U'  // scramble
(R) R2 U F2 R  // NISS EO on R/L, 1 + 4: switch, so R' goes in front of the scramble
```

After the switch the R/L axis has 4 bad edges (the ones `R2 U F2 R` fixes). On the other two axes: 10 4-movers, a count of 10. A switch with a count of 10–12 gives a sub-12 40% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad red edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `L' B' R U` | U/D | F/B | 2 | 6c4e (12) | DR, UR | 4 + 4 − 4 = 4 |
| 2 | `L' B' R U'` | U/D | F/B | 2 | 6c4e (13) | DR, UR | 4 + 4 − 4 = 4 |
| 3 | `R L' B' U` | U/D | F/B | 2 | 6c4e (13) | DR | 4 + 4 − 2 = 6 |
| 4 | `R L' B' U'` | U/D | F/B | 2 | 6c4e (12) | DR | 4 + 4 − 2 = 6 |
| 5 | `R U2 F U` | U/D | F/B | 1 | 6c4e (12) | BR, DR | 4 + 4 − 4 = 4 |
| 6 | `R U2 F U'` | U/D | F/B | 1 | 6c4e (12) | BR, DR | 4 + 4 − 4 = 4 |
| 7 | `U' R F U` | U/D | F/B | 1 | 6c6e (12) | BR, DR | 6 + 4 − 4 = 6 |
| 8 | `U' R F U'` | U/D | F/B | 1 | 6c6e (11) | BR, DR | 6 + 4 − 4 = 6 |
| 9 | `U2 L' F' U` | U/D | F/B | 1 | 6c4e (12) | FR, UR | 4 + 4 − 4 = 4 |
| 10 | `U2 L' F' U'` | U/D | F/B | 1 | 6c4e (12) | FR, UR | 4 + 4 − 4 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `L' B' R U` | 4c4e | **10** | 12 |
| 2 | `L' B' R U'` | 4c4e | **11** | 13 |
| 3 | `R L' B' U` | 5c6e | 13 | 13 |
| 4 | `R L' B' U'` | 5c6e | 13 | 12 |
| 5 | `R U2 F U` | 5c4e | 13 | 12 |
| 6 | `R U2 F U'` | 5c4e | 12 | 12 |
| 7 | `U' R F U` | 6c6e | 13 | 12 |
| 8 | `U' R F U'` | 6c6e | 12 | 11 |
| 9 | `U2 L' F' U` | 8c4e | 14 | 12 |
| 10 | `U2 L' F' U'` | 8c4e | 13 | 12 |

Sub-12: 2 of 10 (#1, #2). Best: 10.

```
L' B' R U F2 D2 R2 F2 R (R)        // #1: DR on F/B, 1 + 4 + 5 = 10
L' B' R U' D2 B2 U2 R2 F2 R (R)    // #2: DR on F/B, 1 + 4 + 6 = 11
R U2 F U' R' F2 B R' L2 F R (R)    // #6: DR on F/B, 1 + 4 + 7 = 12
U' R F U' L D2 F R' L2 B' L (R)    // #8: DR on F/B, 1 + 4 + 7 = 12
```

</details>

**16.**

```
F2 L2 U' B2 R2 D' B2 U' B2 D2 F2 R2 D R' B L F2 D' U2 L F L'  // scramble
(D) F D U  // NISS EO on U/D, 1 + 3: switch, so D' goes in front of the scramble
```

After the switch the U/D axis has 8 bad edges (the ones `F D U` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of U/D in the EO | Linear case on the DR axis (turns in all) | Bad yellow edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `D L' B2 R` | R/L | F/B | 1 | 7c8e (11) | DF, DL, DR | 8 + 4 − 6 = 6 |
| 2 | `D L' B2 R'` | R/L | F/B | 1 | 7c8e (11) | DF, DL, DR | 8 + 4 − 6 = 6 |
| 3 | `D R' U2 L` | R/L | F/B | 1 | 7c8e (12) | DF, DL, DR | 8 + 4 − 6 = 6 |
| 4 | `D R' U2 L'` | R/L | F/B | 1 | 7c8e (12) | DF, DL, DR | 8 + 4 − 6 = 6 |
| 5 | `D' L' B2 R` | R/L | F/B | 1 | 8c8e (11) | DF, DL, DR | 8 + 4 − 6 = 6 |
| 6 | `D' L' B2 R'` | R/L | F/B | 1 | 8c8e (11) | DF, DL, DR | 8 + 4 − 6 = 6 |
| 7 | `D' R' U2 L` | R/L | F/B | 1 | 8c8e (11) | DF, DL, DR | 8 + 4 − 6 = 6 |
| 8 | `D' R' U2 L'` | R/L | F/B | 1 | 8c8e (10) | DF, DL, DR | 8 + 4 − 6 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `D L' B2 R` | 6c6e | 13 | 11 |
| 2 | `D L' B2 R'` | 6c6e | 12 | 11 |
| 3 | `D R' U2 L` | 6c6e | 13 | 12 |
| 4 | `D R' U2 L'` | 6c6e | 13 | 12 |
| 5 | `D' L' B2 R` | 7c6e | 12 | 11 |
| 6 | `D' L' B2 R'` | 7c6e | 13 | 11 |
| 7 | `D' R' U2 L` | 7c6e | 12 | 11 |
| 8 | `D' R' U2 L'` | 7c6e | **11** | 10 |

Sub-12: 1 of 8 (#8). Best: 11.

```
D L' B2 R' B D B2 D F' B' U (D)      // #2: DR on F/B, 1 + 4 + 7 = 12
D' L' B2 R L2 B' D' F' L2 F U (D)    // #5: DR on F/B, 1 + 4 + 7 = 12
D' R' U2 L L2 F' U' B' L2 B D (D)    // #7: DR on F/B, 1 + 4 + 7 = 12
= D' R' U2 L' F' U' B' L2 B D (D)    // merges into the EO: 11, the line of #8
D' R' U2 L' F' U' B' L2 B D (D)      // #8: DR on F/B, 1 + 4 + 6 = 11
```

</details>

**17.**

```
L2 D' R2 U F2 L2 B2 R2 U2 B2 U L2 U' L2 R2 B' D2 L F L2 U L2 R' D' L2  // scramble
(L) D F2 U' R  // NISS EO on R/L, 1 + 4: switch, so L' goes in front of the scramble
```

After the switch the R/L axis has 4 bad edges (the ones `D F2 U' R` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad orange edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `D2 F U D` | U/D | F/B | 0 | 3c8e (12) | BL, DL, FL, UL | 8 + 4 − 8 = 4 |
| 2 | `D2 F U D'` | U/D | F/B | 0 | 3c8e (13) | BL, DL, FL, UL | 8 + 4 − 8 = 4 |
| 3 | `D2 F U' D` | U/D | F/B | 0 | 3c8e (13) | BL, DL, FL, UL | 8 + 4 − 8 = 4 |
| 4 | `D2 F U' D'` | U/D | F/B | 0 | 3c8e (12) | BL, DL, FL, UL | 8 + 4 − 8 = 4 |
| 5 | `D2 F' U D` | U/D | F/B | 0 | 3c8e (13) | BL, DL, FL, UL | 8 + 4 − 8 = 4 |
| 6 | `D2 F' U D'` | U/D | F/B | 0 | 3c8e (13) | BL, DL, FL, UL | 8 + 4 − 8 = 4 |
| 7 | `D2 F' U' D` | U/D | F/B | 0 | 3c8e (12) | BL, DL, FL, UL | 8 + 4 − 8 = 4 |
| 8 | `D2 F' U' D'` | U/D | F/B | 0 | 3c8e (13) | BL, DL, FL, UL | 8 + 4 − 8 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `D2 F U D` | 4c4e | **10** | 12 |
| 2 | `D2 F U D'` | 4c4e | **9** | 13 |
| 3 | `D2 F U' D` | 4c4e | **11** | 13 |
| 4 | `D2 F U' D'` | 4c4e | **10** | 12 |
| 5 | `D2 F' U D` | 4c4e | **11** | 13 |
| 6 | `D2 F' U D'` | 4c4e | **10** | 13 |
| 7 | `D2 F' U' D` | 4c4e | 12 | 12 |
| 8 | `D2 F' U' D'` | 4c4e | **11** | 13 |

Sub-12: 7 of 8 (#1, #2, #3, #4, #5, #6, #8). Best: 9.

```
D2 F U D F B' L2 B' L (L)          // #1: DR on F/B, 1 + 4 + 5 = 10
D2 F U D' F U2 F2 R (L)            // #2: DR on F/B, 1 + 4 + 4 = 9
D2 F U' D D2 F' B L2 B' R (L)      // #3: DR on F/B, 1 + 4 + 6 = 11
= D2 F U' D' F' B L2 B' R (L)      // merges into the EO: 10, the line of #4
D2 F U' D' F' B L2 B' R (L)        // #4: DR on F/B, 1 + 4 + 5 = 10
D2 F' U D F' B R2 D2 B' R (L)      // #5: DR on F/B, 1 + 4 + 6 = 11
D2 F' U D' L2 F U2 F2 R (L)        // #6: DR on F/B, 1 + 4 + 5 = 10
D2 F' U' D U2 F' B R2 D2 B' R (L)  // #7: DR on F/B, 1 + 4 + 7 = 12
= D2 F' U D F' B R2 D2 B' R (L)    // merges into the EO: 11, the line of #5
D2 F' U' D' R' F2 R2 U2 B L (L)    // #8: DR on F/B, 1 + 4 + 6 = 11
```

</details>

**18.**

```
F2 U R2 U2 F2 R2 U L2 D L2 U' R2 U' B2 U' B' R2 U L' B' D F2 L' F2 U  // scramble
(L) B' F D R  // NISS EO on R/L, 1 + 4: switch, so L' goes in front of the scramble
```

After the switch the R/L axis has 4 bad edges (the ones `B' F D R` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad orange edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `F D F2 U` | U/D | F/B | 0 | 6c6e (12) | BL, DL, UL | 6 + 4 − 6 = 4 |
| 2 | `F D F2 U'` | U/D | F/B | 0 | 6c6e (11) | BL, DL, UL | 6 + 4 − 6 = 4 |
| 3 | `F U L2 D` | U/D | F/B | 0 | 6c6e (12) | BL, DL, UL | 6 + 4 − 6 = 4 |
| 4 | `F U L2 D'` | U/D | F/B | 0 | 6c6e (11) | BL, DL, UL | 6 + 4 − 6 = 4 |
| 5 | `U F L2 D` | U/D | F/B | 0 | 8c6e (11) | BL, DL, UL | 6 + 4 − 6 = 4 |
| 6 | `U F L2 D'` | U/D | F/B | 0 | 8c6e (11) | BL, DL, UL | 6 + 4 − 6 = 4 |
| 7 | `U L2 F D` | U/D | F/B | 0 | 8c6e (12) | BL, DL, UL | 6 + 4 − 6 = 4 |
| 8 | `U L2 F D'` | U/D | F/B | 0 | 8c6e (13) | BL, DL, UL | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `F D F2 U` | 5c4e | 12 | 12 |
| 2 | `F D F2 U'` | 5c4e | 13 | 11 |
| 3 | `F U L2 D` | 5c4e | **11** | 12 |
| 4 | `F U L2 D'` | 5c4e | 12 | 11 |
| 5 | `U F L2 D` | 5c4e | 14 | 11 |
| 6 | `U F L2 D'` | 5c4e | 13 | 11 |
| 7 | `U L2 F D` | 7c4e | 13 | 12 |
| 8 | `U L2 F D'` | 7c4e | 14 | 13 |

Sub-12: 1 of 8 (#3). Best: 11.

```
F D F2 U R' F L2 B' R2 F R (L)     // #1: DR on F/B, 1 + 4 + 7 = 12
F U L2 D R' U2 B' R' U2 R (L)      // #3: DR on F/B, 1 + 4 + 6 = 11
F U L2 D' F R2 D2 R D2 F' R (L)    // #4: DR on F/B, 1 + 4 + 7 = 12
```

</details>

**19.**

```
D2 F2 U' R2 U F2 D' R2 D B2 U' R2 U F2 U' B' R2 U F' D R B' D2 R2 D  // scramble
(B') F R2 D B  // NISS EO on F/B, 1 + 4: switch, so B goes in front of the scramble
```

After the switch the F/B axis has 6 bad edges (the ones `F R2 D B` fixes). On the other two axes: 10 4-movers, a count of 10. A switch with a count of 10–12 gives a sub-12 40% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `B U F' R` | R/L | U/D | 2 | 4c2e (10) | BR, UB | 2 + 4 − 4 = 2 |
| 2 | `B U F' R'` | R/L | U/D | 2 | 4c2e (10) | BR, UB | 2 + 4 − 4 = 2 |
| 3 | `F' B U R` | R/L | U/D | 2 | 4c4e (11) | BR, UB | 4 + 4 − 4 = 4 |
| 4 | `F' B U R'` | R/L | U/D | 2 | 4c4e (12) | BR, UB | 4 + 4 − 4 = 4 |
| 5 | `F' R2 D' R` | R/L | U/D | 1 | 6c6e (12) | BL, BR, DB | 6 + 4 − 6 = 4 |
| 6 | `F' R2 D' R'` | R/L | U/D | 1 | 6c6e (12) | BL, BR, DB | 6 + 4 − 6 = 4 |
| 7 | `R F' D' R` | R/L | U/D | 1 | 5c8e (12) | BL, BR, DB | 8 + 4 − 6 = 6 |
| 8 | `R F' D' R'` | R/L | U/D | 1 | 5c8e (13) | BL, BR, DB | 8 + 4 − 6 = 6 |
| 9 | `R2 B D R` | R/L | U/D | 1 | 3c4e (11) | BL, UB | 4 + 4 − 4 = 4 |
| 10 | `R2 B D R'` | R/L | U/D | 1 | 3c4e (10) | BL, UB | 4 + 4 − 4 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `B U F' R` | 5c2e | 12 | 10 |
| 2 | `B U F' R'` | 5c2e | 13 | 10 |
| 3 | `F' B U R` | 5c4e | **11** | 11 |
| 4 | `F' B U R'` | 5c4e | 12 | 12 |
| 5 | `F' R2 D' R` | 8c4e | 13 | 12 |
| 6 | `F' R2 D' R'` | 8c4e | 12 | 12 |
| 7 | `R F' D' R` | 6c6e | 14 | 12 |
| 8 | `R F' D' R'` | 6c6e | 14 | 13 |
| 9 | `R2 B D R` | 5c4e | 12 | 11 |
| 10 | `R2 B D R'` | 5c4e | 13 | 10 |

Sub-12: 1 of 10 (#3). Best: 11.

```
B U F' R U' B' D2 R2 D' R2 B (B')      // #1: DR on U/D, 1 + 4 + 7 = 12
F' B U R F2 R2 F' U R2 F (B')          // #3: DR on U/D, 1 + 4 + 6 = 11
F' B U R' L2 B R2 B' D' L2 F (B')      // #4: DR on U/D, 1 + 4 + 7 = 12
F' R2 D' R' F L2 U' R2 U' R2 F (B')    // #6: DR on U/D, 1 + 4 + 7 = 12
R2 B D R U F U B2 U2 D' F (B')         // #9: DR on U/D, 1 + 4 + 7 = 12
```

</details>

**20.**

```
B2 U' F2 D B2 L2 D R2 F2 U F2 D2 R2 U' F' L' U2 B D F L2 D F' U2  // scramble
(L) D' L F' R  // NISS EO on R/L, 1 + 4: switch, so L' goes in front of the scramble
```

After the switch the R/L axis has 8 bad edges (the ones `D' L F' R` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad orange edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `U B L F` | F/B | U/D | 1 | 6c4e (12) | none | 4 + 4 − 0 = 8 |
| 2 | `U B L F'` | F/B | U/D | 1 | 6c4e (13) | none | 4 + 4 − 0 = 8 |
| 3 | `U B' L F` | F/B | U/D | 1 | 8c6e (13) | BL | 6 + 4 − 2 = 8 |
| 4 | `U B' L F'` | F/B | U/D | 1 | 8c6e (13) | BL | 6 + 4 − 2 = 8 |
| 5 | `F R' L U` | U/D | F/B | 2 | 4c6e (12) | DL, FL, UL | 6 + 4 − 6 = 4 |
| 6 | `F R' L U'` | U/D | F/B | 2 | 4c6e (12) | DL, FL, UL | 6 + 4 − 6 = 4 |
| 7 | `R' F L U` | U/D | F/B | 2 | 5c6e (12) | DL, FL, UL | 6 + 4 − 6 = 4 |
| 8 | `R' F L U'` | U/D | F/B | 2 | 5c6e (12) | DL, FL, UL | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `U B L F` | 7c8e | 12 | 12 |
| 2 | `U B L F'` | 7c8e | **11** | 13 |
| 3 | `U B' L F` | 8c8e | **11** | 13 |
| 4 | `U B' L F'` | 8c8e | 12 | 13 |
| 5 | `F R' L U` | 2c4e | 13 | 12 |
| 6 | `F R' L U'` | 2c4e | 13 | 12 |
| 7 | `R' F L U` | 5c4e | 13 | 12 |
| 8 | `R' F L U'` | 5c4e | 12 | 12 |

Sub-12: 2 of 8 (#2, #3). Best: 11.

```
U B L F D R B2 U L' D' R (L)       // #1: DR on U/D, 1 + 4 + 7 = 12
U B L F' L' U' R2 D R L (L)        // #2: DR on U/D, 1 + 4 + 6 = 11
U B' L F D R U L' D' R (L)         // #3: DR on U/D, 1 + 4 + 6 = 11
U B' L F' R2 U2 R' D L U' R (L)    // #4: DR on U/D, 1 + 4 + 7 = 12
R' F L U' L B R U2 R2 B' L (L)     // #8: DR on F/B, 1 + 4 + 7 = 12
```

</details>

**21.**

```
L2 B2 F2 U' F2 L2 D' B2 F2 U' R2 D' R2 U2 B' U R F2 U F D' R D2 L'  // scramble
(B') R' L2 U B  // NISS EO on F/B, 1 + 4: switch, so B goes in front of the scramble
```

After the switch the F/B axis has 4 bad edges (the ones `R' L2 U B` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `L U' D' R` | R/L | U/D | 0 | 8c8e (11) | BL, BR, DB, UB | 8 + 4 − 8 = 4 |
| 2 | `L U' D' R'` | R/L | U/D | 0 | 8c8e (11) | BL, BR, DB, UB | 8 + 4 − 8 = 4 |
| 3 | `L' U' D' R` | R/L | U/D | 0 | 8c8e (11) | BL, BR, DB, UB | 8 + 4 − 8 = 4 |
| 4 | `L' U' D' R'` | R/L | U/D | 0 | 8c8e (10) | BL, BR, DB, UB | 8 + 4 − 8 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `L U' D' R` | 7c4e | 13 | 11 |
| 2 | `L U' D' R'` | 7c4e | 14 | 11 |
| 3 | `L' U' D' R` | 7c4e | 12 | 11 |
| 4 | `L' U' D' R'` | 7c4e | **11** | 10 |

Sub-12: 1 of 4 (#4). Best: 11.

```
L' U' D' R R2 D L2 B' U2 D B (B')  // #3: DR on U/D, 1 + 4 + 7 = 12
= L' U' D' R' D L2 B' U2 D B (B')  // merges into the EO: 11, the line of #4
L' U' D' R' D L2 B' U2 D B (B')    // #4: DR on U/D, 1 + 4 + 6 = 11
```

</details>

**22.**

```
R2 D B2 D' B2 U2 R2 B2 L2 F2 D2 U F2 L' D F R2 D U2 B' R'  // scramble
(R) U R' U2 L  // NISS EO on R/L, 1 + 4: switch, so R' goes in front of the scramble
```

After the switch the R/L axis has 6 bad edges (the ones `U R' U2 L` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad red edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `L D' L' B` | F/B | U/D | 2 | 4c4e (11) | FR | 4 + 4 − 2 = 6 |
| 2 | `L D' L' B'` | F/B | U/D | 2 | 4c4e (12) | FR | 4 + 4 − 2 = 6 |
| 3 | `L' D' L' B` | F/B | U/D | 2 | 4c6e (11) | FR, UR | 6 + 4 − 4 = 6 |
| 4 | `L' D' L' B'` | F/B | U/D | 2 | 4c6e (11) | FR, UR | 6 + 4 − 4 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `L D' L' B` | 6c6e | **11** | 11 |
| 2 | `L D' L' B'` | 6c6e | 12 | 12 |
| 3 | `L' D' L' B` | 5c6e | 13 | 11 |
| 4 | `L' D' L' B'` | 5c6e | 12 | 11 |

Sub-12: 1 of 4 (#1). Best: 11.

```
L D' L' B U R' L2 D R L (R)            // #1: DR on U/D, 1 + 4 + 6 = 11
L D' L' B' B2 U R' L2 D R L (R)        // #2: DR on U/D, 1 + 4 + 7 = 12
= L D' L' B U R' L2 D R L (R)          // merges into the EO: 11, the line of #1
L' D' L' B' L' F2 U' F2 L' D2 R (R)    // #4: DR on U/D, 1 + 4 + 7 = 12
```

</details>

**23.**

```
L2 U' R2 D R2 U' L2 R2 B2 D2 L2 D2 U' F' R' U' L2 B2 U' R2 F2 U  // scramble
(R) D F R L  // NISS EO on R/L, 1 + 4: switch, so R' goes in front of the scramble
```

After the switch the R/L axis has 8 bad edges (the ones `D F R L` fixes). On the other two axes: 10 4-movers, a count of 10. A switch with a count of 10–12 gives a sub-12 40% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad red edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `F R' U' F` | F/B | U/D | 1 | 6c4e (13) | BR | 4 + 4 − 2 = 6 |
| 2 | `F R' U' F'` | F/B | U/D | 1 | 6c4e (12) | BR | 4 + 4 − 2 = 6 |
| 3 | `F2 L U F` | F/B | U/D | 1 | 5c6e (13) | DR, FR | 6 + 4 − 4 = 6 |
| 4 | `F2 L U F'` | F/B | U/D | 1 | 5c6e (12) | DR, FR | 6 + 4 − 4 = 6 |
| 5 | `L D R' F` | F/B | U/D | 2 | 7c8e (11) | BR, DR, FR, UR | 8 + 4 − 8 = 4 |
| 6 | `L D R' F'` | F/B | U/D | 2 | 7c8e (11) | BR, DR, FR, UR | 8 + 4 − 8 = 4 |
| 7 | `R' F2 U' F` | F/B | U/D | 1 | 6c6e (12) | BR | 6 + 4 − 2 = 8 |
| 8 | `R' F2 U' F'` | F/B | U/D | 1 | 6c6e (12) | BR | 6 + 4 − 2 = 8 |
| 9 | `R' L D F` | F/B | U/D | 2 | 6c8e (12) | BR, DR, FR | 8 + 4 − 6 = 6 |
| 10 | `R' L D F'` | F/B | U/D | 2 | 6c8e (12) | BR, DR, FR | 8 + 4 − 6 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `F R' U' F` | 6c6e | 13 | 13 |
| 2 | `F R' U' F'` | 6c6e | 13 | 12 |
| 3 | `F2 L U F` | 5c6e | **11** | 13 |
| 4 | `F2 L U F'` | 5c6e | 12 | 12 |
| 5 | `L D R' F` | 6c4e | 13 | 11 |
| 6 | `L D R' F'` | 6c4e | 13 | 11 |
| 7 | `R' F2 U' F` | 7c8e | **11** | 12 |
| 8 | `R' F2 U' F'` | 7c8e | **11** | 12 |
| 9 | `R' L D F` | 4c6e | 13 | 12 |
| 10 | `R' L D F'` | 4c6e | 13 | 12 |

Sub-12: 3 of 10 (#3, #7, #8). Best: 11.

```
F2 L U F L U L2 U D' R (R)          // #3: DR on U/D, 1 + 4 + 6 = 11
F2 L U F' R' D' R F2 U2 D' R (R)    // #4: DR on U/D, 1 + 4 + 7 = 12
R' F2 U' F R2 L2 F2 R D L (R)       // #7: DR on U/D, 1 + 4 + 6 = 11
R' F2 U' F' R2 L2 F2 R D L (R)      // #8: DR on U/D, 1 + 4 + 6 = 11
```

</details>

**24.**

```
F2 U2 F2 U F2 D' L2 U' F2 U2 R2 U' B' R2 U R D F L2 D U  // scramble
(R') U' B' R  // NISS EO on R/L, 1 + 3: switch, so R goes in front of the scramble
```

After the switch the R/L axis has 4 bad edges (the ones `U' B' R` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad red edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `L2 D F B` | F/B | U/D | 0 | 6c4e (11) | BR, FR | 4 + 4 − 4 = 4 |
| 2 | `L2 D F B'` | F/B | U/D | 0 | 6c4e (12) | BR, FR | 4 + 4 − 4 = 4 |
| 3 | `L2 D F' B` | F/B | U/D | 0 | 6c4e (11) | BR, FR | 4 + 4 − 4 = 4 |
| 4 | `L2 D F' B'` | F/B | U/D | 0 | 6c4e (12) | BR, FR | 4 + 4 − 4 = 4 |
| 5 | `L2 D' F B` | F/B | U/D | 0 | 6c4e (12) | BR, FR | 4 + 4 − 4 = 4 |
| 6 | `L2 D' F B'` | F/B | U/D | 0 | 6c4e (12) | BR, FR | 4 + 4 − 4 = 4 |
| 7 | `L2 D' F' B` | F/B | U/D | 0 | 6c4e (12) | BR, FR | 4 + 4 − 4 = 4 |
| 8 | `L2 D' F' B'` | F/B | U/D | 0 | 6c4e (12) | BR, FR | 4 + 4 − 4 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `L2 D F B` | 5c4e | 12 | 11 |
| 2 | `L2 D F B'` | 5c4e | 12 | 12 |
| 3 | `L2 D F' B` | 5c4e | 12 | 11 |
| 4 | `L2 D F' B'` | 5c4e | **11** | 12 |
| 5 | `L2 D' F B` | 5c4e | **11** | 12 |
| 6 | `L2 D' F B'` | 5c4e | 12 | 12 |
| 7 | `L2 D' F' B` | 5c4e | 12 | 12 |
| 8 | `L2 D' F' B'` | 5c4e | 13 | 12 |

Sub-12: 2 of 8 (#4, #5). Best: 11.

```
L2 D F B U D R U R' U2 R (R')         // #1: DR on U/D, 1 + 4 + 7 = 12
L2 D F B' F2 U2 F2 L F2 U' L (R')     // #2: DR on U/D, 1 + 4 + 7 = 12
= L2 D F' B' U2 F2 L F2 U' L (R')     // merges into the EO: 11, the line of #4
L2 D F' B R L2 F2 D F2 B2 R (R')      // #3: DR on U/D, 1 + 4 + 7 = 12
L2 D F' B' U2 F2 L F2 U' L (R')       // #4: DR on U/D, 1 + 4 + 6 = 11
L2 D' F B D2 F2 R' F2 D' R (R')       // #5: DR on U/D, 1 + 4 + 6 = 11
L2 D' F B' B2 D2 F2 R' F2 D' R (R')   // #6: DR on U/D, 1 + 4 + 7 = 12
= L2 D' F B D2 F2 R' F2 D' R (R')     // merges into the EO: 11, the line of #5
L2 D' F' B U2 D2 L B2 U2 D' R (R')    // #7: DR on U/D, 1 + 4 + 7 = 12
```

</details>

**25.**

```
D B2 U B2 L2 D2 B2 L2 F2 D R2 D' B' L' D R2 F U2 L B' F  // scramble
(B') B D F  // NISS EO on F/B, 1 + 3: switch, so B goes in front of the scramble
```

After the switch the F/B axis has 8 bad edges (the ones `B D F` fixes). On the other two axes: 10 4-movers, a count of 10. A switch with a count of 10–12 gives a sub-12 40% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `B' D' F R` | R/L | U/D | 2 | 4c4e (9) | BL, BR, DB | 4 + 4 − 6 = 2 |
| 2 | `B' D' F R'` | R/L | U/D | 2 | 4c4e (10) | BL, BR, DB | 4 + 4 − 6 = 2 |
| 3 | `F B' D' R` | R/L | U/D | 2 | 5c4e (13) | BL, BR, DB | 4 + 4 − 6 = 2 |
| 4 | `F B' D' R'` | R/L | U/D | 2 | 5c4e (12) | BL, BR, DB | 4 + 4 − 6 = 2 |
| 5 | `F R2 U R` | R/L | U/D | 1 | 8c4e (12) | BL | 4 + 4 − 2 = 6 |
| 6 | `F R2 U R'` | R/L | U/D | 1 | 8c4e (12) | BL | 4 + 4 − 2 = 6 |
| 7 | `R' F U R` | R/L | U/D | 1 | 6c4e (12) | none | 4 + 4 − 0 = 8 |
| 8 | `R' F U R'` | R/L | U/D | 1 | 6c4e (12) | none | 4 + 4 − 0 = 8 |
| 9 | `R2 B' U' R` | R/L | U/D | 1 | 3c4e (11) | BL, BR | 4 + 4 − 4 = 4 |
| 10 | `R2 B' U' R'` | R/L | U/D | 1 | 3c4e (10) | BL, BR | 4 + 4 − 4 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `B' D' F R` | 5c2e | 13 | 9 |
| 2 | `B' D' F R'` | 5c2e | 13 | 10 |
| 3 | `F B' D' R` | 3c2e | **10** | 13 |
| 4 | `F B' D' R'` | 3c2e | **11** | 12 |
| 5 | `F R2 U R` | 6c6e | 12 | 12 |
| 6 | `F R2 U R'` | 6c6e | 13 | 12 |
| 7 | `R' F U R` | 5c8e | 14 | 12 |
| 8 | `R' F U R'` | 5c8e | 13 | 12 |
| 9 | `R2 B' U' R` | 6c4e | 13 | 11 |
| 10 | `R2 B' U' R'` | 6c4e | 13 | 10 |

Sub-12: 2 of 10 (#3, #4). Best: 10.

```
F B' D' R U' D' F' D' F (B')       // #3: DR on U/D, 1 + 4 + 5 = 10
F B' D' R' R2 U' D' F' D' F (B')   // #4: DR on U/D, 1 + 4 + 6 = 11
= F B' D' R U' D' F' D' F (B')     // merges into the EO: 10, the line of #3
F R2 U R U' B U D2 F' D' F (B')    // #5: DR on U/D, 1 + 4 + 7 = 12
```

</details>

**26.**

```
U' R2 F2 U' L2 U' B2 U L2 R2 U B2 U F' L F L B' D2 R D U'  // scramble
(B') D2 R B  // NISS EO on F/B, 1 + 3: switch, so B goes in front of the scramble
```

After the switch the F/B axis has 4 bad edges (the ones `D2 R B` fixes). On the other two axes: 10 4-movers, a count of 10. A switch with a count of 10–12 gives a sub-12 40% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `D' R2 B' R` | R/L | U/D | 1 | 6c6e (11) | BL, BR, UB | 6 + 4 − 6 = 4 |
| 2 | `D' R2 B' R'` | R/L | U/D | 1 | 6c6e (12) | BL, BR, UB | 6 + 4 − 6 = 4 |
| 3 | `R D' B' R` | R/L | U/D | 1 | 7c4e (13) | BL, BR, UB | 4 + 4 − 6 = 2 |
| 4 | `R D' B' R'` | R/L | U/D | 1 | 7c4e (12) | BL, BR, UB | 4 + 4 − 6 = 2 |
| 5 | `R2 U B R` | R/L | U/D | 1 | 5c4e (12) | BL | 4 + 4 − 2 = 6 |
| 6 | `R2 U B R'` | R/L | U/D | 1 | 5c4e (11) | BL | 4 + 4 − 2 = 6 |
| 7 | `U D' F R` | R/L | U/D | 1 | 5c4e (12) | UB | 4 + 4 − 2 = 6 |
| 8 | `U D' F R'` | R/L | U/D | 1 | 5c4e (12) | UB | 4 + 4 − 2 = 6 |
| 9 | `U F D' R` | R/L | U/D | 1 | 6c6e (12) | BL, DB, UB | 6 + 4 − 6 = 4 |
| 10 | `U F D' R'` | R/L | U/D | 1 | 6c6e (13) | BL, DB, UB | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `D' R2 B' R` | 5c4e | **11** | 11 |
| 2 | `D' R2 B' R'` | 5c4e | 12 | 12 |
| 3 | `R D' B' R` | 4c2e | 12 | 13 |
| 4 | `R D' B' R'` | 4c2e | 13 | 12 |
| 5 | `R2 U B R` | 6c6e | 12 | 12 |
| 6 | `R2 U B R'` | 6c6e | 12 | 11 |
| 7 | `U D' F R` | 5c6e | 14 | 12 |
| 8 | `U D' F R'` | 5c6e | 13 | 12 |
| 9 | `U F D' R` | 6c4e | 12 | 12 |
| 10 | `U F D' R'` | 6c4e | 13 | 13 |

Sub-12: 1 of 10 (#1). Best: 11.

```
D' R2 B' R B2 U2 F R2 D F (B')        // #1: DR on U/D, 1 + 4 + 6 = 11
D' R2 B' R' D B U2 L2 U' R2 F (B')    // #2: DR on U/D, 1 + 4 + 7 = 12
R D' B' R F2 L2 F' D' F2 U' F (B')    // #3: DR on U/D, 1 + 4 + 7 = 12
R2 U B R B' U' F D L2 D2 F (B')       // #5: DR on U/D, 1 + 4 + 7 = 12
R2 U B R' D2 R2 B U' F D' F (B')      // #6: DR on U/D, 1 + 4 + 7 = 12
U F D' R U2 F R2 D F D B (B')         // #9: DR on U/D, 1 + 4 + 7 = 12
```

</details>

**27.**

```
F2 D B2 U' R2 B2 D F2 U F2 U' F2 D' R2 F' D2 L D' U L' B2 D L2  // scramble
(B) U2 D' L F  // NISS EO on F/B, 1 + 4: switch, so B' goes in front of the scramble
```

After the switch the F/B axis has 4 bad edges (the ones `U2 D' L F` fixes). On the other two axes: 6 4-movers, a count of 6. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `L' B2 D L` | R/L | U/D | 0 | 4c4e (10) | BL, BR | 4 + 4 − 4 = 4 |
| 2 | `L' B2 D L'` | R/L | U/D | 0 | 4c4e (11) | BL, BR | 4 + 4 − 4 = 4 |
| 3 | `L2 B U' L` | R/L | U/D | 1 | 6c2e (12) | none | 2 + 4 − 0 = 6 |
| 4 | `L2 B U' L'` | R/L | U/D | 1 | 6c2e (13) | none | 2 + 4 − 0 = 6 |
| 5 | `L2 U' B2 L` | R/L | U/D | 0 | 5c4e (11) | BL, BR | 4 + 4 − 4 = 4 |
| 6 | `L2 U' B2 L'` | R/L | U/D | 0 | 5c4e (11) | BL, BR | 4 + 4 − 4 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `L' B2 D L` | 4c4e | **10** | 10 |
| 2 | `L' B2 D L'` | 4c4e | **9** | 11 |
| 3 | `L2 B U' L` | 7c6e | 14 | 12 |
| 4 | `L2 B U' L'` | 7c6e | 14 | 13 |
| 5 | `L2 U' B2 L` | 8c4e | 14 | 11 |
| 6 | `L2 U' B2 L'` | 8c4e | 13 | 11 |

Sub-12: 2 of 6 (#1, #2). Best: 9.

```
L' B2 D L L2 F2 U D2 F (B)  // #1: DR on U/D, 1 + 4 + 5 = 10
= L' B2 D L' F2 U D2 F (B)  // merges into the EO: 9, the line of #2
L' B2 D L' F2 U D2 F (B)    // #2: DR on U/D, 1 + 4 + 4 = 9
```

</details>

**28.**

```
F2 U' B2 U2 B2 R2 D U2 F2 L2 D2 L2 U F2 F' L' D2 F2 R' B D F' D  // scramble
(B) L U' L' F  // NISS EO on F/B, 1 + 4: switch, so B' goes in front of the scramble
```

After the switch the F/B axis has 4 bad edges (the ones `L U' L' F` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `R2 B L' U` | U/D | R/L | 1 | 7c4e (12) | DB, UB | 4 + 4 − 4 = 4 |
| 2 | `R2 B L' U'` | U/D | R/L | 1 | 7c4e (11) | DB, UB | 4 + 4 − 4 = 4 |
| 3 | `R2 L' B U` | U/D | R/L | 1 | 6c4e (12) | DB | 4 + 4 − 2 = 6 |
| 4 | `R2 L' B U'` | U/D | R/L | 1 | 6c4e (11) | DB | 4 + 4 − 2 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `R2 B L' U` | 4c4e | 13 | 12 |
| 2 | `R2 B L' U'` | 4c4e | 12 | 11 |
| 3 | `R2 L' B U` | 4c6e | **11** | 12 |
| 4 | `R2 L' B U'` | 4c6e | **10** | 11 |

Sub-12: 2 of 4 (#3, #4). Best: 10.

```
R2 B L' U' L2 U2 L' D2 B2 R B (B)    // #2: DR on R/L, 1 + 4 + 7 = 12
R2 L' B U U2 B L2 F2 L F (B)         // #3: DR on R/L, 1 + 4 + 6 = 11
= R2 L' B U' B L2 F2 L F (B)         // merges into the EO: 10, the line of #4
R2 L' B U' B L2 F2 L F (B)           // #4: DR on R/L, 1 + 4 + 5 = 10
```

</details>

**29.**

```
D L2 D R2 U B2 D B2 F2 D2 U' L2 F' D' R' U F2 U B' L2 D  // scramble
(U') U F R2 D  // NISS EO on U/D, 1 + 4: switch, so U goes in front of the scramble
```

After the switch the U/D axis has 6 bad edges (the ones `U F R2 D` fixes). On the other two axes: 6 4-movers, a count of 6. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of U/D in the EO | Linear case on the DR axis (turns in all) | Bad white edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `L' D2 F L` | R/L | F/B | 0 | 7c4e (12) | UR | 4 + 4 − 2 = 6 |
| 2 | `L' D2 F L'` | R/L | F/B | 0 | 7c4e (11) | UR | 4 + 4 − 2 = 6 |
| 3 | `L2 B' D2 L` | R/L | F/B | 0 | 5c4e (10) | UR | 4 + 4 − 2 = 6 |
| 4 | `L2 B' D2 L'` | R/L | F/B | 0 | 5c4e (10) | UR | 4 + 4 − 2 = 6 |
| 5 | `L2 D B' L` | R/L | F/B | 1 | 5c4e (11) | UR | 4 + 4 − 2 = 6 |
| 6 | `L2 D B' L'` | R/L | F/B | 1 | 5c4e (10) | UR | 4 + 4 − 2 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `L' D2 F L` | 8c6e | 12 | 12 |
| 2 | `L' D2 F L'` | 8c6e | 13 | 11 |
| 3 | `L2 B' D2 L` | 6c6e | 12 | 10 |
| 4 | `L2 B' D2 L'` | 6c6e | **11** | 10 |
| 5 | `L2 D B' L` | 7c6e | 13 | 11 |
| 6 | `L2 D B' L'` | 7c6e | 12 | 10 |

Sub-12: 1 of 6 (#4). Best: 11.

```
L' D2 F L R2 B U' R2 F2 L2 U (U')    // #1: DR on F/B, 1 + 4 + 7 = 12
L2 B' D2 L L2 B' U D F B2 D (U')     // #3: DR on F/B, 1 + 4 + 7 = 12
= L2 B' D2 L' B' U D F B2 D (U')     // merges into the EO: 11, the line of #4
L2 B' D2 L' B' U D F B2 D (U')       // #4: DR on F/B, 1 + 4 + 6 = 11
L2 D B' L' U' L2 F D' R2 B U (U')    // #6: DR on F/B, 1 + 4 + 7 = 12
```

</details>

**30.**

```
U' B2 U' B2 U' L2 B2 U2 L2 D' R2 U2 L' F' L' R U' F2 L F R'  // scramble
(B') F' R2 L' B  // NISS EO on F/B, 1 + 4: switch, so B goes in front of the scramble
```

After the switch the F/B axis has 6 bad edges (the ones `F' R2 L' B` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `R2 B L' U` | U/D | R/L | 1 | 5c4e (11) | BL, UB | 4 + 4 − 4 = 4 |
| 2 | `R2 B L' U'` | U/D | R/L | 1 | 5c4e (12) | BL, UB | 4 + 4 − 4 = 4 |
| 3 | `R2 L' B U` | U/D | R/L | 1 | 5c4e (12) | BL, BR, UB | 4 + 4 − 6 = 2 |
| 4 | `R2 L' B U'` | U/D | R/L | 1 | 5c4e (12) | BL, BR, UB | 4 + 4 − 6 = 2 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `R2 B L' U` | 4c4e | **10** | 11 |
| 2 | `R2 B L' U'` | 4c4e | **11** | 12 |
| 3 | `R2 L' B U` | 5c2e | 13 | 12 |
| 4 | `R2 L' B U'` | 5c2e | 13 | 12 |

Sub-12: 2 of 4 (#1, #2). Best: 10.

```
R2 B L' U R2 U2 R U2 B (B')         // #1: DR on R/L, 1 + 4 + 5 = 10
R2 B L' U' D2 L2 D2 R' D2 F (B')    // #2: DR on R/L, 1 + 4 + 6 = 11
```

</details>

**31.**

```
L2 B2 L2 U F2 U' F2 L2 U' L2 D' F2 R2 U' F' R B' F' R' U2 B2 D L'  // scramble
(R) U L' U' L  // NISS EO on R/L, 1 + 4: switch, so R' goes in front of the scramble
```

After the switch the R/L axis has 2 bad edges (the ones `U L' U' L` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad red edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `B2 L' F' U` | U/D | F/B | 1 | 5c4e (12) | DR, FR, UR | 4 + 4 − 6 = 2 |
| 2 | `B2 L' F' U'` | U/D | F/B | 1 | 5c4e (12) | DR, FR, UR | 4 + 4 − 6 = 2 |
| 3 | `L F R2 D` | U/D | F/B | 1 | 7c4e (11) | DR, FR, UR | 4 + 4 − 6 = 2 |
| 4 | `L F R2 D'` | U/D | F/B | 1 | 7c4e (12) | DR, FR, UR | 4 + 4 − 6 = 2 |
| 5 | `L' F' B2 U` | U/D | F/B | 1 | 5c4e (12) | DR, FR, UR | 4 + 4 − 6 = 2 |
| 6 | `L' F' B2 U'` | U/D | F/B | 1 | 5c4e (12) | DR, FR, UR | 4 + 4 − 6 = 2 |
| 7 | `R' L F D` | U/D | F/B | 2 | 7c8e (11) | DR, FR, UR | 8 + 4 − 6 = 6 |
| 8 | `R' L F D'` | U/D | F/B | 2 | 7c8e (10) | DR, FR, UR | 8 + 4 − 6 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `B2 L' F' U` | 4c2e | **11** | 12 |
| 2 | `B2 L' F' U'` | 4c2e | 12 | 12 |
| 3 | `L F R2 D` | 8c2e | 14 | 11 |
| 4 | `L F R2 D'` | 8c2e | 14 | 12 |
| 5 | `L' F' B2 U` | 5c2e | 14 | 12 |
| 6 | `L' F' B2 U'` | 5c2e | 14 | 12 |
| 7 | `R' L F D` | 5c6e | 13 | 11 |
| 8 | `R' L F D'` | 5c6e | 12 | 10 |

Sub-12: 1 of 8 (#1). Best: 11.

```
B2 L' F' U B' L D2 B' D2 L (R)        // #1: DR on F/B, 1 + 4 + 6 = 11
B2 L' F' U' D2 F' R D2 F' D2 R (R)    // #2: DR on F/B, 1 + 4 + 7 = 12
R' L F D' U2 R U2 L D2 B R (R)        // #8: DR on F/B, 1 + 4 + 7 = 12
```

</details>

**32.**

```
R2 B2 U' R2 U2 R2 B2 U' L2 D' L2 U L2 B' L F' D' B2 D B' L D B2  // scramble
(B) R2 U L' F  // NISS EO on F/B, 1 + 4: switch, so B' goes in front of the scramble
```

After the switch the F/B axis has 4 bad edges (the ones `R2 U L' F` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `F' L' U2 R` | R/L | U/D | 1 | 6c4e (13) | BL | 4 + 4 − 2 = 6 |
| 2 | `F' L' U2 R'` | R/L | U/D | 1 | 6c4e (13) | BL | 4 + 4 − 2 = 6 |
| 3 | `F' R' F2 L` | R/L | U/D | 1 | 6c4e (13) | BL | 4 + 4 − 2 = 6 |
| 4 | `F' R' F2 L'` | R/L | U/D | 1 | 6c4e (13) | BL | 4 + 4 − 2 = 6 |
| 5 | `L' F' U2 R` | R/L | U/D | 1 | 5c4e (12) | BL, UB | 4 + 4 − 4 = 4 |
| 6 | `L' F' U2 R'` | R/L | U/D | 1 | 5c4e (12) | BL, UB | 4 + 4 − 4 = 4 |
| 7 | `L' U2 F' R` | R/L | U/D | 1 | 4c6e (12) | BL, BR, UB | 6 + 4 − 6 = 4 |
| 8 | `L' U2 F' R'` | R/L | U/D | 1 | 4c6e (12) | BL, BR, UB | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `F' L' U2 R` | 4c6e | 14 | 13 |
| 2 | `F' L' U2 R'` | 4c6e | 13 | 13 |
| 3 | `F' R' F2 L` | 4c6e | 13 | 13 |
| 4 | `F' R' F2 L'` | 4c6e | 13 | 13 |
| 5 | `L' F' U2 R` | 3c4e | **11** | 12 |
| 6 | `L' F' U2 R'` | 3c4e | 12 | 12 |
| 7 | `L' U2 F' R` | 2c4e | 13 | 12 |
| 8 | `L' U2 F' R'` | 2c4e | 13 | 12 |

Sub-12: 1 of 8 (#5). Best: 11.

```
L' F' U2 R U2 F R2 F U F (B)      // #5: DR on U/D, 1 + 4 + 6 = 11
L' F' U2 R' R2 U2 F R2 F U F (B)  // #6: DR on U/D, 1 + 4 + 7 = 12
= L' F' U2 R U2 F R2 F U F (B)    // merges into the EO: 11, the line of #5
```

</details>

**33.**

```
D2 R2 D' R2 B2 D' R2 B2 D' F2 L2 U2 R' U L2 R2 B' F2 L B R2 U'  // scramble
(D) U' R2 B' D  // NISS EO on U/D, 1 + 4: switch, so D' goes in front of the scramble
```

After the switch the U/D axis has 6 bad edges (the ones `U' R2 B' D` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of U/D in the EO | Linear case on the DR axis (turns in all) | Bad yellow edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `D F' L' F` | F/B | R/L | 1 | 6c4e (12) | DR | 4 + 4 − 2 = 6 |
| 2 | `D F' L' F'` | F/B | R/L | 1 | 6c4e (12) | DR | 4 + 4 − 2 = 6 |
| 3 | `D' F R F` | F/B | R/L | 1 | 5c4e (11) | DR | 4 + 4 − 2 = 6 |
| 4 | `D' F R F'` | F/B | R/L | 1 | 5c4e (12) | DR | 4 + 4 − 2 = 6 |
| 5 | `U B' L' B` | F/B | R/L | 1 | 7c4e (13) | DB, DF | 4 + 4 − 4 = 4 |
| 6 | `U B' L' B'` | F/B | R/L | 1 | 7c4e (12) | DB, DF | 4 + 4 − 4 = 4 |
| 7 | `U' B R B` | F/B | R/L | 1 | 5c4e (12) | DB, DF | 4 + 4 − 4 = 4 |
| 8 | `U' B R B'` | F/B | R/L | 1 | 5c4e (12) | DB, DF | 4 + 4 − 4 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `D F' L' F` | 7c6e | 12 | 12 |
| 2 | `D F' L' F'` | 7c6e | 13 | 12 |
| 3 | `D' F R F` | 5c6e | 12 | 11 |
| 4 | `D' F R F'` | 5c6e | 13 | 12 |
| 5 | `U B' L' B` | 4c4e | **10** | 13 |
| 6 | `U B' L' B'` | 4c4e | **11** | 12 |
| 7 | `U' B R B` | 3c4e | 13 | 12 |
| 8 | `U' B R B'` | 3c4e | 12 | 12 |

Sub-12: 2 of 8 (#5, #6). Best: 10.

```
D F' L' F L F2 U' L' F2 B2 U (D)    // #1: DR on R/L, 1 + 4 + 7 = 12
D' F R F R' L2 D2 U' F2 L' D (D)    // #3: DR on R/L, 1 + 4 + 7 = 12
U B' L' B D R' U2 L D (D)           // #5: DR on R/L, 1 + 4 + 5 = 10
U B' L' B' F2 U L' D2 R U (D)       // #6: DR on R/L, 1 + 4 + 6 = 11
U' B R B' R L2 D R' F2 B2 U (D)     // #8: DR on R/L, 1 + 4 + 7 = 12
```

</details>

**34.**

```
L2 U2 R2 U L2 F2 U R2 U' R2 U L2 U' L' D' B' U2 L' D2 B' R' D U2  // scramble
(L) L' U' D2 R  // NISS EO on R/L, 1 + 4: switch, so L' goes in front of the scramble
```

After the switch the R/L axis has 6 bad edges (the ones `L' U' D2 R` fixes). On the other two axes: 6 4-movers, a count of 6. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad orange edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `D' R2 F D` | U/D | F/B | 0 | 4c6e (12) | FL, UL | 6 + 4 − 4 = 6 |
| 2 | `D' R2 F D'` | U/D | F/B | 0 | 4c6e (13) | FL, UL | 6 + 4 − 4 = 6 |
| 3 | `D2 B' R2 D` | U/D | F/B | 0 | 7c6e (12) | FL, UL | 6 + 4 − 4 = 6 |
| 4 | `D2 B' R2 D'` | U/D | F/B | 0 | 7c6e (11) | FL, UL | 6 + 4 − 4 = 6 |
| 5 | `D2 R B' D` | U/D | F/B | 1 | 5c8e (12) | BL, DL, FL, UL | 8 + 4 − 8 = 4 |
| 6 | `D2 R B' D'` | U/D | F/B | 1 | 5c8e (11) | BL, DL, FL, UL | 8 + 4 − 8 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `D' R2 F D` | 7c6e | 13 | 12 |
| 2 | `D' R2 F D'` | 7c6e | 13 | 13 |
| 3 | `D2 B' R2 D` | 6c6e | 14 | 12 |
| 4 | `D2 B' R2 D'` | 6c6e | 13 | 11 |
| 5 | `D2 R B' D` | 3c4e | 12 | 12 |
| 6 | `D2 R B' D'` | 3c4e | **11** | 11 |

Sub-12: 1 of 6 (#6). Best: 11.

```
D2 R B' D D2 B' L F U2 B2 R (L)  // #5: DR on F/B, 1 + 4 + 7 = 12
= D2 R B' D' B' L F U2 B2 R (L)  // merges into the EO: 11, the line of #6
D2 R B' D' B' L F U2 B2 R (L)    // #6: DR on F/B, 1 + 4 + 6 = 11
```

</details>

**35.**

```
F2 R2 D' R2 B2 U B2 F2 L2 F2 U2 R2 D2 U' B' U' R2 B R U' R2 D2  // scramble
(L') D' B' U' R  // NISS EO on R/L, 1 + 4: switch, so L goes in front of the scramble
```

After the switch the R/L axis has 4 bad edges (the ones `D' B' U' R` fixes). On the other two axes: 10 4-movers, a count of 10. A switch with a count of 10–12 gives a sub-12 40% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad orange edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `B' U2 R B` | F/B | U/D | 1 | 4c4e (8) | BL, DL | 4 + 4 − 4 = 4 |
| 2 | `B' U2 R B'` | F/B | U/D | 1 | 4c4e (9) | BL, DL | 4 + 4 − 4 = 4 |
| 3 | `B2 L' U2 B` | F/B | U/D | 1 | 4c6e (12) | BL | 6 + 4 − 2 = 8 |
| 4 | `B2 L' U2 B'` | F/B | U/D | 1 | 4c6e (11) | BL | 6 + 4 − 2 = 8 |
| 5 | `B2 U L' B` | F/B | U/D | 1 | 6c6e (12) | BL, FL | 6 + 4 − 4 = 6 |
| 6 | `B2 U L' B'` | F/B | U/D | 1 | 6c6e (12) | BL, FL | 6 + 4 − 4 = 6 |
| 7 | `U' D F' U` | U/D | F/B | 0 | 8c4e (12) | BL, DL | 4 + 4 − 4 = 4 |
| 8 | `U' D F' U'` | U/D | F/B | 0 | 8c4e (12) | BL, DL | 4 + 4 − 4 = 4 |
| 9 | `U' D' F' U` | U/D | F/B | 0 | 8c4e (13) | BL, DL | 4 + 4 − 4 = 4 |
| 10 | `U' D' F' U'` | U/D | F/B | 0 | 8c4e (12) | BL, DL | 4 + 4 − 4 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `B' U2 R B` | 4c4e | **11** | 8 |
| 2 | `B' U2 R B'` | 4c4e | **11** | 9 |
| 3 | `B2 L' U2 B` | 7c8e | 13 | 12 |
| 4 | `B2 L' U2 B'` | 7c8e | 13 | 11 |
| 5 | `B2 U L' B` | 6c6e | 13 | 12 |
| 6 | `B2 U L' B'` | 6c6e | 13 | 12 |
| 7 | `U' D F' U` | 7c4e | 12 | 12 |
| 8 | `U' D F' U'` | 7c4e | 13 | 12 |
| 9 | `U' D' F' U` | 6c4e | 12 | 13 |
| 10 | `U' D' F' U'` | 6c4e | 13 | 12 |

Sub-12: 2 of 10 (#1, #2). Best: 11.

```
B' U2 R B U F2 U2 R2 D L (L')        // #1: DR on U/D, 1 + 4 + 6 = 11
B' U2 R B' U D2 B2 D B2 R (L')       // #2: DR on U/D, 1 + 4 + 6 = 11
U' D F' U B' L' B L' F' B L (L')     // #7: DR on F/B, 1 + 4 + 7 = 12
U' D' F' U L' U2 B' R U2 B L (L')    // #9: DR on F/B, 1 + 4 + 7 = 12
```

</details>

**36.**

```
R2 D2 F2 D L2 U' F2 D B2 U L2 U2 L2 B2 B' R B' U B D' L' R B'  // scramble
(B) F U2 D' B  // NISS EO on F/B, 1 + 4: switch, so B' goes in front of the scramble
```

After the switch the F/B axis has 6 bad edges (the ones `F U2 D' B` fixes). On the other two axes: 4 4-movers, a count of 4. A switch with a count of 2–4 gives a sub-12 15% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `U' F R' D` | U/D | R/L | 1 | 4c6e (12) | DB, UB | 6 + 4 − 4 = 6 |
| 2 | `U' F R' D'` | U/D | R/L | 1 | 4c6e (12) | DB, UB | 6 + 4 − 4 = 6 |
| 3 | `U' R' F2 D` | U/D | R/L | 0 | 4c6e (12) | DB, UB | 6 + 4 − 4 = 6 |
| 4 | `U' R' F2 D'` | U/D | R/L | 0 | 4c6e (12) | DB, UB | 6 + 4 − 4 = 6 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `U' F R' D` | 6c6e | **11** | 12 |
| 2 | `U' F R' D'` | 6c6e | **11** | 12 |
| 3 | `U' R' F2 D` | 5c6e | 13 | 12 |
| 4 | `U' R' F2 D'` | 5c6e | 12 | 12 |

Sub-12: 2 of 4 (#1, #2). Best: 11.

```
U' F R' D R U2 B' F L F (B)         // #1: DR on R/L, 1 + 4 + 6 = 11
U' F R' D' R U2 B' F L F (B)        // #2: DR on R/L, 1 + 4 + 6 = 11
U' R' F2 D' R F2 L' F L U2 B (B)    // #4: DR on R/L, 1 + 4 + 7 = 12
```

</details>

**37.**

```
L2 B2 D' F2 D2 R2 B2 L2 R2 U' F2 R2 U L' R' F' L' U B F D2 L' D  // scramble
(R') U' B2 R  // NISS EO on R/L, 1 + 3: switch, so R goes in front of the scramble
```

After the switch the R/L axis has 4 bad edges (the ones `U' B2 R` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad red edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `B' D' L2 F` | F/B | U/D | 0 | 5c2e (12) | DR | 2 + 4 − 2 = 4 |
| 2 | `B' D' L2 F'` | F/B | U/D | 0 | 5c2e (12) | DR | 2 + 4 − 2 = 4 |
| 3 | `B' L2 D' F` | F/B | U/D | 0 | 5c2e (12) | DR | 2 + 4 − 2 = 4 |
| 4 | `B' L2 D' F'` | F/B | U/D | 0 | 5c2e (12) | DR | 2 + 4 − 2 = 4 |
| 5 | `D' B' L2 F` | F/B | U/D | 0 | 6c2e (12) | DR | 2 + 4 − 2 = 4 |
| 6 | `D' B' L2 F'` | F/B | U/D | 0 | 6c2e (12) | DR | 2 + 4 − 2 = 4 |
| 7 | `D' F' D2 B` | F/B | U/D | 0 | 6c2e (12) | DR | 2 + 4 − 2 = 4 |
| 8 | `D' F' D2 B'` | F/B | U/D | 0 | 6c2e (12) | DR | 2 + 4 − 2 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `B' D' L2 F` | 4c4e | 12 | 12 |
| 2 | `B' D' L2 F'` | 4c4e | **11** | 12 |
| 3 | `B' L2 D' F` | 5c4e | 14 | 12 |
| 4 | `B' L2 D' F'` | 5c4e | 14 | 12 |
| 5 | `D' B' L2 F` | 4c4e | 13 | 12 |
| 6 | `D' B' L2 F'` | 4c4e | 13 | 12 |
| 7 | `D' F' D2 B` | 4c4e | 13 | 12 |
| 8 | `D' F' D2 B'` | 4c4e | 13 | 12 |

Sub-12: 1 of 8 (#2). Best: 11.

```
B' D' L2 F B2 L2 D B2 R2 D2 R (R')    // #1: DR on U/D, 1 + 4 + 7 = 12
B' D' L2 F' R2 U B2 R2 D2 L (R')      // #2: DR on U/D, 1 + 4 + 6 = 11
```

</details>

**38.**

```
U R2 F2 D2 L2 F2 D F2 U B2 U' B2 L2 R2 U' L' D B' F D2 U' R U2 B U'  // scramble
(B') R L' F  // NISS EO on F/B, 1 + 3: switch, so B goes in front of the scramble
```

After the switch the F/B axis has 4 bad edges (the ones `R L' F` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `U L B2 R` | R/L | U/D | 0 | 2c6e (13) | BL, BR, UB | 6 + 4 − 6 = 4 |
| 2 | `U L B2 R'` | R/L | U/D | 0 | 2c6e (13) | BL, BR, UB | 6 + 4 − 6 = 4 |
| 3 | `U R D2 L` | R/L | U/D | 0 | 2c6e (12) | BL, BR, UB | 6 + 4 − 6 = 4 |
| 4 | `U R D2 L'` | R/L | U/D | 0 | 2c6e (13) | BL, BR, UB | 6 + 4 − 6 = 4 |
| 5 | `U' L B2 R` | R/L | U/D | 0 | 4c6e (12) | BL, BR, UB | 6 + 4 − 6 = 4 |
| 6 | `U' L B2 R'` | R/L | U/D | 0 | 4c6e (11) | BL, BR, UB | 6 + 4 − 6 = 4 |
| 7 | `U' R D2 L` | R/L | U/D | 0 | 4c6e (12) | BL, BR, UB | 6 + 4 − 6 = 4 |
| 8 | `U' R D2 L'` | R/L | U/D | 0 | 4c6e (11) | BL, BR, UB | 6 + 4 − 6 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `U L B2 R` | 5c4e | 12 | 13 |
| 2 | `U L B2 R'` | 5c4e | 12 | 13 |
| 3 | `U R D2 L` | 5c4e | 12 | 12 |
| 4 | `U R D2 L'` | 5c4e | 13 | 13 |
| 5 | `U' L B2 R` | 5c4e | **11** | 12 |
| 6 | `U' L B2 R'` | 5c4e | 12 | 11 |
| 7 | `U' R D2 L` | 5c4e | 12 | 12 |
| 8 | `U' R D2 L'` | 5c4e | **11** | 11 |

Sub-12: 2 of 8 (#5, #8). Best: 11.

```
U L B2 R U' F' R2 U' F U2 F (B')     // #1: DR on U/D, 1 + 4 + 7 = 12
U L B2 R' U2 F U F' R2 U2 F (B')     // #2: DR on U/D, 1 + 4 + 7 = 12
U R D2 L U2 F' L2 U R2 U' B (B')     // #3: DR on U/D, 1 + 4 + 7 = 12
U' L B2 R U F' U R2 U F (B')         // #5: DR on U/D, 1 + 4 + 6 = 11
U' L B2 R' R2 U F' U R2 U F (B')     // #6: DR on U/D, 1 + 4 + 7 = 12
= U' L B2 R U F' U R2 U F (B')       // merges into the EO: 11, the line of #5
U' R D2 L U2 D B' F2 D' L2 B (B')    // #7: DR on U/D, 1 + 4 + 7 = 12
U' R D2 L' U D' F' R2 U F (B')       // #8: DR on U/D, 1 + 4 + 6 = 11
```

</details>

**39.**

```
U2 F2 D2 F2 L2 U R2 U R2 F2 R2 D' F2 R' D2 U' F' L F R2 D B'  // scramble
(B) F R2 B  // NISS EO on F/B, 1 + 3: switch, so B' goes in front of the scramble
```

After the switch the F/B axis has 6 bad edges (the ones `F R2 B` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of F/B in the EO | Linear case on the DR axis (turns in all) | Bad blue edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `B R L2 U` | U/D | R/L | 1 | 6c2e (13) | DB | 2 + 4 − 2 = 4 |
| 2 | `B R L2 U'` | U/D | R/L | 1 | 6c2e (12) | DB | 2 + 4 − 2 = 4 |
| 3 | `B' R' F2 D` | U/D | R/L | 1 | 6c2e (12) | DB | 2 + 4 − 2 = 4 |
| 4 | `B' R' F2 D'` | U/D | R/L | 1 | 6c2e (11) | DB | 2 + 4 − 2 = 4 |
| 5 | `F B' R' D` | U/D | R/L | 2 | 4c2e (12) | BR, UB | 2 + 4 − 4 = 2 |
| 6 | `F B' R' D'` | U/D | R/L | 2 | 4c2e (11) | BR, UB | 2 + 4 − 4 = 2 |
| 7 | `L2 B R U` | U/D | R/L | 1 | 6c4e (12) | BR, DB | 4 + 4 − 4 = 4 |
| 8 | `L2 B R U'` | U/D | R/L | 1 | 6c4e (12) | BR, DB | 4 + 4 − 4 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `B R L2 U` | 5c4e | 12 | 13 |
| 2 | `B R L2 U'` | 5c4e | **11** | 12 |
| 3 | `B' R' F2 D` | 5c4e | 13 | 12 |
| 4 | `B' R' F2 D'` | 5c4e | 12 | 11 |
| 5 | `F B' R' D` | 7c2e | 13 | 12 |
| 6 | `F B' R' D'` | 7c2e | 13 | 11 |
| 7 | `L2 B R U` | 5c4e | 12 | 12 |
| 8 | `L2 B R U'` | 5c4e | **11** | 12 |

Sub-12: 2 of 8 (#2, #8). Best: 11.

```
B R L2 U B2 F U2 L U2 R2 F (B)       // #1: DR on R/L, 1 + 4 + 7 = 12
B R L2 U' B' U2 B D2 R B (B)         // #2: DR on R/L, 1 + 4 + 6 = 11
B' R' F2 D' L F' R' L F' R2 F (B)    // #4: DR on R/L, 1 + 4 + 7 = 12
L2 B R U R' L' U2 F' R' U2 F (B)     // #7: DR on R/L, 1 + 4 + 7 = 12
L2 B R U' L B2 F' D2 R F (B)         // #8: DR on R/L, 1 + 4 + 6 = 11
```

</details>

**40.**

```
U2 R2 D' B2 U L2 U' F2 U F2 L2 F2 U' B' R U' L2 R2 F' R2 D2 U  // scramble
(L') U D B' R  // NISS EO on R/L, 1 + 4: switch, so L goes in front of the scramble
```

After the switch the R/L axis has 4 bad edges (the ones `U D B' R` fixes). On the other two axes: 8 4-movers, a count of 8. A switch with a count of 6–8 gives a sub-12 28% of the time (write-up, 4.3).

| # | Linear EO | EO on | DR on | Qt of R/L in the EO | Linear case on the DR axis (turns in all) | Bad orange edges (b) | Edges after: e + 4 − 2b |
|---:|---|---|---|---:|---|---|---|
| 1 | `F D' R2 U` | U/D | F/B | 0 | 4c4e (12) | DL, FL | 4 + 4 − 4 = 4 |
| 2 | `F D' R2 U'` | U/D | F/B | 0 | 4c4e (11) | DL, FL | 4 + 4 − 4 = 4 |
| 3 | `F U' B2 D` | U/D | F/B | 0 | 4c4e (12) | DL, FL | 4 + 4 − 4 = 4 |
| 4 | `F U' B2 D'` | U/D | F/B | 0 | 4c4e (11) | DL, FL | 4 + 4 − 4 = 4 |
| 5 | `F' D' R2 U` | U/D | F/B | 0 | 4c4e (12) | DL, FL | 4 + 4 − 4 = 4 |
| 6 | `F' D' R2 U'` | U/D | F/B | 0 | 4c4e (13) | DL, FL | 4 + 4 − 4 = 4 |
| 7 | `F' U' B2 D` | U/D | F/B | 0 | 4c4e (12) | DL, FL | 4 + 4 − 4 = 4 |
| 8 | `F' U' B2 D'` | U/D | F/B | 0 | 4c4e (13) | DL, FL | 4 + 4 − 4 = 4 |

<details><summary>Premove abuse DRs</summary>

| # | Linear EO | Case after the premove | Premove abuse DR, turns in all | Linear DR on the DR axis |
|---:|---|---|---:|---:|
| 1 | `F D' R2 U` | 6c4e | 12 | 12 |
| 2 | `F D' R2 U'` | 6c4e | 12 | 11 |
| 3 | `F U' B2 D` | 6c4e | 13 | 12 |
| 4 | `F U' B2 D'` | 6c4e | 12 | 11 |
| 5 | `F' D' R2 U` | 4c4e | **10** | 12 |
| 6 | `F' D' R2 U'` | 4c4e | **11** | 13 |
| 7 | `F' U' B2 D` | 4c4e | **10** | 12 |
| 8 | `F' U' B2 D'` | 4c4e | **11** | 13 |

Sub-12: 4 of 8 (#5, #6, #7, #8). Best: 10.

```
F D' R2 U L U2 B L' U2 B L (L')      // #1: DR on F/B, 1 + 4 + 7 = 12
F D' R2 U' B' L2 B' L F' B L (L')    // #2: DR on F/B, 1 + 4 + 7 = 12
F U' B2 D' B' L2 B' L F' B L (L')    // #4: DR on F/B, 1 + 4 + 7 = 12
F' D' R2 U L2 D2 R2 B' R (L')        // #5: DR on F/B, 1 + 4 + 5 = 10
F' D' R2 U' U2 L2 D2 R2 B' R (L')    // #6: DR on F/B, 1 + 4 + 6 = 11
= F' D' R2 U L2 D2 R2 B' R (L')      // merges into the EO: 10, the line of #5
F' U' B2 D R2 U2 R2 B' R (L')        // #7: DR on F/B, 1 + 4 + 5 = 10
F' U' B2 D' R2 U2 R2 L2 B' R (L')    // #8: DR on F/B, 1 + 4 + 6 = 11
```

</details>


## Part 4. From the server

**Greek Nationals 2023 A3**, the scramble dougcube posted ([21 Apr 2026](https://discord.com/channels/1007840975726575667/1007841273111117924/1496292972734451794)):

```
R' U' F U' B' R' D' F R2 F2 D R2 D2 L2 U' L' D2 L' D L F2 R' U' F
```

Daichi's line to the official optimal 15 ([21 Apr 2026](https://discord.com/channels/1007840975726575667/1007841273111117924/1496341134031585321)), with the B' done on normal first:

```
B' //premove abuse
(B U R)
(D2 B') U R2 D2 B' //4b2 4e (10)
R2 U F2 L2 D
```

Their point ([21 Apr 2026](https://discord.com/channels/1007840975726575667/1007841273111117924/1496341478643990548)): "7c6e switch isn't realistic, but through premove abuse, you're switching on either a 6 move 4c4e 3 pair or 4 pair". Here the "premove" is a normal turn in front of the inverse side, the mirror image of the switches above.

The edges by the rule: without the B', the inverse EO (B U R) (D2 B') leaves 7c6e on U/D, and three of the blue edges are among the 6 bad ones (BL, BR, UB). With it, that's 6 + 4 − 6 = 4, and the case is 4c4e. On the sticker model the line reaches DR after U R2 D2 B' and solves the cube.
