"""trainer_battle_full_auto_slot

Fully automates a trainer battle from intro dialogue to overworld. Selects move slot args['slot'] (1-4, default 4 = WATER GUN for Wartortle) each turn using the Gen1 cursor reset: UP x3 is not safe because the cursor wraps, so it uses explicit DOWN counts from a B-reset FIGHT reopen. Presses B on 'change POKeMON?' prompts and A through all text. Stops when the context is back to overworld, or when HP drops below args['hp_floor_frac'] (default 0.25) so the agent can heal. Returns the number of turns taken and the final state.

effectiveness: medium
"""
