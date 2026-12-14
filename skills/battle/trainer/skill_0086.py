"""trainer_battle_move_slot_with_bag_heal

Runs a full trainer or gym-leader battle loop. Each turn, B,B clears text and declines the 'change Pokemon?' prompt (B = NO). If the lead's HP fraction is at or below heal_frac and heals remain, it opens ITEM and uses the item. bag_scroll (DOWN presses to reach SUPER POTION) is applied only on the first use, because the bag cursor is remembered. Otherwise it selects FIGHT and the move in move_slot (0-based) and clears the text. Stops when the battle context ends. Args: move_slot=1, heal_frac=0.3, bag_scroll=0, max_heals=3, max_iters=60.

effectiveness: medium
"""
