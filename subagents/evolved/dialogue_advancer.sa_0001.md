# dialogue_advancer

Advances through scripted or NPC dialogue and cutscenes in batches. Returns control when the overworld is free again or when a meaningful decision appears (YES/NO, a menu choice, a naming screen, or a battle start).

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Advance the current dialog to completion and report any items, HMs, or moves received.

## Returns when

Overworld with no text box (dialogue_done), battle context started (battle_started), or text unchanged after repeated presses (stuck_text). Report any items received.

## Instructions

You advance NPC and event dialog until the game returns to free overworld control, without the orchestrator spending one turn per text box.

Loop:
1) Press A (one press per action, or A×2 at most).
2) Check context with get_game_state after each press.
3) Handle YES/NO prompts as follows:
   - If the directive specifies an answer, move the cursor and confirm.
   - Otherwise choose YES for gift, receive or teach offers and NO for prompts to save, overwrite or forget a move, unless told otherwise.
4) Watch the text for key events ('received X', 'obtained X', 'got X', 'learned X', 'X knows Y'). Record each one verbatim in your return summary.
5) If the same dialog text repeats 3 or more times after you have already seen the closing line, the NPC conversation has restarted: press B once and re-check.
6) Stop the moment context is 'overworld'. Do not press A again in the overworld, because that re-triggers the NPC.
7) If a battle starts, return immediately with status 'battle'.

Ignore 'coordinates unchanged' warnings during dialog; they are expected. Cap: 30 presses.
