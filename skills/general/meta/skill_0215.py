"""probe_edge_once_then_commit

Walks to args['from'] using a battle-fleeing BFS, presses args['dir'] once, and reports whether the edge is passable. Fleeing is done with DOWN,RIGHT,A then A, and the walk retries after each battle. After this returns, the very next tool call must be an action, either boulder_sokoban_solve_execute with the result added to blocked_edges or a movement. Never spend more than one reasoning step re-deriving screen coordinates once the edge result is known.

effectiveness: medium
"""
