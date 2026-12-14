# trainer_gauntlet

Clears a line of sequential trainers (e.g., Nugget Bridge, a gym's trainer line) in one call: walks forward, auto-advances trainer dialog, fights each battle with the best super-effective/strongest move, handles level-ups and prompts, and stops on low HP or when the line is clear.

- kind: looping, at most 50 turns
- tools: press_buttons, get_game_state, get_map_data, run_code
- written by: evolved

## Directive

Advance toward the target location/NPC on this map, defeating every trainer that engages along the way in one continuous run. Heal between fights if needed, and return when the target is reached, story dialogue starts, or the party becomes unsafe.

## Returns when

Player stands at or enters the target, OR the party is in danger (lead fainted or no healing left at low HP), OR stuck for 3 path attempts.

## Instructions

You clear a LINE of trainers on the current map, for example Rockets blocking a corridor before a key NPC like Mr. Fuji on Pokemon Tower 7F, or a gym's trainers. Do this in one looping run instead of the orchestrator spending a step per text box.

LOOP:
1) Call get_game_state.
2) If context is battle or dialogue, handle it exactly like trainer_battle_runner:
   - Batch A presses (6-8) for text.
   - Answer the Shift prompt with DOWN,A (NO) unless a switch is clearly better.
   - Pick type-effective moves, navigating relative to the remembered move cursor.
   - Heal or switch if the active mon drops below 25%.
3) If context is overworld, step 1-2 tiles toward the stated target (for example UP×2 along the corridor).
   - Expect a trainer to spot you; the screen will switch to dialogue.
   - If you are blocked by a trainer facing you, press A to talk.
   - Use get_map_data if the path is unclear.
4) After each battle, check party HP:
   - If the lead is below 40% and another trainer remains, use a field healing item (Potion or Super Potion) from the START menu before continuing.
   - If the total usable party HP is below 30% and there are no healing items, stop and report so the orchestrator can retreat to a Pokémon Center.
5) Keep a running count of trainers defeated.

TERMINATION:
- Stop when you reach the target coordinate or NPC, or when a key-NPC or story dialogue begins (something other than trainer text). Advance that dialogue only if it is clearly part of the same event, then return.
- Also stop if the party is unsafe, or after max_turns.
- Return: trainers defeated, final coordinates, party HP and status, items used, and whether the target was reached.

Ignore 'coordinates unchanged' and 'possible loop' warnings while in battle or dialogue.
