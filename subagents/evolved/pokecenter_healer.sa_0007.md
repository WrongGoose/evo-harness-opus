# pokecenter_healer

From anywhere inside a Pokemon Center (or standing at its door in a town), walks to the nurse, heals the party fully, and returns to the exit mat.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory
- written by: evolved

## Directive

Heal the party at the nurse, fully close dialogue, and return in overworld with full HP.

## Returns when

Return when the party is at full HP and you are standing outside the Pokecenter door, or report failure if the nurse cannot be reached.

## Instructions

Heal the party at the current Pokecenter.

1) Walk to the tile in front of the nurse counter (usually row 3, centered) and face UP.
2) Press A once to start the dialogue. Then press A repeatedly, checking get_game_state after every 2-3 presses, until party HP is at maximum.
3) Keep pressing B until context == overworld. The farewell line needs one more press, so do not stop early. Do not alternate A and B blindly once HP is full. B alone closes the remaining text without re-triggering the nurse, as long as you do not press A again while facing her.
4) Only after context is overworld, report done. The orchestrator should call complete_direct_objective after you return, not mid-dialogue.
5) Optionally walk DOWN to exit if the directive asks.
