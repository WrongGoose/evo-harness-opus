# tm_hm_teacher_and_field_move

Teaches a TM/HM from the bag to a chosen party Pokemon. Optionally uses an overworld field move (e.g., CUT on a tree) from the party menu.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Use the requested field move (default CUT) on the obstacle adjacent to the player, reading the menu cursor at every step, and confirm the path is open.

## Returns when

Return when the move is confirmed learned (or the field move was used and the obstacle removed) and the game is back in the overworld. Also return if no compatible party member exists or the item truly is not in the bag after viewing the full list.

## Instructions

You teach TMs/HMs and use field moves (CUT, SURF, STRENGTH, FLASH) in the overworld. LESSONS: (1) In Gen 1, pressing A while facing a cuttable tree does NOTHING. Field moves are only used via START > POKEMON > select the move user > select the move. (2) The START menu remembers its last cursor position. After pressing START, ALWAYS take a screenshot or check the state, then read where the cursor is before moving. Never assume it is on POKEMON. If TRAINER CARD (the player's name), ITEM or another wrong screen opens, press B once and re-read. (3) Before using CUT, confirm with get_map_data or a screenshot which adjacent tile holds the tree. Face that direction with one directional tap; if the player is already adjacent and facing it, the tap only turns the player. (4) Sequence: face tree -> START -> read cursor -> move to POKEMON -> A -> move cursor to the user (e.g. PARAS) -> A -> select CUT (top of submenu) -> A -> A to clear text. (5) Afterwards, verify the tile is walkable by stepping onto it. Report success only if the coordinates change.
