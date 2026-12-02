# Premove abuse: worked examples

Examples to play along with [the write-up](./). Each one is a switch you'd make anyway: a NISS EO (P) N of at most 5 turns (in parts 2 and 3, 4 or 5). Next to it is the list of linear EOs of at most 4 turns on the other two axes, the ones premove abuse checks, each for DR on its target axis. Count the EOs, work out the edges, then open the answers.

- **Part 1** is three switches read step by step.
- **Part 2** is {= ex_stats('switches')['n'] =} switches as they come: drawn at random from the study's uniformly random scrambles, among switches with between 3 and 10 such EOs (a list you can actually work through). Most of them give nothing: {= ex_stats('switches')['with_hit'] =} of the {= ex_stats('switches')['n'] =} have a sub-12, which is what premove abuse is like at these counts.
- **Part 3** is {= ex_stats('hits')['n'] =} more switches, drawn the same way among those that do have a sub-12. That's {= ex_stats('hits')['hits'] =} premove-abuse DRs of 11 or less, so you can see what the good ones look like.
- **Part 4** is a line from the server.

**How to read a switch.**

- `(F') R L2 U' F` is a NISS EO with F' on the inverse side. Switching it puts F in front of the scramble. A premove-abuse DR is written `E D (P)`: the linear EO E and the DR turns D on normal, with (P) on the inverse side. Counted in all: 1 + the EO + the DR.
- *The count*, under the NISS EO: the 4-movers on the other two axes plus three times the 3-movers, and how often a switch with that count gives a sub-12 (write-up, 4.3). At a glance.
- *Qt of the premove's axis in the EO*: when it's 0, the edges after the premove are the NISS EO's bad edges, at a glance (write-up, 3.2).
- *Linear case on the DR axis*: what your normal search showed on that EO's target axis, with its best DR in turns in all. Its edge count is e.
- *Bad edges of the premove's colour*: the edges with that colour (pieces, wherever they sit) that are among the e, by name. There are b of them, found by tracing four edges. *Edges after* is e + 4 − 2b (write-up, 3.1).
- The answers, folded: the case after the premove (its corners take Zagros's trace), the premove-abuse DR of every EO, and a line for each one of 12 or less. Every turn count is the fewest there are for an EO-kept DR (exact). A sub-12 is in bold.

**Replay check.** Every move sequence and every count on this page was checked on a sticker model independent of the study's engine (54 stickers built from geometry) before the page was written: {= n(EX['checks']) =} checks, 0 mismatches. Each NISS EO is an EO on its axis, of the stated length. Each linear EO is an EO, and stays one after the premove. Every case is read off the stickers and matches the tables. On all {= n_eos_all() =} EOs the edges after the premove are e + 4 − 2b, with b read off the stickers, and the glance holds on every EO it applies to. Each DR line reaches DR, with the stated number of turns (nissy 2.0.8 found the lines). Where every shortest DR starts with a turn on the axis of the EO's last turn ({= n_cancel() =} of the {= n_lines() =} lines), that turn merges into the EO. The line below it shows the merged form, which is often the line of another EO on the list.

## Part 1. Three switches, step by step

{= ex_switch(walk(0), 1, 'A short NISS EO with lots of EOs') =}

This is the switch of the write-up's section 3.1. (R) B2 L is a 1+2, and after (R) there are {= walk(0)['badP'] =} bad R/L edges.

- **The count.** {= walk(0)['n3'] =} 3-movers and {= walk(0)['n4'] =} 4-movers make {= walk(0)['n4'] =} + 3 × {= walk(0)['n3'] =} = {= wcount(0) =}. The rule says {= pc(rule(wcount(0)), 0) =}, and switches with a count of {= chance(wcount(0))['w'] =} give a sub-12 {= pc(chance(wcount(0))['reach11'][0], 0) =} of the time. Worth it.
- **Edges at a glance.** Every EO above with 0 in the qt column has no R or L quarter turn, so it's {= walk(0)['badP'] =}e after (R) without looking. That's all four 3-movers and most of the list.
- **Edges by the rule.** `U2 L U' F` has an L. Its U/D case is {= wrow(0, "U2 L U' F")['drmC'] =}, and three red edges are among the 6 bad ones ({= ', '.join(wrow(0, "U2 L U' F")['lay']) =}), so after (R) it's 6 + 4 − 6 = 4. `R U' R' U` is {= wrow(0, "R U' R' U")['drmC'] =}, with only {= wrow(0, "R U' R' U")['lay'][0] =} bad among the red edges: 4 + 4 − 2 = 6, a step the wrong way.
- **What the edges don't tell you.** Most of this list is 4e after (R). The sub-12s are the four 3-movers and the `L2 B2 U F` pair; the corners decide which 4e cases come out short.

{= ex_switch(walk(1), 2, 'Eight 8e cases that all become 4e') =}

(L) D F2 U' R is a 1+4 with {= walk(1)['badP'] =} bad R/L edges after (L), and the list is one family of eight U/D EOs.

- **The count** is {= wcount(1) =}: a switch like this gives a sub-12 {= pc(chance(wcount(1))['reach11'][0], 0) =} of the time. Not much on paper.
- **The edges.** None of the eight has an R or L quarter turn, so all eight are {= walk(1)['badP'] =}e after (L) at a glance. The rule agrees. The normal search showed {= wrow(1, 'D2 F U D')['drmC'] =} on F/B, and all four orange edges are among the 8 bad ones, so it's 8 + 4 − 8 = 4.
- **The answer.** {= sum(e['pre'] <= 11 for e in walk(1)['eos']) =} of the 8 are sub-12, the best a {= min(e['pre'] for e in walk(1)['eos']) =}. Their linear DRs on F/B were 12 and 13, so a short linear DR on the target axis isn't what to look for.

{= ex_switch(walk(2), 3, 'A NISS EO that leaves 8 bad edges') =}

(B') B D F is a 1+3 that leaves {= walk(2)['badP'] =} bad F/B edges after (B'), the worst count at a glance. But every EO here has an F or B quarter turn, so the glance doesn't apply, and the rule tells them apart.

- **The count** is {= wcount(2) =}: {= pc(chance(wcount(2))['reach11'][0], 0) =} for a switch like this, a bit less with 8 bad edges on the NISS EO (write-up, 4.4).
- **Three bad blue edges.** `B' D' F R` and `F B' D' R` each have {= ', '.join(wrow(2, "F B' D' R")['lay']) =} among their 4 bad U/D edges: 4 + 4 − 6 = 2. Both are 2e after (B').
- **No bad blue edge.** `R' F U R` has none: 4 + 4 − 0 = 8.
- **The answer.** `F B' D' R` was a {= wrow(2, "F B' D' R")['linC'] =} on U/D without the premove and is a {= wrow(2, "F B' D' R")['pre'] =} after it ({= wrow(2, "F B' D' R")['drmP'] =}). `B' D' F R`, the best linear DR on the list at {= wrow(2, "B' D' F R")['linC'] =}, is a {= wrow(2, "B' D' F R")['pre'] =} after it ({= wrow(2, "B' D' F R")['drmP'] =}): the same edges, worse corners.

## Part 2. {= ex_stats('switches')['n'] =} switches as they come

{= ex_part('switches') =}

## Part 3. {= ex_stats('hits')['n'] =} switches that give a sub-12

{= ex_part('hits') =}

## Part 4. From the server

**Greek Nationals 2023 A3**, the scramble dougcube posted ([[D17250]]):

```
{= EX['server']['scramble'] =}
```

Daichi's line to the official optimal 15 ([[D17309]]), with the B' done on normal first:

```
B' //premove abuse
(B U R)
(D2 B') U R2 D2 B' //4b2 4e (10)
R2 U F2 L2 D
```

Their point ([[D17310]]): "7c6e switch isn't realistic, but through premove abuse, you're switching on either a 6 move 4c4e 3 pair or 4 pair". Here the "premove" is a normal turn in front of the inverse side, the mirror image of the switches above.

The edges by the rule: without the B', the inverse EO (B U R) (D2 B') leaves {= EX['server']['lin'] =} on U/D, and three of the blue edges are among the 6 bad ones ({= ', '.join(EX['server']['lay']) =}). With it, that's 6 + 4 − 6 = 4, and the case is {= EX['server']['pre'] =}. On the sticker model the line reaches DR after U R2 D2 B' and solves the cube.
