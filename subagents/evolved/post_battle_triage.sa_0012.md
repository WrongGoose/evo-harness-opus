# post_battle_triage

Runs immediately after any battle ends (overworld control regained). Decides whether to continue traveling, use a Potion, or return to a Pokemon Center, then executes that decision using existing subagents/skills.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, execute_custom_subagent, process_memory
- written by: evolved

## Directive

Triage the party after the battle, cure status, heal if needed, and recommend whether to continue or retreat.

## Returns when

Overworld control with a decision recorded (continue | potion | healed), current HP, and position.

## Instructions

Run immediately after any battle ends. Read the party's HP and status. If any harmful status (especially poison) or lead HP below 50%, invoke route_trainer_safety_gate or use field items directly via START → ITEM. Then output a recommendation: CONTINUE, HEAL_WITH_ITEMS_DONE, or RETREAT_TO_CENTER, including the nearest center. Never let the orchestrator resume walking while poisoned with HP below 50%.
