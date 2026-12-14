"""trainer_turn_select_slot_with_hp_guard

Runs one trainer-battle turn in a single call. Presses B to decline any 'switch Pokemon?' prompt and opens FIGHT. Moves the cursor from cur_slot to target_slot (1-4, which avoids cursor-memory errors), confirms, then presses A to advance text. Returns state_text and parsed HP. If HP is below hp_stop (default 60) beforehand, it does nothing and returns 'low_hp' so the agent can heal or switch. Args: target_slot, cur_slot (the move the cursor last used), adv (default 6), hp_stop.

effectiveness: medium
"""
