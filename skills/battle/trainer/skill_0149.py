"""trainer_battle_decline_switch_loop

Full trainer battle against a multi-Pokemon trainer such as a Silph Rocket. It presses B on the 'Will RED change POKéMON?' and 'about to use' prompts, then uses the given move slot (args: slot 0-3, default 0) until the battle ends. It stops early and reports if your HP drops below args.hp_stop (fraction, default 0.25). This replicates the pattern that beat Golbat, Drowzee, Hypno and Machop on 9F.

effectiveness: medium
"""
