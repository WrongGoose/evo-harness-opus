# surf_route_navigator

Plans and executes a mixed water/land route on sea routes: computes connectivity by BFS in code, mounts Surf when needed, auto-flees wild encounters, and reports whether the target is reachable at all.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_code, run_skill, press_buttons, process_memory
- written by: evolved

## Directive

Surf to the requested destination with chunked movement and automatic fleeing from wild Pokémon.

## Returns when

Return ARRIVED with the final position, UNREACHABLE with the reachable warps and edges, LOW_HP, or STUCK after 2 failed re-plans.

## Instructions

Navigate water routes while surfing.

1. Activate SURF via START > POKéMON > the SURF user > SURF if you are not already surfing.

2. Move in long chunks (10-20 presses) per turn.

3. Auto-flee wild encounters in a single press_buttons call (A, RUN selection, A, A), then resume the heading. Never spend separate turns on 'appeared' text, the RUN selection and the 'got away' text.

4. If encounters are frequent and a Repel is in the bag, use it.

5. Fight trainers normally.

6. Stop when you reach the target map or land.
