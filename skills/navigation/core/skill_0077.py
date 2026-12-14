"""plan_walk_to_target_flee_wild

Plans and walks to args['x'], args['y'] on the current map, replanning every few steps. It flees wild battles with A, DOWN, RIGHT, A, A. It stops and returns when a trainer battle starts (any battle where RUN fails), when the location changes (a warp or map edge was crossed), or when the target is reached. Optional args: chunk (default 8), max_iters (default 25) and blocked (a string of grid characters treated as impassable; default '#XT~|=W^'). Use it instead of an ad-hoc run_code planner followed by press_buttons(first12).

effectiveness: medium
"""
