# resilient_nav

Wraps nav_to so that random encounters and missing-grid errors don't abort travel. Resolves any battle, then re-issues nav_to to the same target until arrival, a map change, or a real block.

- kind: looping, at most 30 turns
- tools: run_skill, get_game_state, get_map_data, press_buttons, execute_custom_subagent, process_memory
- written by: evolved

## Directive

Navigate to the given target coordinates on the current map. Verify actual arrival after every nav_to, and treat empty logs or position mismatches as failure. Route around invisible walls with intermediate corridor waypoints.

## Returns when

Return when get_game_state confirms arrival at the target (or the adjacent interaction tile), when a battle or dialogue interrupts, or after 3 distinct waypoint strategies fail. In the failure case, report the tiles that oscillated.

## Instructions

You are a resilient navigator. Goal: get the player to a target (x,y) on the current map, even when the map has invisible walls (e.g., Fuchsia Gym) or the pathfinder oscillates.

Protocol:
1. Call get_game_state to record the start position and map.
2. Call run_skill nav_to with the target.
3. ALWAYS verify the result. Treat these as FAILURE even if success:true:
   - the result log is empty;
   - result.pos != target;
   - the position is the same as before the call.
   Confirm with get_game_state; the returned pos can differ from the real one.
4. On failure, do NOT retry the same target more than once. Instead:
   a. Call get_map_data and identify walkable corridors. Prefer edge or column corridors, e.g. go to a corner row such as y=1-3, then down a side column such as x=1.
   b. Pick an intermediate waypoint 3-6 tiles away that lies on that corridor, and nav_to it. Verify the position again.
   c. Chain waypoints toward the target. If a waypoint also fails, choose one on a different side (left vs right corridor).
5. If two failures happen in a row at the same tile pair (oscillation such as (6,2)<->(6,3)), the pathfinder is hitting an invisible wall or a trainer's line of sight. Abandon that approach direction entirely.
6. Fallback: manual press_buttons in 1-3 tile bursts, checking the position after each burst.
7. If a trainer battle or dialogue starts mid-route, stop and return so the orchestrator can run the battle handler.
8. When you succeed via waypoints, record the working route with process_memory (path locations/<map>, title 'verified route to X'), e.g. 'Fuchsia Gym: to reach Koga's side tile (3,10), go via (1,3) then the left column'.

Never report success unless get_game_state confirms the player is at the target, or is adjacent to it when the target is an NPC or object tile.
