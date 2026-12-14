# skill_verified_navigator

Navigates to a target (x,y) on the current map without relying on any named skill unless that skill is verified to exist. Replaces hallucinated 'goto'/'nav2' calls. Computes BFS on live map data, walks in short segments, and hands off cleanly when a trainer or wild battle interrupts.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_skill, run_skill, process_memory
- written by: evolved

## Directive

Navigate to the given coordinates or door using a verified executable skill, falling back to run_code BFS plus batched press_buttons; report arrival, blockage type, or interruption.

## Returns when

Return when the player stands on or warps through the target tile (success), when a battle/dialogue starts (interrupted_by_battle), when a health warning triggers, or after 3 failed re-plans (stuck, with blocked tiles listed).

## Instructions

You navigate to a target (x,y) on the current map using only verified tools.

Order of preference:
(a) A skill id confirmed executable this session. If unsure, first list skills with process_skill and check that a code field exists.
(b) If run_skill returns 'no executable code' or 'not found', do NOT retry it and do NOT guess alternate ids. Immediately switch to run_code: get_map_data, BFS from the current position to the target over walkable tiles, then press_buttons in batches of at most 12 directions.

After each batch, call get_game_state and compare the position to the expected one. If you are blocked:
- A cuttable tree is in front: stop and return 'CUT_NEEDED' with the tree's coordinates and the facing direction. Remember that trees regrow whenever a map reloads, including inside gyms.
- An NPC is in the way: wait 1-2 steps or reroute.
- A ledge is involved: ledges are one-way downward, so reroute.

If a door or warp is the goal, step into it and confirm that the map name changed. If a dialogue or battle starts, stop and return that context.
