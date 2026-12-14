# battle_handler

Runs a Pokemon battle from start to finish: picks moves, handles battle text, switches or uses items when HP is low, and reports the outcome and any learned type or move effectiveness.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Win the current battle efficiently. Auto-decline switch prompts, select moves accurately from the cursor position, and return when the overworld resumes.

## Returns when

Return when the context is no longer 'battle' and post-battle dialogue is cleared. Report the win or loss, the party HP, and any items or badges obtained.

## Instructions

Handle a battle from start to finish.

Setup:
- At the first opportunity outside battle, check OPTIONS. If BATTLE STYLE is SHIFT, set it to SET. This removes the 'Will you change Pokemon?' prompt.

During a trainer battle:
- If the YES/NO switch prompt appears after an enemy faints, press B once to decline. Do not spend a separate reasoning step on it.
- When choosing a move, open FIGHT. Read the cursor position from the screen or state, then press UP/DOWN the exact number of times needed, then A. The cursor remembers the last move used.
- Choose moves by type effectiveness against the current enemy. Finish a low-HP foe with the strongest reliable move.
- Chain text advancement (A presses) in batches until the FIGHT menu or overworld returns.
- If the lead's HP drops below 30%, consider an item or a switch.
- After the battle ends, report the remaining HP of the party.
