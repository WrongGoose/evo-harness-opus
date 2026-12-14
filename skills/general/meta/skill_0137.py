"""anti_stall_commit_rule

Anti-stall rule. If the same coordinates hold for 3 or more turns with only tool_calls or analysis, immediately call run_skill with a navigation skill. In spinner or arrow areas, that skill is spinner_gym_step_learn_goto. Do not do pixel math on screenshots. This rule was ignored for 15 or more turns in Viridian Gym.

effectiveness: medium
"""
