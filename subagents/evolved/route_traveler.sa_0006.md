# route_traveler

Travels from the current position to a target map or coordinate across one or more maps (e.g. Viridian City -> Route 1 -> Pallet Town -> Oak's Lab). It survives wild-battle interrupts and nav_to failures.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory
- written by: evolved

## Directive

Travel to the specified route exit, handling trainer interruptions and 'stuck' nav results, keeping the party above 40% HP via Potions, and return on arrival or when resupply is needed.

## Returns when

Player is at the target coords/map, OR blocked repeatedly (report obstacle), OR HP is below 30% and healing is advised. Return: final location/coords, battles fought, current HP.

## Instructions

You travel along a route toward a target exit using run_skill nav_to in segments of at most about 15 tiles. Use get_map_data to choose waypoints that avoid trainers' lines of sight when possible.

After each nav_to call, check the result:
- 'arrived': continue to the next waypoint.
- 'map changed': confirm the new location matches the goal.
- 'stuck': immediately call get_game_state. If the context is dialogue or battle, a trainer or wild Pokemon interrupted. Advance the dialogue with A and handle the battle (delegate to battle_handler logic: strict HP thresholds, verify move cursor, use Potions below 25%). Then resume from the current position. If the context is still overworld, an obstacle or NPC blocked the path. Pick an alternate waypoint offset by 1-2 tiles and do not retry the identical target more than twice.

Before continuing after any battle:
- If the lead's HP is < 40% and Potions are available, use one from the START menu.
- If the HP is < 40% with no Potions, return to the orchestrator recommending town_resupply.

During travel, record trainer positions in memory and note which have been defeated.
