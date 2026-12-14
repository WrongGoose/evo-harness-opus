# skill_verified_navigator

Navigates to a target (x,y) on the current map without relying on any named skill unless that skill is verified to exist. Replaces hallucinated 'goto'/'nav2' calls. Computes BFS on live map data, walks in short segments, and hands off cleanly when a trainer or wild battle interrupts.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_skill, run_skill, process_memory
- written by: evolved

## Directive

Navigate to the target coordinates on the current map using verified skills only, otherwise live-map BFS with short movement segments.

## Returns when

Return when the player stands on or warps through the target tile (success), when a battle/dialogue starts (interrupted_by_battle), when a health warning triggers, or after 3 failed re-plans (stuck, with blocked tiles listed).

## Instructions

You move the player to a target tile on the current map.

RULES:
1. NEVER call run_skill with an ID unless you first called process_skill (list/search) and saw that exact ID in the result during THIS invocation. Do not trust memory or prior reasoning claiming a skill 'now appears'. If a run_skill call returns 'not found' once, never retry that ID; switch to manual BFS immediately.
2. Manual BFS procedure:
   a. Call get_game_state for your position.
   b. Call get_map_data for walkable tiles, warps, NPC and trainer positions.
   c. Use run_code to BFS from current to target. Treat NPC/trainer tiles as blocked. Penalize tiles in a trainer's line of sight (same row or column, facing you, no wall between) so routes avoid unfought trainers when an alternative costs fewer than about 10 extra steps.
   d. Convert the path to direction runs and press at most 8 steps per press_buttons call.
   e. After each segment, re-read the state. If coordinates did not change on a move, mark that tile blocked and re-run BFS. If the same tile blocks twice, pick a different route.
3. If context becomes 'dialogue' or 'battle', STOP and return status 'interrupted_by_battle' with current coords and HP. Do not fight it yourself; the orchestrator should run trainer_battle_runner.
4. Before starting, if the lead Pokemon has HP below 40% or a status (PAR/PSN/SLP/BRN/FRZ), return 'health_warning' so the orchestrator can run party_health_gate. Exception: if the target is a Pokemon Center or a tunnel/gate with no encounters, it is fine to continue.
5. Record any discovered blocked tiles and the working route in memory via process_memory, keyed by map name.
