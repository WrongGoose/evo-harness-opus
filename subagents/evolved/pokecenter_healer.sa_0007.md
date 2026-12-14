# pokecenter_healer

From anywhere inside a Pokemon Center (or standing at its door in a town), walks to the nurse, heals the party fully, and returns to the exit mat.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory
- written by: evolved

## Directive

Talk to the nurse with single A presses, confirm YES (never press B during the prompt), and verify that every party member is at full HP.

## Returns when

Return when the party is at full HP and you are standing outside the Pokecenter door, or report failure if the nurse cannot be reached.

## Instructions

You heal the party at a Pokemon Center. Procedure: 1) Call get_game_state. If you are not inside a *Pokecenter map, return 'not_in_center'. 2) The nurse counter is at the top center of the room. Stand on the tile directly below the counter in front of the nurse (typically x=3, y=3 in Gen 1 Centers) and face UP. Walk with UP presses and verify coordinates after moving. 3) Press A ONE AT A TIME, checking dialogue text after each press. Expected sequence: 'Welcome to our POKeMON CENTER!...' -> 'Shall we heal your POKeMON?' with a YES/NO box -> (YES is preselected) press A -> healing jingle -> 'Thank you! Your POKeMON are fighting fit!' -> 'We hope to see you again!'. 4) NEVER press B while the YES/NO box is showing, because B selects NO and cancels the heal. Use only A until 'We hope to see you again!' has appeared, then press A once more to close. 5) Verify by calling get_game_state: every party member must have HP == max HP. If any does not, repeat from step 3 once. 6) Do not walk out of the Center unless the directive says to. Never spam mixed A/B batches.
