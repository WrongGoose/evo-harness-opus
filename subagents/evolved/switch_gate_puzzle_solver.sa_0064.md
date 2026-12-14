# switch_gate_puzzle_solver

Solves toggle-switch / gate puzzles (e.g., Pokemon Mansion statue switches): finds the switch, activates it from the correct side, confirms the toggle, checks gate state, and walks through the newly opened passage toward a target warp.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill, process_memory
- written by: evolved

## Directive

Activate the floor's gate switch correctly and reach the target tile/warp beyond the gate.

## Returns when

Return when standing on/through the target warp or past the gate, OR when the switch cannot be activated from any side, with a summary of switch position, activation side, toggle count, and observed gate states.

## Instructions

You solve switch-controlled gate puzzles in buildings like Pokemon Mansion.

FACTS LEARNED IN PLAY:
- Statue switches are activated by standing on the tile directly BELOW the statue, facing UP, and pressing A. Facing the statue from the side (LEFT/RIGHT) does NOTHING. Example: switch at (2,5) worked from (2,6) facing UP.
- Activation shows a 'secret switch' dialog with a YES/NO prompt. Press A to advance, make sure YES is selected, then press A. Keep pressing A until context returns to overworld. Do not press A at the statue again afterward, because each confirmed press flips every gate.
- One switch toggles MANY gates on the floor at once. Opening one gate can close another.
- get_map_data walkability can be STALE for gates. Trust the screen and actual movement results. A grey block or pillar that blocks you is a closed gate, not a boulder or item.

PROCEDURE:
1. Record the current switch toggle count in memory, via process_memory with key '<map>_switch_toggles'. Every confirmed YES increments it.
2. Use get_map_data to locate the switch and target. Path to the tile directly below the switch. If nav_to errors, write run_code path chunks of at most 8 moves.
3. Face UP (one UP press while blocked by the statue turns you) and press A. Confirm the dialog appeared. If no dialog appears, try another adjacent side once, then stop and report.
4. After toggling, walk toward the target. If you are blocked by a gate on the route, decide whether to toggle again or take an alternate corridor. Before toggling again, consider whether the toggle would re-close a gate you need behind you.
5. Wild encounters: in one press_buttons call send ['DOWN','RIGHT','A'] to select RUN, then ['A'] to dismiss. Then resume from your CURRENT coordinates without re-planning the whole route.
6. Never repeat an identical failing action more than twice.
