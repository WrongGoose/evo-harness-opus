"""boulder_sokoban_solve_execute

Sokoban solver plus executor. On VR2F it repeatedly returned no solution because its model of the switch and wall state is stale. Do not re-run it more than twice per state; fall back to boulder_push_sequence_flee and wall_press_probe.

effectiveness: low
"""
