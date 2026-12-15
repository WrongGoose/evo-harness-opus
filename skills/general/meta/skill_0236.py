"""cave_platform_cliff_rule

Victory Road and other caves have raised platforms whose borders are one-way cliffs. These look walkable in the grid but block movement. If 2 or more moves out of the same row or column fail, assume the whole border is a cliff. Leave by the side that has stairs, or walk straight along the open axis: on VR3F, DOWN along x=9 from (9,3) worked. Never spend more than 2 turns re-deriving edges by hand. Call cave_goto_learn_edges_autoflee, which records them automatically, and reuse the returned edges. Do not re-read the same memory guide twice in 25 steps.

effectiveness: medium
"""
