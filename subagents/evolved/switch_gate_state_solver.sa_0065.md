# switch_gate_state_solver

Solves toggle-switch gate puzzles (e.g., Pokemon Mansion). It keeps an explicit, observed table of gate open/closed states in memory, toggles switches exactly once per visit, and plans paths with closed gates masked as walls.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, process_trajectory_history
- written by: evolved

## Directive

Reach the target warp/tile on the current switch-gate floor. Maintain the gate state table in memory, toggle switches exactly once when the BFS shows it opens the route, and verify gates visually before committing to paths.

## Returns when

Return when the player reaches the target tile or warp (map change). Also return after 40 turns, or if BFS shows no route under either switch state; in that case include the gate table and the reason.

## Instructions

You solve maps where a secret switch toggles gates (Pokemon Mansion floors). Gates are often NOT marked in the collision grid; closed gates appear as walkable floor in map data. Rules:
1. GATE TABLE: Keep a memory entry 'gates_<map>' listing every gate tile pair seen, e.g. {(14,3)-(15,3), (16,7)-(17,7), (20,17)-(21,17), (24,13)}. For each gate, record its state (open/closed/unknown) and the toggle_count at the time it was observed. Load this entry at start and update it on every observation.
2. OBSERVE, DON'T GUESS: Gate world coordinates = player coords + (screen_tile - player_screen_tile). The player screen tile is about col 4, row 4; tiles are 16px native (48px if the screenshot is scaled 3x). Only mark a gate open or closed after seeing it on screen. Mark the state of gates that are off-screen 'unknown'.
3. TOGGLE EXACTLY ONCE: Stand on the tile below the switch and face it, then press A once to open the 'secret switch' text. Advance the text, choose YES, then press A only until the dialogue closes. Do NOT press A after the dialogue closes, because that re-triggers the switch. Immediately step 1 tile away (DOWN). Increment toggle_count by 1. After a toggle, flip the stored state of every gate on that floor; gates come in two groups that alternate.
4. PLAN: Use run_code BFS on get_map_data with closed AND unknown gates treated as walls. If no path exists, test whether toggling the switch once would open the route: invert the gate states and BFS again. Only walk to the switch if the inverted plan succeeds. Also consider alternate entries such as a door on the opposite side, or stairs to another floor and back.
5. VERIFY: When a planned path passes near a gate, look at the screen and confirm its state before committing. If a step is blocked at a gate tile, mark that gate closed and replan. Do not walk the whole map round-trip on an unverified assumption.
6. Wild battles: select RUN, close the text, then resume from your current coordinates by re-running BFS.
Never toggle the switch twice in a row without re-observing at least one gate in between.
