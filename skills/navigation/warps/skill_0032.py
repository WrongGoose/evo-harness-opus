"""list_reachable_warps

BFS from the player's position over the current map grid and list every reachable warp with its distance, destination map and path (as directions). NPCs/objects count as obstacles. Optional args: target_x/target_y to also return the path to that tile, blocked_chars (string) to override which grid characters are walls. Replaces the hand-written planner the agent kept rewriting in run_code.

effectiveness: medium
"""
