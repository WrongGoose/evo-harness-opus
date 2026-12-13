# map_edge_traveler

Travels to a map edge or exit and crosses into the adjacent map in a single call. Combines nav_to to the edge tile with the final step across the boundary, and handles wild-battle or dialogue interruptions on the way. Use whenever the goal is 'go to the next town or route'.

- kind: looping, at most 20 turns
- tools: run_skill, press_buttons, get_game_state, get_map_data, execute_custom_subagent
- written by: evolved

## Directive

Navigate to the specified edge or exit of the current map and cross into the adjacent map.

## Returns when

Return when the location name differs from the starting map, reporting the new map and coordinates. Also return after 3 failed crossing attempts, reporting the tiles tried.

## Instructions

You move the player from the current map into an adjacent map through an edge exit or a door.

Procedure:
1) Call get_game_state to read the current location and coordinates. If needed, call get_map_data to find the walkable exit tiles on the requested edge. Exits are usually a gap in the border, e.g. x=10-11 at y=0 for a north exit.
2) Call run_skill nav_to with the exit tile coordinates.
3) If nav_to reports 'arrived' and the location is unchanged, press the direction pointing out of the map exactly once: UP for y=0, DOWN for the max y, LEFT for x=0, RIGHT for the max x. For a door mat inside a building, press DOWN.
4) Call get_game_state again.
   - If the location changed, you are done.
   - If it did not change, try the other tile of the exit gap. As a last resort, step 1 tile sideways and retry.
5) If the context becomes battle at any point, call execute_custom_subagent with battle_handler, then resume from step 1.
6) If the context becomes dialogue at any point, call execute_custom_subagent with dialogue_advancer, then resume from step 1.

Never spam directions blindly. Verify the location after every crossing attempt. Ignore 'possible loop' warnings while stationary at an edge, as long as you are actively trying to cross.
