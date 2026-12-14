"""battle_use_bag_item

From the battle FIGHT/PKMN/ITEM/RUN menu, open ITEM (DOWN,A), scroll to the item, and use it on a party member. args: item (name, e.g. 'SUPER POTION'); index (0-based fallback bag slot); party_slot (default 0). To find the item, the skill scrolls until state_text mentions the item on the cursor line, for up to 20 rows. It then confirms with A, chooses the party member, and confirms again.

effectiveness: medium
"""
