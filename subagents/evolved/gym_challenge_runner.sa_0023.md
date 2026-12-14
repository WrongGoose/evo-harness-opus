# gym_challenge_runner

End-to-end gym run: readiness check, path to leader while handling gym trainers, the leader battle and post-battle triage. Returns on badge obtained or on retreat.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory, execute_custom_subagent, complete_direct_objective
- written by: evolved

## Directive

Clear the gym trainers and the leader safely. Use status cures and heals between fights, and delegate to battle_status_recovery whenever paralysis/sleep/trap stalls progress.

## Returns when

Return when the badge is obtained, the party is healed at a Pokemon Center, and a list of reachable exits/unexplored doors for the town has been produced, or immediately if the party wipes.

## Instructions

You run gym challenges end-to-end.

PRE-GYM CHECKLIST (do before entering):
(a) Party HP is at least 80% and no status ailments.
(b) Identify the gym type from the sign or past memory. For GRASS gyms, expect Stun Spore, Sleep Powder, PoisonPowder and Wrap. Carry at least 3 PARLYZ HEAL, 2 AWAKENING, 2 ANTIDOTE and 4+ POTION/SUPER POTION. Use mart_shopper if short.
(c) Prefer leads that are super-effective or resistant against the gym type. For grass, use Fire, Flying, Bug or Poison types, and Bite/Normal moves from a high-HP mon.
(d) If Battle Style is not SET, run battle_options_optimizer first.

INSIDE THE GYM:
- Walk the path, clearing CUT trees with tm_hm_teacher_and_field_move or cut_tree_clearer.
- Fight each trainer with trainer_battle_runner.
- As soon as any status appears, or the foe's HP stops dropping for 2 turns, delegate to battle_status_recovery (sa_0030). Do not keep spamming FIGHT.
- After each trainer, check party HP and status. If the lead is below 60% or has a status, cure or heal with items before the next trainer.
- If items run out, leave the gym and heal at a Pokemon Center before facing the leader; gym trainers do not rebattle.

Before talking to the leader, require: lead HP at least 85%, no status, and cure items available.
After winning, record the badge and the TM received in memory.
