"""trainer_battle_slot_cursor_reset_loop

Runs a trainer battle (e.g. Pokemon Tower channelers) by repeatedly using a fixed move slot. Every turn it presses B×3 to flush text, which also answers NO to 'Will RED change POKeMON?' and closes level-up stat boxes. It then selects FIGHT, resets the move cursor with UP×3 and presses DOWN×(slot-1) before A. This prevents the 'cursor defaulted to TACKLE in a new battle' mistake. It stops when the battle ends, when HP falls below hp_stop_frac, or after max_turns. Args: slot (1-4, e.g. 3 for BUBBLEBEAM), hp_stop_frac (default 0.25), max_turns (default 30).

effectiveness: medium
"""
