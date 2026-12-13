"""battle_use_potion

Uses a bag item (default: Potion) on a party Pokemon during battle. Run it from the battle menu or the move-select screen. Args: bag_slot (0-based position in the bag list, e.g. 3 for POTION when the bag is TOWN MAP, ..., POTION), party_slot (0-based, default 0). The skill backs out to the main battle menu, moves the cursor to ITEM, resets the bag cursor to the top, moves down to the slot, selects the target Pokemon, and clears the heal text.

effectiveness: high
"""
bag_slot = int(args.get('bag_slot', 0))
party_slot = int(args.get('party_slot', 0))
tools['press_buttons'](buttons=['B'], reasoning='back out to main battle menu')
tools['press_buttons'](buttons=['UP', 'LEFT'], reasoning='reset cursor to FIGHT')
tools['press_buttons'](buttons=['DOWN', 'A'], reasoning='open ITEM bag')
tools['press_buttons'](buttons=['UP'] * 12, reasoning='reset bag cursor to top')
if bag_slot > 0:
    tools['press_buttons'](buttons=['DOWN'] * bag_slot, reasoning='move to item slot')
tools['press_buttons'](buttons=['A'], reasoning='select item')
if party_slot > 0:
    tools['press_buttons'](buttons=['DOWN'] * party_slot, reasoning='select party member')
tools['press_buttons'](buttons=['A'], reasoning='use item on pokemon')
txt = str(tools['get_game_state']().get('state_text', ''))
tools['press_buttons'](buttons=['A'], reasoning='clear recovered text')
result = {'success': True, 'text': txt[:200]}
