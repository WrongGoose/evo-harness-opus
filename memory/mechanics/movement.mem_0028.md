# process_skill add/update does not take effect mid-session; don't loop on it

process_skill add/update returns success but does NOT take effect mid-session. A newly added skill id gives run_skill 'Skill X not found' (seen with bfs_go at steps 6052-6055). An updated nav_to keeps its old behavior. Never retry a newly added skill. If you need custom pathfinding, compute the path with run_code and send the moves with press_buttons. nav_to returning an empty log [] means no path exists: try a different region or warp route instead of debugging the grid.
