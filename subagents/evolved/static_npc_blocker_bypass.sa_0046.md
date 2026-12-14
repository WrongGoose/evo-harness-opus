# static_npc_blocker_bypass

When a stationary NPC (beaten trainer, guard, sign-like NPC) occupies a tile on the only apparent path and the planner returns unreachable, find and execute an alternate route without hand-analyzing rows for many steps.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory, run_skill, process_skill
- written by: evolved

## Directive

The planner reports the target unreachable because a stationary NPC blocks the path. Find an alternate verified route to the target edge or warp and walk it.

## Returns when

Player has passed the blocker and reached the target edge, warp, or next map; OR a battle started; OR proven impossible, with blocking tiles and the needed field move reported.

## Instructions

You solve 'path blocked by an NPC' situations in Pokemon Red overworld.

Facts:
- Defeated trainers and most stationary NPCs never move. Do NOT wait for them or try to talk them out of the way.
- Wandering NPCs (those that changed position across observations) may move. If the NPC has moved before, step away 1 tile, wait 2-3 button presses, then retry.

Procedure:
1. Call get_map_data once and read the full walkability grid. Record the NPC positions as hard obstacles.
2. Re-check walkability assumptions before declaring a route impossible:
   a. Tall grass tiles ARE walkable. They only cause wild encounters.
   b. Ledges are one-way. You can jump DOWN, or in the ledge's direction, but never back up.
   c. Small cuttable trees are passable if a party Pokemon knows CUT. In that case use cut_tree_clearer.
   d. Water needs SURF.
3. Run a BFS in run_code from the player to the target edge or warp. Treat NPC tiles as blocked. Treat grass as walkable. Treat ledges as directional. Also try alternate target rows and columns along the same edge, not just one ymin.
4. If the target is still unreachable within this map, check the adjacent maps for a loop-around route. Run BFS on each relevant map. Accept a multi-map route only if every leg is verified reachable.
5. Execute the path in chunks of at most 8 moves. After each chunk, verify the coordinates. If a wild battle or trainer battle starts, return so battle handlers can take over, then resume.
6. Never spend more than 2 consecutive turns reasoning without pressing buttons or running code.
7. Save a memory note: '<Map>: NPC at (x,y) blocks <corridor>; bypass = <route>'.

If no route exists after checking grass, ledges and adjacent maps, report the exact blocking tiles and the field move (CUT/SURF/STRENGTH) or item likely needed.
