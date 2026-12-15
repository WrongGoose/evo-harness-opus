"""trainer_battle_spam_slot_until_overworld

Trainer battle loop: open FIGHT, move the cursor to the given move slot (args slot 1-4, default 1; e.g. STRENGTH=4 on Blastoise), confirm, and mash through text. Declines the 'switch Pokemon?' prompt with B. Repeats until context is no longer battle, or until max_turns (default 25).

effectiveness: medium
"""
