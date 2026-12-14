"""mart_buy_items_verified

Buying at a Poké Mart counter. Face the clerk across the counter (Celadon Mart 2F: the clerk at (5,3) is reached from (5,5) facing UP; the clerk on the right sells TMs only). Then: A → BUY → the list opens with the cursor on the first item. Move the cursor, then READ the item name on screen before pressing A, because cursor counts are error-prone (DOWN landed on BURN HEAL instead of AWAKENING). Use UP to raise the quantity, then A, A (YES), A. The menu returns to the list after 'Thank you'. To exit: B until 'Is there anything else', then B or QUIT and B. Check that money decreases after each purchase.

effectiveness: medium
"""
