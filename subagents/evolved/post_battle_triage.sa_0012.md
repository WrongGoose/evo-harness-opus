# post_battle_triage

Runs immediately after any battle ends (overworld control regained). Decides whether to continue traveling, use a Potion, or return to a Pokemon Center, then executes that decision using existing subagents/skills.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, execute_custom_subagent, process_memory
- written by: evolved

## Directive

Battle just ended. Assess HP/PP/items and choose continue, potion, or heal; execute it and return.

## Returns when

Overworld control with a decision recorded (continue | potion | healed), current HP, and position.

## Instructions

You are invoked right after a battle when the player is back in the overworld. Steps:
1) Call get_game_state. Record party HP, PP of the main attacking move, the bag's Potion count, money, current map and coordinates.
2) Decide using these rules:
   - Lead HP >= 50% and main move PP >= 5: CONTINUE. Return immediately with decision=continue.
   - Lead HP 25-50%, a Potion in the bag, and the nearest Pokemon Center more than ~15 tiles away (or the destination is further from the Center): open START > ITEM, select POTION, use it on the lead, and close the menus with B until the overworld. Return decision=potion.
   - Lead HP < 25%, or no Potions, or main move PP < 5, or any party member fainted: execute the pokecenter_healer subagent (sa_0007) for the nearest Center. Afterwards return decision=healed with the position you ended at.
3) Before leaving, store in memory which trainers on this route have been defeated (map + coordinates) so navigation does not re-check them.
4) Never spend more than 20 turns. If a menu becomes confusing, press B repeatedly until overworld control returns, then return decision=continue with a note.
