"""trainer_battle_move_with_hp_guard

Trainer and gym battles: repeatedly selects the move in args['slot'] (0-based; Squirtle's BUBBLE is slot 2) and advances text. It STOPS and returns control when the player's HP fraction drops below args.get('hp_frac', 0.35), so the agent can open ITEM and use a POTION. At the 'Will you change POKeMON?' YES/NO prompt it presses B to keep fighting. Stops when the battle ends. Because the move cursor is remembered in Gen 1, it resets the cursor by pressing UP 4 times before pressing DOWN 'slot' times. Lesson from Pewter Gym: Squirtle fell to 1/25 vs Diglett because no Potion was used, so always heal below about 35% HP.

effectiveness: medium
"""
