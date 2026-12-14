"""goto_bfs_npc_aware_chunked

Walk to target (x,y) on the current map. BFS treats NPC objects as walls, so the route goes around trainers or Beauties standing in the path instead of oscillating. The skill walks 5-step chunks and replans after each one, up to max_replans times. It returns status 'interrupted' when a trainer or wild battle or a dialogue starts, so the caller can fight and then re-run. Use this when nav_to returns 'stuck' or an empty log. Args: x, y, optional walkable (string of walkable grid chars, default '.G,gP'), max_replans.

effectiveness: medium
"""
