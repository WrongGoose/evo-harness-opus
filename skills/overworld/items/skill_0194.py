"""mart_buy_item_bag_full_aware

Run this only when the mart's BUY/SELL/QUIT menu is open with the cursor on BUY. It opens BUY, moves DOWN by `row` (0-based index into the buy list), raises the quantity by pressing UP (qty-1) times, and confirms with A,A,A. It then reads state_text for 'no room' or 'full'. If found, the purchase failed: the skill presses B to back out and returns bag_full=True. In that case, use SELL (DOWN,A from the mart menu) to sell a junk stack and free a slot, then call the skill again. Known Cinnabar Mart example: HYPER POTION is row 2 at $1500 each.

effectiveness: medium
"""
