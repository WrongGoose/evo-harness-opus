"""decision_paralysis_breaker

Use when 3 or more consecutive steps occur at the same coordinates with only deliberation and no button or skill action. Commit immediately to the most concrete next action: the nearest reachable warp, or a skill call such as nav_to_grid_safe or list_reachable_warps. Act first and re-evaluate afterwards. Route planning across many maps should be written once into memory, not re-derived every step.

effectiveness: medium
"""
