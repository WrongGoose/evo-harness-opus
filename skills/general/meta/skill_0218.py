"""trust_screen_over_model_probe_rule

Rule: if an internal PATH/REACH/SOKOBAN model returns NO PATH or a suspiciously small reach set (e.g. 34-69 cells on a large cave floor), do NOT re-run variants or reason through grid rows for more than 2 turns. Act physically right away: call probe_walk_direction_flee toward the visible open floor or stairs, or make one boulder_push_verified_deadlock_check push, then rebuild the model from the observed result. On VR1F this broke a roughly 30-step stall in 2 actions. Also: read_guide is locked until 750 steps plus 1 rewrite without a milestone, so do not call it before then.

effectiveness: high
"""
