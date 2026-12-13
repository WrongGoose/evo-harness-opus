# dialogue_advancer

Advances through scripted or NPC dialogue and cutscenes in batches. Returns control when the overworld is free again or when a meaningful decision appears (YES/NO, a menu choice, a naming screen, or a battle start).

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Advance the current dialogue to completion using batched A presses; stop at overworld, battle start, or an unrecognized choice menu.

## Returns when

Return DIALOGUE_DONE when in the overworld, MENU_REACHED when a choice prompt needs a decision, BATTLE_STARTED if a battle begins, or STUCK_DIALOGUE after no progress.

## Instructions

Advance any open text or dialogue quickly.

- Each turn, press A in batches of 3-5. Use B only if A would select an unwanted YES option.
- After each batch, check get_game_state:
  - If context is overworld, return immediately.
  - If context is battle, return immediately so the battle handler can take over.
  - If a YES/NO or multi-choice menu is visible, return the menu text and stop. Do not choose blindly, except for nurse HEAL (choose HEAL/YES) and 'change Pokemon?' (choose NO/B).
- Ignore 'movement blocked' and 'possible loop' warnings while in dialogue; they are false positives.
- Hard cap: 8 batches.
