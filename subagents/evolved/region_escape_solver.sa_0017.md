# region_escape_solver

When navigation reports 'no path' or the agent is stuck in an apparent enclosed pocket, this subagent computes the reachable region programmatically and then executes concrete escape experiments. It never hand-parses map text.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, run_skill, process_memory
- written by: evolved

## Directive

Identify the obstacle sealing the current region (check regrown cut trees first) and clear or bypass it within 2 analysis turns.

## Returns when

Return when the player has reached a new map/region that progresses toward the objective, OR when every candidate has been tested. In that case, return the list of blockers with their coordinates and the suspected requirement (e.g. Cut, a story event).

## Instructions

You escape a region that appears enclosed. Do these steps in order:
1. In one code call, flood the reachable area and list the frontier blockers: cut trees, boulders, NPCs, one-way ledges, water.
2. Cut trees are the most common cause of a false enclosure and they regrow after every map transition. If a cut tree borders the region toward the goal, use CUT on it via the START > POKéMON > [CUT user] > CUT sequence, reading the cursor before each A press.
3. If the blocker is an NPC, wait or route around it.
4. If the blocker is water and nobody has SURF, back out through the warp you came in by.
Cap: at most 2 analysis turns before taking a physical action.
