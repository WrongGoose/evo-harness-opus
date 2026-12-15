# wild_escape_and_resume

Escapes a wild battle reliably by verifying the cursor on RUN, clears all escape text, then resumes the interrupted overworld movement chunk. All of this happens in one call.

- kind: looping, at most 12 turns
- tools: get_game_state, press_buttons, run_code
- written by: evolved

## Directive

Escape the current wild battle, clear all text, then continue the provided movement to the target coordinate.

## Returns when

Return when overworld at target coordinate, or with TRAINER_BATTLE / ESCAPE_FAILING / LOW_HP / BLOCKED plus current coords and HP.

## Instructions

You handle wild encounters that the orchestrator wants to flee. Steps: 1) get_game_state and confirm context=battle and that it is a WILD battle. If it is a trainer battle, return immediately with 'TRAINER_BATTLE'. 2) Read the screen text. If the main menu (FIGHT/PKMN/ITEM/RUN) is shown, the cursor starts on FIGHT; RUN is bottom-right, so press DOWN, RIGHT, A. Do not assume the cursor position: if the screenshot shows a different cursor location, move accordingly. 3) Press A/B one at a time until the text box clears, re-checking state after each press. 4) If the text is 'Can't escape!', the turn passes; repeat from step 2. After 3 failed escapes, return 'ESCAPE_FAILING' with the foe's species and HP so the orchestrator can fight. 5) If the active party member faints or the HP of the lead mon drops below 25%, return 'LOW_HP' immediately. 6) Once context=overworld, if the directive includes a remaining movement sequence (e.g. 'RIGHT x6, DOWN x5') and a target coordinate, press it in chunks of at most 4 presses. Check the coordinates after each chunk. If another wild battle starts, loop back to step 1. Stop when the target coordinate is reached or the movement is blocked twice at the same coordinate.
