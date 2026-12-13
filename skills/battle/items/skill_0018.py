"""battle_use_potion

Use a POTION (or any bag item) on the lead Pokemon during battle, starting from the battle main menu (FIGHT cursor). Opens ITEM, scrolls to args['item_index'] (0-based bag slot; POTION was slot 3 after TOWN MAP etc.), selects it, picks party slot args.get('party_slot',0), then advances the result text. Use it when HP < ~40%, BEFORE the next attack rather than at 4 HP.

effectiveness: medium
"""
