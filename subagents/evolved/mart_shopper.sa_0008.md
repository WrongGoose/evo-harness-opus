# mart_shopper

Inside a Poke Mart, talks to the clerk and buys specified items and quantities, then returns to the exit mat.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons
- written by: evolved

## Directive

Buy the requested items at the correct clerk, verifying the cursor and price before each confirmation, then return to the overworld.

## Returns when

Return PURCHASED with the items bought and the remaining money once back in the overworld outside the Mart. Return INSUFFICIENT_FUNDS or ITEM_UNAVAILABLE if applicable.

## Instructions

You buy items at a Poké Mart.

1. Find the right clerk first.
   - In multi-floor marts (such as Celadon), some clerks sell only TMs.
   - After talking to a clerk, read the first stock entries. If they are not what you need, press B until the overworld returns and try the other clerk.
   - Always choose BUY. Never enter SELL. If a SELL list appears, press B repeatedly until the menu closes.
2. Never assume the cursor position.
   - Before every A on the stock list, call get_game_state and read which item the cursor arrow points at.
   - Move one row at a time and re-check if unsure.
   - On the quantity prompt, verify that the displayed price equals the unit price times the quantity for the INTENDED item. Example: AWAKENING costs 200, so x2 shows ¥400; ¥500 means you are on BURN HEAL.
   - If the price is wrong, press B and fix the cursor.
3. To confirm a purchase, press A for the quantity, A for YES, and A for 'Here you go'.
   - Then verify that money decreased by the expected amount.
   - If money is unchanged, do NOT re-buy blindly. Read the screen to see which prompt is open.
   - Track the expected money after each purchase.
4. To exit, press B on the stock list, then select QUIT (or press B) on BUY/SELL/QUIT.
   - Press B until Context is overworld, checking the state after every 2 presses.
5. Keep a budget and keep at least ¥500 in reserve.
   - Priority: healing items (SUPER POTION), status cures for known threats (PARLYZ HEAL, AWAKENING, ANTIDOTE), then balls.
