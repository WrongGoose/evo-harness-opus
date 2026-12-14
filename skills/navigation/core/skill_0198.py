"""nav_bfs_learn_blockers_boulder_aware

Inline BFS to (args x,y) that walks one step at a time. Map objects (boulders, NPCs) are treated as blocked, and non-target warps are avoided unless allow_warps. If a step doesn't change position (elevation ledge, invisible wall), that tile is added to a blocked set and the path is replanned. Wild battles are fled with DOWN,RIGHT,A and dialogs are cleared. Pass args: x, y, optional extra_blocked=[[x,y],...], allow_warps (bool), max_steps. Use this instead of hand-written run_code path chunks, especially in Victory Road, where plateaus look walkable on the grid. Returns arrived, pos, learned_blocked, and reason.

effectiveness: medium
"""
