# Premove abuse: the edges after the premove, and how many EOs make a switch pay

You found a NISS EO like (F) U L' F and switched (F). While the cube is like that, every linear EO you do on normal on the other two axes gets an (F) on it for free. On each of those EOs the (F) changes the DR on one axis, the target axis, and that's the axis you check. That's premove abuse. This page is about two things you can count before you check. One is how many edges the case on the target axis will have after the premove. The other is how many 3- and 4-movers the switch gives you.

It uses every switch on 50,000 uniformly random scrambles (248,886 switches), with every linear EO of up to 4 turns on the other two axes. The edge rules are also exact over every EO state, and proved in Lean.

December 2026. A date in brackets is a link to that message on the FMC solvers Discord (#fmc-theory or #fmc-discussion).

**This builds on** a technique the server has used for a while, and two earlier studies here.

- **Jay's first description** ([11 Dec 2022](https://discord.com/channels/1007840975726575667/1007841273111117924/1051659809499381760)), before it had a name: "It's also possible to arrive at that premove by doing some sort of EO that starts with B on inverse, and then while on normal checking to see if that move gives you anything from EO's on other axes".
- **The definitions.** Gezza Cubing ([25 Nov 2024](https://discord.com/channels/1007840975726575667/1007841273111117924/1310531385127207003)): "you can do a premove, then the scramble, and then check all of the linear eo's and it will check for rzp on inverse that way". Yura Riabov ([25 Nov 2024](https://discord.com/channels/1007840975726575667/1007841273111117924/1310571608234000465)): "also if you have (B) <moves on normal> eo, after checking the eo itself you can check eos on R/L and U/D while having B premove". Radek B asked whether it's really "maximizing switching" ([26 Nov 2024](https://discord.com/channels/1007840975726575667/1007841273111117924/1310911694112948246)), and Yura answered ([26 Nov 2024](https://discord.com/channels/1007840975726575667/1007841273111117924/1310912025647648788)): "i think it is premove abuse, because you abuse the fact that you already premoved for eo". Dunni ([16 Sep 2025](https://discord.com/channels/1007840975726575667/1007841273111117924/1417509110387052644)) and caycala ([16 Sep 2025](https://discord.com/channels/1007840975726575667/1007841273111117924/1417509554463441026)): "it's really nice if just do this when checking 1+4 niss eos since there is no extra switching needed".
- **Yura Riabov's [*Hitchhiker's Guide to DR*](https://docs.google.com/document/d/1E_5wSKvQFXXZY4f3xLM76qMUrVGp9Pe7vgotS0X-T4U)** (February 2025), the only guide that describes it, without the name: with a U (R F U) EO you "check if the U on other side of the scramble has given you an rzp".
- **Zagros's NISS trace of a premove** ([7 Feb 2026](https://discord.com/channels/1007840975726575667/1007841273111117924/1469749416582713536)): "For (R), edges with red on them flip states, and for corners with red on them, the other two colors basically swap." And ([22 May 2025](https://discord.com/channels/1007840975726575667/1007841273111117924/1375263707466043465)): "just simply check from the other side and flip the state of all green edges". Zagros traces the edges first ([10 Mar 2025](https://discord.com/channels/1007840975726575667/1007841273111117924/1348804461925105758)): "I can like almost instantly trace the edges to determine if I even need to check corners".
- **The bad-edge counts.** Andrew ([2 Oct 2022](https://discord.com/channels/1007840975726575667/1007841273111117924/1026243331367387267)): "doing an FB EO solution without any quarter turns on RL will never change the number of bad RL edges". Jay ([12 Apr 2023](https://discord.com/channels/1007840975726575667/1007841335434285126/1095913568148406334)): "after eo you could have anywhere from 0-8 bad edges on the other 2 axis, but never 10 or 12".
- **Only quarter turns.** Daichi: "half turns aren't going to affect RZP" ([24 Jul 2026](https://discord.com/channels/1007840975726575667/1007841273111117924/1530168264859189311)).
- **When it's worth it**, from habit: mrauo asked "In what situations it is worth to check premove abuse??" ([25 Nov 2024](https://discord.com/channels/1007840975726575667/1007841273111117924/1310578464750960702)), and wen, Jay, Tom Nelson and Yura answered with thresholds (section 4.5). Nobody posted numbers.
- **[EO to DR](../eo-to-dr/)**, the study whose exact table of EO-kept DR distances every distance here comes from, and **[When to switch an EO](../eo-switch/)**, whose case table names the cases.

**What this adds:**

- **The edges after the premove, by hand: e + 4 − 2b.** e is the edge count of the linear case on the target axis, and b is how many of the four edges with the premove's colour are among those e. It's Zagros's "edges with red on them flip states" turned into a count, proved for every scramble (section 3.1).
- **The edges at a glance** for EOs with no quarter turn of the premove's axis. Their count after the premove is the number of bad edges your NISS EO fixes, which you already know. That's 56% of 3-movers and 43% of 4-movers. Proved, and checked on every EO of the 50,000 scrambles (section 3.2).
- **How the edges move, and what they're worth**, exactly. A linear 0e always becomes 4e, and on average e edges become 4 + e/4. For a 4-mover, a 2e after the premove is a sub-12 nearly twice as often as an 8e (sections 3.3 and 3.4).
- **How the chance of a sub-12 grows with the EOs.** Count the 4-movers and add three for each 3-mover. With a count of 16, premove abuse gives a sub-12 about half the time, and with 32 about three quarters: 1 − 2^(−count/16). On scrambles it wasn't fitted on, that's within 3 percentage points of every row (section 4).
- **Why a 3-mover counts three, not five**: the sub-12s of one switch come together (section 4.3).
- **The server's thresholds**, with numbers (section 4.5).

**Terms.**

- *Premove abuse*: you switched (P), the lone inverse turn of a NISS EO (P) N. Then you do linear EOs on normal on the other two axes with (P) still on the inverse side (P' in front of the scramble), and check each for DR on its target axis. In NISS notation the DR reads `E D (P)`: E is the linear EO, D the DR turns, and the (P) ends up at the end of the solution.
- *The three axes.* The *premove's axis* is the axis of (P), which is also the axis of your NISS EO. The *EO's axis* is the axis of the linear EO E. The *target axis* is the third one: the DR axis the premove changes, and the one premove abuse checks. Example: NISS EO (R) B2 L on R/L, linear EO L2 U F on F/B, target U/D.
- *Turns in all*: 1 (the premove) + the EO + the DR. *Sub-12* means 11 or fewer. Moves are HTM.
- *EO-kept DR*: a DR that keeps the EO (no quarter turns of the EO's axis), as in the EO to DR study. Every DR length here is the fewest turns of that kind.
- *Case*: bad corners and edges out of place for the target axis, written 4c4e as in Cale's *DR setup stats* sheet (which writes the edges first, 4e4c). The edges are the slice edges outside the slice plus as many other edges inside it. *e* is the edge count on the target axis without the premove (the case your normal search showed for that EO).
- *The premove's colour*: the colour of the face of (P), red for (R) or (R'). The four edges with that colour are the four edges of its layer as pieces, wherever they are now: UR, DR, FR and BR for (R). *b* is how many of them are among the e.
- *A 3-mover*, *a 4-mover*: a linear EO of 3 or 4 turns. EOs are counted as move sequences that solve EO for the first time at their last turn, both directions of the last turn counted, as nissy's `-a` lists them: `R U F` and `R U F'` are two. So the counts are always even.
- *A switch*: a scramble and an inverse turn (P) that starts a NISS EO (P) N with N at most 4 turns, so you'd switch it anyway. Its *count* is the number of 4-movers plus three times the number of 3-movers on the other two axes.

**How to read it.** Section 1 is the whole answer. Each count is marked with what it takes:

- *at a glance*: you have it from the normal search or from finding the NISS EO, or you count it in a second;
- *by tracing*: looking at the four edges with the premove's colour, without switching;
- *needs a search*: finding a DR;
- *computer only*: the answer key.

Populations are marked. *Exact* numbers count every EO-solved state with each premove, all equally likely; that's the state after a random scramble and any fixed EO. *Real* numbers are from the 50,000 scrambles, with 95% error bars that treat each scramble as one draw. The [examples](examples.html) are 143 real switches with every EO listed, each with its count and its edges by the rule, answers folded away.

| Section | What is in it |
|---|---|
| [1. The short version](#1-the-short-version) | The answer: the count rule, the edge rule, what is new, what is confirmed. |
| [2. What was asked](#2-what-was-asked) | The question, and the parts the server asked before. |
| [3. The edges after the premove](#3-the-edges-after-the-premove) | **e + 4 − 2b**; at a glance without a quarter turn of the premove's axis; how the count moves; what it's worth. |
| [4. How many EOs make a switch pay](#4-how-many-eos-make-a-switch-pay) | **The count rule** 1 − 2^(−count/16), by 3- and 4-movers; the NISS EO's edges; the server's thresholds. |
| [5. The claims, checked](#5-the-claims-checked) | Everything said on the server that the numbers or the proofs can check. |
| [6. What this does not cover](#6-what-this-does-not-cover) | Limits. |
| [Appendix: how it was computed, and what is proved in Lean](#appendix-how-it-was-computed-and-what-is-proved-in-lean) | The engine, the checks, the Lean theorems by name. |

## 1. The short version

**How many EOs make a switch worth it?** At a glance: count your 4-movers on the other two axes and add three for each 3-mover. The chance that premove abuse gives a sub-12 is about 1 − 2^(−count/16):

| Count | Sub-12 chance by the rule |
|---|---:|
| 4 | 16% |
| 8 | 29% |
| 12 | 41% |
| 16 | 50% |
| 24 | 65% |
| 32 | 75% |
| 48 | 88% |

- **Every 16 of the count halves the chance of no sub-12.** The rule is fitted on half the scrambles. On the other half it's within 3 percentage points of the real rate in every count range of the table in 4.3. **New.**
- **A 3-mover counts three, not five.** Check by check, a 3-mover gives a sub-12 31.8% ± 0.4 of the time and a 4-mover 6.55% ± 0.07, five times less often. But the EOs of one switch hit together: 16 4-movers would give a sub-12 66% of the time if each were its own draw, and they give about half. The *number* of sub-12 DRs does add up EO by EO: 0.32 per 3-mover and 0.065 per 4-mover on average (4.3). **New.**
- **A third of the switches have nothing to check below 5 turns**: 34% have no 3- or 4-mover on the other two axes. The 3% with a 0-, 1- or 2-mover there give a sub-12 96.5% ± 0.6 of the time.
- **The NISS EO's bad edges matter a little.** If it leaves 8 after its premove, the count that halves the chance is 19 instead of 15–16 (4.4).
- **The server's thresholds, checked.** Yura's "over 10 eos" ([16 Sep 2025](https://discord.com/channels/1007840975726575667/1007841273111117924/1417511234345111634)) gives a sub-12 65.8% ± 0.5 of the time, against 22.0% ± 0.5 with 1 to 10. Tom Nelson's "more than 4 eos on 1 axis" ([29 Oct 2023](https://discord.com/channels/1007840975726575667/1007841273111117924/1168082045570928703)): one axis's 6 4-movers give 26.4% ± 1.3 (4.5).

**What will the edges be after the premove?** e + 4 − 2b, by tracing four edges, or at a glance.

- **The rule.** Your normal search showed the case on the target axis, with e edges. Look at the four edges with the premove's colour (red for (R)), wherever they are; b of them are among the e. After the premove there are e + 4 − 2b. Each of the four flips: a bad one turns good, a good one turns bad. That's Zagros's "edges with red on them flip states" ([7 Feb 2026](https://discord.com/channels/1007840975726575667/1007841273111117924/1469749416582713536)) as a count, proved for every scramble (3.1). **New** as a count.
- **At a glance.** If the EO has no quarter turn of the premove's axis, the count after the premove is the number of bad edges on that axis right after the premove: the edges your NISS EO's N fixes. That covers 56% of 3-movers and 43% of 4-movers. Proved, and it held on all 23,903,808 premoved EOs of the 50,000 scrambles (3.2). **New.**
- **How the count moves** (exact). A linear 0e always becomes 4e. An 8e becomes 4e, 6e or 8e, never fewer. On average e edges become 4 + e/4, so the premove pulls every count toward the middle (3.3). **New.**
- **What it's worth** (exact, and the real switches agree). A 4-mover needs a DR of 6 or fewer after the premove. A 2e gives one 8.1% of the time and a 4e 7.4%, against 4.9% for a 6e and 4.4% for an 8e. For a 3-mover (a DR of 7 or fewer) the best is 4e at 34%, and 8e is down at 24%. So Zagros's edges-first habit ([10 Mar 2025](https://discord.com/channels/1007840975726575667/1007841273111117924/1348804461925105758)) pays on 8e: skip those when you're short on time (3.4). **New.**
- **Within one switch.** If your NISS EO left 2 or 4 bad edges, the 4-movers without a quarter turn of its axis do better, because they keep that count. With 6 or 8, the ones with such a turn do better (3.5). **New.**

**Does a short linear DR help?** On the target axis, barely. A 4-mover with a sub-12 linear DR there gives a premove-abuse sub-12 7.07% ± 0.11 of the time, against 6.31% ± 0.08 without one (real, switched). The premove changes how half the pieces count on that axis, the four corners and four edges of its layer, so the linear case says little about the one after it.

**Confirmed:** Zagros's edge descriptions ([7 Feb 2026](https://discord.com/channels/1007840975726575667/1007841273111117924/1469749416582713536), [22 May 2025](https://discord.com/channels/1007840975726575667/1007841273111117924/1375263707466043465)). Andrew's bad-edge rule ([2 Oct 2022](https://discord.com/channels/1007840975726575667/1007841273111117924/1026243331367387267)). Jay's 0–8 bad edges ([12 Apr 2023](https://discord.com/channels/1007840975726575667/1007841335434285126/1095913568148406334)). Daichi's "half turns aren't going to affect RZP" ([24 Jul 2026](https://discord.com/channels/1007840975726575667/1007841273111117924/1530168264859189311)). Daichi's 4c4e from a premove on Greek Nationals 2023 A3 ([21 Apr 2026](https://discord.com/channels/1007840975726575667/1007841273111117924/1496341478643990548)). Section 5 has them all.

**Corrected:** nothing. No statement on the server about these turned out wrong, so this study has no errata page.

## 2. What was asked

When you switch a NISS EO, usually a 1+N EO like (F) U L' F, the (F) you put in front of the scramble also sits in front of every linear EO you do on normal. Any linear R/L or U/D EO on normal checks an (F) RZP on that EO for free. The question:

- **Which features of an EO make a short (sub-12) DR through premove abuse more likely?** There's rarely time to check every EO, so this sets the order.
- **In particular**: you've already done your DR search on normal. Do the EOs that gave short linear DRs have a better chance of more short DRs through premove abuse?
- **And anything else** that says an EO, or a switch, is good for premove abuse.

Premove abuse here is the way it's done: after switching a quarter turn, you check the linear EOs on the other two axes, each on the one DR axis the premove changed. The two things that tell you most before checking are the edges after the premove (section 3) and the number of 3- and 4-movers (section 4). The short linear DR question has its answer in section 1: on the target axis, barely.

The server had asked parts of this and never got numbers.

- JTuu ([29 Oct 2023](https://discord.com/channels/1007840975726575667/1007841273111117924/1168074691936792596)): "how often do y'all do premove abuse and do you have any particular writing system to keep track of what you've checked using it?"
- mrauo ([25 Nov 2024](https://discord.com/channels/1007840975726575667/1007841273111117924/1310578464750960702)): "In what situations it is worth to check premove abuse??"
- Andrew ([2 Oct 2022](https://discord.com/channels/1007840975726575667/1007841273111117924/1026220833888292956)): "Is there anything you can look at in the moves of the EO to tell if those are possible?  Like counting L/R quarter turns, for instance?"

## 3. The edges after the premove

### 3.1 e + 4 − 2b

Take a NISS EO on R/L with (R), a linear EO on F/B, and the DR on U/D. Doing (R) in front of the scramble doesn't move a single sticker of the state you're looking at. It renames colours: wherever a sticker is now, its colour is read through the state R' alone leaves (`premove_recolours`). For the edges that means (`zagros_edges`, `edge_flip`):

- the E-slice pieces become FL, BL and the two red edges with white or yellow, UR and DR;
- FR and BR stop being E-slice pieces;
- so each of the four red edges (UR, DR, FR and BR as pieces, wherever they are) flips between in place and out of place, and no other edge changes.

Now count. Say the U/D case without the premove has e edges out of place, and b of the four red edges are among them. Those b come back in, and the other 4 − b red edges go out:

$$e - b + (4 - b) = e + 4 - 2b.$$

That's `edge_count_after`, proved for every scramble with (R), (R'), (L) or (L'); for (L) it's the orange edges. In another frame it's the edges with the premove's colour, out of place for the target axis's slice. At the table: on the target axis the bad edges are the slice pieces outside the slice and the other pieces inside it. Count how many of the four edges with the premove's colour are bad, and that's b. With b = 3 or 4 the premove takes edges away, with 2 it keeps the count, and with 0 or 1 it adds them.

Scramble 625 of the study's 50,000 (also in the Lean, `witness_625`):

```
U' R2 F2 R2 F2 D2 U B2 L2 D' L2 B2 F2 U' B' R' U2 L' B2 R2 F' L U  // scramble
(R) B2 L  // NISS EO on R/L, 1 + 2
L2 U F  // linear EO on F/B: 6c4e on U/D
L2 D' B2 D L  // DR on U/D after (R): 9 in all
```

L2 U F leaves 4 edges out of place for U/D, and two of them are red (DR and FR). After (R) that's 4 + 4 − 4 = 4. Without the premove the best U/D DR is 12 in all. After it the case is 4c4e, and the line above makes it 9.

Daichi's 4c4e on Greek Nationals 2023 A3 ([21 Apr 2026](https://discord.com/channels/1007840975726575667/1007841273111117924/1496341478643990548)) is the same count, with the premove on the other side. The inverse EO (B U R) (D2 B') leaves 7c6e on U/D, and three of the blue edges are among the 6 (BL, BR, UB). With the normal B' in front it's 6 + 4 − 6 = 4: 4c4e. The [examples](examples.html#part-4-from-the-server) have the whole line.

### 3.2 At a glance: EOs with no quarter turn of the premove's axis

With an EO on F/B solved, the DR on U/D has as many edges out of place as there are edges bad for R/L (`change_axis`). That's Jay's "0-8 bad edges on the other 2 axis" ([12 Apr 2023](https://discord.com/channels/1007840975726575667/1007841335434285126/1095913568148406334)). And only R/L quarter turns change the R/L bad-edge count, which is Andrew's rule ([2 Oct 2022](https://discord.com/channels/1007840975726575667/1007841273111117924/1026243331367387267), `bad_count_kept`). Put together (`edge_count_glance`):

> **If the linear EO has no quarter turn of the premove's axis, its edge count after the premove is the number of bad edges on that axis right after the premove.** That's the bad-edge count your NISS EO's N fixes.

So with (R) B2 L on R/L, (R) leaves 4 bad R/L edges, and every F/B or U/D EO without an R or L quarter turn is a 4e case after (R). Across the 50,000 scrambles this held on all 23,903,808 premoved EOs and all 5,975,952 linear ones it applies to, without an exception. In switches it covers 56% of 3-movers and 43% of 4-movers. The rest take e + 4 − 2b.

That's an answer to Andrew's question ([2 Oct 2022](https://discord.com/channels/1007840975726575667/1007841273111117924/1026220833888292956)), "Like counting L/R quarter turns, for instance?". For premove abuse, counting them tells you whether the edges come for free.

### 3.3 How the count moves

Exact, over every EO state with each premove; all four premoves give the same table. Each row is an edge count on the target axis without the premove, and the columns are the chance of each count after it. b decides it. An e of 2k means k slice pieces outside the slice and k other pieces inside it, and each of those two groups holds two of the four edges with the premove's colour. The table was computed both ways: from that formula, and by counting all 76,385,786,400 combinations of EO state and premove.

| Linear edges on the target axis (e) | Share of EO states | → 0e | → 2e | → 4e | → 6e | → 8e | Edges after, on average |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0e | 0.2% | 0 | 0 | 100.0% | 0 | 0 | 4.00 |
| 2e | 6.5% | 0 | 12.5% | 50.0% | 37.5% | 0 | 4.50 |
| 4e | 33.9% | 0.6% | 9.5% | 38.1% | 42.9% | 8.9% | 5.00 |
| 6e | 45.3% | 0 | 5.4% | 32.1% | 44.6% | 17.9% | 5.50 |
| 8e | 14.1% | 0 | 0 | 21.4% | 57.1% | 21.4% | 6.00 |

- **A linear 0e is always 4e after the premove**: all four edges with its colour were in place, and they all go out.
- **A linear 8e is never better than 4e** after it, and stays 8e 21% of the time.
- **On average e edges become 4 + e/4.** The premove pulls every count toward the middle. A count far from the middle tells you which way it'll move, not how far.

### 3.4 What the count is worth

The state after the premove is a fresh uniformly random EO state. For a fixed EO, the state after the scramble and the EO is uniform when the scramble is, and the premove is a fixed renaming of colours. So the chance of a short DR given the edges after the premove is the chance for any EO state with that many edges, exactly. The real switches agree with it:

| Edges after the premove | Exact: share of EO states | Exact: DR ≤ 6 (a 4-mover's sub-12) | Exact: DR ≤ 7 (a 3-mover's sub-12) | Real 4-movers: share | Sub-12 | Real 3-movers: share | Sub-12 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0e | 0.2% | 3.4% | 19.8% | 0.5% | 3.8% ± 0.9 | 0.4% | 19.4% ± 5.8 |
| 2e | 6.5% | 8.1% | 28.9% | 11.8% | 8.2% ± 0.3 | 12.0% | 28.9% ± 1.3 |
| 4e | 33.9% | 7.4% | 34.4% | 49.2% | 7.5% ± 0.1 | 53.6% | 34.4% ± 0.6 |
| 6e | 45.3% | 4.9% | 30.2% | 30.1% | 5.0% ± 0.1 | 26.2% | 30.5% ± 0.7 |
| 8e | 14.1% | 4.4% | 23.9% | 8.4% | 4.2% ± 0.2 | 7.8% | 23.4% ± 1.2 |

- **For a 4-mover, 2e and 4e are the counts to want**: 8.1% and 7.4% exact, against 4.4% for an 8e. 0e is the worst, and rare.
- **For a 3-mover, 4e is best** (34.4%), then 6e (30.2%) and 2e (28.9%); 8e is down at 23.9%.
- **Switched EOs have fewer edges than random ones.** 61% of switched 4-movers are 2e or 4e after the premove, against 40% of EO states. That's the glance at work: a NISS EO of 1+4 or shorter leaves 2 or 4 bad edges in 58% of switches, and the EOs without a quarter turn of its axis keep them. It's why a switched 4-mover hits 6.55% ± 0.07 of the time, against the exact 5.92% for a random EO state: the exact odds by edge count, weighted by these switched counts, give 6.49%.
- **Edges alone are a mild read**: from the best count to the worst common one is less than two to one. Zagros traces edges first to decide whether to look at the corners at all ([10 Mar 2025](https://discord.com/channels/1007840975726575667/1007841273111117924/1348804461925105758)). An 8e is the one worth skipping when you're short on time.

### 3.5 Inside one switch: with or without a quarter turn of the premove's axis

The glance gives every EO without a quarter turn of the premove's axis the same count, the NISS EO's. The others get e + 4 − 2b, which is 4 + e/4 on average. So for 4-movers, if your NISS EO left 2 or 4 bad edges, the EOs without such a turn do better. With 6 or 8, the ones with one do better.

| NISS EO's bad edges after the premove | Edges after, EO with no qt of the premove's axis | Sub-12 (4-movers with no qt) | Share of the EOs | Sub-12 (with one or more) | Share of the EOs |
|---|---:|---:|---:|---:|---:|
| 2 | 2e | 8.26% ± 0.48 | 5.3% | 7.36% ± 0.32 | 4.1% |
| 4 | 4e | 7.39% ± 0.15 | 25.5% | 6.48% ± 0.11 | 28.9% |
| 6 | 6e | 4.89% ± 0.19 | 8.2% | 6.41% ± 0.16 | 14.7% |
| 8 | 8e | 4.09% ± 0.30 | 3.5% | 5.72% ± 0.19 | 9.7% |

3-movers, where 4e beats 2e (3.4), so only a 4-edge NISS EO favours the EOs without one:

| NISS EO's bad edges after the premove | Edges after, EO with no qt of the premove's axis | Sub-12 (3-movers with no qt) | Share of the EOs | Sub-12 (with one or more) | Share of the EOs |
|---|---:|---:|---:|---:|---:|
| 2 | 2e | 28.4% ± 1.8 | 7.0% | 34.2% ± 2.1 | 3.1% |
| 4 | 4e | 34.4% ± 0.7 | 34.5% | 31.9% ± 0.8 | 21.8% |
| 6 | 6e | 29.9% ± 1.1 | 10.2% | 31.7% ± 1.1 | 11.2% |
| 8 | 8e | 23.0% ± 1.7 | 4.4% | 30.2% ± 1.3 | 7.6% |

For 4-movers the differences are a point or two per check: they're for breaking ties, after the count. For 3-movers with an 8-edge NISS EO the gap is wider.

## 4. How many EOs make a switch pay

### 4.1 One EO

Per check, the chance of a premove-abuse DR by the EO's length. Real, switched: every EO of every switch on the other two axes, DR on its target axis.

| Linear EO, turns | EOs checked (EO and switch pairs) | Premove abuse DR ≤ 10 | ≤ 11 (sub-12) | ≤ 12 |
|---|---:|---:|---:|---:|
| 0 | 442 | 99.5% ± 0.9 | 100.0% ± 0.0 | 100.0% ± 0.0 |
| 1 | 1,272 | 79.1% ± 3.8 | 99.5% ± 0.7 | 100.0% ± 0.0 |
| 2 | 15,244 | 31.2% ± 1.3 | 81.7% ± 1.1 | 99.7% ± 0.2 |
| 3 | 195,040 | 6.6% ± 0.2 | 31.8% ± 0.4 | 82.4% ± 0.3 |
| 4 | 2,579,916 | 1.05% ± 0.03 | 6.55% ± 0.07 | 31.52% ± 0.15 |

### 4.2 By 3- and 4-movers

Per switch: the chance that premove abuse on its linear EOs of 3 and 4 turns gives a sub-12. Real: 248,886 switches on 48,359 scrambles, about 5 per scramble. This leaves out the 3.2% of switches that also have a linear EO of 2 turns or fewer on the other two axes; those give a sub-12 96.5% ± 0.6 of the time. A dash means fewer than 300 switches: across all 50,000 scrambles, a switch with a 3-mover always had at least 12 4-movers.

| 3-movers | Share of the switches | 0 4-movers | 2–4 4-movers | 6–8 4-movers | 10–12 4-movers | 14–16 4-movers | 18–24 4-movers | 26+ 4-movers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 79.2% | 0 | 14.9% ± 0.5 | 28.0% ± 0.7 | 40.2% ± 1.2 | 47.7% ± 1.0 | 58.4% ± 1.4 | 73.7% ± 2.4 |
| 2 | 9.5% | – | – | – | 62.2% ± 2.9 | 67.3% ± 2.0 | 71.6% ± 1.3 | 79.4% ± 1.3 |
| 4 | 9.1% | – | – | – | – | 72.2% ± 2.4 | 78.8% ± 1.2 | 85.1% ± 1.0 |
| 6+ | 2.1% | – | – | – | – | – | 77.3% ± 3.5 | 91.1% ± 1.3 |

- **34% of switches have no 3- or 4-mover** on the other two axes, so there's nothing to check below 5 turns.
- **4-movers help steadily**, from 14.9% ± 0.5 with 2–4 of them to 73.7% ± 2.4 with 26 or more.
- **3-movers lift every column.** With 18–24 4-movers, two 3-movers take it from 58.4% ± 1.4 to 71.6% ± 1.3.

### 4.3 The rule: count each 3-mover three times

One number does it: the 4-movers plus three times the 3-movers. The fit is maximum likelihood of 1 − (1 − q3)^n3 (1 − q4)^n4 on the even-numbered scrambles, with n3 and n4 the 3- and 4-movers. It weights a 3-mover 3.2 times a 4-mover. On the count it halves the chance of no sub-12 every 15.6. Rounded:

> **Sub-12 chance ≈ 1 − 2^(−count/16), where the count is the 4-movers + 3 × the 3-movers.**

By count. Real; the rule's column is the rule averaged over the switches in the row:

| Count: 4-movers + 3 × 3-movers | Share of the switches | Premove abuse DR ≤ 10 | ≤ 11 (sub-12) | ≤ 12 | Sub-12 DRs it gives, mean | The rule 1 − 2^(−count/16) |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 34.4% | 0 | 0 | 0 | 0.00 | 0.0% |
| 2–4 | 14.3% | 2.6% ± 0.2 | 14.9% ± 0.5 | 57.0% ± 0.8 | 0.20 | 13.1% |
| 6–8 | 12.3% | 5.6% ± 0.4 | 28.0% ± 0.7 | 78.9% ± 0.7 | 0.50 | 28.0% |
| 10–12 | 5.5% | 8.3% ± 0.7 | 40.2% ± 1.2 | 91.9% ± 0.7 | 0.76 | 38.7% |
| 14–16 | 7.7% | 10.1% ± 0.6 | 47.7% ± 1.0 | 94.5% ± 0.5 | 0.98 | 49.1% |
| 18–24 | 7.8% | 16.2% ± 0.7 | 62.6% ± 1.0 | 98.2% ± 0.3 | 1.47 | 59.7% |
| 26–32 | 6.9% | 23.5% ± 0.9 | 74.1% ± 1.0 | 99.4% ± 0.2 | 2.22 | 71.4% |
| 34–40 | 5.5% | 26.8% ± 1.1 | 79.7% ± 1.0 | 99.5% ± 0.2 | 2.83 | 79.4% |
| 42+ | 5.7% | 35.1% ± 1.1 | 86.5% ± 0.8 | 99.8% ± 0.1 | 4.10 | 89.0% |

On the odd-numbered scrambles, which the fit didn't see, the rule is within 3.1 percentage points of the real rate in every row, off in both directions. A DR of 10 or fewer in all is a different matter: even a count of 42 or more gives one only 35.1% ± 1.1 of the time. A DR of 12 or fewer comes almost free: a count of 10–12 already gives one 91.9% ± 0.7 of the time.

**Why three, not five.** Check by check, a 3-mover is 4.9 times as likely as a 4-mover to give a sub-12 (31.8% ± 0.4 against 6.55% ± 0.07). The mean number of sub-12 DRs adds up that way: 0.86 per switch, and 0.86 from the per-EO rates. The chance of *at least one* doesn't. The EOs of one switch hit together, because they share the scramble, the premove and, within a family, most of their turns. 16 4-movers would give a sub-12 66% of the time if each were its own draw; they give about half. On the chance of at least one, 3-movers lose more of their per-check edge to this than 4-movers do, and the fit puts the trade at about three.

### 4.4 The NISS EO's edges

The NISS EO's bad edges after its premove are the edges of every EO without a quarter turn of its axis (3.2). So they move the chance a little at the same count. Each row has its own halving count, fitted the same way:

| NISS EO's bad edges after the premove | Share of the switches | Count that halves the chance of no sub-12 | Count 2–4 | Count 6–8 | Count 10–12 | Count 14–16 | Count 18–24 | Count 26–32 | Count 34–40 | Count 42+ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 7.1% | 16 | 16.1% ± 2.0 | 27.7% ± 2.6 | 42.6% ± 4.1 | 47.5% ± 4.0 | 61.6% ± 3.4 | 75.3% ± 3.1 | 74.3% ± 3.6 | 83.5% ± 2.6 |
| 4 | 51.1% | 15 | 15.5% ± 0.7 | 29.7% ± 1.0 | 42.2% ± 1.6 | 50.3% ± 1.5 | 65.2% ± 1.4 | 75.6% ± 1.3 | 82.2% ± 1.2 | 88.3% ± 1.0 |
| 6 | 24.7% | 16 | 14.2% ± 1.1 | 26.8% ± 1.5 | 38.8% ± 2.5 | 46.3% ± 2.0 | 62.2% ± 2.0 | 73.8% ± 2.0 | 79.6% ± 2.1 | 86.5% ± 1.7 |
| 8 | 16.9% | 19 | 13.1% ± 1.3 | 24.0% ± 1.8 | 33.4% ± 3.0 | 43.1% ± 2.4 | 55.9% ± 2.6 | 68.3% ± 2.7 | 73.4% ± 3.0 | 80.1% ± 3.1 |

With 2, 4 or 6 bad edges the count that halves the chance of no sub-12 is 15 to 16. With 8 it's 19: an 8-edge NISS EO needs about a fifth more EOs for the same chance.

### 4.5 The server's thresholds

- **Tom Nelson** ([29 Oct 2023](https://discord.com/channels/1007840975726575667/1007841273111117924/1168082045570928703)): "I premove abuse whenever there are more than 4 eos on 1 axis I want to niss for +1 rzp". The chance of a sub-12 through one axis's 4-movers alone, by how many there are (axes of a switch with no 3-mover):

| 4-movers on one axis (no 3-mover) | Share of these axes | Sub-12 through them |
|---|---:|---:|
| 2 | 15.0% | 10.8% ± 0.6 |
| 4 | 25.6% | 18.1% ± 0.5 |
| 6 | 5.7% | 26.4% ± 1.3 |
| 8 | 24.2% | 28.5% ± 0.7 |
| 10 | 2.8% | 36.8% ± 2.1 |
| 12+ | 26.8% | 47.3% ± 0.7 |

  More than 4 on one axis means 6 or more, and that gives 26.4% ± 1.3 with 6 and 28.5% ± 0.7 with 8. By the rule, those are counts of 6 and 8.
- **Yura Riabov** ([16 Sep 2025](https://discord.com/channels/1007840975726575667/1007841273111117924/1417511234345111634)): "yeah but if it's over 10 eos it's worth it". Switches with more than 10 3- and 4-movers (37% of them) give a sub-12 65.8% ± 0.5 of the time; with 1 to 10, 22.0% ± 0.5.
- **wen** ([25 Nov 2024](https://discord.com/channels/1007840975726575667/1007841273111117924/1310578667633774612), [25 Nov 2024](https://discord.com/channels/1007840975726575667/1007841273111117924/1310578691130134538), [25 Nov 2024](https://discord.com/channels/1007840975726575667/1007841273111117924/1310578898211442719)): "i do it when there's 2/1 move eo", "or eo skip i guess", "or sometimes the scramble is like 8/8/10 and one of the 8 bad axis has a 4 move EO". An EO skip on another axis under a premove is a sub-12 100.0% ± 0.0 of the time, and a 1- or 2-move EO 99.5% ± 0.7 and 81.7% ± 1.1. A switch with any of these gives a sub-12 96.5% ± 0.6 of the time. A single 4-mover (2 EOs with both last turns) is a count of 2: switches with 2–4 give 14.9% ± 0.5.
- **Jay** ([25 Nov 2024](https://discord.com/channels/1007840975726575667/1007841273111117924/1310736690310156318)): "I still do it for 3 move EO sometimes but it feels like it isn't worth it most of the time, idk why". Per check, a 3-mover under a premove is a sub-12 31.8% ± 0.4 of the time, five times a 4-mover, and it's worth three 4-movers on the count. What it costs is the switch, if you weren't switching anyway.

## 5. The claims, checked

Everything said on the server about the edges after a premove, or about when premove abuse is worth it, that the numbers or the proofs can check.

| Who, when | What they said | What the numbers say |
|---|---|---|
| Zagros [7 Feb 2026](https://discord.com/channels/1007840975726575667/1007841273111117924/1469749416582713536) | "For (R), edges with red on them flip states, and for corners with red on them, the other two colors basically swap." | Confirmed for every scramble (`edge_flip`; the corners by `zagros_rule`). As a count: e + 4 − 2b (`edge_count_after`, section 3.1). |
| Zagros [22 May 2025](https://discord.com/channels/1007840975726575667/1007841273111117924/1375263707466043465) | "just simply check from the other side and flip the state of all green edges" | Confirmed (`edge_flip`). |
| Andrew [2 Oct 2022](https://discord.com/channels/1007840975726575667/1007841273111117924/1026243331367387267) | "doing an FB EO solution without any quarter turns on RL will never change the number of bad RL edges" | Confirmed (`bad_count_kept`). It's what makes the edges free (section 3.2). |
| Jay [12 Apr 2023](https://discord.com/channels/1007840975726575667/1007841335434285126/1095913568148406334) | "after eo you could have anywhere from 0-8 bad edges on the other 2 axis, but never 10 or 12" | Confirmed: with an EO solved, the bad edges on another axis are the slice edges out of place for the third, at most 8 (`change_axis`). |
| Daichi [24 Jul 2026](https://discord.com/channels/1007840975726575667/1007841273111117924/1530168264859189311) | "half turns aren't going to affect RZP" | Confirmed: a half turn is in every DR group. |
| Daichi [21 Apr 2026](https://discord.com/channels/1007840975726575667/1007841273111117924/1496341478643990548) | "7c6e switch isn't realistic, but through premove abuse, you're switching on either a 6 move 4c4e 3 pair or 4 pair" | Confirmed on the sticker model: without the B', (B U R) (D2 B') leaves 7c6e on U/D, and with it 4c4e. The edges go by e + 4 − 2b with three bad blue edges (section 3.1). Scramble in [21 Apr 2026](https://discord.com/channels/1007840975726575667/1007841273111117924/1496292972734451794). |
| Tom Nelson [29 Oct 2023](https://discord.com/channels/1007840975726575667/1007841273111117924/1168082045570928703), Yura Riabov [16 Sep 2025](https://discord.com/channels/1007840975726575667/1007841273111117924/1417511234345111634), wen [25 Nov 2024](https://discord.com/channels/1007840975726575667/1007841273111117924/1310578667633774612), Jay [25 Nov 2024](https://discord.com/channels/1007840975726575667/1007841273111117924/1310736690310156318) | Thresholds for when to premove abuse | Habits, not claims. Section 4.5 has the numbers for each. |

## 6. What this does not cover

- **DR length only.** A DR here is graded by its length. The finish after it (HTR, the rest) isn't looked at, so there are no finish odds for 9–13. [Judging a DR](../judging-a-dr/) and [Every HTR case of a DR](../htr-cases/) do that part.
- **The corners.** The case after the premove has corners too, and Zagros's corner rule ([19 Dec 2024](https://discord.com/channels/1007840975726575667/1007841273111117924/1319501871089717332)) traces them. This page counts only the edges and the EOs.
- **5-movers.** They aren't in the count. A 5-mover's sub-12 needs a DR of 5 or fewer after the premove, which 0.87% of EO states have (exact).
- **Time.** Nothing here measures how long a count or a trace takes. caycala's ~20 seconds for a switch ([16 Jul 2025](https://discord.com/channels/1007840975726575667/1007841273111117924/1395178075649478797)) is the only timing on the server.
- **Mis-undos.** The worry people have most about premove abuse is undoing an EO wrong ([26 Nov 2024](https://discord.com/channels/1007840975726575667/1007841273111117924/1310922635386949723), [16 Sep 2025](https://discord.com/channels/1007840975726575667/1007841273111117924/1417510768097886399)). That isn't modelled.
- **EO-kept DRs only**, no DR that breaks the EO. Linear EOs of at most 4 turns (5 for the edge checks), NISS EOs of at most 5 (1+4).
- **EO counts** count both directions of the last turn, as nissy's `-a` lists them. If you count `R U F` and `R U F'` as one, halve the count: 8 such pairs halve the chance of no sub-12. When every shortest DR of an EO starts with a turn on the axis of the EO's last turn, that turn merges into the EO, and the line is really another EO's, one turn shorter. The study counts each EO with its own shortest DR, as the EO to DR study does; the examples show such lines merged.
- **The blockbuilding sense** of "premove abuse" in #non-dr-discussion is a different thing.

## Appendix: how it was computed, and what is proved in Lean

**The engine.** A Rust program (`patools`) reuses the cube model and coset coordinates of the EO to DR study.

- **Exact.** For each premove, every pair of corner states before and after (2,187 twist patterns × 420 ways to place the corners the premove changes = 918,540) and every placement of the edge classes (83,160). Corners and edges are independent, so their product is all 76,385,786,400 equally likely combinations. Each is looked up in the exact EO-kept DR table of the EO to DR study. The edge table of 3.3 also matches the formula there exactly.
- **Real.** The EO to DR study's 50,000 uniformly random scrambles. For each: every linear EO of at most 5 turns on each axis (first reach, canonical), and every quarter turn as the premove, with the case and the DR distance on the target axis with and without it. That's 81,283,752 EO and premove pairs. The NISS EOs (P) N with N of at most 4 turns come from the same search.
- **Checks.** 600 random distances against nissy 2.0.8's `solve drXX-eoYY`, linear and premoved: 0 disagreements. The examples page replays every line and every edge count on an independent sticker model.

**Error bars** are 95%, with each scramble as one draw (the EOs and switches of one scramble aren't independent). The count rule is fitted on the even-numbered scrambles and graded on the odd ones.

**The Lean proofs** (Lean 4, no Mathlib, about 680 lines, built on the EO to DR study's sticker model):

| Theorem | What it says |
|---|---|
| `premove_recolours` | A turn in front of the scramble moves no sticker of the later state; it renames colours. |
| `keeps_eo` | A turn of axis A in front keeps every edge good or bad for the two other axes, so the linear EO stays solved. |
| `zagros_rule`, `zagros_edges` | The renaming, for all 12 quarter turns, and the E-slice pieces after (R) or (L). |
| `edge_table`, `edge_flip` | The edge classes, and the four edges of the turned layer flipping between in place and out of place. |
| `edge_count_after` | e + 4 − 2b. |
| `change_axis`, `bad_count_kept`, `edge_count_glance` | Section 3.2. |
| `exact_sizes` | 918,540 × 83,160 = 76,385,786,400. |
| `witness_625` | The scramble of section 3.1, replayed: the cases, the two bad red edges, and the DR line. |

The folder also proves Zagros's corner rule (`zagros_good_corner`, `corner_table`), which the exact count uses and this page doesn't discuss. Every theorem that mentions a scramble holds for all turn lists, by induction on the scramble. The base facts are finite tables checked by compiled computation (`native_decide`, which trusts Lean's compiler). There's no `sorry` and no added axiom; the audit file prints the axioms of every theorem. The probabilities are not in Lean: they come from the Rust counts above.
