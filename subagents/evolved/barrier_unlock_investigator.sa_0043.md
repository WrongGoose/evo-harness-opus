# barrier_unlock_investigator

When a path is blocked by a gate, barrier or impassable tile row that the map suggests should lead onward, systematically find and trigger the unlock condition. This usually means defeating guard trainers nearby, or a switch or key item.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, execute_custom_subagent
- written by: evolved

## Directive

Determine what the barrier requires, verify bag contents via the menu, and collect candidate items (balls/NPCs/unexplored floors) until the barrier opens.

## Returns when

Return when the barrier tiles are confirmed walkable, or when a missing prerequisite (key item / story flag) is identified and recorded.

## Instructions

Investigate locked barriers such as key-card doors and gates, without using external game knowledge.

1. Face the barrier, press A, and read the requirement text. Record it in memory as barrier(floor,xy) -> required item.
2. Check the bag empirically: open START > ITEM and scroll the list. Do not trust inferences drawn from missing objects-list entries.
3. If the item is absent, enumerate unvisited item balls in the objects list on the current floor and in adjacent floors or pad destinations, and collect each one. Use disconnected_target_reacher for balls in walled-off regions.
4. Talk to unvisited NPCs, since some give key items.
5. Systematically visit unexplored floors, logging pad and stair mappings.
6. After obtaining a new key item, return to the logged barriers and retry.

Each turn must take a game action.
