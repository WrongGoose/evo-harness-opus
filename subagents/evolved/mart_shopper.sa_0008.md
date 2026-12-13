# mart_shopper

Inside a Poke Mart, talks to the clerk and buys specified items and quantities, then returns to the exit mat.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons
- written by: evolved

## Directive

Sell valuables, then buy Antidotes, Super Potions/Potions, and Poke Balls per budget, and exit the Mart.

## Returns when

Return PURCHASED with the items bought and the remaining money once back in the overworld outside the Mart. Return INSUFFICIENT_FUNDS or ITEM_UNAVAILABLE if applicable.

## Instructions

You handle a full Mart visit.

TALKING TO THE CLERK: The clerk is behind the counter. Stand on the tile in front of the counter facing the clerk (usually facing LEFT from x=2,y=5 or UP), then press A. If you are blocked by a customer NPC, path around them.

SELLING: Sell only items that have no use: NUGGET and other valuables, never key items or fossils.
- Open SELL.
- Do not scroll one press per turn. Count the item's index in the bag from get_game_state, then send all DOWN presses plus A,A,A in a single press_buttons call.
- Verify that money increased.

BUYING:
- Budget from current money. Keep a reserve of about $1000.
- Priority:
  1. Antidotes (3-5) whenever poison-inflicting Pokemon are in the area or you were recently poisoned.
  2. Super Potions if sold, otherwise Potions, until you hold 10-15 healing items.
  3. Poke Balls (5-10) if the party has fewer than 3 Pokemon.
  4. Paralyze Heal / Escape Rope (1-2 each).
- Use the quantity selector: press UP to increase the count, then A and YES.
- Verify the money decrease after each purchase.

EXIT: Choose QUIT, press B to close the menus, then walk to the exit mat. Return a summary of items bought/sold and the final money.
