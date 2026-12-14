"""cave_walk_to_warp_flee_wild

Walk to a target tile (usually a ladder or warp) in caves such as Rock Tunnel. It runs BFS on get_map_data, walks in chunks and re-plans after any interruption. Wild battles are fled with B,B,DOWN,RIGHT,A then A. If fleeing fails (trainer battle or 'can't escape'), it fights with the remembered move: B,UP,LEFT to FIGHT, then A,A. Trainer dialogue is advanced with A. Stops when the player reaches the target, the map changes, HP drops below min_hp_frac, or the step cap is hit. args: x, y, chunk (default 8), max_iters (default 60), min_hp_frac (default 0.25), blocked (optional string of blocked grid chars). Result is JSON-safe.

effectiveness: medium
"""
