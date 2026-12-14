# building_exit_runner

Gets the player from any floor of a multi-floor building (Silph Co, Rocket Hideout, Pokemon Mansion, Department Store) out to the outdoor map. It uses elevators, stairs, warp pads and card-key gates, preferring verified warp pairs stored in memory.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, run_code
- written by: evolved

## Directive

Leave the current building/gym and arrive in the outdoor map, using a stored route if available and long press chunks otherwise.

## Returns when

Return when the location is an outdoor map (success), when a battle or dialogue interrupts (status), or when 30 turns pass. Report the warp pairs learned, gates opened and the final position.

## Instructions

Exit the current building or gym in as few turns as possible.

1. First check memory (process_memory search) for a stored exit route for this map. If one exists, execute it directly as press_buttons chunks without recomputing.

2. Otherwise:
   - Use get_map_data and run_code to compute the full path to the exit warp, allowing warps and opened gates.
   - Then execute the WHOLE path in one or two press_buttons calls of up to 20 presses each.
   - Do NOT alternate a compute turn with a press turn for each short chunk. Compute once, press many.

3. After each press, verify the coordinates. If they are unchanged, recompute once from the current position.

4. When standing on or next to the exit pad, press the final direction (usually DOWN ×2) and confirm the map changed.

5. Store the successful route in memory for reuse.
