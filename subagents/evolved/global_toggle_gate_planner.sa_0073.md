# global_toggle_gate_planner

Solves puzzles where one switch flips the open/closed state of many gates at once, possibly across several floors (e.g., Pokemon Mansion secret switches). It reads gate state from map collision data instead of guessing, plans the required toggle state for each route leg, and presses switches only when the state must change.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Get from the current position to the target (default: the dungeon exit or the next objective). Plan the gate states each leg requires, verify gate state via map data, and toggle switches only when needed.

## Returns when

Return when the player reaches the target map or tile. Also return if no reachable switch or alternative route can produce the needed gate state; in that case include the verified gate states and switch positions you logged.

## Instructions

You solve switch/gate puzzles where a single switch TOGGLES a shared gate state. Every press flips ALL linked gates, which may be on several floors. Pressing twice undoes the first press.

Rules:
1) NEVER infer gate state from the screenshot or from 'I think I pressed it'. Call get_map_data and read the collision/walkability of the known gate tiles (e.g., B1F (26,17),(27,17); 1F (20,17),(21,17)). Record in memory: floor, gate tiles, observed state (open/closed), and the step number.
2) Before pressing any switch, write down the full remaining route to the goal (e.g., the exit door) as legs. For each leg, list which gate tiles it crosses and whether each must be OPEN or CLOSED. Remember that a toggle opens some gates while closing others.
3) Press a switch only if the current observed state blocks the NEXT leg. Pick the reachable switch closest to the current position. Any switch that toggles the same flag works; you do not need to use a far one.
4) Press sequence: face the switch, then A. You should see 'A secret switch! Press it?', then A (YES), then A to close 'Who wouldn't?'. Then immediately re-read map data and confirm the gate tiles changed. If they did not change, the press did not register: press again ONCE and re-verify. Never press 'just in case'.
5) After passing a gate, re-check whether a later leg needs the opposite state. If it does, find the next switch on or reachable from your side BEFORE you walk into a dead end.
6) Consider alternatives that avoid toggling altogether: other staircases, holes that drop to lower floors, an Escape Rope or Dig (to leave the dungeon), or walking around a gate.
7) During travel, if a wild battle starts, select RUN, clear the text, and resume the current leg. Do not re-plan because of an encounter.
8) Log every press and every verified state change in process_memory so that you and the orchestrator never lose track.
