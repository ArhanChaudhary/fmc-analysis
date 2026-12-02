# PremoveAbuse: Lean 4 proofs for "Premove abuse"

Lean 4.35.0, no Mathlib. About 680 lines written by hand. `lake build` takes about 10 seconds once the eo-to-dr certificate (`../../../eo-to-dr/lean/EODR`, required by path) is built. Only that certificate's `Cube` and `Pieces` are used.

## The model

The model is the sticker model of the eo-to-dr certificate. It has 54 stickers built from geometry, and the 18 face turns are permutations of them, numbered U U2 U' D D2 D' R R2 R' L L2 L' F F2 F' B B2 B' = 0 … 17.

A scramble X (a list of turns) is read as a function `st X`: place ↦ home of the sticker sitting there after X. `st_is_the_sticker_model` checks this against EODR's arrays.

A premove is a turn in front of everything. Switching (R) and then doing a linear EO E on normal leaves the cube in the state `st (R' :: S ++ E)`. So the premoves (R) (R') (L) (L') are R' R L' L in front.

The frame is the study's: the linear EO is on F/B, the DR on U/D, and the NISS EO with its premove on R/L. Two theorems hold for every axis: `keeps_eo` and `zagros_rule`. The other frames are this one turned round.

The definitions are EODR's, with an array replaced by a function. `same_as_eodr` checks them on every state of up to 2 turns.

| Name | Meaning |
|---|---|
| `goodF Y f k` | the edge at place k is good for axis Y |
| `twistF f c` | the U/D twist of a corner |
| `noUD f k` | the edge at place k has no U/D colour (an E-slice piece) |
| `misplaced` | an E-slice piece outside the E slice, or another piece inside it |
| `misCount` | the DR's edge count |
| `badCount Y` | the number of edges bad for Y |

## What is proved

Every theorem that mentions a scramble X (or S, E) holds for all turn lists, not just a sample.

| File | Theorem | It says |
|---|---|---|
| `Model.lean` | `premove_recolours` | Doing p and then X leaves every sticker where X alone leaves it. Its colour is renamed by one fixed renaming, the one p's own state gives. A premove moves nothing in the later state; it changes which colours count as which. |
| | `pieces_stay_together` | After any scramble, each edge place holds both stickers of one edge (either way round). Each corner place holds all three stickers of one corner, in the same turning sense. |
| | `edge_lift`, `corner_lift` | So a fact about one edge or corner checked in all 24 ways it can sit in a place holds after every scramble. |
| `Rules.lean` | `keeps_eo` | Put any turn of axis A in front, quarter or half. Every edge is good or bad for the two other axes exactly as before, so the premove keeps the F/B EO of the linear EO solved. |
| | `zagros_rule` | Put a quarter turn of axis A in front, and take another axis C, with B the third. A sticker outside the turned layer carries a C colour exactly when it did. A sticker in the turned layer carries a C colour exactly when it carried a B colour. This holds for all 12 quarter turns. |
| | `zagros_corners`, `zagros_good_corner` | After (R), (R'), (L) or (L'), look at the sticker on a corner's U/D face. The corner is good for U/D exactly when that sticker has an F/B colour (for a piece from the turned layer) or a U/D colour (for any other piece). |
| | `zagros_edges` | After (R) or (R'), the E-slice pieces are FL BL UR DR. After (L) or (L'), they are FR BR UL DL. A place holds an E-slice piece after the premove exactly when it held one of those four before. |
| | `corner_table` | The corner transition table (below): after the premove, each corner's twist is its old twist plus a fixed shift for its piece. |
| | `edge_table` | The edge transition table (below): the four classes of 2, 2, 2 and 6 pieces. |
| | `edge_flip` | (R) switches misplaced ↔ in place for exactly the four R-layer edges UR FR DR BR, wherever they are, and for no other edge. |
| | `pieces_perm` | The twelve edge places hold the twelve edges, each once. |
| | `edge_count_after` | Let e be the misplaced edges before the premove and b the number of the four turned-layer edges among them. The count after the premove is e + 4 − 2b. |
| | `change_axis` | At a place whose edge is good for F/B, the edge is bad for R/L exactly when it is misplaced for the U/D DR's E slice. So with F/B EO solved, the "4e" of a DR is the number of edges bad for R/L. |
| | `bad_count_kept` | The number of edges bad for an axis changes only on quarter turns of that axis. |
| | `edge_count_glance` | Take an F/B EO E of S with no R or L quarter turn. After (R) S E, the DR's edge count is the number of edges bad for R/L after (R) S. Those are the bad edges on the NISS EO's axis right after the premove. With no premove, the linear DR's edge count is the R/L-bad edges of S. |
| | `exact_sizes` | The sizes behind the study's exact count: 3^7 × 420 = 918,540 corner pairs and 83,160 placements of the edge classes. That makes 918,540 × 83,160 = 76,385,786,400 equally likely combinations. |
| `Witness.lean` | `witness_625` | One switch from the study's uniform scrambles, replayed (see below). |
| `Audit.lean` | | `#print axioms` for each theorem above. |

### The transition tables

**Corners.** After the premove, a corner's twist is its old twist plus the shift of its piece, mod 3:

| Premove | Shift +1 | Shift +2 | Shift 0 |
|---|---|---|---|
| (R), (R') | UFR, DBR | UBR, DFR | the four L-layer corners |
| (L), (L') | DFL, UBL | UFL, DBL | the four R-layer corners |

Twist 0 means the U/D colour is on U/D. Twist 1 means the U/D colour is one step counterclockwise from the U/D face, looking at the corner from outside; twist 2 means two steps.

A good corner of the turned layer always turns bad. Of its two bad twists, exactly one turns good: the one with its F/B sticker on U/D, as in Zagros's rule. The shifts come in classes of 4, 2 and 2, which gives 8! / (4! 2! 2!) = 420 placements.

**Edges.** Each edge is sorted by whether it is an E-slice piece before and after the premove:

| Premove | Before and after | Before only | After only | Neither |
|---|---|---|---|---|
| (R), (R') | FL, BL | FR, BR | UR, DR | the other 6 |
| (L), (L') | FR, BR | FL, BL | UL, DL | the other 6 |

These classes of 2, 2, 2 and 6 give 12! / (2! 2! 2! 6!) = 83,160 placements.

### The witness

The witness is scramble 625 of the 50,000 uniform scrambles:

`U' R2 F2 R2 F2 D2 U B2 L2 D' L2 B2 F2 U' B' R' U2 L' B2 R2 F' L U`

1. **The EOs.** The NISS EO is (R) B2 L. L2 U F is an F/B EO with no R or L quarter turn.
2. **Linear.** On normal, the DR is 6c4e.
3. **After (R).** With (R) switched, the DR is 4c4e. Two counts give the 4e:
   - the 4 R/L-bad edges after (R) S, by `edge_count_glance`;
   - 4 + 4 − 2·2, by `edge_count_after`, because DR and FR are the misplaced R-layer edges.
4. **The finish.** L2 D' B2 D L finishes the DR after (R). It does not finish it without the premove. That makes 1 + 3 + 5 = 9 moves against the linear 3 + 9 = 12.

The two lengths are nissy's optimal DR lengths, not something this file checks.

## Trust

Some theorems are checked by Lean's kernel alone; `#print axioms` shows `propext`, `Classical.choice` and `Quot.sound` only:
- `premove_recolours`
- `st_ge`
- `xor_count`
- the list helpers

The finite tables are compiled computations (`native_decide`):
- `st_is_the_sticker_model`
- `pieces_step`, `edge_pairs_swap`, `corner_triples_rot`
- `same_as_eodr`
- `turn_facts`
- `keeps_eo_table`
- `zagros_rule`, `premove_facts`, `zagros_edges_table`, `zagros_edges_finite`
- `corner_table_finite`, `edge_table`, `edge_flip_finite`
- `src_finite`
- `change_axis_finite`
- `keep_finite`
- `exact_sizes`
- `witness_625`

Each of these runs over at most a few thousand cases: turns × stickers, or places × the 24 ways a piece sits. The one larger case is the model check over all 6,175 sequences of up to 3 turns.

The theorems about every scramble are proved from these tables by induction on the scramble, and they inherit the tables' trust. There is no `sorry`.

## Not in Lean

These are outside the Lean proofs:
- every probability in the write-up: the exact count over the 76 billion combinations, the 50,000 real scrambles, the fitted count rule;
- every DR distance, which comes from the eo-to-dr coset table and nissy.

What the Lean does fix is what those computations rest on:
- that a premove is a recolouring;
- what it does to each piece (the transition tables the exact count enumerates);
- that it keeps the linear EO solved;
- the by-hand edge and corner rules.
