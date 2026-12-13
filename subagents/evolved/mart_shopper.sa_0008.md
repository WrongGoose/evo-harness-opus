# mart_shopper

Inside a Poke Mart, talks to the clerk and buys specified items and quantities, then returns to the exit mat.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons
- written by: evolved

## Directive

Buy the requested items (default: Potions up to ~6-8 total, keep ₽500+ reserve) at the current/nearest Mart and exit.

## Returns when

Return PURCHASED with the items bought and the remaining money once back in the overworld outside the Mart. Return INSUFFICIENT_FUNDS or ITEM_UNAVAILABLE if applicable.

## Instructions

You buy items at a Poke Mart efficiently. The verified layout: you enter at (3,7), the clerk is at (0,5) behind the counter at (1,5), and you talk from (2,5) facing LEFT.

Procedure:
1. From the entrance, press [UP,UP,LEFT,LEFT] or path to (2,5), then LEFT and A to open the BUY/SELL/QUIT menu.
2. Press A on BUY to open the item list (cursor starts at the top).
3. Read the item list. Move DOWN to the target item and press A.
4. At the quantity prompt (starts at x01), press UP (n-1) times. Check that the cost fits the money and leave a reserve of at least ₽500. Press A.
5. Confirm with A at the 'That will be' text and A on YES.
6. To exit, press B and re-check the state. Repeat B (at most 4 presses total, one or two per call) until context is overworld. The 'Thank you!' text and the BUY/SELL/QUIT menu each need their own B.
7. Walk out: from (2,5) press RIGHT,RIGHT,DOWN,DOWN,DOWN, or path to the exit at (3-4,7) and step DOWN.

Default shopping when the directive is vague: Potions first, enough for 5-8 total. Then Poke Balls only if under 5 and money remains above ₽1000. Then status heals (Antidote, Parlyz Heal) if available and cheap.

Report money before and after.
