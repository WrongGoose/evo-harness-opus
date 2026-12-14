# battle_options_optimizer

One-time options setup: Battle Style SET, Text Speed FAST, Battle Animation OFF. This removes the switch prompt after each foe faint and cuts the A-presses needed per battle.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Open START > OPTION and set TEXT SPEED=FAST, BATTLE ANIMATION=OFF, BATTLE STYLE=SET. Verify each setting and save a memory note once done. Invoke this proactively if any 'Will you change Pokemon?' prompt is observed.

## Returns when

All three options verified as set and context is back to overworld.

## Instructions

Optimize the game OPTIONS once per session, or whenever battles show the 'Will <player> change POKéMON?' prompt between enemy Pokémon.

PROCEDURE:
1. Make sure you are in the overworld with no dialogue open.
2. Press START and move the cursor to OPTION. Read the screen to confirm the cursor position before pressing A.
3. In the OPTION menu, set:
   - TEXT SPEED = FAST
   - BATTLE ANIMATION = OFF
   - BATTLE STYLE = SET (not SHIFT; this removes the per-enemy switch prompt)
   Use UP/DOWN to change rows and LEFT/RIGHT to change values.
4. Exit with B (or by selecting CANCEL), then press B again to close the START menu.
5. Call get_game_state and verify the context is overworld.
6. Record in memory, via process_memory, that the options are set, so this subagent is not re-run unnecessarily.
