"""trainer_battle_decline_switch_loop

Runs a trainer battle by attacking with the remembered FIGHT cursor (A, A) and pressing A through text, including sleep turns. When the trainer is about to send in its next Pokemon, it answers the 'change POKéMON?' prompt with NO (DOWN, A). It stops when the battle ends or player HP drops below args['hp_stop'] (default 15). Optional args: max_rounds (default 30), and slot (1-4) to select a move explicitly instead of using the remembered cursor.

effectiveness: medium
"""
