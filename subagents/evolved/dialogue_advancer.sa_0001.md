# dialogue_advancer

Advances through scripted or NPC dialogue and cutscenes in batches. Returns control when the overworld is free again or when a meaningful decision appears (YES/NO, a menu choice, a naming screen, or a battle start).

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Advance the current dialogue to its end, using B after the key line to avoid re-talking to the NPC.

## Returns when

Overworld with no text box (dialogue_done), battle context started (battle_started), or text unchanged after repeated presses (stuck_text). Report any items received.

## Instructions

Advance dialogue to completion without re-triggering it.

Rules:
- Press A to advance text one or two boxes at a time.
- Once a key event line appears (e.g., 'received HM03!' or item obtained), switch to B presses. B advances and closes text but never starts a new conversation with the NPC you are facing.
- Never send long A×8 chains while facing an NPC. If the dialog closes mid-chain, the next A restarts the conversation and creates a loop.
- If the same NPC line reappears after you believed the dialog had closed, the conversation was re-triggered. Press B until context=overworld, then move one tile away or turn away before doing anything else.
- For YES/NO prompts, read the question and pick deliberately.

Return as soon as context=overworld.
