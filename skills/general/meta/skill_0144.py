"""no_runtime_skill_creation

Skills added through process_skill during play are NOT runnable by run_skill: run_skill returns 'Skill <id> not found'. Do not burn turns creating a skill and then calling it.

What to do instead:
- Use run_code for one-off BFS or path computation, then press_buttons along the computed path in chunks of 4 or fewer.
- Or use an existing library walker such as bfs_walk_report_blockers or nav_to_avoid_warps_report_blockers.
- If a computed path crosses an object tile, the object is blocking it. Replan rather than re-tracing grid columns by hand.

effectiveness: high
"""
