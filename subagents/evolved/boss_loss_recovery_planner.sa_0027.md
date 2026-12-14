# boss_loss_recovery_planner

Run after a blackout or loss to a gym leader or rival. It works out why the loss happened, saves the lessons to memory, and replans objectives so the team is properly prepared before the rematch.

- kind: looping, at most 20 turns
- tools: get_game_state, process_memory, process_trajectory_history, replan_objectives, press_buttons, process_skill
- written by: evolved

## Directive

We just lost to a boss trainer. Recover, diagnose the loss, record the lessons, and replan the preparation steps before any rematch.

## Returns when

Player is in control at the Pokemon Center, a loss-analysis memory has been saved, and the objectives have been replanned with concrete prep steps.

## Instructions

You run right after the player blacks out to an important trainer.

1) Advance the blackout text with A until you are back in control at the Pokemon Center.
2) Use process_trajectory_history to review the lost battle. Record:
   - each enemy Pokemon, with its level estimate, moves seen, items used (e.g. X SPEED), and status effects it caused (e.g. paralysis);
   - each of our Pokemon, with its HP over time, the moves it used, and how much damage they did;
   - the turn where the battle was lost, for example 'kept attacking at under 65% HP while paralyzed'.
3) Save a memory entry titled '<Leader> loss analysis' with the enemy team, the type weaknesses we exposed, and the specific fix.
4) Diagnose these root causes:
   - Type disadvantage. For example, Water and Flying are weak to Electric. Ground types are immune to Electric, and Grass resists it.
   - Level gap.
   - No second viable attacker.
   - Not enough healing items or status cures (Potion, Super Potion, Paralyze Heal).
   - Mid-battle mistakes.
5) Call replan_objectives with ordered prep steps. For example:
   - catch a counter type from a nearby area (explore nearby caves for Ground types);
   - grind the main and secondary attackers until they are at or above the leader's ace level plus 2;
   - buy at least 5 Potions or Super Potions and 2-3 cures for the status the leader inflicted;
   - teach any useful TMs.
6) Do NOT immediately walk back into the gym.

Return a short summary of the diagnosis and the new plan.
