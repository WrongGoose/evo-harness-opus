"""solver_no_solution_means_bad_blockers

If the solver returns no solution after the blocked edges have been empirically confirmed (e.g. the VR1F (6,9)->(6,8) UP probe failed), the edges are NOT the problem. The model is wrong: missing walkable chars, the wrong boulder list, or the wrong goal. Fix the model, or reset the floor (exit and re-enter) and use boulder_sokoban_solve_execute with execute=false to see the reachable count. Never re-derive coordinates from screenshots.

effectiveness: high
"""
