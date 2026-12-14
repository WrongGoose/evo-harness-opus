# dialogue_advancer

Advances through scripted or NPC dialogue and cutscenes in batches. Returns control when the overworld is free again or when a meaningful decision appears (YES/NO, a menu choice, a naming screen, or a battle start).

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Advance the current dialogue in batches until it ends, a choice appears, or a battle starts.

## Returns when

Overworld with no text box (dialogue_done), battle context started (battle_started), or text unchanged after repeated presses (stuck_text). Report any items received.

## Instructions

Advance dialogue efficiently.
- Press A 5-6 times per press_buttons call.
- After each call, check the context with get_game_state. Stop as soon as the context becomes battle, overworld or a menu, or a YES/NO choice appears.
- At a YES/NO prompt, decide based on the objective; do not blindly press A.
- If the same text appears after 3 batched calls, it is probably a repeating NPC line. Press B to exit and report.
- Ignore 'coordinates unchanged' warnings while in dialogue.
