"""nav_bfs_diagnostic

Step-by-step BFS navigation to args x,y on the current map. It re-plans after every step. Warps are blocked unless they are the target, and NPC objects are blocked unless ignore_npcs=True. It stops on map change or a non-overworld context (battle/dialog). If unreachable it returns: reachable_warps (the exits from the current pocket), nearest_reachable tile, blocked_only_by_npc (true means battle or talk to that NPC, or take another warp), adjacent_npcs, a local grid window (P = player) and the grid characters present. Use scan_only=True to get these diagnostics without moving, e.g. to list the ladders reachable on Mt Moon floors. Optional args: max_steps (default 60), blocked (string of blocking chars, default '#XTN~|B'), walkable (chars to remove from the blocked set). Statuses: arrived, map_changed, interrupted, unreachable, max_steps, scan.

effectiveness: medium
"""
