/-
  PremoveAbuse.Rules — what a premove does to a DR, for every scramble.

  Frame of the study: the linear EO is on F/B (axis 2), the DR is on U/D (axis 1), the NISS EO and its premove are on
  R/L (axis 0).  The premove (R) on the inverse is R' in front of the scramble, so (R), (R'), (L), (L') are the turns
  R' R L' L = 8 6 11 9 put in front.  Other frames are the same up to a rotation; `keeps_eo` and `zagros_rule` are
  stated for every axis.

  Words used below, all read off the stickers (EODR's definitions with an array s replaced by a function f):
    * `goodF Y f k`: the edge at place k is good for axis Y (EODR `good`);
    * `twistF f c`: twist of the corner at place c for U/D, 0 = U/D colour on U/D (EODR `twistAt`);
    * `noUD f k`: the edge at place k has no U/D colour, i.e. is an E-slice piece (EODR `eMask`);
    * `misplaced f k`: an E-slice piece outside the E slice or another piece in it (`noUD` differs from the place
      being an E-slice place); `misCount` counts them, `badCount Y` counts the edges bad for Y.
  `same_as_eodr` checks these against EODR's own definitions on every state of at most 2 turns.
-/
import PremoveAbuse.Model

namespace PremoveAbuse
open EODR EODR.cube EODR.pieces

set_option maxHeartbeats 0

def goodF (Y : Nat) (f : Nat → Nat) (k : Nat) : Bool := (REF Y).contains (f (ref Y k))
def twistF (f : Nat → Nat) (c : Nat) : Nat := (CORD[c]!.findIdx? fun i => cax (f i) == 1).getD 3
def noUD (f : Nat → Nat) (k : Nat) : Bool := !(cax (f EPL[k]![0]!) == 1 || cax (f EPL[k]![1]!) == 1)
def misplaced (f : Nat → Nat) (k : Nat) : Bool := noUD f k != (kind k == 1)
def misCount (f : Nat → Nat) : Nat := (List.range 12).countP (misplaced f)
def badCount (Y : Nat) (f : Nat → Nat) : Nat := (List.range 12).countP fun k => !goodF Y f k
/-- The edge piece at place k (its home place). -/
def pieceAt (f : Nat → Nat) (k : Nat) : Nat := edgeOf (f EPL[k]![0]!)
/-- The corner piece at place c. -/
def cpieceAt (f : Nat → Nat) (c : Nat) : Nat := cornerOf (f CORD[c]![0]!)

/-- The same notions as EODR's (`good`, `twistAt`, `eMask`), on every state of at most 2 turns. -/
theorem same_as_eodr : ∀ X ∈ seqs 2,
    (∀ Y ∈ List.range 3, ∀ k ∈ List.range 12, goodF Y (st X) k = good Y (do_ SOLVED (spell X)) k) ∧
    (∀ c ∈ List.range 8, twistF (st X) c = twistAt (do_ SOLVED (spell X)) c) ∧
    (∀ k ∈ List.range 12, noUD (st X) k = ((eMask (do_ SOLVED (spell X)) >>> k) % 2 == 1)) := by
  native_decide

/-! ## Facts about single turns and pieces (all checked by running them) -/

theorem turn_facts :
    (∀ Y ∈ List.range 3, ∀ k ∈ List.range 12, ref Y k < 54 ∧ (ref Y k == EPL[k]![0]! || ref Y k == EPL[k]![1]!)) ∧
    (∀ c ∈ List.range 8, CORD[c]! = [CORD[c]![0]!, CORD[c]![1]!, CORD[c]![2]!] ∧ CORD[c]![0]! < 54) ∧
    (∀ k ∈ List.range 12, EPL[k]![0]! < 54 ∧ EPL[k]![1]! < 54 ∧ edgeOf EPL[k]![0]! = k ∧ edgeOf EPL[k]![1]! = k) ∧
    (∀ pr ∈ EDGE_PAIRS, edgeOf pr.1 = edgeOf pr.2) := by
  native_decide

/-- Outside the 54 places nothing moves (a convention of `minv`). -/
theorem st_ge (X : List Nat) {i : Nat} (hi : ¬ i < 54) : st X i = i := by
  induction X using rev_ind with
  | nil => rfl
  | snoc X m ih => rw [st_append]; simp only [minv, hi, ite_false]; exact ih

/-- A statement about the colour of each sticker, checked for the 54 stickers of a turn's renaming, holds at every
place after every scramble with that turn in front. -/
theorem pointwise {q : Nat} {X : List Nat} (hX : Valid X) (P Q : Nat → Bool)
    (h : ∀ h ∈ List.range 54, P (st [q] h) = Q h) (hout : ∀ i, ¬ i < 54 → P i = Q i) (i : Nat) :
    P (st (q :: X) i) = Q (st X i) := by
  rw [premove_recolours]
  by_cases hi : i < 54
  · exact h _ (List.mem_range.2 (st_lt X hX i hi))
  · simp only [st_ge X hi, st_ge [q] hi]; exact hout i hi

theorem goodF_ref {Y k : Nat} (hY : Y < 3) (hk : k < 12) :
    ref Y k = EPL[k]![0]! ∨ ref Y k = EPL[k]![1]! := by
  have := (turn_facts.1 Y (List.mem_range.2 hY) k (List.mem_range.2 hk)).2
  simp only [Bool.or_eq_true, beq_iff_eq] at this
  exact this

/-- `goodF` only looks at the two stickers of the place. -/
theorem goodF_epair {Y k : Nat} (hY : Y < 3) (hk : k < 12) (f : Nat → Nat) :
    goodF Y f k = (REF Y).contains (if ref Y k == EPL[k]![0]! then (epair f k).1 else (epair f k).2) := by
  unfold goodF epair
  rcases goodF_ref hY hk with h | h
  · rw [h]; simp
  · by_cases h' : EPL[k]![1]! = EPL[k]![0]!
    · rw [h, h']; simp
    · have : (EPL[k]![1]! == EPL[k]![0]!) = false := by simpa using h'
      rw [h, this]; rfl

theorem find3 {l : List Nat} {x y z : Nat} (hl : l = [x, y, z]) (p : Nat → Bool) :
    (l.findIdx? p).getD 3 = if p x then 0 else if p y then 1 else if p z then 2 else 3 := by
  subst hl
  simp only [List.findIdx?_cons, List.findIdx?_nil]
  cases p x <;> cases p y <;> cases p z <;> rfl

theorem find0 {l : List Nat} {x y z : Nat} (hl : l = [x, y, z]) (p : Nat → Bool) :
    (l.findIdx? p).getD 3 = 0 ↔ p x = true := by
  rw [find3 hl]; cases p x <;> cases p y <;> cases p z <;> simp

theorem twistF_triple {c : Nat} (hc : c < 8) (f : Nat → Nat) :
    twistF f c = (if cax (ctriple f c).1 == 1 then 0 else if cax (ctriple f c).2.1 == 1 then 1
      else if cax (ctriple f c).2.2 == 1 then 2 else 3) :=
  find3 (turn_facts.2.1 c (List.mem_range.2 hc)).1 _

/-! ## The premove keeps the linear EO -/

/-- The finite part: a turn of axis A, as a renaming of colours, keeps the EO reference stickers of the two other
axes. -/
theorem keeps_eo_table : ∀ q ∈ List.range 18, ∀ h ∈ List.range 54,
    ∀ Y ∈ List.range 3, Y ≠ maxis q → (REF Y).contains (st [q] h) = (REF Y).contains h := by
  native_decide

/-- **The linear EO survives the premove.**  Put any turn q of an axis A in front of any scramble: every edge is good
or bad for each of the two other axes exactly as before.  In particular (R) keeps the F/B EO of a linear EO solved. -/
theorem keeps_eo {q : Nat} (hq : q < 18) {X : List Nat} (hX : Valid X) :
    ∀ Y < 3, Y ≠ maxis q → ∀ k < 12, goodF Y (st (q :: X)) k = goodF Y (st X) k := by
  intro Y hY hne k _
  exact pointwise hX (fun h => (REF Y).contains h) (fun h => (REF Y).contains h)
    (fun h hh => keeps_eo_table q (List.mem_range.2 hq) h hh Y (List.mem_range.2 hY) hne) (fun _ _ => rfl) _

/-! ## Zagros's rule -/

/-- **Zagros's rule**, every frame.  Put a quarter turn q of axis A in front.  For each other axis C (B the third):
a sticker of a piece outside q's layer carries a C colour exactly when it did; a sticker of a piece in q's layer
carries a C colour exactly when it carried a B colour.  (Both directions of the quarter turn give the same.) -/
theorem zagros_rule : ∀ q ∈ List.range 18, qturn q = true → ∀ C ∈ List.range 3, C ≠ maxis q →
    ∀ h ∈ List.range 54,
      (cax (st [q] h) == C) = (if onLayer q h then cax h == 3 - maxis q - C else cax h == C) := by
  native_decide

/-- The premoves of the study: (R) (R') (L) (L') are R' R L' L in front. -/
def PREMOVES : List Nat := [8, 6, 11, 9]

theorem premove_facts : ∀ q ∈ PREMOVES, q < 18 ∧ qturn q = true ∧ maxis q = 0 := by native_decide

/-- Zagros's rule for corners, for every scramble X: after (R), (R'), (L) or (L'), the U/D twist of each corner is
where, in the plain state, the sticker sits that has an F/B colour (a piece from the turned layer) or a U/D colour
(any other piece). -/
theorem zagros_corners {q : Nat} (hq : q ∈ PREMOVES) {X : List Nat} (hX : Valid X) (c : Nat) :
    twistF (st (q :: X)) c =
      (CORD[c]!.findIdx? fun i => if onLayer q (st X i) then cax (st X i) == 2 else cax (st X i) == 1).getD 3 := by
  obtain ⟨h18, hqt, hax⟩ := premove_facts q hq
  unfold twistF
  congr 2
  funext i
  refine pointwise hX (fun h => cax h == 1) (fun h => if onLayer q h then cax h == 2 else cax h == 1) ?_ ?_ i
  · intro h hh
    have := zagros_rule q (List.mem_range.2 h18) hqt 1 (by simp) (by omega) h hh
    rw [hax] at this; exact this
  · intro i hi; simp [onLayer, hi]

/-- The same as one glance per corner: after the premove the corner at place c is good for U/D exactly when the
sticker on its U/D face has an F/B colour (if the piece is from the turned layer) or a U/D colour (otherwise). -/
theorem zagros_good_corner {q : Nat} (hq : q ∈ PREMOVES) {X : List Nat} (hX : Valid X) {c : Nat} (hc : c < 8) :
    twistF (st (q :: X)) c = 0 ↔
      (if onLayer q (st X CORD[c]![0]!) then cax (st X CORD[c]![0]!) = 2 else cax (st X CORD[c]![0]!) = 1) := by
  rw [zagros_corners hq hX, find0 (turn_facts.2.1 c (List.mem_range.2 hc)).1]
  split <;> simp

/-- Zagros's rule for edges, finite part: after (R) or (R') the edges with no U/D colour are FL, BL, UR, DR; after
(L) or (L'), FR, BR, UL, DL. -/
theorem zagros_edges_table :
    (∀ q ∈ [8, 6], ((List.range 12).filter fun p => noUD (st [q]) p).map ename = ["BL", "FL", "DR", "UR"]) ∧
    (∀ q ∈ [11, 9], ((List.range 12).filter fun p => noUD (st [q]) p).map ename = ["DL", "UL", "BR", "FR"]) ∧
    ((List.range 12).filter fun p => noUD id p).map ename = ["BL", "FL", "BR", "FR"] := by
  native_decide

/-- The E-slice pieces after the premove, by home place: BL FL DR UR for (R) and (R'), DL UL BR FR for (L), (L'). -/
def SLICE_AFTER (q : Nat) : List Nat := if q == 8 || q == 6 then [1, 2, 8, 11] else [0, 3, 9, 10]

theorem zagros_edges_finite : ∀ q ∈ PREMOVES, ∀ pr ∈ EDGE_PAIRS,
    (!(cax (st [q] pr.1) == 1 || cax (st [q] pr.2) == 1)) = (SLICE_AFTER q).contains (edgeOf pr.1) := by
  native_decide

/-- **Zagros's rule for edges**, every scramble: after the premove, place k holds an E-slice piece exactly when in
the plain state it holds FL, BL, UR or DR (for (R), (R')), or FR, BR, UL, DL (for (L), (L')). -/
theorem zagros_edges {q : Nat} (hq : q ∈ PREMOVES) {X : List Nat} (hX : Valid X) {k : Nat} (hk : k < 12) :
    noUD (st (q :: X)) k = (SLICE_AFTER q).contains (pieceAt (st X) k) := by
  unfold noUD pieceAt
  rw [premove_recolours]
  exact edge_lift hX hk (fun pr => (!(cax (st [q] pr.1) == 1 || cax (st [q] pr.2) == 1)) =
    (SLICE_AFTER q).contains (edgeOf pr.1)) (zagros_edges_finite q hq)

/-! ## The transition tables (what the exact count of the study uses) -/

/-- How much the premove adds to the twist of each corner piece (by home place DBL DFL UBL UFL DBR DFR UBR UFR). -/
def CSHIFT (q : Nat) : List Nat := if q == 8 || q == 6 then [0, 0, 0, 0, 1, 2, 2, 1] else [2, 1, 1, 2, 0, 0, 0, 0]

theorem corner_table_finite : ∀ q ∈ PREMOVES, ∀ t ∈ CORNER_TRIPLES,
    (if cax (st [q] t.1) == 1 then 0 else if cax (st [q] t.2.1) == 1 then 1
      else if cax (st [q] t.2.2) == 1 then 2 else 3) =
    ((if cax t.1 == 1 then 0 else if cax t.2.1 == 1 then 1 else if cax t.2.2 == 1 then 2 else 3) +
      (CSHIFT q)[cornerOf t.1]!) % 3 := by
  native_decide

/-- **Corner table**, every scramble: after (R) or (R') the twist of the corner at each place is its twist before
plus 1 (UFR, DBR) or 2 (UBR, DFR), mod 3, and unchanged for the L-layer corners; after (L), (L') plus 1 for DFL,
UBL and 2 for UFL, DBL.  So a good corner of the turned layer always turns bad, and of its two bad twists exactly one
turns good.  (Twists are positions in `CORD`, read counterclockwise seen from outside the corner.) -/
theorem corner_table {q : Nat} (hq : q ∈ PREMOVES) {X : List Nat} (hX : Valid X) {c : Nat} (hc : c < 8) :
    twistF (st (q :: X)) c = (twistF (st X) c + (CSHIFT q)[cpieceAt (st X) c]!) % 3 := by
  rw [twistF_triple hc, twistF_triple hc, cpieceAt, premove_recolours]
  exact corner_lift hX hc (fun t => (if cax (st [q] t.1) == 1 then 0 else if cax (st [q] t.2.1) == 1 then 1
      else if cax (st [q] t.2.2) == 1 then 2 else 3) =
    ((if cax t.1 == 1 then 0 else if cax t.2.1 == 1 then 1 else if cax t.2.2 == 1 then 2 else 3) +
      (CSHIFT q)[cornerOf t.1]!) % 3) (corner_table_finite q hq)

/-- **Edge table**, the classes of the exact count: by whether a piece is an E-slice piece before and after the
premove, the twelve edges fall into four classes of 2, 2, 2 and 6.  For (R), (R'): FL BL stay, FR BR leave, UR DR
join; for (L), (L'): FR BR stay, FL BL leave, UL DL join. -/
theorem edge_table : ∀ q ∈ PREMOVES,
    ((List.range 12).filter fun p => noUD id p && noUD (st [q]) p).length = 2 ∧
    ((List.range 12).filter fun p => noUD id p && !noUD (st [q]) p).length = 2 ∧
    ((List.range 12).filter fun p => !noUD id p && noUD (st [q]) p).length = 2 ∧
    ((List.range 12).filter fun p => !noUD id p && !noUD (st [q]) p).length = 6 ∧
    (((List.range 12).filter fun p => noUD id p != noUD (st [q]) p).map ename =
      if q == 8 || q == 6 then ["DR", "BR", "FR", "UR"] else ["DL", "BL", "FL", "UL"]) := by
  native_decide

/-- The four edges of the turned layer, by home place. -/
def LAYER_EDGES (q : Nat) : List Nat := if q == 8 || q == 6 then [8, 9, 10, 11] else [0, 1, 2, 3]

theorem edge_flip_finite : ∀ q ∈ PREMOVES, ∀ k ∈ List.range 12, ∀ pr ∈ EDGE_PAIRS,
    ((!(cax (st [q] pr.1) == 1 || cax (st [q] pr.2) == 1)) != (kind k == 1)) =
      (((!(cax pr.1 == 1 || cax pr.2 == 1)) != (kind k == 1)) != (LAYER_EDGES q).contains (edgeOf pr.1)) := by
  native_decide

/-- **Edge flip**, every scramble: the premove (R) changes misplaced ↔ in place (for the U/D DR's E slice) for
exactly the four R-layer edges UR FR DR BR, wherever they are, and for no other edge. -/
theorem edge_flip {q : Nat} (hq : q ∈ PREMOVES) {X : List Nat} (hX : Valid X) {k : Nat} (hk : k < 12) :
    misplaced (st (q :: X)) k = (misplaced (st X) k != (LAYER_EDGES q).contains (pieceAt (st X) k)) := by
  unfold misplaced noUD pieceAt
  rw [premove_recolours]
  exact edge_lift hX hk (fun pr => ((!(cax (st [q] pr.1) == 1 || cax (st [q] pr.2) == 1)) != (kind k == 1)) =
      (((!(cax pr.1 == 1 || cax pr.2 == 1)) != (kind k == 1)) != (LAYER_EDGES q).contains (edgeOf pr.1)))
    (edge_flip_finite q hq k (List.mem_range.2 hk))

/-! ## Where the pieces go: a permutation -/

/-- The place whose edge one turn m brings to place k. -/
def src (m k : Nat) : Nat := edgeOf (minv m EPL[k]![0]!)

theorem src_finite : (∀ m ∈ List.range 18, ((List.range 12).map (src m)).Perm (List.range 12)) ∧
    (List.range 12).map (pieceAt id) = List.range 12 := by
  native_decide

theorem pieceAt_step {X : List Nat} (hX : Valid X) {m : Nat} (hm : m < 18) {k : Nat} (hk : k < 12) :
    pieceAt (st (X ++ [m])) k = pieceAt (st X) (src m k) := by
  obtain ⟨p, hp, h⟩ := mem_edge_pairs (pieces_step.2.2.1 m (List.mem_range.2 hm) k (List.mem_range.2 hk))
  have tf := (turn_facts.2.2.1 p (List.mem_range.2 hp))
  unfold pieceAt src
  simp only [st_append]
  rcases h with h | h
  · simp only [epair, id, Prod.mk.injEq] at h
    rw [h.1, tf.2.2.1]
  · simp only [epair, id, Prod.swap, Prod.mk.injEq] at h
    rw [h.1, tf.2.2.2]
    have e := (pieces_stay_together X hX).1 p hp
    exact (turn_facts.2.2.2 _ e).symm

/-- **The edges are a permutation**: after every scramble the twelve edge places hold the twelve edges, each once. -/
theorem pieces_perm : ∀ X : List Nat, Valid X → ((List.range 12).map (pieceAt (st X))).Perm (List.range 12) := by
  intro X
  induction X using rev_ind with
  | nil => intro _; rw [st_nil, src_finite.2]
  | snoc X m ih =>
    intro hv
    obtain ⟨hX, hm⟩ := hv.append
    have : (List.range 12).map (pieceAt (st (X ++ [m]))) = ((List.range 12).map (src m)).map (pieceAt (st X)) := by
      rw [List.map_map]
      apply List.map_congr_left
      intro k hk
      exact pieceAt_step hX hm (List.mem_range.1 hk)
    rw [this]
    exact ((src_finite.1 m (List.mem_range.2 hm)).map _).trans (ih hX)

theorem xor_count (a b : Nat → Bool) : ∀ l : List Nat,
    l.countP (fun x => a x != b x) + 2 * l.countP (fun x => a x && b x) = l.countP a + l.countP b := by
  intro l
  induction l with
  | nil => rfl
  | cons x l ih =>
    simp only [List.countP_cons]
    cases a x <;> cases b x <;> simp <;> omega

/-- **Edge count after the premove, by hand**: with e the misplaced edges before (the linear DR's edge count when
F/B EO is solved) and b the number of the four turned-layer edges (UR FR DR BR for (R), (R')) that are among them,
the count after the premove is e + 4 − 2b. -/
theorem edge_count_after {q : Nat} (hq : q ∈ PREMOVES) {X : List Nat} (hX : Valid X) :
    misCount (st (q :: X)) + 2 * (List.range 12).countP
        (fun k => misplaced (st X) k && (LAYER_EDGES q).contains (pieceAt (st X) k)) =
      misCount (st X) + 4 := by
  have h4 : (List.range 12).countP (fun k => (LAYER_EDGES q).contains (pieceAt (st X) k)) = 4 := by
    have e : (List.range 12).countP (fun k => (LAYER_EDGES q).contains (pieceAt (st X) k)) =
        ((List.range 12).map (pieceAt (st X))).countP (fun p => (LAYER_EDGES q).contains p) := by
      rw [List.countP_map]; rfl
    rw [e, (pieces_perm X hX).countP_eq]
    have : ∀ q ∈ PREMOVES, (List.range 12).countP (fun p => (LAYER_EDGES q).contains p) = 4 := by native_decide
    exact this q hq
  have e : misCount (st (q :: X)) =
      (List.range 12).countP (fun k => misplaced (st X) k != (LAYER_EDGES q).contains (pieceAt (st X) k)) := by
    unfold misCount
    apply List.countP_congr
    intro k hk
    rw [edge_flip hq hX (List.mem_range.1 hk)]
  rw [e, xor_count, h4]
  rfl

/-- The sizes of the exact count: 3^7 twist vectors times 420 ways to place the corners' three twist classes
(4 unshifted, 2 + 1, 2 + 2) give 918,540 corner pairs; 12! / (2! 2! 2! 6!) = 83,160 ways to place the four edge
classes; 918,540 × 83,160 equally likely combinations. -/
theorem exact_sizes :
    (∀ q ∈ PREMOVES, (CSHIFT q).count 0 = 4 ∧ (CSHIFT q).count 1 = 2 ∧ (CSHIFT q).count 2 = 2) ∧
    (8 * 7 * 6 * 5 * 4 * 3 * 2) / (4 * 3 * 2 * 2 * 2) = 420 ∧ 3 ^ 7 * 420 = 918540 ∧
    (12 * 11 * 10 * 9 * 8 * 7) / (2 * 2 * 2) = 83160 ∧ 918540 * 83160 = 76385786400 := by
  native_decide

/-! ## The edge counts -/

/-- With F/B EO solved, an edge is bad for R/L exactly when it is misplaced for the E slice (finite part). -/
theorem change_axis_finite : ∀ k ∈ List.range 12, ∀ pr ∈ EDGE_PAIRS,
    (REF 2).contains (if ref 2 k == EPL[k]![0]! then pr.1 else pr.2) = true →
      ((!(cax pr.1 == 1 || cax pr.2 == 1)) != (kind k == 1)) =
        !(REF 0).contains (if ref 0 k == EPL[k]![0]! then pr.1 else pr.2) := by
  native_decide

/-- **F/B EO turns R/L EO into the E slice**: on every scramble, at every place with an edge good for F/B, the edge
is bad for R/L exactly when it is misplaced for the U/D DR's E slice.  So with F/B EO solved, the DR's edge count
("4e") is the number of edges bad for R/L. -/
theorem change_axis {X : List Nat} (hX : Valid X) {k : Nat} (hk : k < 12) (heo : goodF 2 (st X) k = true) :
    misplaced (st X) k = !goodF 0 (st X) k := by
  rw [goodF_epair (by omega) hk] at heo ⊢
  unfold misplaced noUD
  exact edge_lift hX hk (fun pr => (REF 2).contains (if ref 2 k == EPL[k]![0]! then pr.1 else pr.2) = true →
      ((!(cax pr.1 == 1 || cax pr.2 == 1)) != (kind k == 1)) =
        !(REF 0).contains (if ref 0 k == EPL[k]![0]! then pr.1 else pr.2))
    (change_axis_finite k (List.mem_range.2 hk)) heo

/-- One turn that is not a quarter turn of Y carries the reference sticker for Y of each place to the reference
sticker of another place, the places being permuted (finite part of `bad_count_kept`). -/
def dest (Y m k : Nat) : Nat := edgeOf (minv m (ref Y k))

theorem keep_finite : ∀ Y ∈ List.range 3, ∀ m ∈ List.range 18, ¬ (qturn m = true ∧ maxis m = Y) →
    (∀ k ∈ List.range 12, minv m (ref Y k) = ref Y (dest Y m k)) ∧
    ((List.range 12).map (dest Y m)).Perm (List.range 12) := by
  native_decide

/-- A turn that is not a quarter turn of axis Y keeps the number of edges bad for Y. -/
theorem bad_count_step {Y m : Nat} (hY : Y < 3) (hm : m < 18) (hq : ¬ (qturn m = true ∧ maxis m = Y))
    (X : List Nat) : badCount Y (st (X ++ [m])) = badCount Y (st X) := by
  obtain ⟨h1, h2⟩ := keep_finite Y (List.mem_range.2 hY) m (List.mem_range.2 hm) hq
  unfold badCount
  have : (List.range 12).countP (fun k => !goodF Y (st (X ++ [m])) k) =
      (List.range 12).countP ((fun k => !goodF Y (st X) k) ∘ dest Y m) := by
    apply List.countP_congr
    intro k hk
    simp only [Function.comp, goodF, st_append, h1 k hk]
  rw [this, ← List.countP_map]
  exact h2.countP_eq _

/-- **The bad-edge count only changes on quarter turns of its axis**: if E has no quarter turn of Y, the number of
edges bad for Y after X E is the number after X. -/
theorem bad_count_kept {Y : Nat} (hY : Y < 3) : ∀ (E X : List Nat), Valid E →
    (∀ m ∈ E, ¬ (qturn m = true ∧ maxis m = Y)) → badCount Y (st (X ++ E)) = badCount Y (st X) := by
  intro E
  induction E with
  | nil => intro X _ _; simp
  | cons m E ih =>
    intro X hv hq
    have hm : m < 18 := hv m (by simp)
    rw [show X ++ m :: E = (X ++ [m]) ++ E by simp,
      ih (X ++ [m]) (fun x hx => hv x (by simp [hx])) (fun x hx => hq x (by simp [hx])),
      bad_count_step hY hm (hq m (by simp)) X]

/-- **Edge count, at a glance.**  Let E be an F/B EO of S with no R or L quarter turn, and (q) one of the premoves
(R) (R') (L) (L').  Then the DR's edge count after (q) S E (E-slice edges misplaced) is the number of edges bad for
R/L after (q) S: the bad edges of the NISS EO's axis right after the premove, a number the solver already has from
finding the NISS EO.  With no premove the same holds: the linear DR's edge count is the R/L-bad edges of S. -/
theorem edge_count_glance {q : Nat} (hq : q ∈ PREMOVES) {S E : List Nat} (hS : Valid S) (hE : Valid E)
    (hnq : ∀ m ∈ E, ¬ (qturn m = true ∧ maxis m = 0)) (heo : ∀ k < 12, goodF 2 (st (S ++ E)) k = true) :
    misCount (st (q :: (S ++ E))) = badCount 0 (st (q :: S)) ∧ misCount (st (S ++ E)) = badCount 0 (st S) := by
  obtain ⟨h18, -, hax⟩ := premove_facts q hq
  have hv : Valid (S ++ E) := Valid.app hS hE
  have hvq : Valid (q :: (S ++ E)) := Valid.cons h18 hv
  have heoq : ∀ k < 12, goodF 2 (st (q :: (S ++ E))) k = true := by
    intro k hk
    rw [keeps_eo h18 hv 2 (by omega) (by omega) k hk]; exact heo k hk
  have count (Z : List Nat) (hZ : Valid Z) (h : ∀ k < 12, goodF 2 (st Z) k = true) :
      misCount (st Z) = badCount 0 (st Z) := by
    unfold misCount badCount
    apply List.countP_congr
    intro k hk
    have hk' := List.mem_range.1 hk
    rw [change_axis hZ hk' (h k hk')]
  refine ⟨?_, ?_⟩
  · rw [count _ hvq heoq, show q :: (S ++ E) = (q :: S) ++ E from rfl]
    exact bad_count_kept (by omega) E (q :: S) hE hnq
  · rw [count _ hv heo]
    exact bad_count_kept (by omega) E S hE hnq

end PremoveAbuse
