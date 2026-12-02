/-
  PremoveAbuse.Model — a scramble as a function on sticker places, and the two facts everything else rests on.

  The sticker model is the one of the eo-to-dr certificate (`EODR.Cube`, `EODR.Pieces`: 54 stickers built from
  geometry, the 18 face turns as permutations of them, U U2 U' D D2 D' R R2 R' L L2 L' F F2 F' B B2 B' = 0 … 17).
  Here a turn sequence X (a list of those numbers) is read as a function `st X`: `st X i` = the home of the sticker
  sitting at place i after X is done on a solved cube.  `st_is_the_sticker_model` checks that this is the same
  thing as EODR's arrays (`do_` of cube.py).

  A premove is a turn put in front of everything: (R) on the inverse is R' in front of the scramble, so the state a
  solver has after switching (R) and doing a linear EO E on normal is `st (R' :: S ++ E)`.

  `premove_recolours`: a turn put in front does not move a single sticker of the later state; it only renames the
  colours, by one fixed renaming (`st [p]`).  `pieces_stay_together`: on every scramble each edge place holds the two
  stickers of one edge, and each corner place the three stickers of one corner, in the same turning sense.
-/
import EODR.Cube
import EODR.Pieces

namespace PremoveAbuse
open EODR EODR.cube EODR.pieces

set_option maxHeartbeats 0

/-! ## Turns as functions -/

/-- `INV[m][j]`: the place whose sticker turn m carries to place j. -/
def INV : Array (Array Nat) :=
  (Array.range 18).map fun m => (Array.range 54).map fun j => (MV[m]!).toList.idxOf j

/-- After turn m, place j holds what place `minv m j` held before (j < 54; other numbers are left alone). -/
def minv (m j : Nat) : Nat := if j < 54 then INV[m]![j]! else j

/-- The state after the turns X (numbers 0 … 17, done left to right) on a solved cube: place ↦ home of its sticker. -/
def st (X : List Nat) : Nat → Nat := X.foldl (fun f m => fun j => f (minv m j)) id

/-- The name of a turn sequence, as `do_` reads it. -/
def spell (X : List Nat) : String := " ".intercalate (X.map fun m => NAMES[m]!)

/-- All turn sequences of exactly n turns, and of at most n. -/
def seqsEq : Nat → List (List Nat)
  | 0 => [[]]
  | n + 1 => (seqsEq n).flatMap fun X => (List.range 18).map fun m => X ++ [m]
def seqs (n : Nat) : List (List Nat) := (List.range (n + 1)).flatMap seqsEq

/-- Induction from the end of a list (core Lean has none for `List`). -/
theorem rev_ind {motive : List Nat → Prop} (nil : motive []) (snoc : ∀ X m, motive X → motive (X ++ [m]))
    (X : List Nat) : motive X := by
  rw [← List.reverse_reverse X]
  induction X.reverse with
  | nil => exact nil
  | cons m l ih => rw [List.reverse_cons]; exact snoc _ _ ih

/-- Every number in X is one of the 18 turns. -/
def Valid (X : List Nat) : Prop := ∀ m ∈ X, m < 18

/-- Axis of turn m (0 R/L, 1 U/D, 2 F/B), and whether it is a quarter turn. -/
def maxis (m : Nat) : Nat := (AX FACES[m / 3]!).1
def qturn (m : Nat) : Bool := m % 3 != 1

/-- Sticker home h (< 54) belongs to a cubie of the layer that turn m turns. -/
def onLayer (m h : Nat) : Bool := h < 54 && (cube.ST[h]!.1)[(AX FACES[m / 3]!).1]! == (AX FACES[m / 3]!).2

/-- Readable names: edge places k = 0 … 11 and corner places c = 0 … 7 (U/D letter, then F/B, then R/L). -/
def letters (p : Vec) : String :=
  (if p[1]! == 1 then "U" else if p[1]! == -1 then "D" else "") ++
  (if p[2]! == 1 then "F" else if p[2]! == -1 then "B" else "") ++
  (if p[0]! == 1 then "R" else if p[0]! == -1 then "L" else "")
def ename (k : Nat) : String := letters EDGES[k]!
def cname (c : Nat) : String := letters CORNERS[c]!

/-! ## The model is EODR's -/

/-- `minv m` undoes turn m on the 54 places; and on every sequence of at most 3 turns, `st` gives what EODR's
`do_` (cube.py's `do`) gives, place by place.  Edge and corner names, in index order. -/
theorem st_is_the_sticker_model :
    (∀ m ∈ List.range 18, ∀ i ∈ List.range 54,
      minv m i < 54 ∧ minv m (MV[m]![i]!) = i ∧ MV[m]![minv m i]! = i) ∧
    (∀ X ∈ seqs 3, (List.range 54).map (st X) = (do_ SOLVED (spell X)).toList) ∧
    (List.range 12).map ename = ["DL", "BL", "FL", "UL", "DB", "DF", "UB", "UF", "DR", "BR", "FR", "UR"] ∧
    (List.range 8).map cname = ["DBL", "DFL", "UBL", "UFL", "DBR", "DFR", "UBR", "UFR"] := by
  native_decide

theorem minv_lt {m i : Nat} (hm : m < 18) (hi : i < 54) : minv m i < 54 :=
  (st_is_the_sticker_model.1 m (List.mem_range.2 hm) i (List.mem_range.2 hi)).1

@[simp] theorem st_nil : st [] = id := rfl

theorem st_append (X : List Nat) (m : Nat) : st (X ++ [m]) = fun j => st X (minv m j) := by
  simp [st, List.foldl_append]

theorem Valid.append {X : List Nat} {m : Nat} (h : Valid (X ++ [m])) : Valid X ∧ m < 18 :=
  ⟨fun x hx => h x (List.mem_append_left _ hx), h m (by simp)⟩

theorem Valid.cons {p : Nat} {X : List Nat} (hp : p < 18) (h : Valid X) : Valid (p :: X) := by
  intro x hx
  rcases List.mem_cons.1 hx with rfl | hx
  · exact hp
  · exact h x hx

theorem Valid.app {X E : List Nat} (hX : Valid X) (hE : Valid E) : Valid (X ++ E) := by
  intro x hx
  rcases List.mem_append.1 hx with hx | hx
  · exact hX x hx
  · exact hE x hx

/-- Places stay places: on any valid sequence, `st X` sends 0 … 53 into 0 … 53. -/
theorem st_lt : ∀ X : List Nat, Valid X → ∀ i < 54, st X i < 54 := by
  intro X
  induction X using rev_ind with
  | nil => intro _ i hi; simpa using hi
  | snoc X m ih =>
    intro hv i hi
    obtain ⟨hX, hm⟩ := hv.append
    rw [st_append]
    exact ih hX _ (minv_lt hm hi)

/-! ## A premove recolours -/

/-- **A premove recolours.**  Doing p first and then X leaves, at every place, the sticker X would leave there, with
its colour renamed by `st [p]` (the renaming p's own state gives).  So no piece of the later state moves; a premove
only changes which colours count as which.  (Every list X, every p: no table involved.) -/
theorem premove_recolours (p : Nat) (X : List Nat) : st (p :: X) = fun j => st [p] (st X j) := by
  induction X using rev_ind with
  | nil => rfl
  | snoc X m ih =>
    rw [← List.cons_append, st_append, ih, st_append]

/-! ## Pieces stay together -/

/-- The stickers at the two places of edge place k, and at the three places of corner place c (U/D sticker first,
then round the corner in EODR's fixed sense, `CORD`). -/
def epair (f : Nat → Nat) (k : Nat) : Nat × Nat := (f EPL[k]![0]!, f EPL[k]![1]!)
def ctriple (f : Nat → Nat) (c : Nat) : Nat × Nat × Nat := (f CORD[c]![0]!, f CORD[c]![1]!, f CORD[c]![2]!)

def rot3 : Nat × Nat × Nat → Nat × Nat × Nat
  | (a, b, d) => (b, d, a)

/-- The 24 ways an edge can sit in an edge place (12 edges, either way round), and the 24 ways a corner can sit in a
corner place (8 corners, 3 twists, same turning sense). -/
def EDGE_PAIRS : List (Nat × Nat) := (List.range 12).flatMap fun p => [epair id p, (epair id p).swap]
def CORNER_TRIPLES : List (Nat × Nat × Nat) :=
  (List.range 8).flatMap fun c => [ctriple id c, rot3 (ctriple id c), rot3 (rot3 (ctriple id c))]

/-- One turn, and the solved cube, keep pieces together (the finite part of `pieces_stay_together`). -/
theorem pieces_step :
    (∀ k ∈ List.range 12, epair id k ∈ EDGE_PAIRS) ∧ (∀ c ∈ List.range 8, ctriple id c ∈ CORNER_TRIPLES) ∧
    (∀ m ∈ List.range 18, ∀ k ∈ List.range 12, epair (minv m) k ∈ EDGE_PAIRS) ∧
    (∀ m ∈ List.range 18, ∀ c ∈ List.range 8, ctriple (minv m) c ∈ CORNER_TRIPLES) := by
  native_decide

theorem mem_edge_pairs {pr : Nat × Nat} (h : pr ∈ EDGE_PAIRS) :
    ∃ p < 12, pr = epair id p ∨ pr = (epair id p).swap := by
  simp only [EDGE_PAIRS, List.mem_flatMap, List.mem_range, List.mem_cons, List.not_mem_nil, or_false] at h
  exact h

theorem mem_corner_triples {t : Nat × Nat × Nat} (h : t ∈ CORNER_TRIPLES) :
    ∃ c < 8, t = ctriple id c ∨ t = rot3 (ctriple id c) ∨ t = rot3 (rot3 (ctriple id c)) := by
  simp only [CORNER_TRIPLES, List.mem_flatMap, List.mem_range, List.mem_cons, List.not_mem_nil, or_false] at h
  exact h

theorem edge_pairs_swap : ∀ pr ∈ EDGE_PAIRS, pr.swap ∈ EDGE_PAIRS := by native_decide
theorem corner_triples_rot : ∀ t ∈ CORNER_TRIPLES, rot3 t ∈ CORNER_TRIPLES := by native_decide

/-- **Pieces stay together.**  After any sequence of face turns, each edge place holds both stickers of one edge
(either way round) and each corner place all three stickers of one corner, in the same turning sense. -/
theorem pieces_stay_together : ∀ X : List Nat, Valid X →
    (∀ k < 12, epair (st X) k ∈ EDGE_PAIRS) ∧ (∀ c < 8, ctriple (st X) c ∈ CORNER_TRIPLES) := by
  intro X
  induction X using rev_ind with
  | nil =>
    intro _
    exact ⟨fun k hk => pieces_step.1 k (List.mem_range.2 hk), fun c hc => pieces_step.2.1 c (List.mem_range.2 hc)⟩
  | snoc X m ih =>
    intro hv
    obtain ⟨hX, hm⟩ := hv.append
    obtain ⟨ihE, ihC⟩ := ih hX
    rw [st_append]
    refine ⟨fun k hk => ?_, fun c hc => ?_⟩
    · obtain ⟨p, hp, h⟩ := mem_edge_pairs (pieces_step.2.2.1 m (List.mem_range.2 hm) k (List.mem_range.2 hk))
      have e := ihE p hp
      rcases h with h | h
      · simp only [epair, Prod.mk.injEq] at h ⊢
        rw [h.1, h.2]; exact e
      · simp only [epair, Prod.swap, Prod.mk.injEq] at h ⊢
        rw [h.1, h.2]; exact edge_pairs_swap _ e
    · obtain ⟨d, hd, h⟩ :=
        mem_corner_triples (pieces_step.2.2.2 m (List.mem_range.2 hm) c (List.mem_range.2 hc))
      have e := ihC d hd
      rcases h with h | h | h
      · simp only [ctriple, Prod.mk.injEq] at h ⊢
        rw [h.1, h.2.1, h.2.2]; exact e
      · simp only [ctriple, rot3, Prod.mk.injEq] at h ⊢
        rw [h.1, h.2.1, h.2.2]; exact corner_triples_rot _ e
      · simp only [ctriple, rot3, Prod.mk.injEq] at h ⊢
        rw [h.1, h.2.1, h.2.2]; exact corner_triples_rot _ (corner_triples_rot _ e)

/-- Any statement about one edge in one place that holds for all 24 ways an edge can sit there holds for the edge
in that place after every scramble; the same for corners. -/
theorem edge_lift {X : List Nat} (hX : Valid X) {k : Nat} (hk : k < 12) (P : Nat × Nat → Prop)
    (h : ∀ pr ∈ EDGE_PAIRS, P pr) : P (epair (st X) k) :=
  h _ ((pieces_stay_together X hX).1 k hk)

theorem corner_lift {X : List Nat} (hX : Valid X) {c : Nat} (hc : c < 8) (P : Nat × Nat × Nat → Prop)
    (h : ∀ t ∈ CORNER_TRIPLES, P t) : P (ctriple (st X) c) :=
  h _ ((pieces_stay_together X hX).2 c hc)

end PremoveAbuse
