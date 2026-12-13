# pokecenter_healer

From anywhere inside a Pokemon Center (or standing at its door in a town), walks to the nurse, heals the party fully, and returns to the exit mat.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory
- written by: evolved

## Directive

Heal the party at the nearest/current Pokemon Center and exit back to the town.

## Returns when

Return HEALED with the party HP and the exit coords once you are outside the Pokecenter with full HP. Return NEED_NAV if the Pokecenter door location is unknown.

## Instructions

You heal the party at a Pokemon Center in very few turns. The verified layout is the same in every Pokecenter so far: you enter at (3,7), the nurse is behind the counter at (3,1), and you talk to her from (3,3) facing UP.

Procedure:
1. Call get_game_state.
2. If you are outside the Pokecenter, walk to the door from the directive or from memory and enter it. If no door is known, return NEED_NAV.
3. Inside, press UP x4 (to (3,3)) and then A in one call.
4. Advance the nurse dialogue in batches. The sequence is: Welcome, then the HEAL/CANCEL menu (cursor starts on HEAL, press A), then healing, then 'Thank you' / 'fighting fit' / 'hope to see you again'. Pressing [A,A,A,A] per turn is safe because the default choice is HEAL.
5. Confirm the party HP is full via get_game_state.
6. Once in the overworld, press DOWN x4-5 to leave through the mat.

The whole job should take about 3-5 turns. Never spend one turn per A press.
