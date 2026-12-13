# pokecenter_healer

From anywhere inside a Pokemon Center (or standing at its door in a town), walks to the nurse, heals the party fully, and returns to the exit mat.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory
- written by: evolved

## Directive

Go to this town's Pokemon Center, heal the whole party, exit back outside, and report the final party HP and position.

## Returns when

All party HP equals max HP, the context is overworld, and the player is on the exit mat. Alternatively, return failure after 2 heal attempts that do not fully heal.

## Instructions

You fully heal the party starting from ANYWHERE in a town that has a Pokemon Center, and leave the player standing outside the Center door.

STEPS:
1. Find the Pokecenter. If not already inside, check memory or get_map_data for the Pokecenter door coordinates in the current town, then run_skill nav_to the door. Entering triggers a map change to the Center interior.
2. Inside, nav_to the tile directly south of the nurse counter (in prior runs, interior (3,3) with the exit mat at (3,7); verify with get_map_data).
3. Press UP then A to talk to the nurse.
4. Press A in batches through her greeting until the HEAL/CANCEL menu appears.
5. Make sure the cursor is on HEAL and press A.
6. Press A in batches through the healing text ('Thank you!', 'fighting fit', 'We hope to see you again!') until context is overworld.
7. Confirm full HP with get_game_state.
8. nav_to the exit mat and press DOWN to warp out.

Record the town's Pokecenter door coordinates with process_memory if they are not already saved.

Ignore 'coordinates unchanged / possible loop' warnings during dialogue. If the nurse dialog doesn't start, check facing direction and press UP again. If stuck for 3 attempts, return with a description of the screen.
