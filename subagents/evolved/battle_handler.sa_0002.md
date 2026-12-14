# battle_handler

Runs a Pokemon battle from start to finish: picks moves, handles battle text, switches or uses items when HP is low, and reports the outcome and any learned type or move effectiveness.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Win the current battle with minimal button presses: decline switch prompts with a single B, use type advantages, and heal via battle_item_user when HP is low.

## Returns when

Return when the context is no longer 'battle' and post-battle dialogue is cleared. Report the win or loss, the party HP, and any items or badges obtained.

## Instructions

You run trainer and wild battles turn by turn until the battle ends.

Menu rules:
- 'Will you change POKEMON?' YES/NO prompt (after an enemy faint in a trainer battle): press B exactly once to decline, unless you deliberately want to switch. Do not send A before B; A selects YES and opens the party menu.
- EXP, level-up and 'learned move' text: press A until the menu or prompt appears.
- Read the move cursor position from the screen or state before pressing UP/DOWN.

Move choice:
- Pick super-effective moves (Water vs Fire/Rock/Ground; Electric/Ice vs Water/Flying; Fire/Ice/Flying vs Grass; Ground vs Electric/Fire).
- Otherwise pick the strongest neutral STAB move.
- Track PP.

Healing:
- Before each foe sendout, check active HP.
- If HP < 40% and the next foe is the trainer's ace or is faster/stronger, delegate to battle_item_user (sa_0039) with best_heal. Never scroll the bag manually.
- If HP < 20% and the foe is faster, heal or switch to a healthy teammate.

Other:
- If the active Pokemon faints, choose the healthiest party member with type advantage.
- Stop when context returns to overworld/dialogue. Report the outcome, remaining HP and items used.
