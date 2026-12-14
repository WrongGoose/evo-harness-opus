"""plan_walk_to_target_or_edge

BFS-plan on the current map grid to a target (args x,y) or to a map edge (args edge='north'|'south'|'east'|'west'). Walks in chunks of args.chunk steps (default 8), re-plans after each chunk, and stops on a battle, dialogue, map change or arrival. When walking off an edge it presses one extra step in that direction to cross. Replaces the ad-hoc run_code planners used on Route6, Cerulean and Route9. Optional args: blocked (string of tile chars treated as walls), max_iters.

effectiveness: medium
"""
