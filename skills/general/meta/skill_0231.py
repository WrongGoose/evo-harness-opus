"""switch_unchanged_reach_stop_solving_rule

RULE: Once a boulder sits on a floor switch, or the Sokoban solver returns 'no solution' twice, stop re-running the solver or REACH with tweaked floor sets. In order: (1) run wall_press_probe on the boundary cells between the regions; (2) try untried exits such as the warps at (0,8) and (1,1) to change floors and come back, which resets the boulders; (3) reconsider the canonical Victory Road route. Every turn must make exactly one tool call; never end a turn with no action.

effectiveness: medium
"""
