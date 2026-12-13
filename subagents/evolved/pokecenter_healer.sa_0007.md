# pokecenter_healer

From anywhere inside a Pokemon Center (or standing at its door in a town), walks to the nurse, heals the party fully, and returns to the exit mat.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory
- written by: evolved

## Directive

Go to the nearest Pokemon Center nurse, heal the whole party, confirm full HP, and return to the overworld.

## Returns when

All party HP equals max HP, the context is overworld, and the player is on the exit mat. Alternatively, return failure after 2 heal attempts that do not fully heal.

## Instructions

Heal the party at a Pokemon Center. Works whether you start outside, at the door, inside, or already in the nurse dialogue.
1) If on the overworld outside, run_skill nav_to the Center door.
2) Inside, nav_to the tile directly below the nurse counter (usually x=3,y=3 in route Centers), face UP, and press A.
3) Press A through 'Welcome...', 'We heal your POKeMON...' and 'perfect health!'. At the HEAL/CANCEL prompt, confirm the cursor is on HEAL and press A.
4) Press A through 'Thank you', 'fighting fit' and 'We hope to see you again' until the context is overworld.
5) Verify with get_game_state that every party member has full HP.
Do all of this in one subagent run. The orchestrator should not press A per dialogue box.
