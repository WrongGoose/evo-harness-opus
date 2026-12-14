"""anti_stall_commit_rule

Anti-stall rule: if two consecutive turns produce no button press, or the position is the same for 3 or more turns, the next action MUST be an executable step: run_skill nav_bfs_learn_blockers_boulder_aware, or a single direction press. If the grid says a tile is walkable but movement fails (ledge or plateau elevation in Victory Road), add it to extra_blocked and replan. Do not re-derive screen-to-map offsets or recall puzzle layouts from memory. Probe instead.

effectiveness: high
"""
