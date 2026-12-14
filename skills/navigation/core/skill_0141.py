"""nav_verify_arrival_no_warps

BFS over get_map_data().grid that treats every warp tile as a wall unless it is the target, so the path cannot teleport by accident (as happened on Silph 5F). It treats objects as walls and walks one step at a time, checking the map after each step. On a map change, a battle or dialogue interrupt, or a blocked step it returns early with a reason. Success requires being at the target. Args: x, y. Returns ok, reason, pos, location.

effectiveness: medium
"""
