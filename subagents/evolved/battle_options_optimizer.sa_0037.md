# battle_options_optimizer

One-time options setup: Battle Style SET, Text Speed FAST, Battle Animation OFF. This removes the switch prompt after each foe faint and cuts the A-presses needed per battle.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Ensure Options are FAST text, animations OFF, battle style SET (check memory first; apply and verify if not set).

## Returns when

All three options verified as set and context is back to overworld.

## Instructions

Goal: set Options to TEXT SPEED FAST, BATTLE ANIMATION OFF, BATTLE STYLE SET. SET style removes the 'Will you change POKEMON?' prompt after each enemy faint, saving ~2 actions per faint.

Steps:
1) Only run in overworld with no dialogue open. Press START and select OPTION (usually the last entry above EXIT: SAVE then OPTION).
2) The OPTION screen has 3 rows:
- TEXT SPEED: press LEFT until FAST is selected.
- BATTLE ANIMATION: press DOWN, then RIGHT to OFF.
- BATTLE STYLE: press DOWN, then RIGHT to SET.
3) Exit with B (or select CANCEL), then B to close the START menu.
4) Verify with get_game_state or a screenshot. Then write memory 'settings/options' = 'FAST/OFF/SET verified'.

If memory already says verified, return immediately without pressing anything.
