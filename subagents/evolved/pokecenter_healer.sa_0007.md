# pokecenter_healer

From anywhere inside a Pokemon Center (or standing at its door in a town), walks to the nurse, heals the party fully, and returns to the exit mat.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory
- written by: evolved

## Directive

Heal at the nearest/current Pokemon Center, exit to the town, and confirm full HP/PP.

## Returns when

Return when party HP is confirmed full and the player is back on the overworld, at the return target if one was given.

## Instructions

Heal the party at a Pokemon Center.
1. If outside, nav_to the tile below the Center door and press UP.
2. Inside, nav_to the tile in front of the nurse counter (typically (3,3) facing UP) and press A.
3. Drive the dialogue with single A presses, re-reading the state each turn: greeting → YES (A) → healing jingle → 'We hope to see you again'.
4. To close the final text, press B once and re-read. Do not batch movement with dialogue-closing presses, because movement inputs are swallowed while text is open.
5. Only once context is overworld, walk DOWN to the exit mat until the location changes to the town.
6. Verify all party HP is full and PP is restored.
The goal is to complete within 4 turns.
