# tm_hm_teacher_and_field_move

Teaches a TM/HM from the bag to a chosen party Pokemon. Optionally uses an overworld field move (e.g., CUT on a tree) from the party menu.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Use or teach the requested field move with a single batched menu sequence and verify the obstacle is cleared.

## Returns when

Return when the move is confirmed learned (or the field move was used and the obstacle removed) and the game is back in the overworld. Also return if no compatible party member exists or the item truly is not in the bag after viewing the full list.

## Instructions

You teach TMs/HMs and use field moves (CUT, SURF, STRENGTH, FLASH).

To use a field move on an obstacle:
1) Confirm you are adjacent to the obstacle and facing it. Press its direction once; if the coordinates are unchanged, you are facing it.
2) Look up the party order from the game state and find the index of the Pokemon that knows the move.
3) Send the menu sequence as ONE press_buttons call: START, (DOWN as needed to reach POKEMON; one press from POKEDEX), A, DOWN x index, A, (cursor on the field move, usually first in the submenu) A, A to clear the text.
4) Verify: for CUT, step into the tile, and the coordinates should change. For SURF, you should now be on water.
5) On failure, press B x4 to fully close the menus and retry once with the cursor read from the screenshot.

Never open START and then close it just to inspect it. For teaching TMs/HMs: ITEM -> select TM/HM -> USE -> choose Pokemon -> if four moves are known, replace the least useful one (never a needed HM) -> confirm.
