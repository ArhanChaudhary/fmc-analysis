/-
  PairFloor.HtrPairs — HTR-equivalent pairs.

  An *HTR-equivalent pair* is a corner and a U/D-layer edge that sit next to each other in the same layer and
  look joined once opposite colours count as the same: the two stickers on their shared side face are of the
  same colour or of opposite colours.  Every true pair is one; the others are what Rodney Kinney calls
  pseudo-pairs.  In DR the U/D stickers always agree up to opposite colours, so only the side face matters.

  A state has between 0 and 16 of them, and 16 in HTR: there every face shows only its own colour and the
  opposite one.  Unlike true pairs, the number is not the same on the inverse of a state.

  `htrPair_iff_orbits`: a slot holds an HTR-equivalent pair exactly when its corner and its edge are both in
  their own half-turn orbit (the corner in its tetrad, the edge in its slice) or both out of it.
-/
import PairFloor.Pairs

namespace DRBound

/-- Corner piece `c` at corner position `p` and edge piece `e` at the touching edge position `q` form an
HTR-equivalent pair: the colour the corner shows on the shared side face and the edge's side colour are on the
same axis (both F/B or both R/L). -/
def htrPair (p q c e : Fin 8) : Bool :=
  faceRL (cornerCol c (faceRL (edgeFace q) != (tetrad c != tetrad p))) == faceRL (edgeFace e)

/-- Every true pair is an HTR-equivalent pair. -/
theorem htrPair_of_truePair : ∀ p q c e : Fin 8, truePair p q c e = true → htrPair p q c e = true := by decide

/-- A slot holds an HTR-equivalent pair exactly when the corner is out of its tetrad and the edge out of its
slice orbit, or neither is. -/
theorem htrPair_iff_orbits : ∀ p q c e : Fin 8,
    htrPair p q c e = ((tetrad c != tetrad p) == (faceRL (edgeFace e) != faceRL (edgeFace q))) := by decide

/-- Number of HTR-equivalent pairs, given the piece at each corner position and at each U/D-layer edge
position.  The 16 terms are the 16 places where a corner touches a U/D-layer edge. -/
def hpairsF (cf ef : Fin 8 → Fin 8) : Nat :=
  ind (htrPair 0 0 (cf 0) (ef 0)) + ind (htrPair 0 3 (cf 0) (ef 3)) +
  ind (htrPair 1 0 (cf 1) (ef 0)) + ind (htrPair 1 1 (cf 1) (ef 1)) +
  ind (htrPair 2 1 (cf 2) (ef 1)) + ind (htrPair 2 2 (cf 2) (ef 2)) +
  ind (htrPair 3 2 (cf 3) (ef 2)) + ind (htrPair 3 3 (cf 3) (ef 3)) +
  ind (htrPair 4 4 (cf 4) (ef 4)) + ind (htrPair 4 7 (cf 4) (ef 7)) +
  ind (htrPair 5 4 (cf 5) (ef 4)) + ind (htrPair 5 5 (cf 5) (ef 5)) +
  ind (htrPair 6 5 (cf 6) (ef 5)) + ind (htrPair 6 6 (cf 6) (ef 6)) +
  ind (htrPair 7 6 (cf 7) (ef 6)) + ind (htrPair 7 7 (cf 7) (ef 7))

/-- Number of HTR-equivalent pairs of a state. -/
def hpairs (g : State) : Nat := hpairsF (fun p => g.c.get p) (fun q => g.e.get q)

theorem hpairs_move (g : State) (m : Move) :
    hpairs (g.move m) = hpairsF (fun p => g.c.get (m.srcC.get p)) (fun q => g.e.get (m.srcE.get q)) := by
  simp [hpairs, State.move]

end DRBound
