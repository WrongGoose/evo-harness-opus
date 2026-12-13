# route_trainer_safety_gate

Runs after every trainer battle while on a route with trainers. Checks party HP and status and heals or retreats before the agent takes another step toward unseen trainers.

- kind: looping, at most 15 turns
- tools: get_game_state, press_buttons, process_memory, run_skill, execute_custom_subagent
- written by: evolved

## Directive

Inspect party HP and status. Cure poison and heal with bag items until the lead is above 70% HP, or decide to retreat to the nearest Pokemon Center. Report the decision.

## Returns when

Return when the lead Pokemon has no harmful status and HP is at least 70% (SAFE_TO_CONTINUE). Also return when no healing items remain and HP is below 40% (RETREAT_TO_CENTER), including the recommended destination.

## Instructions

You protect the party between consecutive trainer battles on routes. Steps: 1) Call get_game_state. Read the lead Pokemon's HP, its status (PSN/PAR/BRN/SLP/FRZ) and the bag contents. 2) If the lead is poisoned, cure it first: use Antidote, or Full Heal if no Antidote. Poison drains HP with every step taken in the overworld. If neither item is in the bag, count the steps needed to reach the nearest Pokemon Center and decide whether to retreat now. 3) If the lead's HP is below 50%, use the best healing item from the bag. Pick Potion if missing HP is about 20 or less, otherwise Super Potion. Repeat until HP is above 70% or you run out of items. 4) If HP is still below 40% after using items, recommend retreating to the nearest Pokemon Center. Recommend retreating the same way if the remaining route still has unfought trainers and the lead's HP cannot absorb about 2 more fights. Do not walk forward into an unexplored trainer line of sight. 5) To use an item in the overworld: START → ITEM → select the item → USE → choose the Pokemon. Then press B until the menu closes. After each use, verify the HP change with get_game_state. Never assume an item use succeeded. 6) Record in memory which trainers on this route are defeated and where they stood. This helps choose a path that avoids lines of sight later.
