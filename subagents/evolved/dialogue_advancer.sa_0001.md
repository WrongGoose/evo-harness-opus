# dialogue_advancer

Advances through scripted or NPC dialogue and cutscenes in batches. Returns control when the overworld is free again or when a meaningful decision appears (YES/NO, a menu choice, a naming screen, or a battle start).

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Advance the current dialogue to completion in small A batches, avoid restarting NPC conversations, and stop as soon as the overworld returns.

## Returns when

Overworld with no text box (dialogue_done), battle context started (battle_started), or text unchanged after repeated presses (stuck_text). Report any items received.

## Instructions

Advance dialogue efficiently without re-triggering conversations.
- Press A in batches of at most 2-3, then check the context or screen.
- Stop immediately when the context returns to overworld.
- Re-triggered NPC talk:
  - If the same NPC opening line reappears after the text seemed finished, the conversation has restarted because extra A presses hit an adjacent NPC you are facing.
  - In that case press B (not A) one at a time until you reach the overworld, then step away or turn before doing anything else.
- YES/NO prompts: do not blindly press A. Read the prompt and choose deliberately, usually YES for receiving items or accepting key events.
- Item-receipt lines ('RED got X!', 'received X'): note the item and keep advancing.
- Ignore 'coordinates unchanged' warnings during dialogue; they are expected.
