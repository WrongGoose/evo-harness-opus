"""anti_stall_commit_rule

Anti-stall commit rule. It was not followed at VR1F, where 45+ turns passed with zero inputs. Enforce it with no_action_two_turns_hard_rule: after 2 non-acting turns, run physical_edge_sweep_reachable.

effectiveness: low
"""
