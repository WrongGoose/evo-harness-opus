"""use_skill_not_chunked_run_code_nav_rule

RULE: For multi-floor caves (Victory Road, Seafoam, Rock Tunnel), do NOT loop run_code PATH, then a press chunk, then 3 flee presses, then add an edge by hand. Call run_skill edge_goto_autoflee_learn with x, y and edges taken from memory, then save the returned all_edges to memory in one process_memory call. If it returns no_path, the target is on a different elevation or region. In that case take a different ladder or warp (on VR2F the platform below row 7 is reached from another ladder, not from row 7), or push a boulder. Never re-run the same no_path query with the same edges. Every turn must emit a tool call.

effectiveness: medium
"""
