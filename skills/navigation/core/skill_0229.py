"""reach_and_unreached_warps

Runs a BFS from the player over walkable grid chars (args.floor, default '.~D*IN?'), treating objects as blocked. Returns the reachable cell count plus the reachable and unreached warps. Use it once after each boulder or switch change. If the count does not change, press-test the wall physically (wall_press_probe) instead of re-running solvers.

effectiveness: medium
"""
