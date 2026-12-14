"""trainer_battle_species_aware_loop

Runs a whole trainer battle until the overworld returns. Declines the 'Will you switch?' prompt (DOWN,A) and keeps advancing through text, including sleep turns. Each time FIGHT is used, it picks a move slot based on the current opposing species, looked up in args['species_slots'] (a dict of name-substring to slot), and otherwise uses args['default_slot']. Cursor movement is computed as DOWN presses modulo num_moves, which works because the Gen-1 move menu wraps around. It stops early if the 'Context: overworld' marker appears or if HP drops below args['hp_stop_frac']. Args: default_slot (0-based, default 0), species_slots (e.g. {'GEODUDE':1,'GRAVELER':1,'ONIX':1,'BELLSPROUT':0,'ODDISH':0}), cursor_slot (current remembered cursor position, default = default_slot), num_moves (default 4), hp_stop_frac (default 0.25), max_iters (default 60). The caller must supply cursor_slot as the move menu's actual remembered position, or the first move selection will be wrong.

effectiveness: medium
"""
