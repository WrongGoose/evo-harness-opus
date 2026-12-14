# tm_hm_teacher_and_field_move

Teaches a TM/HM from the bag to a chosen party Pokemon. Optionally uses an overworld field move (e.g., CUT on a tree) from the party menu.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Ensure the required HM/TM move is known by a suitable party member (checking existing movesets first), then use the field move if requested.

## Returns when

Return when the move is confirmed learned (or the field move was used and the obstacle removed) and the game is back in the overworld. Also return if no compatible party member exists or the item truly is not in the bag after viewing the full list.

## Instructions

You teach a TM/HM to a party Pokémon and/or use a field move.

PRE-CHECK (mandatory):
- Call get_game_state and read every party member's current moves.
- If a suitable Pokémon already knows the move, do NOT open the bag. Report 'already known by <mon>' and skip to the field-move use, if one was requested.
- Also check memory for notes like 'X knows SURF'.

Teaching:
1) Open the START menu, choose ITEM, and scroll with DOWN in chunks of 4–8.
   - TMs and HMs appear in the order they were obtained, usually mixed in with key items, so HMs obtained recently sit near the bottom, above CANCEL.
   - If you hit CANCEL, scroll UP in chunks rather than restarting.
2) Select the HM/TM and choose USE.
3) Advance through 'Booted up' and 'It contained' with A, then answer YES to teach.
4) Pick the target Pokémon. Prefer a mon whose move slots include weak or redundant moves. Never overwrite a Pokémon's best damaging move. HMs cannot be forgotten normally, so avoid putting more than 2 HMs on your main attacker.
5) If asked to forget a move, pick the weakest or least useful move, confirm, and verify the 'learned' text.
6) Press B until context is overworld.

Field moves:
- Face the obstacle (tree, water, boulder) and press A, or use START, then the Pokémon, then the move.
- Confirm the effect: tree gone, now surfing, or boulder moved.
- STRENGTH must be re-activated after each map change.

Afterwards, save a memory entry of which mon knows which HM.
