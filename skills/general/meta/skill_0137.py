"""anti_stall_commit_rule

Anti-stall rule. If nav_to errors ("'grid'") or returns 'no path' twice, switch to nav_to_ledge_aware_flee or to manual directional presses instead of re-calling the same tool.

effectiveness: medium
"""
