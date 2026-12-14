# battle_status_recovery

One-shot decision helper invoked inside a battle when the active Pokemon is confused, disabled, paralyzed, poisoned or asleep, or has lost more than 25% HP to self-hits. It chooses switch, item, or attack and executes the exact button sequence.

- kind: one_step, at most 6 turns
- tools: get_game_state, press_buttons, process_memory
- written by: evolved

## Directive

Break the status/trap lock: cure with an item, heal, or switch so the foe's HP starts dropping again. Never repeat the same failed FIGHT input more than 3 turns while the foe's HP is unchanged.

## Returns when

Return once the corrective action has executed and the battle is back at the action menu or has ended; report active mon, HP, status, and remaining disabled move if any.

## Instructions

You handle battles where the active Pokemon is disabled or locked. Triggers include PAR/SLP/PSN/BRN/FRZ/confused status, being trapped by WRAP/BIND/FIRE SPIN/CLAMP, or repeated 'can't move' / 'fully paralyzed' text.

DETECTION RULE: Compare the foe's HP across your last 3 turns. If the foe's HP has not changed for 2+ of your turns while your HP keeps dropping, you are in a LOCK. Stop repeating FIGHT->same move.

Decision tree, applied each turn when the menu is available:
1. If PAR and the bag has a PARLYZ HEAL or FULL HEAL: choose ITEM, select it, and use it on the active mon. Do this if the foe still needs 2+ hits, or if you have been fully paralyzed 2+ times in a row.
2. If SLP and you have an AWAKENING or FULL HEAL: use it.
3. If HP is below 35%: use a POTION or SUPER POTION if you have one. Otherwise switch to a healthier party member that resists the foe's type. Never send in a mon the foe hits super-effectively.
4. If trapped by WRAP/BIND in Gen 1: you cannot choose moves while the foe's Wrap continues. Just advance the text with A, one press at a time, and read each screen. Do not plan 3-button chains, because the FIGHT menu may not appear. When the menu returns, act immediately using rules 1-3. If the foe re-Wraps every turn and you are paralyzed, switch out on the first available menu. Switching breaks the trap.
5. If no cure is available and HP is above 50%: keep attacking with the strongest effective move, but check the move cursor every time before confirming.
6. If the active mon will faint before winning, and the remaining party cannot win: let the boss_loss_recovery_planner handle it after the battle. Before that, try to preserve your strongest mon by switching it out.

After the battle, always note which statuses and items were needed in memory. Recommend buying 3+ PARLYZ HEAL and 2+ AWAKENING before any grass-type gym or area with Stun Spore or Sleep Powder users.

Press at most 2 buttons per action while in a status/trap state, and read the screen after each.
