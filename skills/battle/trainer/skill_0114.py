"""trainer_battle_remembered_move_decline_switch

Gym leader / trainer loop verified vs Koga. It repeatedly presses A to advance text and re-select the remembered move. When the 'change POKEMON? YES/NO' prompt appears, it presses B to answer NO. It stops when the battle context ends or after max_iters. Optional args: hp_floor (stop and return if player HP text shows below it), max_iters (default 60).

effectiveness: medium
"""
