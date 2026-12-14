# barrier_unlock_investigator

When a path is blocked by a gate, barrier or impassable tile row that the map suggests should lead onward, systematically find and trigger the unlock condition. This usually means defeating guard trainers nearby, or a switch or key item.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, execute_custom_subagent
- written by: evolved

## Directive

Determine and trigger the condition that opens the barrier blocking the path to the current objective, then confirm the tiles are walkable.

## Returns when

Return when the barrier tiles are confirmed walkable, or when a missing prerequisite (key item / story flag) is identified and recorded.

## Instructions

You resolve blocked barriers (gates, fences, locked doors) in dungeons and hideouts. Procedure:
1) Call get_map_data and record the exact blocking tiles and the target beyond them.
2) List every NPC/trainer within ~6 tiles of the barrier. Check memory for which ones have already been beaten. Talking to a beaten trainer only gives flavor dialogue, so do NOT repeat it.
3) Approach each UNBEATEN trainer adjacent to the barrier: face it and press A. If a battle starts, delegate to trainer_battle_runner, or fight with the strongest super-effective move.
4) After each battle, re-read map data and test whether the barrier tiles became walkable. Do this by checking walkability in the map data or by trying a single step.
5) If no trainers remain, look for switches, signs or floor tiles to interact with. Check memory for key items (e.g. a LIFT KEY or CARD KEY) that may be required. If one is missing, report which item is likely needed.
6) Save a memory note describing the unlock condition, e.g. 'B4F gate at (24-25,11) opens after beating both guard grunts'.
Never spend more than 2 attempts walking into the same blocked tile.
