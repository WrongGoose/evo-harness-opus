"""wild_battle_until_overworld

Wild battle loop for when the party lead has a solid damaging move. It presses A,A,A once per turn; this clears the text, opens FIGHT and uses the cursor-remembered move (verified with TACKLE). The battle counts as over when get_map_data returns a non-empty grid and state_text does not mention 'battle'. Args: max_iters (default 40), min_hp_frac (optional; reserved, not yet acted on). Returns status ('overworld', 'not_in_battle' or 'max_iters') and presses. Do not use it when the lead will learn a 5th move, since the forget-move prompt needs manual handling.

effectiveness: medium
"""
