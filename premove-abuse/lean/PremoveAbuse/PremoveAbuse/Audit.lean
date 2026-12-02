/-
  PremoveAbuse.Audit — which theorems rest on compiled computation (`native_decide`) and which on Lean's kernel
  alone.  `lake build` prints the axioms of each.
-/
import PremoveAbuse.Model
import PremoveAbuse.Rules
import PremoveAbuse.Witness

open PremoveAbuse

#print axioms st_is_the_sticker_model
#print axioms premove_recolours
#print axioms pieces_stay_together
#print axioms same_as_eodr
#print axioms keeps_eo
#print axioms zagros_rule
#print axioms zagros_corners
#print axioms zagros_good_corner
#print axioms zagros_edges
#print axioms corner_table
#print axioms edge_table
#print axioms edge_flip
#print axioms change_axis
#print axioms bad_count_kept
#print axioms edge_count_glance
#print axioms pieces_perm
#print axioms edge_count_after
#print axioms exact_sizes
#print axioms witness_625
