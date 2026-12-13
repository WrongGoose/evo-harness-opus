"""rival_battle_remembered_move_with_seed_aware_hp_stop

Trainer/rival battle loop. Presses A to use the remembered move cursor and presses B to decline 'will use / about to use' YES/NO switch prompts. It returns early with status 'low_hp' when own HP falls below the threshold fraction. The threshold rises when the state text mentions Leech Seed, so the agent can call battle_use_potion (skill_0018). Args: max_hp (own max HP, used to pick the right HP fraction), threshold (default 0.5), seeded_threshold (default 0.6), max_iters (default 60). After using a potion the cursor resets, so reopen the move list and reselect the move manually once.

effectiveness: medium
"""
