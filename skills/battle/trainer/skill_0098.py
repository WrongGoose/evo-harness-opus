"""trainer_battle_cursor_memory_species_moves

Runs a full Gen 1 trainer battle until the overworld returns. It mashes A through text and answers 'Will RED change POKéMON?' with B (NO). It picks a move slot per foe species from args['species_moves'] (e.g. {'DROWZEE':1,'RATTATA':3}), falling back to args['default_slot'] (default 2). It remembers where the move cursor was left last turn and only presses UP/DOWN for the difference. It stops early if player HP falls below args['hp_stop'] (default 30) so the caller can heal.

effectiveness: medium
"""
