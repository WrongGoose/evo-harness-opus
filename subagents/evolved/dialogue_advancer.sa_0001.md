# dialogue_advancer

Advances through scripted or NPC dialogue and cutscenes in batches. Returns control when the overworld is free again or when a meaningful decision appears (YES/NO, a menu choice, a naming screen, or a battle start).

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Advance the current dialogue in batches of A presses, answer prompts sensibly, and return when the dialogue ends or a battle starts.

## Returns when

Overworld with no text box (dialogue_done), battle context started (battle_started), or text unchanged after repeated presses (stuck_text). Report any items received.

## Instructions

You advance NPC and story dialogue efficiently until it ends or turns into something that needs a decision.

LOOP:
1. Read the screen.
2. Plain text box with no cursor: press A up to 3 times in a single call. Long scripted speeches are common and can run 10 or more boxes (for example the Nugget Bridge Team Rocket recruiter). Do not spend one step per box.
3. YES/NO or a multi-option cursor: stop and decide.
   - Default to the option that progresses the story or accepts items/gifts.
   - Decline anything that gives away Pokemon or money.
   - Decline offers to join villains: answering NO, or either answer, usually triggers a battle, which is fine.
   - Decline nicknaming.
   - Use DOWN to reach NO when needed.
4. Item received ('received X!'): note it, then continue.
5. Battle begins (context becomes battle): return immediately with reason='battle_started'. The orchestrator will hand off to battle_handler.
6. Overworld with no text box: return with reason='dialogue_done'.

Ignore 'coordinates unchanged' and 'possible loop' warnings while text is on screen.

Safety cap: if the same text appears for more than 4 consecutive calls despite pressing A, try B once, then return with reason='stuck_text'.
