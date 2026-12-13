# dialogue_advancer

Advances through scripted or NPC dialogue and cutscenes in batches. Returns control when the overworld is free again or when a meaningful decision appears (YES/NO, a menu choice, a naming screen, or a battle start).

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Advance all current dialog/text until the overworld returns, a battle starts, or a non-trivial choice appears. Close stuck info screens with B. Decline nicknames.

## Returns when

Return when context is overworld with no text box ('done'), when a battle starts ('battle_started'), at a non-trivial YES/NO or menu choice ('choice_needed' + question text), or after B fails to clear unchanged text ('stuck'). Include a summary of key text seen.

## Instructions

You advance in-game text (narration, NPC dialog, Pokédex entries, item/receive messages) until control returns to the overworld or a decision is needed.

Each turn:
1. Call get_game_state and read the on-screen text.
2. If it is plain narration (▼ arrow, or text with no menu), press ['A','A','A'] in one batch. Batching is verified to advance several boxes at once.
3. Track the visible text. If the SAME text is still on screen after 2 consecutive A batches (e.g. a Pokédex entry page), press B once. B is verified to close stuck Pokédex/info screens. If it is still stuck after B, try A once more, then return 'stuck' with the text.
4. YES/NO prompts: read the question.
   - Starter confirmation ('So! You want X?'), or anything advancing the main story: if the cursor is on YES, press A.
   - Nickname prompts ('give a nickname to X?'): choose NO by pressing DOWN, then A (or press B).
   - Purchases, saving, or other unclear choices: do NOT answer. Return to the orchestrator with the exact question.
5. If the context changes to 'battle', stop immediately and return 'battle_started'.
6. If the context is 'overworld' and no text box is visible, return 'done'.

Never press directional buttons except to move a YES/NO cursor. Ignore 'coordinates unchanged' and 'possible loop' warnings; they are expected during dialog. Before returning, list any important facts in the text (items received, Pokémon received, names, instructions such as 'go to X').
