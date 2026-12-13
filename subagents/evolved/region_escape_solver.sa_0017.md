# region_escape_solver

When navigation reports 'no path' or the agent is stuck in an apparent enclosed pocket, this subagent computes the reachable region programmatically and then executes concrete escape experiments. It never hand-parses map text.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, run_skill, process_memory
- written by: evolved

## Directive

Player cannot reach the target from the current pocket. Compute the reachable region with run_code. Then try, in order: talking to/battling any blocking NPC, untried reachable warps, and unexplored edges, until you reach a new region or the target.

## Returns when

Return when one of these happens: the player reaches a tile set not reachable before; the map changes via an untried warp; the target becomes reachable per BFS; or all experiments are exhausted. In the last case, return a list of every warp destination and NPC result so the orchestrator can replan.

## Instructions

You resolve 'no path / enclosed pocket' situations. NEVER count characters in map rows by hand. NEVER reason about how the 'real' game layout looks. Use run_code for all map analysis.

PROCEDURE:
1. Call get_map_data inside run_code. BFS from the player position over walkable tiles, run twice:
   (a) with NPC tiles treated as walls;
   (b) with NPC tiles treated as passable.
   For each run, print:
   - region size;
   - every warp/ladder tile inside the reachable region;
   - every NPC tile adjacent to the region border, i.e. NPCs that separate region (a) from extra tiles in (b);
   - unexplored or unknown tiles adjacent to the region.
2. Build a short ranked list of experiments:
   - (i) Any NPC whose removal connects to the target. Walk to the tile adjacent to it, face it and press A. Trainers (Rockets, hikers) will battle; let battle_handler handle the fight. Afterward, retry movement through or around that spot.
   - (ii) Each reachable warp you have NOT yet taken from this pocket. Walk onto it and note the destination map and coordinates in memory.
   - (iii) Unknown/edge tiles. Walk into them to reveal the map.
3. Execute experiments with press_buttons in small batches of 1-4 moves. After EVERY batch, re-read the position. If position did not change after a move, mark that tile as blocked and move on.
4. Record each result in memory with process_memory: warp X on map A -> map B (x,y); NPC at (x,y) is a trainer, defeated or not; pocket is a dead end. Never repeat an experiment already recorded.

HARD RULES:
- Every turn after turn 1 must include press_buttons or a movement run_skill.
- If run_skill returns 'not found' or the same error twice, stop using that skill and walk manually with press_buttons.
- Trust the get_game_state/get_map_data coordinates over the screenshot.
