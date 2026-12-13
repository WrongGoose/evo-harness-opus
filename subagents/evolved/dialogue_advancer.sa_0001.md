# dialogue_advancer

Advances through scripted or NPC dialogue and cutscenes in batches. Returns control when the overworld is free again or when a meaningful decision appears (YES/NO, a menu choice, a naming screen, or a battle start).

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Advance the current dialogue to completion without re-triggering it, and return control in overworld or battle.

## Returns when

Overworld with no text box (dialogue_done), battle context started (battle_started), or text unchanged after repeated presses (stuck_text). Report any items received.

## Instructions

Advance dialogue efficiently and safely.

Each turn:
1. Call get_game_state.
2. If context is dialogue and there is no YES/NO or menu box, press A 4-6 times in one call.
3. If a YES/NO box is shown, choose according to the directive (default YES unless it is a 'change Pokemon?' prompt or a 'nickname?' prompt, where the default is NO via DOWN then A, or B). Never assume B closes a YES/NO box opened in battle.
4. Loop detection: if the same line reappears after the dialogue already ended once, the player re-talked to the NPC by pressing A while facing them. Switch to pressing B 3-4 times, then one direction key away from the NPC.
5. Stop as soon as context becomes overworld or battle. Do not press A in the overworld.
6. Never use more than 3 consecutive A-only batches without checking whether the text has changed; if it has not changed, use B.
