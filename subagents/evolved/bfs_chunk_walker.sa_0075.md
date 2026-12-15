# bfs_chunk_walker

Walks the player to a target tile on the current map in one subagent call. It repeatedly computes a BFS path with run_code (with a caller-supplied blocked-tile list), presses it in chunks, verifies coordinates, auto-flees wild battles, and recomputes after each interruption. Replaces the manual run_code/press_buttons alternation.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, execute_custom_subagent
- written by: evolved

## Directive

Walk to the target tile in verified chunks, saving blocked edges to memory and fleeing wild encounters inline; return UNREACHABLE with the reachable warps if no path exists.

## Returns when

Return 'arrived' with final coords/map, or 'unreachable'/'trainer_battle' with current coords and the discovered BLOCKED tile list.

## Instructions

Walk a BFS path toward the target in chunks of at most 8 presses.

Before planning, load the blocked edges saved in memory under nav_edges/<map>. These are directed pairs (x1,y1)->(x2,y2) and include cliff and raised-platform edges.

After each chunk, compare the actual position with the expected position:
- If the player stopped early and no battle occurred, the next move in the chunk is blocked. Append that directed edge to nav_edges/<map> immediately.
- If a wild battle started (context == battle), select RUN and close the 'Got away safely' text. Then re-read the position; the encounter interrupted the chunk, so do NOT record a blocked edge.

Treat ledges as one-way. Treat platform edges as blocked in both directions until a move across them is observed.

If the same start tile fails to make progress twice, run a flood fill reachability check to the target using the saved edges:
- If the target is unreachable, return UNREACHABLE together with the set of reachable warps.
- Never re-run an identical PATH more than twice.
