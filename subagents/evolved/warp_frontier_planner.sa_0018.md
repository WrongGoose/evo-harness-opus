# warp_frontier_planner

One-shot planner. Given the current map, it computes reachable warps with BFS that avoids NPCs, ranks them unvisited first, and returns a button sequence to the best one (or to a requested target).

- kind: one_step, at most 3 turns
- tools: get_map_data, get_game_state, run_code, process_memory
- written by: evolved

## Directive

Plan a path from the current position to the best unvisited reachable warp (or to the given target) and return the direction list.

## Returns when

Return JSON {target:(x,y), dest_map, path:[dirs], reachable_warps:[...]}, or {error} if no path exists.

## Instructions

You compute paths. You do NOT press buttons.

1. Call get_map_data once.
2. In a single run_code, do a BFS from the player's tile over walkable grid cells. Treat every NPC/sprite tile as blocked, and also the tiles directly in front of trainers if they are known. Use this tested pattern exactly, with no undefined names:
   d=tools['get_map_data'](); g=d['grid']; sx,sy=d['player']['x'],d['player']['y']; warps={(w['x'],w['y']):w.get('dest_map') for w in d.get('warps',[])}; blocked={(n['x'],n['y']) for n in d.get('npcs',d.get('objects',[]))}; then a deque BFS storing parent pointers; result=[{'warp':k,'dest':warps[k],'dist':dist[k],'path':reconstruct(k)} for k in warps if k in dist].
   Always reference warps[k], never a loop variable from another scope. Wrap the code in try/except and print the traceback if it fails.
3. Use process_memory to read the list of warps already visited on this map. Rank unvisited warps first, then by distance. If a target was given in the directive, use that target instead.
4. Convert the path to a list of directions (UP/DOWN/LEFT/RIGHT).
5. Save the chosen warp and its destination to memory as 'visited_warps:<map>'.
