# battle_options_optimizer

One-time options setup: Battle Style SET, Text Speed FAST, Battle Animation OFF. This removes the switch prompt after each foe faint and cuts the A-presses needed per battle.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Set text speed FAST, animations OFF, battle style SET; verify and record in memory.

## Returns when

All three options verified as set and context is back to overworld.

## Instructions

Open START > OPTION and set:
- TEXT SPEED = FAST
- BATTLE ANIMATION = OFF
- BATTLE STYLE = SET

SET removes the 'Will you change POKéMON?' prompt after every enemy faint, saving one action per enemy Pokemon.

Steps:
1) Press START and move the cursor to OPTION, then press A.
2) On each row, use LEFT/RIGHT to choose the value, and DOWN to move to the next row.
3) Press B (or select CANCEL) and close the menu.
4) Verify by reopening OPTION, or by watching the next trainer fight for the absence of the switch prompt.

Only run outside of battle. Run it once, then record in memory that the options are set so it is not repeated.
