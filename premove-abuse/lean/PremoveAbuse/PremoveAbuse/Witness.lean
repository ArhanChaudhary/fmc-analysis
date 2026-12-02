/-
  PremoveAbuse.Witness — one switch from the study's uniform scrambles (eo-to-dr's 50,000, number 625), replayed on
  the sticker model.  The NISS EO is B2 L (R), i.e. (R) B2 L; the linear EO L2 U F on F/B has a 9-move DR on U/D
  (12 in all); with (R) switched, L2 D' B2 D L is a DR on the same EO: 1 + 3 + 5 = 9.  (That 9 and 5 are optimal is
  nissy's and the study's tables' word, not this file's.)
-/
import PremoveAbuse.Rules

namespace PremoveAbuse
open EODR EODR.cube EODR.pieces

set_option maxHeartbeats 0

/-- A move sequence as text → turn numbers. -/
def nums (s : String) : List Nat := (parse s).map fun n => NAMES.idxOf n

/-- Bad corners for U/D. -/
def badCorners (f : Nat → Nat) : Nat := (List.range 8).countP fun c => twistF f c != 0

/-- DR on U/D with F/B EO kept: no twist, no misplaced E-slice edge, every edge good for R/L and F/B. -/
def isDR (f : Nat → Nat) : Bool :=
  badCorners f == 0 && misCount f == 0 && (List.range 12).all fun k => goodF 0 f k && goodF 2 f k

def S625 : List Nat := nums "U' R2 F2 R2 F2 D2 U B2 L2 D' L2 B2 F2 U' B' R' U2 L' B2 R2 F' L U"

/-- The witness.  (R) is R' (8) in front.
  * L2 U F is an F/B EO, and (R) B2 L an R/L EO;
  * linear: 6 bad corners, 4 misplaced edges ("6c4e"); after (R): 4c4e;
  * the edge count after (R) is the 4 R/L-bad edges after (R) S (`edge_count_glance`: L2 U F has no R or L quarter
    turn), and also 4 + 4 − 2·2 (`edge_count_after`: DR and FR are the misplaced R-layer edges);
  * L2 D' B2 D L finishes the DR after (R), not without the premove. -/
theorem witness_625 :
    let E := nums "L2 U F"
    let D := nums "L2 D' B2 D L"
    (∀ m ∈ S625, m < 18) ∧ S625.length = 23 ∧
    ((List.range 12).all fun k => goodF 2 (st (S625 ++ E)) k) ∧
    ((List.range 12).all fun k => goodF 0 (st (8 :: S625 ++ nums "B2 L")) k) ∧
    (badCorners (st (S625 ++ E)), misCount (st (S625 ++ E))) = (6, 4) ∧
    (badCorners (st (8 :: S625 ++ E)), misCount (st (8 :: S625 ++ E))) = (4, 4) ∧
    badCount 0 (st (8 :: S625)) = 4 ∧
    (((List.range 12).filter fun k => misplaced (st (S625 ++ E)) k &&
      (LAYER_EDGES 8).contains (pieceAt (st (S625 ++ E)) k)).map fun k => ename (pieceAt (st (S625 ++ E)) k)) =
      ["DR", "FR"] ∧
    isDR (st (8 :: S625 ++ E ++ D)) ∧ !isDR (st (S625 ++ E ++ D)) := by
  native_decide

end PremoveAbuse
