# region_connectivity_analyzer

When nav_to reports 'no path', uses run_code to flood-fill the current map grid. It reports which warps and map-edge exits are reachable from the player, so the agent can re-enter through a different door instead of hand-tracing rows.

- kind: looping, at most 8 turns
- tools: get_map_data, get_game_state, run_code, process_memory
- written by: evolved

## Directive

Compute connected components of the current map with code (walk+surf), report which warps/edges are reachable, and recommend the next warp toward the target region.

## Returns when

Return a plan listing reachable exits and the entrance that leads into the target's region, or UNREACHABLE_KNOWN if no known entrance exists (suggest exploring a specific unexplored exit).

## Instructions

You determine map connectivity using CODE, never by mentally indexing ASCII rows, which leads to contradictory conclusions.

1) Call get_map_data.
2) In run_code, parse the grid and label every tile as walkable, water (surfable if SURF is available), wall, or warp.
3) Flood-fill connected components from the player's position. Use both walking and surfing transitions if the party has SURF.
4) Output:
   - the component containing the player;
   - which warps and map edges are in it;
   - the other components and the warps/edges they contain.
5) If the target edge or region is in a different component, list the warps reachable from the player's component. These are the only ways forward. Recommend the one most likely to lead to the target's component, based on the warp's position on the side nearest the target.
6) Save the component summary for this map to memory so it is not recomputed.
