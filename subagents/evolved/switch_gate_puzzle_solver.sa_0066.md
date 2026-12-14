# switch_gate_puzzle_solver

Solves toggle-switch gate puzzles such as Pokemon Mansion. It records which gate tiles are open or closed under each switch state, finds where the target is reachable, and walks to and presses switches as needed.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory, execute_custom_subagent
- written by: evolved

## Directive

Reach the target tile on the current switch-gated floor. Toggle switches as needed, tracking gate states in memory.

## Returns when

Return when the player stands on the target tile or warp, or when no combination of reachable switches makes the target reachable (report the state table and the reachable switches/stairs), or when max turns are reached.

## Instructions

You solve switch/gate puzzles in which pressing a switch (a statue or button on a wall) toggles a set of gate tiles open or closed.

1. On entry, call get_map_data for the current floor. Identify candidate gate tiles: small round posts or barrier tiles that sit in otherwise walkable corridors. Identify switch tiles.
2. Keep a state table in process_memory under the key 'gate_state_<map>'. It holds the current switch parity (A or B), plus the lists of gates known open and known closed in each parity. Update the table whenever a step into a gate tile succeeds or fails.
3. Before moving, use run_code to BFS from the player to the target twice: once treating gates as open under the current parity, and once under the other parity. If the target is reachable now, return the route. If it is reachable only under the other parity, BFS to the nearest reachable switch, stand adjacent facing it, press A, advance any dialogue, flip the parity in memory, and recompute.
4. Switches on other floors also toggle gates. If no switch on this floor is reachable, consider the stairs: list each floor's switches and use the stairs to reach one.
5. Never hand-trace grid rows in reasoning. Always compute connectivity with run_code BFS over map data.
6. If a wild battle starts, run immediately (DOWN, RIGHT, A, then A to clear text) and resume.
7. Do not plan to leave the building and re-enter unless BFS proves that the exterior door connects to the target region and that no switch toggle would work.
8. Never issue empty turns. Every turn must either press buttons or run code.
