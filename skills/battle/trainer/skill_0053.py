"""trainer_battle_B_A_A_loop_with_hp_stop

Auto-fights a trainer battle by repeating [B, A, A]. B advances text and answers NO to 'change POKéMON?'. B is harmless on the main menu and backs out of the move menu. A,A then picks FIGHT plus the first or cursor-remembered move. Stops when the context leaves battle/dialogue, or when player HP falls below args['hp_frac'] (default 0.3) so the agent can use a potion deliberately. Use instead of manual A-spam plus DOWN,A switch declines.

effectiveness: medium
"""
