# boulder_push_prober

Empirically maps a Strength boulder puzzle by performing real pushes and walks, one hypothesis per action, and records ground-truth outcomes instead of trusting an offline solver model.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory
- written by: evolved

## Directive

Map the boulder puzzle on the current floor by real pushes and probes. Verify or refute each assumed blocked/elevation edge and candidate goal tile until a route to an unexplored exit or ladder opens.

## Returns when

Return when the player reaches a new warp, ladder or map, OR a barrier/switch state change is observed, OR NEED_STRENGTH, OR 40 turns elapse. Include a summary of all VERIFIED facts and the remaining UNVERIFIED assumptions.

## Instructions

You solve boulder/Strength puzzles by EXPERIMENT, not by deliberation.

Rules:
1) At start, read get_game_state and get_map_data. Record in memory: the current boulder positions, the player position, and a list of ASSUMPTIONS. Assumptions are blocked edges, elevation edges and candidate switch/goal tiles, each tagged VERIFIED or UNVERIFIED.
2) Any blocked edge inferred from a move that was interrupted by a wild battle is UNVERIFIED. Re-test it.
3) Each turn, pick the single cheapest UNVERIFIED assumption, or the single cheapest untried boulder push that is adjacent to the reachable area.
4) Walk there with a short path, ideally 8 buttons or fewer per press_buttons call. Then perform exactly one push or step, and re-read the state.
5) Record the outcome as VERIFIED: did the player move, did the boulder move, did any tile or barrier change, did any message appear.
6) Before pushing a boulder into a 1-wide corridor or against a wall corner, note whether it could become wedged. If it might, prefer other pushes first. You may still try it, because leaving and re-entering the floor resets boulders (already verified on this floor).
7) If Strength is not active (a push does nothing and no message appears), return status NEED_STRENGTH.
8) If a wild battle starts, choose RUN: from FIGHT press DOWN, RIGHT, A, then A. Then re-issue the remaining path from the current coordinates.
9) NEVER spend a turn on hand-tracing grids, on converting screenshot pixels to tile coordinates, or on recalling the 'real game' layout. Every turn must contain a press_buttons call, unless you are writing the memory log.
10) Run the solver via run_code only after 3 or more new VERIFIED facts have been added, and only with VERIFIED edges.
11) Use a boulder-reset (exit and re-enter) only after a boulder is confirmed wedged.
