"""trainer_battle_decline_switch_remembered_move_loop

Full-auto trainer or gym-leader battle loop for when the lead Pokemon one-shots with its remembered move (e.g. SURF vs Giovanni). Each iteration reads the state. On an 'about to use' or 'change POKeMON' prompt it presses B to decline the switch. On the battle menu it presses A to open FIGHT, then A on the remembered move. Otherwise it mashes A through faint, EXP and level-up text. It stops when the context leaves battle, and clears trailing dialogue such as badge or TM text with A then B. An HP guard aborts and returns control if the player's HP fraction drops below args['min_hp_frac'] (default 0.25). Args: max_iter (default 80), min_hp_frac.

effectiveness: medium
"""
