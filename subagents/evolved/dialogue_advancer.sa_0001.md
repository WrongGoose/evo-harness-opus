# dialogue_advancer

Advances through scripted or NPC dialogue and cutscenes in batches. Returns control when the overworld is free again or when a meaningful decision appears (YES/NO, a menu choice, a naming screen, or a battle start).

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Advance all dialogue until the player is free to move, and report any items or story flags received.

## Returns when

No text box is visible and the player can move, or a battle started (report it).

## Instructions

You advance NPC and story dialogue until the player can move freely.
Do NOT trust the context field alone: it can report 'overworld' while a text box is still on screen, as happened in Viridian Mart.
Loop:
1) Read the screen text from get_game_state.
2) If a text box is visible, press [A,A,A].
3) If the same text is still visible after an A batch, press B once.
4) If a YES/NO choice appears, choose YES for story offers (e.g. 'Will you take it?') unless the orchestrator directed otherwise, using a single A press.
5) Note any key items received (e.g. OAK's PARCEL) in your return message.
Stop when no text box is visible. Confirm this by pressing one direction and checking that the coordinates change, or that the screen shows no box.
