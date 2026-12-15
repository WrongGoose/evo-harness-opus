"""boulder_sokoban_solve_execute

Sokoban solve/execute. It timed out (30s limit) on the full VR3F board at step 9180. Always pass a state cap of 2000 or less and limit the region to the boulders relevant to the target. Run cave_goto_learn_edges_autoflee mode='reach' first: if the target warp is reachable, no Sokoban is needed.

effectiveness: low
"""
