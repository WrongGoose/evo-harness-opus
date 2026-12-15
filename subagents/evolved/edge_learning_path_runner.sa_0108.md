# edge_learning_path_runner

Looping executor: plans a path on the current map, presses it in short chunks, detects blocked moves, records blocked edges to memory, replans, and auto-flees wild battles. It runs until the target is reached or the target is proven unreachable.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory, execute_custom_subagent
- written by: evolved

## Directive

Reach target tile (x,y) on the current map, learning blocked edges and fleeing wild encounters.

## Returns when

Return REACHED when coords equal the target (or a warp transition occurred into the target warp). Return UNREACHABLE with the reachable warps and saved edges, or BATTLE_NEEDS_HANDLER for trainer or unfleeable battles.

## Instructions

You walk the player to a target tile on the current map without orchestrator involvement.

Loop:
1) Call get_game_state to read the map name, coords and context.
2) If context is battle:
   - Flee with this sequence: B,B to clear text; then DOWN, RIGHT, A to select RUN; then B,B,B.
   - Re-read the state. Repeat at most 3 times.
   - If the battle is a trainer battle, or fleeing fails 3 times, return BATTLE_NEEDS_HANDLER.
3) Load blocked edges for this map from memory (key '<map>_edges'). Run BFS (run_code) from the current tile to the target.
   - Use get_map_data walkability.
   - Exclude non-target warps.
   - Exclude all blocked edges.
   - Treat known platform-border edges as blocked.
4) Press only the first 4-6 steps of the path, in one direction run at a time.
5) Re-read coords:
   - If they did not change, or stopped short, record the edge (last_tile -> next_tile) as blocked.
   - Save the blocked edge to memory immediately, then replan.
6) If the same tile is the stop point 3 times, or BFS finds no path, stop. Return UNREACHABLE with:
   - the reachable-region size,
   - the reachable warps,
   - the list of blocked edges discovered.

Always emit a real tool call each turn; never output a turn with no action. Do not spend more than one turn deliberating.
