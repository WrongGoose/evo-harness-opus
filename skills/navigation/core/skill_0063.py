"""plan_path_through_cut_trees

Use this when normal planners return empty or unreachable for a target or map edge. Treats CUT trees as passable at extra cost and returns the path plus the first tree on it. Optionally walks to the tile in front of that tree and faces it, so the CUT skill can run next. Example: Cerulean (25,26) to the Route 9 east edge needs the tree at (19,28). Args: x, y (target; omit with edge='E'/'W'/'N'/'S' to aim at any open edge tile); walk (bool, default True); cut_chars, blocked_chars (override grid legend); debug (bool, include grid legend).

effectiveness: medium
"""
