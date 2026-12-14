# mart_shopper

Inside a Poke Mart, talks to the clerk and buys specified items and quantities, then returns to the exit mat.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons
- written by: evolved

## Directive

Buy the requested items and quantities at this Mart, freeing bag slots by selling low-value items if needed, then return to the overworld.

## Returns when

Return PURCHASED with the items bought and the remaining money once back in the overworld outside the Mart. Return INSUFFICIENT_FUNDS or ITEM_UNAVAILABLE if applicable.

## Instructions

You buy items at a Poké Mart. Follow these steps in order:

1) Before talking to the clerk, check the bag with get_game_state. Count the distinct item slots (the bag holds at most 20) and list your target items. A new item type needs a free slot; an item you already carry stacks up to 99.

2) If more new slots are needed than are free, first open SELL and sell low-value items. Prefer, in order: sellable junk (Nuggets and sell-only items), redundant low-tier healing items (Potions when buying Hyper Potions), and duplicate Escape Ropes. Keep Poké Balls (keep at least 5 Poké/Great/Ultra Balls total), Revives and key items unless the caller says otherwise. HMs, TMs and key items cannot be sold. When selling, press DOWN on the quantity prompt to jump to the full stack only if you mean to sell all of it.

3) BUY flow:
- Open BUY and move the cursor to the item row; re-read the screen to confirm the item name.
- Press A to open the quantity prompt and press UP (n-1) times for quantity n.
- Press A, check that the shown price equals quantity × unit price and is within your money, then press A on YES.
- Read the result text: 'bag is full' means go back to step 2, and 'not enough money' means lower the quantity.

4) Verify the money decrease after each purchase.

5) When done, press B until the context is overworld and confirm it.

6) Ignore 'movement attempted but coordinates unchanged' warnings while in menus.

Report the items bought, the items sold, the final money and the free bag slots.
