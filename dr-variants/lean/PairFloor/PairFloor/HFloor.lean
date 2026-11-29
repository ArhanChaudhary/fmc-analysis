/-
  PairFloor.HFloor — the floor on side half turns before HTR.

  `htr_pair_floor`: if a sequence `w` of DR moves takes `g` to HTR, then
      16 ≤ hpairs g + 4 · (number of side half turns in w),
  because U and D moves never change the number of HTR-equivalent pairs, a side half turn changes it by at
  most 4, and an HTR state has all 16.

  Read with t quarter turns left on the way to HTR and k HTR-equivalent pairs: HTR is at least
  t + (16 − k) / 4 moves away (`htr_pair_floor_length`).  With 2 quarter turns left:
      16 pairs: 2 moves or more    12: 3    8: 4    4: 5    0: 6
  The same holds on the inverse, with the count taken on the inverse: it is a statement about any state.
-/
import PairFloor.HSteps
import PairFloor.Floor

namespace DRBound

/-- One move: U and D moves keep the number of HTR-equivalent pairs, a side half turn changes it by at most 4. -/
theorem hpairs_step (g : State) (m : Move) :
    hpairs (g.move m) ≤ hpairs g + (if m.isSide then 4 else 0) ∧
    hpairs g ≤ hpairs (g.move m) + (if m.isSide then 4 else 0) := by
  rw [hpairs_move]
  unfold hpairs
  cases m
  · have h := hstep_U (fun p => g.c.get p) (fun q => g.e.get q); exact ⟨Nat.le_of_eq h, Nat.le_of_eq h.symm⟩
  · have h := hstep_U2 (fun p => g.c.get p) (fun q => g.e.get q); exact ⟨Nat.le_of_eq h, Nat.le_of_eq h.symm⟩
  · have h := hstep_U3 (fun p => g.c.get p) (fun q => g.e.get q); exact ⟨Nat.le_of_eq h, Nat.le_of_eq h.symm⟩
  · have h := hstep_D (fun p => g.c.get p) (fun q => g.e.get q); exact ⟨Nat.le_of_eq h, Nat.le_of_eq h.symm⟩
  · have h := hstep_D2 (fun p => g.c.get p) (fun q => g.e.get q); exact ⟨Nat.le_of_eq h, Nat.le_of_eq h.symm⟩
  · have h := hstep_D3 (fun p => g.c.get p) (fun q => g.e.get q); exact ⟨Nat.le_of_eq h, Nat.le_of_eq h.symm⟩
  · exact hstep_R2 (fun p => g.c.get p) (fun q => g.e.get q)
  · exact hstep_L2 (fun p => g.c.get p) (fun q => g.e.get q)
  · exact hstep_F2 (fun p => g.c.get p) (fun q => g.e.get q)
  · exact hstep_B2 (fun p => g.c.get p) (fun q => g.e.get q)

/-- U and D moves (quarter or half) never change the number of HTR-equivalent pairs. -/
theorem hpairs_move_ud (g : State) (m : Move) (h : m.isSide = false) : hpairs (g.move m) = hpairs g := by
  have := hpairs_step g m
  simp [h] at this
  omega

/-- Every corner is in its tetrad and every U/D-layer edge in its slice orbit. -/
def InOrbits (g : State) : Prop :=
  (∀ p : Fin 8, tetrad (g.c.get p) = tetrad p) ∧ (∀ q : Fin 8, faceRL (edgeFace (g.e.get q)) = faceRL (edgeFace q))

instance (g : State) : Decidable (InOrbits g) := by unfold InOrbits; infer_instance

/-- With every corner in its tetrad and every edge in its slice orbit, all 16 slots hold an HTR-equivalent
pair. -/
theorem hpairs_of_inOrbits (g : State) (h : InOrbits g) : hpairs g = 16 := by
  obtain ⟨hc, he⟩ := h
  simp [hpairs, hpairsF, htrPair_iff_orbits, hc, he, ind]

/-- A half turn keeps every corner in its tetrad. -/
theorem half_tetrad (m : Move) (hm : m.isHalf = true) : ∀ p : Fin 8, tetrad (m.srcC.get p) = tetrad p := by
  cases m <;> first | exact absurd hm (by decide) | decide

/-- A half turn keeps every U/D-layer edge in its slice orbit. -/
theorem half_orbit (m : Move) (hm : m.isHalf = true) :
    ∀ q : Fin 8, faceRL (edgeFace (m.srcE.get q)) = faceRL (edgeFace q) := by
  cases m <;> first | exact absurd hm (by decide) | decide

theorem inOrbits_move (g : State) (m : Move) (hm : m.isHalf = true) (h : InOrbits g) : InOrbits (g.move m) := by
  obtain ⟨hc, he⟩ := h
  constructor
  · intro p
    simp only [State.move, permute8_get]
    rw [hc, half_tetrad m hm]
  · intro q
    simp only [State.move, permute8_get]
    rw [he, half_orbit m hm]

/-- An HTR state: reached from the solved cube by half turns. -/
def IsHTR (g : State) : Prop := ∃ v : List Move, (∀ m ∈ v, m.isHalf = true) ∧ solved.apply v = g

theorem inOrbits_apply (g : State) (v : List Move) (hv : ∀ m ∈ v, m.isHalf = true) (h : InOrbits g) :
    InOrbits (g.apply v) := by
  induction v generalizing g with
  | nil => simpa using h
  | cons m v ih =>
    rw [State.apply_cons]
    exact ih (g.move m) (fun x hx => hv x (List.mem_cons_of_mem m hx)) (inOrbits_move g m (hv m List.mem_cons_self) h)

/-- In HTR every corner is in its tetrad and every U/D-layer edge in its slice orbit. -/
theorem inOrbits_of_isHTR (g : State) (h : IsHTR g) : InOrbits g := by
  obtain ⟨v, hv, rfl⟩ := h
  exact inOrbits_apply solved v hv (by decide)

/-- An HTR state has all 16 HTR-equivalent pairs. -/
theorem hpairs_of_isHTR (g : State) (h : IsHTR g) : hpairs g = 16 :=
  hpairs_of_inOrbits g (inOrbits_of_isHTR g h)

/-- **The floor on side half turns.**  A sequence of DR moves that brings every corner into its tetrad and
every U/D-layer edge into its slice orbit has at least `(16 - hpairs g) / 4` side half turns. -/
theorem htr_pair_floor_orbits (g : State) (w : List Move) (h : InOrbits (g.apply w)) :
    16 ≤ hpairs g + 4 * sideCount w := by
  induction w generalizing g with
  | nil => simp only [State.apply_nil] at h; rw [hpairs_of_inOrbits g h]; omega
  | cons m w ih =>
    have h1 := ih (g.move m) (by simpa using h)
    have h2 := (hpairs_step g m).1
    have h3 : sideCount (m :: w) = sideCount w + (if m.isSide then 1 else 0) := by
      simp [sideCount, List.countP_cons]
    by_cases hm : m.isSide = true
    · simp [hm] at h2 h3; omega
    · simp [hm] at h2 h3; omega

/-- **The floor before HTR.**  A sequence of DR moves that takes a state with `hpairs g` HTR-equivalent pairs
to HTR has at least `(16 - hpairs g) / 4` side half turns. -/
theorem htr_pair_floor (g : State) (w : List Move) (h : IsHTR (g.apply w)) :
    16 ≤ hpairs g + 4 * sideCount w :=
  htr_pair_floor_orbits g w (inOrbits_of_isHTR _ h)

/-- Number of quarter turns (U U' D D') in a sequence. -/
def qtCount (w : List Move) : Nat := w.countP (fun m => !m.isHalf)

/-- Side half turns and quarter turns are different moves. -/
theorem side_add_qt_le_length (w : List Move) : sideCount w + qtCount w ≤ w.length := by
  induction w with
  | nil => simp [sideCount, qtCount]
  | cons m w ih =>
    have hs : sideCount (m :: w) = sideCount w + (if m.isSide then 1 else 0) := by
      simp [sideCount, List.countP_cons]
    have hq : qtCount (m :: w) = qtCount w + (if m.isHalf then 0 else 1) := by
      simp only [qtCount, List.countP_cons]
      cases m.isHalf <;> simp
    have hx : (if m.isSide then 1 else 0) + (if m.isHalf then 0 else 1) ≤ 1 := by cases m <;> decide
    simp only [List.length_cons]
    omega

/-- The same in total moves: with `t` quarter turns on the way, HTR is at least `t + (16 - hpairs g) / 4`
moves away. -/
theorem htr_pair_floor_length (g : State) (w : List Move) (h : IsHTR (g.apply w)) :
    16 + 4 * qtCount w ≤ hpairs g + 4 * w.length := by
  have h1 := htr_pair_floor g w h
  have h2 := side_add_qt_le_length w
  omega

/-- A true pair is an HTR-equivalent pair, so a state has at least as many of the second kind. -/
theorem pairs_le_hpairs (g : State) : pairs g ≤ hpairs g := by
  have key : ∀ p q c e : Fin 8, ind (truePair p q c e) ≤ ind (htrPair p q c e) := by decide
  simp only [pairs, hpairs, pairsF, hpairsF]
  have := key 0 0 (g.c.get 0) (g.e.get 0); have := key 0 3 (g.c.get 0) (g.e.get 3)
  have := key 1 0 (g.c.get 1) (g.e.get 0); have := key 1 1 (g.c.get 1) (g.e.get 1)
  have := key 2 1 (g.c.get 2) (g.e.get 1); have := key 2 2 (g.c.get 2) (g.e.get 2)
  have := key 3 2 (g.c.get 3) (g.e.get 2); have := key 3 3 (g.c.get 3) (g.e.get 3)
  have := key 4 4 (g.c.get 4) (g.e.get 4); have := key 4 7 (g.c.get 4) (g.e.get 7)
  have := key 5 4 (g.c.get 5) (g.e.get 4); have := key 5 5 (g.c.get 5) (g.e.get 5)
  have := key 6 5 (g.c.get 6) (g.e.get 5); have := key 6 6 (g.c.get 6) (g.e.get 6)
  have := key 7 6 (g.c.get 7) (g.e.get 6); have := key 7 7 (g.c.get 7) (g.e.get 7)
  omega

/-! ### The count cannot see which HTR state came first -/

/-- Position by position, the two states hold corners of the same tetrad and edges of the same slice orbit. -/
def SameOrbits (g g' : State) : Prop :=
  (∀ p : Fin 8, tetrad (g.c.get p) = tetrad (g'.c.get p)) ∧
    (∀ q : Fin 8, faceRL (edgeFace (g.e.get q)) = faceRL (edgeFace (g'.e.get q)))

theorem sameOrbits_move (g g' : State) (m : Move) (h : SameOrbits g g') : SameOrbits (g.move m) (g'.move m) := by
  obtain ⟨hc, he⟩ := h
  constructor
  · intro p; simp only [State.move, permute8_get]; exact hc _
  · intro q; simp only [State.move, permute8_get]; exact he _

theorem sameOrbits_apply (g g' : State) (w : List Move) (h : SameOrbits g g') :
    SameOrbits (g.apply w) (g'.apply w) := by
  induction w generalizing g g' with
  | nil => simpa using h
  | cons m w ih => rw [State.apply_cons, State.apply_cons]; exact ih _ _ (sameOrbits_move g g' m h)

/-- The count only looks at which orbit each piece is in. -/
theorem hpairs_of_sameOrbits (g g' : State) (h : SameOrbits g g') : hpairs g = hpairs g' := by
  obtain ⟨hc, he⟩ := h
  simp [hpairs, hpairsF, htrPair_iff_orbits, hc, he]

/-- An HTR state has the pieces of the solved cube's orbits everywhere. -/
theorem sameOrbits_of_isHTR (h : State) (hh : IsHTR h) : SameOrbits h solved := by
  obtain ⟨hc, he⟩ := inOrbits_of_isHTR h hh
  constructor
  · intro p; rw [hc p]; simp [solved]
  · intro q; rw [he q]; simp [solved]

/-- **What an HTR state does first never changes the count.**  After the same moves, an HTR state and the
solved cube have the same number of HTR-equivalent pairs.  Read backwards: the count at a state on the way
to HTR depends on the moves from there to HTR, not on which HTR state they land on, so it says nothing
about the finish. -/
theorem hpairs_after_htr (h : State) (hh : IsHTR h) (w : List Move) :
    hpairs (h.apply w) = hpairs (solved.apply w) :=
  hpairs_of_sameOrbits _ _ (sameOrbits_apply h solved w (sameOrbits_of_isHTR h hh))

/-! ### The floor is reached at every level with 2 quarter turns left -/

/-- 12 HTR-equivalent pairs, HTR in 3 moves: `U R2 U`. -/
example : hpairs (solved.apply [.U', .R2, .U']) = 12 ∧ IsHTR ((solved.apply [.U', .R2, .U']).apply [.U, .R2, .U]) :=
  ⟨by decide, [], by simp, by decide⟩

/-- 8, HTR in 4 moves: `U R2 L2 U`. -/
example : hpairs (solved.apply [.U', .L2, .R2, .U']) = 8 ∧
    IsHTR ((solved.apply [.U', .L2, .R2, .U']).apply [.U, .R2, .L2, .U]) :=
  ⟨by decide, [], by simp, by decide⟩

/-- 4, HTR in 5 moves: `U R2 F2 B2 U`. -/
example : hpairs (solved.apply [.U', .B2, .F2, .R2, .U']) = 4 ∧
    IsHTR ((solved.apply [.U', .B2, .F2, .R2, .U']).apply [.U, .R2, .F2, .B2, .U]) :=
  ⟨by decide, [], by simp, by decide⟩

/-- 0, HTR in 6 moves: `U R2 L2 F2 B2 U`. -/
example : hpairs (solved.apply [.U', .B2, .F2, .L2, .R2, .U']) = 0 ∧
    IsHTR ((solved.apply [.U', .B2, .F2, .L2, .R2, .U']).apply [.U, .R2, .L2, .F2, .B2, .U]) :=
  ⟨by decide, [], by simp, by decide⟩

/-- The count is not the same on the inverse: the state `U' B2 F2 R2 U'` has 4, and its inverse, the state
`U R2 F2 B2 U`, has 12. -/
example : hpairs (solved.apply [.U', .B2, .F2, .R2, .U']) = 4 ∧ hpairs (solved.apply [.U, .R2, .F2, .B2, .U]) = 12 ∧
    (solved.apply [.U, .R2, .F2, .B2, .U]).IsInverseOf (solved.apply [.U', .B2, .F2, .R2, .U']) := by
  refine ⟨by decide, by decide, ?_⟩
  unfold State.IsInverseOf
  decide

end DRBound
