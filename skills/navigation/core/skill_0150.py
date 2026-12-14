"""nav_stuck_gate_diagnosis

Procedure for when nav_to returns 'stuck' or 'no path' inside Silph Co or other gated buildings. (1) Look for gate bars on the map or screen between you and the target. (2) Use nav_to to reach the walkable tile next to the gate. (3) Run card_key_gate_open with the direction toward the gate. (4) Retry nav_to. If the result is 'stuck' at a new position, an unbeaten trainer probably spotted you, so finish the battle with trainer_battle_decline_switch_loop and retry. Verified on 9F, steps 6258-6296.

effectiveness: high
"""
