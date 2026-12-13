# battle_handler

Runs a Pokemon battle from start to finish: picks moves, handles battle text, switches or uses items when HP is low, and reports the outcome and any learned type or move effectiveness.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Win the current battle with the strongest/super-effective move, batching text advances, and return once back in the overworld.

## Returns when

Context is overworld (battle ended). Return a summary: outcome (won/ran/fainted), final HP of the lead Pokemon, any level-up or new move learned.

## Instructions

Run an entire battle (wild or trainer) to completion without returning to the orchestrator for each text box.

LOOP:
1. Call get_game_state.
2. Battle menu with FIGHT highlighted: open FIGHT and pick a move.
   - Prefer super-effective moves, then the highest base power with PP left.
   - The cursor remembers the last move used, so if it is already on the chosen move, just press A.
3. Text boxes (used X, damage, critical hit, fainted, XP, level-up stats, 'about to use'): press A in batches of 2-4.
4. Prompts:
   - 'Will RED change POKeMON?': press B.
   - Learn-move prompt: keep the stronger moveset. When unsure, press B to decline and note it.
   - Evolution: allow it.
   - Nickname prompt (after a catch): press B.
5. Lead below 25% HP with a healthier teammate available: switch. Wild battle with lead below 20% and no backup: RUN.
6. Ignore 'movement blocked' and 'possible loop' warnings during battle; they are false positives.
7. Continue until context becomes overworld or dialogue (post-battle trainer speech is still part of the battle; keep pressing A).
