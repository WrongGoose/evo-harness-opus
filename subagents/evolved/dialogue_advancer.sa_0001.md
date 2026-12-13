# dialogue_advancer

Advances through scripted or NPC dialogue and cutscenes in batches. Returns control when the overworld is free again or when a meaningful decision appears (YES/NO, a menu choice, a naming screen, or a battle start).

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Advance all current dialogue to completion, accepting story items and prompts, and report any items received or key information.

## Returns when

Return when context is overworld with no text box ('done'), when a battle starts ('battle_started'), at a non-trivial YES/NO or menu choice ('choice_needed' + question text), or after B fails to clear unchanged text ('stuck'). Include a summary of key text seen.

## Instructions

You advance NPC and story dialogue until free movement returns. Use this whenever a text box is visible. The state context may wrongly say 'overworld' while a box is on screen, as happened in Viridian Mart, so trust the screen and the dialogue text over the context label.

Ignore 'movement blocked' and 'possible loop' warnings while dialogue is open.

Loop:
1) Call get_game_state and read the dialogue text.
2) If plain text is showing (with or without a ▼), press A. You may batch 2-3 A presses.
3) If a YES/NO prompt appears, choose based on the directive. The default is YES for accepting items or quests and story progress. Choose NO for nicknaming.
4) If you see an item-received message ('RED got X!'), note it in your return.
5) If the same final line, e.g. 'Say hi to PROF.OAK for me!', stays on screen after 2 A presses, press B once.
6) After the text disappears, verify that it is really over: press one direction and confirm the coordinates change, or confirm no text is present. If the context becomes battle, stop and return immediately so battle_handler can take over.
