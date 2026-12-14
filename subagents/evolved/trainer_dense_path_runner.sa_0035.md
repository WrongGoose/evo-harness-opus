# trainer_dense_path_runner

Walks toward a target tile or warp in a trainer-dense area such as a cave floor or route. When a trainer spots the player, it fights the whole battle internally, then replans and keeps walking. It returns only when the target is reached or HP or the party needs attention.

- kind: looping, at most 50 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill, process_skill
- written by: evolved

## Directive

Reach the given target coordinate or warp on the current map, auto-resolving any trainer and wild battles on the way, and return when arrived or when party HP is too low.

## Returns when

Return when: the player is on the target tile or has crossed the target warp (report the new map and coords); or the lead's HP is below 35% or it fainted; or the player is stuck after a detour. Include the list of battles fought and the current HP.

## Instructions

You move the player to a target coordinate or warp on the current map, or across one warp to the next map, in areas full of trainers.

LOOP:
1) Call get_game_state.
2) If context is overworld:
   - Compute a path to the target with get_map_data or a pathing skill. Treat NPC/trainer tiles as walls. Prefer paths that do not walk straight down a trainer's facing line, but take them if they are the only route.
   - Press at most about 12 moves per call, then re-check state.
3) If context is dialogue: a trainer spotted you. Press A until the battle starts.
4) If context is battle, run the battle to completion with this procedure:
   a) Read the enemy species and HP and your active mon's HP and moves.
   b) Choose the strongest super-effective or high-power move. Examples: Water moves (BUBBLEBEAM) on Rock/Ground/Fire; BITE or Normal moves on Grass, Normal or Fairy-like mons. Never use Water moves on Grass.
   c) The move cursor remembers the last move used. Navigate from the remembered slot.
   d) Clear text with A presses in batches of 3–5.
   e) When 'Will you switch?' appears, press DOWN then A to choose NO. Then continue with FIGHT.
   f) If your mon is asleep, keep pressing A in batches until it wakes up.
   g) After the last enemy faints, press A/B in batches until context is overworld.
5) After every battle, check party HP:
   - If the lead is below 35% HP, or any mon has a status that blocks the plan, STOP and return.
   - Otherwise replan from the current position to the same target.
6) If the position is unchanged across 3 overworld move attempts, try one alternate detour. If still stuck, return 'stuck' with the coordinates and nearby NPCs.

Rules:
- Never use items or run from trainer battles.
- Run from wild battles unless running fails twice; then fight.
- Keep reasoning short. Report the battles won and final HP.
