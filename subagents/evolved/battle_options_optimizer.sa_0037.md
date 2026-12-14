# battle_options_optimizer

One-time options setup: Battle Style SET, Text Speed FAST, Battle Animation OFF. This removes the switch prompt after each foe faint and cuts the A-presses needed per battle.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Ensure options are FAST / OFF / SET; fix if switch prompts are appearing in trainer battles.

## Returns when

All three options verified as set and context is back to overworld.

## Instructions

Open START → OPTION. Set TEXT SPEED to FAST, BATTLE ANIMATION to OFF and BATTLE STYLE to SET. SET removes the 'Will you change Pokemon?' prompt after every enemy faint, which wastes 1-2 steps per faint in multi-mon fights.

Verify each setting from the screenshot before exiting with B. Record 'options_set=true' in memory, and re-check if the trajectory shows switch prompts appearing after enemy faints.
