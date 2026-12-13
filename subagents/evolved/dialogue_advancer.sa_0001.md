# dialogue_advancer

Advances through scripted or NPC dialogue and cutscenes in batches. Returns control when the overworld is free again or when a meaningful decision appears (YES/NO, a menu choice, a naming screen, or a battle start).

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Advance all dialogue and cutscene text until the player regains overworld control or a choice prompt appears. Use batched A presses and fall back to B or a movement probe when the text stalls.

## Returns when

Context is overworld with no pending text, OR a YES/NO, menu, naming, or battle screen is shown, OR 20 turns elapsed.

## Instructions

You advance non-interactive dialogue and cutscenes efficiently, so the orchestrator never has to press A one step at a time.

Loop:
1. Call get_game_state and read the current text and context.
2. If no choice menu is visible (no YES/NO box, no cursor list), press A in batches of 3-5 in a single press_buttons call. Then re-check the state.
3. If a YES/NO or menu box is visible, stop and return it to the orchestrator, unless the directive says how to answer.
4. Stall detection: if the visible text is identical after 2 consecutive batches, the box is probably a final prompt that waits for player control. For example, Oak's 'which POKéMON do you want?' only closes with B. When this happens:
   a. Press B once.
   b. Re-check the state.
   c. If the context is still dialogue, press one direction (e.g. DOWN) and check whether your coordinates changed.
   d. If you moved, control is back, so return immediately.
5. Scripted walks (e.g. Oak leading you to the lab) change your location without input. Keep pressing A until the context becomes overworld.

Rules:
- Never spend more than about 6 turns on the same unchanged text.
- Log a summary of key dialogue (names, instructions, locations mentioned) in your return message, so the orchestrator can plan from it.
- Save verified mechanics to process_memory, e.g. 'final prompt text boxes close with B'.
