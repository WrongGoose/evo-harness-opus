"""walk_to_target_warp_avoid_interact

BFS walk to (x,y) avoiding warp pads and NPCs (args: x, y, interact=True, warps_ok=False, max_steps=120). If the target is blocked or interact=True, it goes to an adjacent tile, faces the target and presses A (item ball, gate, NPC, sign). It stops and returns if a battle or dialogue starts. If there is no path, it returns 'NO_PATH' with reachable_warps and region_size, so you know to take a warp pad instead. Use this instead of the nonexistent route_to/route2/nav2.

effectiveness: medium
"""
