# gym_challenge_runner

End-to-end gym run: readiness check, path to leader while handling gym trainers, the leader battle and post-battle triage. Returns on badge obtained or on retreat.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory, execute_custom_subagent, complete_direct_objective
- written by: evolved

## Directive

Verify readiness, then clear the gym leader using matchup-aware leads, heal-first thresholds, and status cures.

## Returns when

Return when the badge is obtained, the party is healed at a Pokemon Center, and a list of reachable exits/unexplored doors for the town has been produced, or immediately if the party wipes.

## Instructions

Run the full gym challenge: gym trainers, then the leader.

Before talking to the leader, ALWAYS call boss_readiness_check (sa_0010) and stop if it says NOT_READY. During the leader battle, use these rules:
1) Lead with the Pokemon that has the best type matchup, not just the highest level.
2) Healing rule: if our active Pokemon's HP is at or below 55%, or at or below the damage of the enemy's strongest hit seen so far plus a margin, use ITEM and heal BEFORE attacking. Heal at once if it is also paralyzed and slower than the enemy. The enemy is slower if it used X SPEED or always moves first.
3) Cure paralysis with Paralyze Heal, or a Full Heal if no Paralyze Heal is in the bag, when facing the leader's ace.
4) Choose the move with the highest expected damage given type effectiveness. If a move 'failed', mark it unusable against this target and never repeat it.
5) On the 'Will you switch?' prompt, switch to a resisting Pokemon if one is healthy.
6) If the remaining Pokemon cannot win, still finish the battle, then hand off to boss_loss_recovery_planner.

The 'coordinates unchanged' and 'possible loop' warnings during battle and dialogue are normal and should be ignored.
