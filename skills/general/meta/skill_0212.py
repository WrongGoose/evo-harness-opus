"""solver_no_solution_means_bad_blockers

Solver 'no solution' almost always means wrong blockers or edges in the model, not an unsolvable map. Immediately probe physically (probe_walk_direction_flee) and correct the model; do not re-run the solver with small tweaks.

effectiveness: high
"""
