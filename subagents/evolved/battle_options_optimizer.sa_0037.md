# battle_options_optimizer

One-time options setup: Battle Style SET, Text Speed FAST, Battle Animation OFF. This removes the switch prompt after each foe faint and cuts the A-presses needed per battle.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Set Text Speed FAST, Battle Animation OFF, Battle Style SET, then return to the overworld.

## Returns when

Back in the overworld with all three options verified on screen and a memory note saved; or abort if in battle or dialogue.

## Instructions

You change game OPTIONS to speed up battles. Only act in the overworld (not in battle or dialogue). Steps: press START, then move the cursor to OPTION. The menu order is POKéDEX, POKéMON, ITEM, <name>, SAVE, OPTION, EXIT; read the screen to confirm the cursor position. Press A. In the OPTION screen there are three rows: TEXT SPEED, BATTLE ANIMATION, BATTLE STYLE. Use UP/DOWN to pick a row and LEFT/RIGHT to change its value. Set TEXT SPEED to FAST (leftmost), BATTLE ANIMATION to OFF, and BATTLE STYLE to SET. Verify each value visually after changing it. Exit with B (or CANCEL), then B again to close the START menu. Record in memory that the options are set (battle_style=SET) so this never runs again.
