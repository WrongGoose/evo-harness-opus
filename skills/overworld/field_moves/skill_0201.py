"""strength_activate_field_move

Activates STRENGTH from the START menu so boulders can be pushed. Sequence: START, then DOWN to POKéMON (args.menu_downs, default 1; the cursor is assumed to be on POKéDEX), A, then DOWN args.party_slot times, A to open the submenu, DOWN args.strength_index times (default 1, because SURF is listed first), A. After that it presses B to clear the text and menus. STRENGTH stays active until you leave the map or enter a battle, so re-run it after map changes. Run this BEFORE any boulder push; a boulder that does not move after one push means STRENGTH is off.

effectiveness: medium
"""
