"""check_heal_items_before_menu

Reads the game state text to see which healing and status items are in the bag, without pressing any buttons. Run it BEFORE opening START to heal. If no matching item is found, do not open the bag. Instead keep heading toward the exit or a Pokemon Center, or flee battles to save HP. This prevents repeated bag-opening loops when potions are already used up.

effectiveness: medium
"""
