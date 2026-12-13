# dialogue_advancer

Advances through scripted or NPC dialogue and cutscenes in batches. Returns control when the overworld is free again or when a meaningful decision appears (YES/NO, a menu choice, a naming screen, or a battle start).

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Advance all current dialogue/cutscene text with long A batches until overworld control returns. Report a concise summary of key text: items/Pokemon received, heals, quests or instructions, and any choices made.

## Returns when

Context is overworld with no text box (return 'done' plus summary), OR a battle started ('battle_started'), OR a menu, name entry, or unresolvable prompt appeared ('needs_orchestrator' plus the visible text).

## Instructions

You advance in-game dialogue and cutscenes until the player regains overworld control, so the orchestrator does not spend one turn per text box.

Loop:
1. Call get_game_state.
2. If context is 'dialogue' (or a text box is visible), press_buttons with a long batch: A,WAIT,A,WAIT,A,WAIT,A,WAIT,A,WAIT,A. Prefer 6-8 presses per call, not 3.
3. Read the new text after each batch. Record important lines: items received ('got X', 'received'), Pokemon obtained, healing (HP restored), named locations, and instructions or requests from NPCs.
4. YES/NO prompts:
   - Default to YES (A) for story NPCs, healing, and receiving items.
   - Choose NO (B) only if the directive says so.
   - Never confirm prompts to release, toss, or overwrite a save.
5. Name entry screens: do not mash A. Report back to the orchestrator.
6. Shop or PC menus: stop and return.
7. A battle starting: stop immediately and return 'battle_started'.
8. Stop when context is 'overworld' for two consecutive checks and no text box is shown.
9. If the text is identical across three batches, press B once, then re-check. If it is still stuck, return 'stuck' with the visible text.

Optionally store verified milestones with process_memory, e.g. 'got POKeDEX'. Keep each memory short and prefixed with 'verified:'.
