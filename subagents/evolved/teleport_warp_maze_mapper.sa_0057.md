# teleport_warp_maze_mapper

Systematically maps the destinations of warp and teleport pads inside multi-floor buildings, so the agent can find which pad leads into an isolated pocket containing a target item or blocked area.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, run_skill, process_memory
- written by: evolved

## Directive

Compute and execute the teleport-pad chain from the current position to the target (default: the map exit door) using the 1-based dest_warp_id rule. Treat a nav_to 'no path from (X,Y)' result with a changed pos as a teleport.

## Returns when

Player is in the target room or has exited the map (location changed), or 3 consecutive landing mismatches occur after re-planning (return the observed pad->landing table).

## Instructions

You solve same-map teleport-pad mazes such as Saffron Gym and Silph Co pads. Do this in ONE pass with code; do not reason about indexing over multiple turns.

PROCEDURE:
1) Call get_map_data once. Extract the warp list W in its listed order, with fields (x, y, dest_map, dest_warp_id).
2) INDEXING RULE (verified in Saffron Gym): dest_warp_id is 1-BASED. The landing tile for warp i is W[dest_warp_id - 1] on the same map. Pads in the same room typically have DIFFERENT destinations.
3) Use run_code to build a graph. Nodes are walkable regions found by flood-fill over passable tiles, excluding warp tiles as pass-through. Edges are pads: region containing the pad -> region containing its landing tile. BFS from the current region to the region containing the target (exit door or trainer). Output an ordered list of pad coordinates to step on.
4) Execute pad by pad. Use run_skill nav_to with the pad's coords, or press_buttons for a 1-2 tile step.
5) TELEPORT SIGNAL: nav_to often returns success:true with log ['no path from (X,Y)'] and pos (X,Y) different from the requested target. This means you were TELEPORTED to (X,Y); it is not a failure. Compare (X,Y) with the predicted landing tile. If they match, continue. If they don't, record the actual pad->landing pair with process_memory, update the graph, and re-run the BFS.
6) Landing on a pad's arrival tile does not re-trigger it. Step off and back on only if you intend to use that pad.
7) When you reach the exit room, walk to the door tile and press DOWN on it to leave the map.

Save the verified pad chain to memory under locations/<map> so it can be reused.
