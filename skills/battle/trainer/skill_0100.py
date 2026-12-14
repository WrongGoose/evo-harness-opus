"""trainer_battle_slot_auto_shift_no

Fully automates a Gen 1 trainer battle with one move slot. It advances the pre-battle and intro text and answers NO to every 'X is about to use Y. Will RED change POKeMON?' prompt (pressing B selects NO). On the first FIGHT it moves the cursor down (slot-1) times; after that it relies on Gen 1 move-cursor memory and just presses A. It loops until the context is no longer battle or dialogue. args: slot (1-4, default 2), max_iters (default 120), hp_stop (default 0, meaning disabled; otherwise stop when your HP is at or below this value). Use it for repetitive trainers such as the Route 12 Fishermen with BITE in slot 2.

effectiveness: medium
"""
