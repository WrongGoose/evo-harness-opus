"""trainer_battle_slot_loop_disable_aware

Loops a trainer battle with the move in args['slot'] (0-3). If the battle text says that move is disabled, it uses args['fallback_slot'] instead. It declines the 'change POKEMON?' prompt with DOWN+A and keeps attacking through confusion. It stops and returns 'low_hp' when the player's HP fraction drops below args['hp_stop'] (default 0.3), so the agent can heal or use a potion. Returns 'overworld' when the battle ends. Built from the Rock Tunnel PokeManiac fight (Slowpoke Disable on BUBBLEBEAM, fall back to BITE).

effectiveness: medium
"""
