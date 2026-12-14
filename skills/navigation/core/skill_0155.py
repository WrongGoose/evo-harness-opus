"""warp_pad_maze_solver

Solve same-map teleport-pad mazes such as Saffron Gym or the Silph Co pads. It runs a BFS over walkable tiles plus warp edges; a warp's dest_warp_id is 1-based into this map's warp list when dest_map is the current map. Moves are executed one step at a time, and the route is replanned whenever the position jumps because of a teleport. Args: x, y (target); optional blocked (string of blocking grid chars); optional max_steps. Use it instead of nav_to, which stops after the first teleport.

effectiveness: medium
"""
