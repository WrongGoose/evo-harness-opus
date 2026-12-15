"""strength_once_failed_push_is_wall_rule

RULE: Activate STRENGTH once after entering a boulder map. It stays on until you leave the map; do not re-activate it after a failed push. If a push fails twice, the boulder's destination is a wall, a boulder, a raised barrier or an NPC, or the 'boulder' is actually a rock wall tile. Record that edge as blocked and stop pushing in that direction. Raised barrier tiles next to a switch are not walkable until a boulder sits on the switch. Never spend more than 2 consecutive turns on screen-pixel-to-tile analysis. Instead, run probe_neighbors_report, then bfs_goto_learn_failed_edges. If BFS says unreachable, the target requires solving the switch puzzle: find the boulder that can actually reach the switch, using boulder_sokoban_solve_execute, or pick a different exit.

effectiveness: high
"""
