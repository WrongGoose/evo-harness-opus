"""trainer_battle_finish_spam_move

During a trainer or gym battle, repeatedly uses the remembered first move (A,A at the FIGHT menu). When the 'change POKéMON?' YES/NO prompt appears, it answers NO (DOWN, A). It then advances all post-battle text (EXP, level-up, defeat speech, badge/TM/money) until the game is back in the overworld. Stops early if HP looks critical and the args set hp_guard. Use it for type-advantaged fights like Brock with BUBBLE to avoid 30+ single-A steps. Optional arg: max_iters (default 80).

effectiveness: medium
"""
