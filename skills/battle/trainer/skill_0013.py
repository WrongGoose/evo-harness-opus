"""trainer_battle_move_with_hp_guard

Trainer battle with HP guard. Lesson from the Route 3 youngster fight: Squirtle fell to 4/37 before healing, after a crit and a missed tackle. Heal with battle_use_potion as soon as HP is below 40%, before attacking again, unless the enemy faints from one hit and cannot KO you first. Re-check HP every time the trainer sends out a new Pokemon, and use trainer_decline_switch_prompt there.

effectiveness: low
"""
