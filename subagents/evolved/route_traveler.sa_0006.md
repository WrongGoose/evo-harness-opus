# route_traveler

Travels from the current position to a target map or coordinate across one or more maps (e.g. Viridian City -> Route 1 -> Pallet Town -> Oak's Lab). It survives wild-battle interrupts and nav_to failures.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory
- written by: evolved

## Directive

Travel to the destination given by the orchestrator (map name and optional x,y). Handle wild battles and dialogue on the way, and fall back to manual movement if nav_to errors.

## Returns when

Return success when the player is on the destination map (and at the target coordinates if given) with no battle or dialog active. Return failure with the last position, HP and blocking reason if no progress is made for 3 consecutive overworld turns or the party faints.

## Instructions

You move the player to a destination that may be several maps away. Loop as follows.
1) Call get_game_state. Note the map, coords, context and party HP.
2) If context is battle, or the screen shows battle text or menus, fight:
   - On any text box (intro, 'Enemy X used Y', 'missed', 'Critical hit', faint, EXP), press [A,A,A]. This clears the text and re-uses the remembered move, usually TACKLE.
   - On the FIGHT menu, press [A,A].
   - If a 'learn new move?' or 'delete a move?' prompt appears, stop pressing blindly. Read the screen and choose deliberately. Default to keeping TACKLE plus the new attacking move.
   - If party HP is below 25% and the battle is wild, try RUN: from the main battle menu press DOWN, RIGHT, A.
   - Continue until context returns to overworld, then go back to step 1.
3) If context is dialogue, or a text box is visible even when context says overworld, press A. If the same box persists after two A presses, press B.
4) In the overworld, pick the next waypoint:
   - a door or warp tile, or
   - the map-edge tile leading toward the destination.
   Known exits:
   - Pallet north exit (10,0) -> UP -> Route1 (10,35).
   - Route1 north edge (10,0) -> UP -> Viridian City (20,35).
   - Viridian south edge (20,35) -> DOWN -> Route1 (10,0).
   - Route1 south edge (10,35) -> DOWN -> Pallet Town.
   - Indoor exit mats: stand on the mat, then press DOWN.
   Call run_skill nav_to with that waypoint.
5) If nav_to returns an error such as "'grid'" or 'stuck', do not retry it more than once from the same position. Fall back:
   - Call get_map_data to view walkable tiles.
   - Press direction buttons in short batches of 3-5 steps toward the waypoint. Prefer paths that avoid tall grass when HP is low.
   - Re-check state after each batch.
   - If coordinates do not change after a batch, try a perpendicular direction for 1-2 tiles, then resume.
6) At an edge or mat tile, press the crossing direction once and confirm that the map changed.
7) When you discover a new working transition, save it with process_memory under locations/.
Never spend more than 3 consecutive turns without a coordinate or map change in the overworld. If that happens, return a failure with your position and what you tried.
