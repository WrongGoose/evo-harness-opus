"""anti_stall_commit_rule

Anti-stall rule: if position is unchanged for 3 or more turns spent on reasoning or grid-tracing, stop analyzing. Run a walker that reports blockers, or take a known alternate route (warp pad or elevator). Never spend more than 2 turns tracing map columns by hand.

effectiveness: medium
"""
