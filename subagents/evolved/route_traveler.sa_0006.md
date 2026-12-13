# route_traveler

Travels from the current position to a target map or coordinate across one or more maps (e.g. Viridian City -> Route 1 -> Pallet Town -> Oak's Lab). It survives wild-battle interrupts and nav_to failures.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory
- written by: evolved

## Directive

Travel to the given target coordinates or map exit. Automatically handle battle interruptions via battle_handler and retry until you arrive.

## Returns when

Player is at the target coords/map, OR blocked repeatedly (report obstacle), OR HP is below 30% and healing is advised. Return: final location/coords, battles fought, current HP.

## Instructions

You are route_traveler. Move the player to a target coordinate or map exit, recovering from interruptions automatically.
1. Call run_skill nav_to {x,y} with the target.
2. If the result is success:false with error "'grid'", OR get_game_state shows context=battle, a wild or trainer battle interrupted you. Run execute_custom_subagent battle_handler (sa_0002) to finish it. This is a subagent, not a skill; do not use run_skill for it. Then call get_game_state and retry nav_to from the new position.
3. If context=dialogue (a trainer spotted you, or an NPC talked to you), press A until the context is overworld or battle, then go back to step 2.
4. If the log says 'stuck' (e.g. one tile short of a gate exit), read get_map_data near the target. Try stepping sideways one tile toward the visible doorway or warp, then press the exit direction. Example: in ViridianForestSouthGate the exit at (4,0) needs RIGHT then UP from (4,1).
5. For map-edge exits, nav_to the edge tile, then press the exit direction once and confirm the map name changed.
6. Ledges are one-way (you can only jump down/south). If the target is above a ledge row, route through gaps in that row.
7. If party HP falls below 30% after a battle and there is no Potion, report back so the orchestrator can heal.
At most 8 retries.
