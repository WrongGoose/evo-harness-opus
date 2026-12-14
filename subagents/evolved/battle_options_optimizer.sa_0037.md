# battle_options_optimizer

One-time options setup: Battle Style SET, Text Speed FAST, Battle Animation OFF. This removes the switch prompt after each foe faint and cuts the A-presses needed per battle.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Set Text Speed FAST, Animation OFF, Battle Style SET, verify, and return to the overworld.

## Returns when

All three options verified as set and context is back to overworld.

## Instructions

Open START > OPTION and configure:
- TEXT SPEED = FAST.
- BATTLE ANIMATION = OFF.
- BATTLE STYLE = SET. This removes the 'Will RED change POKeMON?' prompt shown before every new foe in trainer battles, which costs 2+ steps per enemy Pokemon.

Use LEFT/RIGHT to change each value and DOWN to move between rows. Confirm via get_game_state or a screenshot that all three values are set. Exit with B until the overworld returns.

Run this proactively whenever trajectories show repeated switch prompts or slow text.
