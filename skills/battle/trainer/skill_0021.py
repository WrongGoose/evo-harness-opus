"""trainer_battle_auto_remembered_move

Runs a trainer battle to completion. In battle it presses A to advance text, opens FIGHT and confirms the move under the cursor. Gen 1 remembers the last move used, so this repeats e.g. WATER GUN. On the first FIGHT it optionally presses DOWN args['down_presses'] times. Declines 'change POKéMON?' prompts with DOWN+A (NO). Stops when back in the overworld or when the turn limit is reached. Args: down_presses (int, default 0), max_iters (default 80).

effectiveness: medium
"""
