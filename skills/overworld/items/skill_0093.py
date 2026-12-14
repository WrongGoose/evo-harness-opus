"""field_potion_heal_loop

Heal the lead Pokemon in the overworld by using POTION repeatedly until HP is near max. The working sequence was: START → DOWN,DOWN,A (ITEM) → scroll to POTION → A (USE) → A (select Blastoise) → A to close the 'recovered' text → repeat → B×4 to exit. Each POTION heals 20 HP, so use two when missing 38 or more. Prefer this to walking out mid-dungeon before a boss like Giovanni. Poison keeps ticking, so heal right before the boss interaction.

effectiveness: medium
"""
