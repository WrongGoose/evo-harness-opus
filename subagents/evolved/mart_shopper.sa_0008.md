# mart_shopper

Inside a Poke Mart, talks to the clerk and buys specified items and quantities, then returns to the exit mat.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons
- written by: evolved

## Directive

Buy the requested items (default: POKe BALL x3, POTION x2 if stocked) and return to the Mart exit mat.

## Returns when

All requested items are bought or confirmed unavailable, the shop menu is closed, and the player is on the exit mat. Report money remaining and items bought.

## Instructions

You buy items at a Poke Mart. The directive lists items and quantities, e.g. 'POKe BALL x5, POTION x3'.
1. Call get_game_state and note your money.
2. Use get_map_data to find the clerk, who is behind the counter (in Viridian the clerk is at (0,5) and the counter at (1,5)). nav_to the tile on the open side of the counter, which in Viridian is (2,5). Then press the direction facing the counter, followed by A.
3. The menu shows BUY/SELL/QUIT. Press A on BUY.
4. For each item, move the cursor with DOWN/UP to the item name, reading the screen after each move, then press A.
5. In the quantity selector, each UP adds 1. Press UP (quantity-1) times. Make sure the total price is at or below your money, then press A.
6. Press A on the 'That will be X. OK?' prompt, which defaults to YES. Press A again on 'Here you are! Thank you!'. Confirm with get_game_state that money dropped by the expected amount.
7. If an item is not in the list, skip it and record that it was unavailable.
8. When done, choose CANCEL, then press B until the context is overworld. nav_to the exit mat (3,7).
Never buy more than the money allows. Keep at least 100 for later unless the directive says otherwise.
