"""boulder_sokoban_solve_execute

Sokoban solver plus executor. WARNING: on VR1F the solver relied on a wrong elevation/edge model. It reported no solution, and the player was blocked from regions that physical pushes opened at once. Only trust it after the edges have been validated with probe_walk_direction_flee. Prefer boulder_push_verified_deadlock_check for step-by-step pushes.

effectiveness: low
"""
