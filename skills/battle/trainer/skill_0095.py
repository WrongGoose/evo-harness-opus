"""trainer_battle_species_move_map

Run a trainer/rival battle to completion. Each turn it picks the move slot from args.species_moves (e.g. {'GYARADOS':2,'default':3}, where slot 0 is the top move). It tracks the remembered move cursor (args.cursor, default 0) and declines 'change Pokemon?' prompts with B. It returns when the battle ends, or stops early if HP falls below args.hp_stop. Learned from the Tower 2F rival fight: BUBBLEBEAM vs Pidgeotto/Growlithe, BITE vs Gyarados.

effectiveness: medium
"""
