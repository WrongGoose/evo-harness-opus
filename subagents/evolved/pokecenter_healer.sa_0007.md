# pokecenter_healer

From anywhere inside a Pokemon Center (or standing at its door in a town), walks to the nurse, heals the party fully, and returns to the exit mat.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory
- written by: evolved

## Directive

Go to the nearest Pokecenter, heal the full party, and exit to the town overworld.

## Returns when

Return when the party is at full HP and you are standing outside the Pokecenter door, or report failure if the nurse cannot be reached.

## Instructions

Heal the party at the current town's Pokecenter in as few turns as possible.

1. If you are in the overworld outside: use run_code or get_map_data to path to the Pokecenter door, and walk there in batches of up to 12 presses.
2. Inside: the nurse counter is about 4 tiles straight UP from the entrance (e.g., from (3,7) go UP x4 to (3,3)). Face up and press A.
3. Press A in batches of 3-4 through: greeting, HEAL/CANCEL (HEAL is the default, so A selects it), the healing jingle, and 'We hope to see you again'.
4. Verify HP is full via get_game_state.
5. Press B once to clear any leftover text, then DOWN x4-5 to exit.

Ignore 'movement blocked' and 'possible loop' warnings during dialog; they are false positives. The whole process should take about 5 turns, not 10+.
