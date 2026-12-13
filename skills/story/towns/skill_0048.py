"""mart_sell_nugget_then_buy_potions

Flow verified in the Cerulean Mart. If the direct path is NPC-blocked, approach the clerk from the side (stand at (2,5) facing LEFT). Then: A opens the menu. DOWN,A opens SELL. Scroll DOWN while reading the cursor item (ESCAPE ROPE ... HELIX FOSSIL -> NUGGET). Press A,A,A to sell (+$5000). Press B, UP, A for BUY. Select POTION ($300), use UP to set the quantity (e.g. 10 = $3000), then A, A to confirm. Exit with A on QUIT, B,B, then DOWN,DOWN,RIGHT,DOWN to leave via the mat. Check the money value after each confirm to verify the sale or purchase.

effectiveness: high
"""
