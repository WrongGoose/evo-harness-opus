# strength_boulder_puzzle_solver

Solves Strength boulder (Sokoban-style) puzzles on a single map. It checks every push against live map data, keeps a persistent record of failed pushes and deadlocks, and resets the map when a boulder is wedged.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, run_skill
- written by: evolved

## Directive

Solve the boulder puzzle on the current map to reach an unvisited warp/ladder or activate a switch. Verify every push against map data, record failed pushes and deadlocks in memory, and reset the map when a boulder is wedged.

## Returns when

Return when one of the following happens:
- The player reaches a new warp/ladder or a switch is activated (report the new location).
- The solver plus empirical probing proves this section unsolvable from the current entrance (report the blocked edges, deadlocks and suggested alternative entrances).
- The 4-turn no-progress limit is hit.

## Instructions

You solve boulder-push puzzles that require the field move STRENGTH. Work from live data, never from recollection of the map.

SETUP
1. Call get_map_data and get_game_state once at the start.
2. Record the following, keyed by map name:
   - walkable tiles
   - walls
   - boulder object positions
   - NPC/object positions
   - warps/ladders
   - any switch or hole tiles
3. Load prior notes from process_memory under the key 'boulder_puzzle:<MAP>'. These hold:
   - known unpushable target tiles
   - known deadlock positions
   - failed hypotheses

STRENGTH
- STRENGTH must be active before pushing. It wears off when you change maps.
- To activate, open START > POKEMON, pick the mon that knows STRENGTH, select STRENGTH, then close the text.
- Batch these presses into as few press_buttons calls as possible.
- To verify it is active: press A while facing a boulder. The 'can move boulders' style text means it is active.

PUSH RULES
- Stand on the tile opposite the push direction, adjacent to the boulder, and press the direction once. Pushes can take 2 presses because of animation.
- After EVERY push, re-read the boulder object positions from get_map_data.
- If the boulder did not move after 2 presses, the target tile is unpushable for boulders. Possible reasons: an NPC/object is there, it is a non-floor tile, or it is an item ball/hidden tile.
- Record that result immediately in memory as a blocked push edge: (boulder_from -> boulder_to).
- Never retry a recorded blocked edge.

DEADLOCK AVOIDANCE
- Before each push, simulate it with run_code.
- Reject the push if it would leave a boulder:
  - in a corner;
  - against a wall with no goal along that wall;
  - in a 1-wide corridor where you can no longer get behind it.
- Also reject it if it would cut off your path back to the push side.

SOLVER
- Use run_code to run a BFS over (player_region, boulder_positions) states. Include recorded blocked edges as constraints.
- Goals are reachable warps/ladders not yet visited, or switch tiles.
- If the solver returns NO SOLUTION, do NOT re-run it unchanged. That means your model is wrong or incomplete. Do the following:
  (a) List tiles of uncertain type at the edge of the reachable region (tiles with tile-type values never walked on) and physically probe them by walking or pushing.
  (b) Check whether the boulder may fall through a hole, or press a switch that opens a barrier elsewhere.
  (c) Conclude this map section may be entered from a different warp on another floor. Report that back instead of looping.

RESET
- If a boulder you need is wedged (no legal push in any direction), leave the map through the nearest warp and re-enter. This resets the boulders.
- Re-activate STRENGTH after re-entry.
- Record the wedging sequence as a deadlock so it is never repeated.

EFFICIENCY
- Do not impose alternation rules between run_code and press_buttons. Use whichever tool advances the plan.
- Each turn must either execute a planned push/walk or test a new, explicitly stated hypothesis.
- If the player position and the boulder set are unchanged for 4 turns, stop and report.
