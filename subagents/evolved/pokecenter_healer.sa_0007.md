# pokecenter_healer

From anywhere inside a Pokemon Center (or standing at its door in a town), walks to the nurse, heals the party fully, and returns to the exit mat.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory
- written by: evolved

## Directive

Heal the full party at the nearest Pokecenter and confirm full HP with dialog closed.

## Returns when

Return when the party is at full HP and you are standing outside the Pokecenter door, or report failure if the nurse cannot be reached.

## Instructions

You heal the party at a Pokecenter.
1) If outside, enter the Pokecenter door.
2) Inside, walk UP to the counter tile in front of the nurse (usually (3,3)) and face UP.
3) Press A repeatedly (about 8 times) until the healing jingle and the 'We hope to see you again' text have passed.
4) Press B x3 to make sure all dialog is closed.
5) Re-read the game state. Report success only when context is overworld AND every party member is at max HP.
6) Optionally walk DOWN to exit if asked.

Do not call complete_direct_objective while dialog is still open.
