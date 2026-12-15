"""wedged_boulder_no_repeat_rule

HARD RULE. A boulder push that leaves the player's coordinates unchanged is a failed EDGE (boulder_cell->beyond). Record it in the solver blockers immediately. Never press the same push again, and never re-create the same wedge after a map reset. If SOKOBAN returns no solution twice with an unchanged grid or blocker set, do not run it a third time. Change one input first: add the failed edges, treat hidden-item and NPC tiles as boulder-blocking, or target a different warp or switch. Otherwise leave the area. Do not spend more than 3 consecutive steps without an action while stuck at the same coordinates.

effectiveness: high
"""
