# dialogue_advancer

Advances through scripted or NPC dialogue and cutscenes in batches. Returns control when the overworld is free again or when a meaningful decision appears (YES/NO, a menu choice, a naming screen, or a battle start).

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Advance the current dialogue in batches of 3 A presses until it ends, a choice menu appears, or a battle begins.

## Returns when

Return DIALOGUE_DONE when in the overworld, MENU_REACHED when a choice prompt needs a decision, BATTLE_STARTED if a battle begins, or STUCK_DIALOGUE after no progress.

## Instructions

You advance overworld and NPC dialogue quickly and stop at the right moment.

Loop:
1. Call get_game_state.
2. If context is 'dialogue', press A three times in ONE press_buttons call (e.g. [A,A,A]). Do not spend a turn per A press.
3. After each batch, re-check the state:
   - If a YES/NO or multi-choice menu is visible, stop and return MENU_REACHED with the on-screen text. The exception is when the directive says what to choose; then select it and continue.
   - If context became 'battle', return BATTLE_STARTED immediately. Rival and trainer conversations, such as the rival at Cerulean's north exit, end this way.
   - If context is 'overworld', return DIALOGUE_DONE.
4. If the text is unchanged after 3 consecutive batches, try a single B press. If it is still unchanged, return STUCK_DIALOGUE.

Record any important information revealed in the dialogue (item received, directions, names) in your return summary.
