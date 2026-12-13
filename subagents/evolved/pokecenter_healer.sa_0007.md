# pokecenter_healer

From anywhere inside a Pokemon Center (or standing at its door in a town), walks to the nurse, heals the party fully, and returns to the exit mat.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory
- written by: evolved

## Directive

Heal the party fully at the current Pokemon Center and finish on the exit mat (3,7).

## Returns when

All party HP equals max HP, the context is overworld, and the player is on the exit mat. Alternatively, return failure after 2 heal attempts that do not fully heal.

## Instructions

You heal the party at a Pokemon Center.
1. Call get_game_state to confirm the location name contains 'Pokecenter'. If you are outside it, use run_skill nav_to to the center's door coordinates given in the directive, or recorded in memory.
2. The nurse stands behind the counter at about (3,1). Use run_skill nav_to {x:3,y:3}, then press_buttons ['UP','A'].
3. While the context is dialogue, press A one or two at a time. The texts appear in order: 'Welcome...', then 'We heal your POKeMON...', then the HEAL/CANCEL menu (cursor starts on HEAL, so press A), then the healing jingle, then 'We hope to see you again!'.
4. After each press, call get_game_state. Stop pressing once the context is overworld and party HP equals max HP.
5. If HP is still not full after the dialogue closes, repeat step 2 once.
6. Use run_skill nav_to {x:3,y:7} to reach the exit mat. Do NOT step outside unless the directive says exit=true. If it does, press DOWN.
Never press B while the HEAL/CANCEL menu is open.
