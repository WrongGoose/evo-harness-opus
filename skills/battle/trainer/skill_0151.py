"""trainer_battle_auto_decline_switch_and_learn

Runs a whole trainer battle (e.g. Giovanni or Rival) using one remembered move slot. When the state text shows the 'about to use X / change Pokemon?' prompt, it presses B to decline. When it shows the 'delete an older move?' prompt, it declines with B and then confirms abandoning the new move with A, unless args.learn_replace_slot is set. Otherwise it presses A to advance text or reuse the remembered move. It stops when the context leaves battle or HP falls below args.hp_stop_pct. Args: max_iters (default 80), learn_replace_slot (optional, 1-4), hp_stop_pct (optional, default 0).

effectiveness: medium
"""
