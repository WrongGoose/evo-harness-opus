"""edge_goto_autoflee_learn

ONE-CALL replacement for the run_code PATH + press chunk + flee + add-edge loop. args: x, y (target; a warp is allowed as the target), edges (optional list of [x1,y1,x2,y2] known blocked edges, e.g. from memory vr2f_facts), max_steps (default 150), blocked_chars (optional string of grid chars treated as walls). The skill moves one tile at a time using BFS on the get_map_data grid, avoiding NPC objects and any warp that is not the target. It auto-flees wild battles (B,B then DOWN,RIGHT,A then B,B,B). When a move fails twice without a battle, it records that edge as blocked and replans. It stops on arrival, on a map or location change (warp taken), or when no path remains. It returns status, pos, learned_edges and all_edges; save all_edges to memory. If it returns no_path, the target region is unreachable with the known edges: use a ladder or warp, or push a boulder, instead of re-running.

effectiveness: medium
"""
