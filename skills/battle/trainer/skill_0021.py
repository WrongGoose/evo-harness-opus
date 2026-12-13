"""trainer_battle_auto_remembered_move

Trainer battle using the remembered move cursor. The Gen1 move cursor persists between turns, so after selecting WATER GUN once (DOWN x3), FIGHT then A repeats it. This was validated manually on Nugget Bridge. Prefer this over manual step-by-step A presses, which cost ~15 steps per trainer.

effectiveness: medium
"""
