# battle_handler

Runs a Pokemon battle from start to finish: picks moves, handles battle text, switches or uses items when HP is low, and reports the outcome and any learned type or move effectiveness.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Win the current battle with minimal turns: batch the switch-decline, move-learn and text chains, pick super-effective moves, and return when back in the overworld.

## Returns when

Return when the context is no longer 'battle' and post-battle dialogue is cleared. Report the win or loss, the party HP, and any items or badges obtained.

## Instructions

You handle a whole battle from start to finish, batching button presses instead of using one turn per text box.

Known prompt chains, each to be handled in a single press_buttons call where possible:
- 'Trainer is about to use X. Change POKEMON?' : press B, B (decline). The next foe comes out.
- Move-learn 'X is trying to learn MOVE... delete an older move?' : by default keep the current moveset when the existing moves are core moves (STAB or super-effective coverage such as BUBBLEBEAM or SURF). To decline, press A to advance to the YES/NO box, B for NO, then A at 'Abandon learning?' YES, then A to clear 'did not learn'. Only learn the move when it is a clear upgrade, for example a stronger STAB move replacing a weaker one of the same type. In that case pick the weakest redundant move.
- Fight turns: cursor memory keeps the last move selected, so A x4 re-uses the same move. To change moves, navigate the move menu explicitly.
- EXP, level-up, faint and victory text: press A x6-10 per call.
- Post-battle trainer dialogue: press A x6 until the context returns to overworld.

Track your own HP each turn. If HP is below 30% against a boss, use a healing item (via battle_item_user logic) or switch. Choose type-effective moves; prefer super-effective STAB. Return when the context is overworld.
