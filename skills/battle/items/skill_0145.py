"""battle_bag_find_and_use_heal

From the battle main menu (cursor on FIGHT), opens ITEM and scrolls down one slot at a time. After each step it reads state_text for the cursor line. When the cursor is on a preferred heal item it presses A twice to use it on the lead Pokemon, then advances the text. Default priority: HYPER POTION > SUPER POTION > FRESH WATER > SODA POP > LEMONADE > POTION. This replaces blind DOWN×3 scrolling through TMs and key items. args: items (optional list), max_scroll (default 30).

effectiveness: medium
"""
