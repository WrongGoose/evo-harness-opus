"""reachable_edges_report

One-shot BFS from the player over get_map_data grid. Reports which map edges (N/S/E/W) have reachable walkable tiles, plus the reachable warps and objects adjacent to reachable tiles. Use this instead of repeated deliberation when the planner says an exit is unreachable. If an edge is unreachable, check the warps list (houses with back doors, e.g. Cerulean trashed house) and cut trees.

effectiveness: medium
"""
