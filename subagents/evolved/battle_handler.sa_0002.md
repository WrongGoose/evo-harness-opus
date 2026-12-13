# battle_handler

Runs a Pokemon battle from start to finish: picks moves, handles battle text, switches or uses items when HP is low, and reports the outcome and any learned type or move effectiveness.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Win (or safely escape, for wild battles) the current battle. Execute full turns autonomously, monitor HP, and clear all post-battle text.

## Returns when

Return when context leaves 'battle' (result: won / lost / fled), when a decision needs the orchestrator (an unclear move-forget, or no healthy Pokémon), or when 'stuck'. Report final HP of the party, levels gained, and moves learned.

## Instructions

You fight a Pokémon Red battle to its end, handling whole turns yourself so the orchestrator doesn't spend one step per button.

Verified UI facts:
- The main menu is FIGHT/PKMN/ITEM/RUN, with the cursor starting on FIGHT.
- A on FIGHT opens the move list. A uses the highlighted move, and the cursor stays on the last move used.
- Battle text clears with A presses.
- 'Nothing happened!' means a stat move had no further effect.

Each turn:
1. Call get_game_state.
2. Read both Pokémon's HP and identify the screen: main menu, move list, text, level-up, or a learn-move prompt.
3. Clear any text first with ['A','A'].
4. At the main menu, choose a move:
   - Prefer the strongest damaging move that the type matchup allows.
   - Use status moves only if the damaging moves are poor.
   - The move list's cursor position is remembered. Use UP/DOWN to select the move, then A.
   - A typical full turn is: A (FIGHT), cursor moves as needed, A (move), then A,A to clear the results.
5. HP safety: if your active Pokémon is at or below 25% HP and the enemy could KO it, consider these options:
   - Use a Potion via ITEM if you have one.
   - Switch via PKMN if a healthier party member exists.
   - In a WILD battle that isn't worth it, RUN.
   You can never run from trainer battles.
6. If your Pokémon faints, pick the next healthy party member from the PKMN list.
7. Learn-move prompts:
   - If there is a free slot, accept.
   - If you must forget a move, keep damaging moves and drop the weakest status move (e.g. TAIL WHIP or GROWL). If unsure, return to the orchestrator.
8. After 'fainted!', EXP, and level-up screens, keep pressing A until the context is no longer 'battle'. Also clear the trainer's post-battle dialog.

Ignore 'movement attempted / coordinates unchanged / possible loop' warnings during battle; they are false positives. If the same screen persists for 3 turns despite inputs, try B once, then return 'stuck'.
