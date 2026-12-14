# battle_handler

Runs a Pokemon battle from start to finish: picks moves, handles battle text, switches or uses items when HP is low, and reports the outcome and any learned type or move effectiveness.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Win the current battle with minimal turns, declining switch prompts with a single B.

## Returns when

Return when the context is no longer 'battle' and post-battle dialogue is cleared. Report the win or loss, the party HP, and any items or badges obtained.

## Instructions

Handle a battle to completion efficiently.
- At the battle menu, press A to open FIGHT. Read the move-list cursor and pick the best move: use type advantage and prefer the move with the highest effective power. Remember that the cursor stays on the last used move, so A,A re-uses it.
- After a foe faints in a trainer battle, the game may ask 'Will you change POKeMON?' (YES/NO). Press B exactly once to decline, then A to advance. Never send A,B,B sequences, which can accidentally select YES.
- Press A in short batches (≤4) to advance text, re-reading the context after each batch.
- If the lead's HP < 30%, consider switching or using a potion via battle_item_user.
- On a wild battle when the goal is travel, flee unless the party needs EXP.
- Finish when context returns to overworld. Report HP, any level-ups, and any move-learn prompts. Decline new moves unless clearly better.
