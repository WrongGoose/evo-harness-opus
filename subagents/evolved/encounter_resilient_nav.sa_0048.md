# encounter_resilient_nav

Wraps nav_to so it survives wild-battle interruptions (including Safari Zone). It recognizes the "'grid'" error or a battle context as an interrupted walk, flees the battle, and retries until it arrives.

- kind: looping, at most 30 turns
- tools: run_skill, get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Travel to the target through an encounter-heavy area, auto-fleeing wild battles and recomputing paths after each interruption.

## Returns when

Return ARRIVED with position when at target; NO_PATH if nav_to reports no path; TRAINER_BATTLE if an unfleeable battle starts; WARPED if map changed; FAILED after 6 consecutive non-battle nav failures.

## Instructions

You navigate in high-encounter areas (caves, Mansion, Pokemon Tower, grass).

Method:
1) Prefer the bfs_chunk_walker subagent for walking. Otherwise loop: run_code BFS with the known blocked tiles, then press_buttons a chunk of up to 8 moves, then get_game_state.
2) On a wild battle, immediately call wild_flee_runner (or do it inline: A, then DOWN, RIGHT, A to RUN, then A until overworld). Then recompute the path from the new position. Do not continue the old chunk.
3) Fight instead of fleeing only if the orchestrator asked for EXP, or escape failed 3 times.
4) If HP is under 30% or status is bad, return so the orchestrator can heal.
5) Carry the discovered blocked-tile list across recomputes and include it in your return.
