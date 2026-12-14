"""anti_stall_commit_rule

Anti-stall: if you are at the same coordinates for 3+ steps while reasoning, stop and take a physical action. Use probe_edge_battle_aware on the questioned edge, or flee/reset. Do not repeat solver runs with unchanged inputs, and do not do pixel/screenshot coordinate maths.

effectiveness: medium
"""
