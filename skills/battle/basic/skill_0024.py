"""wild_battle_select_move_slot

Win a wild battle by using the move in a given slot (0-indexed; WATER GUN is slot 3 on this Wartortle). On the first turn the cursor starts on slot 0, so it presses DOWN x slot. On later turns the Gen1 cursor stays on the last move used, so no DOWN presses are needed. Clears text with A and stops when back in the overworld. Use instead of the nonexistent 'battle_auto'. Args: move_slot (default 3), max_turns (default 8), first_turn (default true; set false if the move was already used this battle).

effectiveness: medium
"""
