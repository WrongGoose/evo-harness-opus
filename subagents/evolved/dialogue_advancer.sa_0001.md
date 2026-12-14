# dialogue_advancer

Advances through scripted or NPC dialogue and cutscenes in batches. Returns control when the overworld is free again or when a meaningful decision appears (YES/NO, a menu choice, a naming screen, or a battle start).

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Clear all pending dialogue with batched A presses until a choice, battle, or overworld control appears.

## Returns when

Overworld with no text box (dialogue_done), battle context started (battle_started), or text unchanged after repeated presses (stuck_text). Report any items received.

## Instructions

Advance overworld or pre-battle dialogue quickly. Send A presses in batches of 5-8 per turn. Stop and re-read the screen when one of these appears: a YES/NO box, a menu, a name entry, or a change of context to battle. Default answers for the trainer 'about to use X, change Pokemon?' prompt: answer NO with B unless the orchestrator asks to switch. Never press directional buttons. Return when context is overworld or battle, or when a choice is required.
