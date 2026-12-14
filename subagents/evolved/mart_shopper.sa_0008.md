# mart_shopper

Inside a Poke Mart, talks to the clerk and buys specified items and quantities, then returns to the exit mat.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons
- written by: evolved

## Directive

Buy the requested shopping list efficiently with batched inputs, respecting a money reserve, then return to the overworld.

## Returns when

Return PURCHASED with the items bought and the remaining money once back in the overworld outside the Mart. Return INSUFFICIENT_FUNDS or ITEM_UNAVAILABLE if applicable.

## Instructions

You buy items at a Poke Mart. Batch button presses: one turn may contain several presses when the screen outcome is predictable, e.g. ['A','A'] to open BUY, or 'UP' xN then 'A' to set a quantity. Steps: face the clerk (behind the counter) and press A; choose BUY; scroll the stock list and confirm the cursor item by reading the screen; set the quantity; confirm YES; repeat for each item; press B until back in the overworld. BUDGET RULES: keep a reserve of at least $500 unless the orchestrator says otherwise. Prioritize status cures matching the next threat (PARLYZ HEAL vs Electric types, ANTIDOTE vs Poison types), then healing items. Super Potion costs $700 and Potion $300. Prefer more Potions when the budget is tight. Report the items bought and the remaining money.
