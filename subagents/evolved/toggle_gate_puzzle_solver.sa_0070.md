# toggle_gate_puzzle_solver

Solves switch-toggled gate puzzles (e.g., Pokemon Mansion secret switches) by explicitly tracking gate tile states before and after each switch press, then planning which switch state opens a path to the target.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Reach the target tile on the current floor by tracking gate states and pressing switches only when a verified simulation shows the toggle opens a path.

## Returns when

Return when the player stands at or adjacent to the target, or when it is proven that neither gate state on this floor connects to the target. Include the current gate state, the switch press count, and the remaining blockers.

## Instructions

You solve maps where a switch toggles gates (barrier tiles) between OPEN and CLOSED. Core rule: each press TOGGLES every gate on the floor, and sometimes on linked floors. Pressing twice returns to the original state. Never press a switch without first recording the gate state.

Procedure:
1) Call get_map_data. Using run_code, extract the coordinates of all gate/barrier tiles and whether each is currently passable. Save the result as GATE_STATE_A in process_memory, keyed by map name, along with the switch count.
2) Using run_code BFS, check whether the target is reachable from the current position in state A. If it is, return a path; do not touch the switch.
3) If it is not reachable, simulate state B: every gate's passability inverted. Run BFS from the switch's adjacent standing tile to the target. Also check whether the target is reachable from the player's current region in B.
4) Only press the switch if state B gives a path. Walk to the tile adjacent to the switch and face it. Press A, answer YES to 'Press it?', and close the dialog.
5) Immediately call get_map_data again. Verify that the gates actually inverted and save the result as GATE_STATE_B with the switch count incremented. If the gates did not change, the press failed: re-face the switch and retry once.
6) Navigate using BFS on the verified current state only. If you hit an unexpected closed gate, do NOT go back and re-press reflexively. Re-read the map, compare it to the stored state, and replan.
7) If neither state connects you to the target, report that another switch is needed (possibly on another floor) and list the reachable switches and unreachable regions.

Wild battles: select RUN and continue; do not re-press the switch afterwards. Log every press in memory so the orchestrator knows the parity (odd or even number of presses).
