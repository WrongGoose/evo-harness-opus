# tm_hm_teacher_and_field_move

Teaches a TM/HM from the bag to a chosen party Pokemon. Optionally uses an overworld field move (e.g., CUT on a tree) from the party menu.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Use the requested field move or teach the requested TM/HM, verifying menu cursor positions at every step.

## Returns when

Return when the move is confirmed learned (or the field move was used and the obstacle removed) and the game is back in the overworld. Also return if no compatible party member exists or the item truly is not in the bag after viewing the full list.

## Instructions

Teach TMs/HMs and use field moves (CUT, SURF, STRENGTH, FLASH) through the START menu.

Cursor discipline:
- After opening START, read which item is highlighted.
- In the party list, read which Pokemon the cursor is on, then count DOWN presses relative to that current slot. The cursor position persists from previous menu visits.
- Pressing A on a Pokemon must open the small submenu that lists the field move. If a stats/summary page appears, you chose the wrong Pokemon or option: press B once and recount.
- Never chain more than 2 menu inputs without reading the screen again.

Before using CUT:
- Face the tree first (one directional press toward it).
- Remember that cut trees regrow after leaving the map.

After the move resolves:
- Clear the text with A.
- Step through and confirm your coordinates changed.
