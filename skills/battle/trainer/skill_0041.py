"""trainer_battle_loop_remembered_move

Runs a full trainer battle, including the intro dialogue, from an already-open battle or trainer text. It presses A to advance text and B on 'change POKeMON' YES/NO prompts. At the battle menu it uses FIGHT plus the move the cursor remembers (A,A), or presses DOWN×move_slot on the first turn if args['move_slot'] is given. It stops when the game is back in the overworld. It also stops if a move-learn prompt appears, or if HP text drops below args['hp_stop_frac'] (default 0.2), so the agent can intervene.

effectiveness: medium
"""
