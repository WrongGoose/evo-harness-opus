"""physical_edge_sweep_reachable

Breaks map-model doubt by physically testing it. BFS-walks to each reachable cell, nearest first, and presses UP/DOWN/LEFT/RIGHT there. If a move succeeds, it records the edge and steps back. If a move fails, it records a blocked edge. It stops at once on any jump (ledge or stairs moving more than 1 tile) or location change (warp), because that means a new area. It flees wild battles. Args: max_cells (25), max_presses (220), blocked_chars ('#'), goal [x,y] optional (stops if a successful move lands on the goal or its row/col frontier), only_dirs optional list. Returns opened (passable edges the grid called blocked), blocked (failed edges the grid called open), jumps and warp. Use this whenever you are 'stuck' and reasoning about screenshots for more than 2 turns.

effectiveness: medium
"""
