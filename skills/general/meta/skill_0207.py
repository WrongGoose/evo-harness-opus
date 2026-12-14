"""failed_move_is_edge_not_cell

A failed move marks the EDGE (from to dir), not the destination cell, as blocked. Caveat: if the move triggered or was followed by a wild battle (the context became battle), the failure is NOT evidence. Re-probe with probe_edge_battle_aware before recording it. Battle-interrupted moves on VR1F produced false blockers at (5,8) and (7,8) that made the boulder solver unsolvable for 50+ steps.

effectiveness: medium
"""
