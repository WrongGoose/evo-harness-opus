"""mansion_nav_flee_replan

Walks by BFS to (args x,y) on the current map. Item balls ('O'), NPCs and blocked characters are obstacles; extra blocked cells can be passed in args['avoid'] as [[x,y],...], e.g. closed mansion gates. Moves in chunks of 4 and re-reads the position after each chunk. On a wild battle it flees (A, DOWN, RIGHT, A, then A,A) and re-plans. Reports 'unreachable' with the reachable cell count if the gate is closed. Args: x, y, optional adjacent=True (stop on a tile next to the target), max_iters.

effectiveness: medium
"""
