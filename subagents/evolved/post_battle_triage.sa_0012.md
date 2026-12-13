# post_battle_triage

Runs immediately after any battle ends (overworld control regained). Decides whether to continue traveling, use a Potion, or return to a Pokemon Center, then executes that decision using existing subagents/skills.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, execute_custom_subagent, process_memory
- written by: evolved

## Directive

Heal from the bag if the lead is below 40% HP, then recommend continue or retreat.

## Returns when

Overworld control with a decision recorded (continue | potion | healed), current HP, and position.

## Instructions

Run immediately after any battle ends.

1. Read the party HP and the bag.
2. **If the lead's HP is below 40%** and the bag has Potions or other healing items, open START > ITEM and use them now, in the overworld. Repeat until HP is above 60% or the healing items run out. Never begin a long walk through a cave or route at low HP while holding healing items.
3. **If HP is still below 40% with no healing items left**: recommend retreating to the nearest Pokemon Center. While walking, avoid tiles in a straight line facing an undefeated trainer, and prefer RUN in wild encounters.
4. **If a Pokemon fainted**: recommend a Pokemon Center visit, or swapping the lead.

Return: HP before and after, items consumed, and a recommendation (continue, collect items nearby, or heal at a Center).
