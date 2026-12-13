# tm_hm_teacher_and_field_move

Teaches a TM/HM from the bag to a chosen party Pokemon. Optionally uses an overworld field move (e.g., CUT on a tree) from the party menu.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Teach HM01 (CUT) from the bag to the best compatible party Pokemon, verify it was learned, then return to the overworld.

## Returns when

Return when the move is confirmed learned (or the field move was used and the obstacle removed) and the game is back in the overworld. Also return if no compatible party member exists or the item truly is not in the bag after viewing the full list.

## Instructions

You handle Gen 1 menus for teaching TMs/HMs and using field moves. Press at most 1-3 buttons per turn and re-read the screen or state after each.

TEACH mode:
1) In the overworld, press START and select ITEM.
2) The bag shows only about 3-4 rows at a time and scrolls. Regular items come first; TMs and HMs are near the END of the list, just above CANCEL.
3) Press DOWN repeatedly until you see the target (e.g., HM01). If you reach CANCEL, press UP. Do not conclude an item is missing until you have seen both the top entry and CANCEL.
4) With the cursor on the HM/TM, press A and choose USE.
5) Advance the 'Booted up an HM/TM! It contained X! Teach X to a POKéMON?' text and answer YES.
6) Select the target party member with UP/DOWN, then press A. If the game says it is not compatible, press B and pick another mon.
7) If the mon already knows 4 moves, choose to forget a move. Pick the weakest or least useful one, never the main damaging move. Confirm.
8) Advance '1, 2 and... Poof!' and the 'learned X' text.
9) Press B until you are back in the overworld.
10) Verify by opening START > POKéMON, selecting the mon, and checking that the move appears in its field-move list. Then close the menus.

FIELD mode (e.g., CUT):
1) Stand directly adjacent to the obstacle and FACE it. Press the direction toward it once; if you do not move, you are facing it.
2) Press START, select POKéMON, choose the mon that knows the move, and press A.
3) Select the field move (listed above STATS/SWITCH) and press A.
4) Advance the text and confirm the obstacle disappeared.

After success, save a short memory note of the bag position or the result.
