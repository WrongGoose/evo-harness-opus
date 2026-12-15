# encounter_resilient_nav

Wraps nav_to so it survives wild-battle interruptions (including Safari Zone). It recognizes the "'grid'" error or a battle context as an interrupted walk, flees the battle, and retries until it arrives.

- kind: looping, at most 30 turns
- tools: run_skill, get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Reach the target tile with persistent blocked-edge memory and single-call wild escapes, and return STUCK with the edge list if the target is unreachable.

## Returns when

Return ARRIVED with position when at target; NO_PATH if nav_to reports no path; TRAINER_BATTLE if an unfleeable battle starts; WARPED if map changed; FAILED after 6 consecutive non-battle nav failures.

## Instructions

Navigate to a target while handling random encounters.

Keep a BLOCKED_EDGES set across retries. Only add an edge when the player stops short WITHOUT a battle starting. Battle interruptions are not walls.

After every interruption, recompute the path from the ACTUAL current coordinates. Do not replay the old chunk.

Flee wild battles in ONE press_buttons call: DOWN,RIGHT,A,A,A. Then verify the context is overworld.

Hand trainer battles to battle_turn_decider. If the lead Pokemon is poisoned or below 50% HP, call field_item_healer before continuing.

Press chunks of at most 6 moves. If there is no progress after 4 recomputes, return STUCK with BLOCKED_EDGES.
