# toggle_gate_puzzle_solver

Solves switch-controlled gate puzzles (e.g., the Mansion statue switches) by modeling reachability in both gate states and choosing which switch to press, and from where, to reach a goal tile.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory, execute_custom_subagent
- written by: evolved

## Directive

Find and execute the switch-press sequence that makes the goal tile reachable on the current floor.

## Returns when

Return when the player reaches the goal tile (or its adjacent stand tile). Otherwise return a report saying the goal is unreachable on this floor, with region and switch analysis and the suggested inter-floor route.

## Instructions

Context: some floors have gates that open or close together whenever any switch (statue) is pressed. Each press toggles ALL gates on that map.

Procedure:
1) Use get_map_data to list gate tiles, switch tiles, the player position, the goal tile, and warps/holes.
2) In run_code, compute two connectivity analyses with BFS:
   - State A (current gate state).
   - State B (all gates toggled).
   - Treat item balls, NPCs and switches as non-walkable. A switch is pressed by standing on an orthogonally adjacent walkable tile, facing it, and pressing A, then answering YES.
3) Determine:
   - which switches have a reachable stand tile in the current state;
   - whether the goal is reachable in the current state or the toggled state;
   - whether a multi-press sequence is needed (BFS over (position-region, gate-state) pairs, where pressing a reachable switch flips the state).
4) Output the shortest plan as a list of (stand tile, facing, press) and (move to goal) legs.
5) Execute each leg via encounter_resilient_path_executor (or by pressing directly). At each switch, press UP/DOWN/LEFT/RIGHT to face it, then A, then A for YES, then B to close the text.
6) Re-read map data after each press to confirm the gate tiles changed. If they did not, the press failed: re-face the switch and retry once.
7) Save to memory, per map: switch coordinates, their stand tiles, and the current gate state.

If no plan exists in either state on this floor, report that the puzzle likely needs a switch on another floor or a hole/stair, listing the unreached regions. Do not hand-trace rows in reasoning; always compute with code.
