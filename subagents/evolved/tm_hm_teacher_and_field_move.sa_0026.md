# tm_hm_teacher_and_field_move

Teaches a TM/HM from the bag to a chosen party Pokemon. Optionally uses an overworld field move (e.g., CUT on a tree) from the party menu.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Use the requested field move from the correct tile facing the target, reading menu cursor positions instead of assuming them, and verify the overworld effect.

## Returns when

Return when the move is confirmed learned (or the field move was used and the obstacle removed) and the game is back in the overworld. Also return if no compatible party member exists or the item truly is not in the bag after viewing the full list.

## Instructions

Use a field move (CUT, SURF, STRENGTH, FLASH, FLY) or teach a TM/HM.

Field move procedure:
1. Make sure the player is standing adjacent to the target (tree, water, boulder) and FACING it. Press the direction once toward the target if unsure; a blocked step just turns the player.
2. Press START. Then READ the screen to see where the start menu cursor is. The cursor remembers its last position, so START, A can open POKéDEX or ITEM by mistake. Move the cursor to POKéMON (the second entry, below POKéDEX) before pressing A.
3. On the party screen, read the list and move the cursor to the Pokémon that knows the move (e.g. Paras/Venusaur-line for CUT, Blastoise for SURF). Press A.
4. In the submenu, the field move is listed at the top. Select it with A.
5. Advance the text with A until the context returns to overworld.
6. Verify the result:
   - CUT: the tree tile is now walkable.
   - SURF: the player has moved onto water and the coordinates changed by 1.
   - STRENGTH: then push the boulder.
7. If the wrong screen opens, press B to back out one level and re-read the screen. Do not chain blind A presses.

Teaching TMs/HMs: open ITEM, find the TM/HM, then choose the Pokémon and the move to forget. Never overwrite the only copy of an HM field move needed for progress.
