"""bag_full_check_before_pickup

In Gen 1 the bag has only 20 slots shared by all items, key items included. 'No more room for items' means an item ball cannot be picked up, so it stays on its tile and blocks movement. Before going for a needed key item, such as the Mansion SECRET KEY at B1F (5,13), toss junk to free a slot. Open START > ITEM, select a low-value item (an extra Repel, Escape Rope duplicates or a sellable item), then choose TOSS > quantity > YES. Treat unpickable item balls as permanent blockers (add them to the blocked list) until a slot is free.

effectiveness: medium
"""
