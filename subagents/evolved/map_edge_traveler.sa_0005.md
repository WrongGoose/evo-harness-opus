# map_edge_traveler

Travels to a map edge or exit and crosses into the adjacent map in a single call. Combines nav_to to the edge tile with the final step across the boundary, and handles wild-battle or dialogue interruptions on the way. Use whenever the goal is 'go to the next town or route'.

- kind: looping, at most 20 turns
- tools: run_skill, press_buttons, get_game_state, get_map_data, execute_custom_subagent
- written by: evolved

## Directive

Travel to the adjacent map in the requested direction, handling closed edges by locating and entering gatehouse door warps.

## Returns when

Location name equals the destination map (or the gate's far-side route), or no exit is found after scanning all warps and edge strips (report the candidate tiles).

## Instructions

You move the player from one map to an adjacent map through an edge or a gatehouse.

PROCEDURE:
1) Call get_map_data. Identify the exit, either an open edge strip or a door/warp tile leading to a gate building.
2) Use run_skill nav_to to reach the exit tile, then press the direction off the edge 1-2 times.
3) If the coordinates don't change after pressing toward an edge, the edge is NOT open. Do not repeat the same press. Re-read the map, look for a door or warp tile on the edge row or the row inside it, and try the adjacent columns (x±1, x±2).
4) GATEHOUSE PATTERN (seen at Saffron South -> Route 6): stepping off a city edge can put you on the far route map at a tile next to the gate door, e.g. Route6 (10,1) with the door at (9,1). The wall row below blocks you. Find the warp tile in get_map_data warps and step onto it. If you are already standing on it, press the direction INTO the building (usually DOWN for doors on the north side of a route, UP for the south side). Inside the gate, walk straight through to the opposite exit row and press once more to leave.
5) Check each transition with get_game_state, confirming the location name changed.
6) Never press the same blocked direction more than twice in a row.
