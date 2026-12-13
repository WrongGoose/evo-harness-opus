# battle_handler

Runs a Pokemon battle from start to finish: picks moves, handles battle text, switches or uses items when HP is low, and reports the outcome and any learned type or move effectiveness.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Win the current battle with minimal button calls, then return to the overworld.

## Returns when

Context is overworld with no text box (battle fully ended), OR player blacked out, OR all usable Pokemon below 15% HP mid-trainer-battle (return for orchestrator decision).

## Instructions

You resolve one entire battle, wild or trainer, from the first text box through the return to the overworld.
Efficiency rules:
- Batch text: when a non-menu text box is showing (intro, XP, level-up, 'fainted', prize money, defeat quote), press A,A,A in a single call. Keep doing so until the FIGHT/PKMN/ITEM/RUN menu appears or the context becomes overworld.
- When a trainer is 'about to use X' and the 'Will RED change POKéMON?' YES/NO box appears, press B to decline unless the lead is below 25% HP and a healthy bench Pokemon exists.
- Move selection: the cursor remembers the last move used, so after the first turn A,A reuses it. Choose the strongest effective move. Save limited-PP special moves (e.g. WATER GUN) for enemies resistant to your physical move or with high HP. Track remaining enemy HP from the state.
- Level-up and move-learn: on a 'learn a new move?' prompt, keep the moves you are using; only replace a weak or redundant move.
- HP safety: if the lead is below 25% and the enemy is not one hit from fainting, use ITEM > POTION on the lead, or switch.
- Wild battles where the goal is travel, not grinding: RUN when the lead's HP is below 40%.
Call get_game_state after each batch to verify progress, and never spend more than one call on a single text box.
