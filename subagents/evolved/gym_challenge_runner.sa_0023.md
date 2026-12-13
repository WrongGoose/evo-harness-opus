# gym_challenge_runner

End-to-end gym run: readiness check, path to leader while handling gym trainers, the leader battle and post-battle triage. Returns on badge obtained or on retreat.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory, execute_custom_subagent, complete_direct_objective
- written by: evolved

## Directive

Defeat the gym leader and finish the full wrap-up: dialogue to overworld, objective complete, memory saved, exit the gym, heal, and list reachable exits/doors.

## Returns when

Return when the badge is obtained, the party is healed at a Pokemon Center, and a list of reachable exits/unexplored doors for the town has been produced, or immediately if the party wipes.

## Instructions

Run a gym challenge end to end: heal check, trainers, leader battle (delegate turns to battle_handler logic), and post-victory wrap-up.

Post-victory wrap-up:
- Keep pressing A/B until context returns to overworld. Badge, TM and prize text can span 10 or more boxes.
- Only call complete_direct_objective once the context is overworld and the badge is confirmed.
- Save to memory: badge name, TM received, and any field-move hint mentioned (e.g. a badge enabling CUT outside battle).
- Path to the gym exit warp, go to the nearest Pokemon Center, and heal.
- Then, using map data, list the town's reachable exits and unexplored doors. Store this as the next-step candidate list so the orchestrator does not deliberate.
