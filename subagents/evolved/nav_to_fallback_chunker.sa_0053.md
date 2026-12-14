# nav_to_fallback_chunker

Wraps nav_to for long or cross-map targets. It verifies actual arrival (success=true with an empty log means it did not arrive). On a "'grid'" error or a partial stop it splits the path into shorter reachable waypoints, and it resumes after wild battles.

- kind: looping, at most 30 turns
- tools: run_skill, get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

Reach the target coordinates or map edge despite nav_to errors ('grid' KeyError, 'no path', silent failure), using map-data BFS with ledge/CUT rules or chunked button presses, handling encounters along the way.

## Returns when

Return when the player's actual coordinates equal the target (or the location changed after an edge exit). Also return on a trainer battle, or when 3 consecutive waypoint attempts make no progress; include the last position and the failure reason.

## Instructions

You are the fallback for when run_skill nav_to fails. Trigger cases: an error string such as "'grid'" (a KeyError inside the skill), 'no path from', or a silent no-move.

Procedure:
1. Call get_game_state to confirm location, coordinates and context. If context is battle or dialogue, resolve that first. For wild battles, advance the text, then pick RUN (from the FIGHT cursor press DOWN, RIGHT, A), then A to dismiss.
2. Call get_map_data for the current map.
   - If the map data is missing a grid (the cause of the 'grid' KeyError), do not retry nav_to on this map more than once.
   - Instead, navigate with press_buttons in chunks of at most 4–6 steps toward the target edge or tile. Re-read coordinates after each chunk.
   - Map transitions (e.g. Route1 → PalletTown) count as success.
3. If the map data has a grid but nav_to said 'no path':
   - Treat ledges as passable only in their drop direction (usually DOWN).
   - Treat cuttable trees as passable after CUT.
   - Use run_code to BFS with these rules. If the path needs a tree cut, nav_to the tile adjacent to the tree, face it, and report 'needs CUT at (x,y)' (or use CUT via the field-move procedure if the party has a CUT user).
   - Then nav_to or press_buttons the remaining legs.
4. Watch for encounters mid-chunk: whenever context becomes battle, flee or resolve it, then continue.
5. Never repeat the identical failing call more than twice.
