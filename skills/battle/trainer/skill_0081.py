"""trainer_battle_slot_loop_hp_stop_status_aware

Loops trainer battle turns: B to clear any open menu, A to dismiss text, A for FIGHT, then the move slot (args['slot'], 0-based; navigates from the top with UP x3 then DOWN x slot). It is tolerant of 'can't move' (Wrap/paralysis) text. It stops when the battle ends, when player HP falls below args['hp_stop_frac'] (default 0.5) so the agent can heal, or after max_turns. It declines switch prompts by pressing B.

effectiveness: medium
"""
