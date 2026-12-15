"""boulder_sokoban_solve_execute

Sokoban solve+execute. On VR2F it returned no solution (213 states) repeatedly because failed push edges and boulder-blocking tiles (hidden items, NPCs) were not fed in. Before calling, pass the known failed edges from boulder_push_verify. Do not re-run it with identical inputs.

effectiveness: low
"""
