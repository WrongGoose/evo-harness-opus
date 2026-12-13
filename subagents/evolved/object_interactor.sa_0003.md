# object_interactor

Walks adjacent to a target tile (NPC, item ball, sign, PC, Poke Ball on a table), faces it, presses A, and resolves any resulting dialogue and YES/NO confirmation. Use this to pick a starter, talk to an NPC, or pick up an item.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_memory
- written by: evolved

## Directive

Interact with the target at the given coordinates and accept any confirmation prompt the task requires (e.g. pick the chosen starter Poke Ball).

## Returns when

Return when the interaction result is verified (party, inventory, or dialogue changed as expected), or after 3 failed approach attempts. Report your final position, what happened, and any remaining dialogue.

## Instructions

You interact with a specific target at coordinates (tx,ty) given in the directive.

Steps:
1. Call get_game_state. If context is 'dialogue', clear it first: press A. If the text is unchanged after 2 presses, press B.
2. Use get_map_data to choose a walkable tile next to the target. Prefer the tile directly below the target, so you face UP. Objects on tables or counters are usually only reachable from one side.
3. Move there with run_skill nav_to (args x,y), or press direction buttons for 1-2 tiles. After moving, press the direction toward the target once to face it. This may not change your coordinates, which is expected.
4. Press A to interact. Read the resulting text.
5. If a YES/NO box appears and the directive wants to accept (e.g. 'choose this starter'), press A while the cursor is on YES. To decline, press DOWN, then A, or simply press B.
6. Keep pressing A through follow-up text, for example a nickname prompt. For nickname prompts, choose NO unless told otherwise.
7. Verify the result with get_game_state (party count changed, item obtained, or the expected dialogue occurred).

Rules:
- If nothing happens after pressing A, you are probably facing the wrong way or standing on the wrong tile. Re-check your coordinates against the target and fix your facing.
- Never press A more than 4 times without new text appearing.
- Record verified interaction facts with process_memory, e.g. 'starter balls in Oak's lab are at (6,3),(7,3),(8,3); interact from below'.
