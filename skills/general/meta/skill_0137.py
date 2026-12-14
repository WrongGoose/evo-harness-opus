"""anti_stall_commit_rule

Behavioral rule. If 2 consecutive steps produce no press_buttons or run_skill, the next step MUST act. Do not try to recall ROM data or re-derive map geometry for more than one step. To check reachability, run walk_to_target_warp_avoid_interact; if it returns NO_PATH, take one of the listed reachable_warps. Skill ids you create via process_skill are not callable by the name you chose. Use library ids (skill_XXXX) shown in the overview. Never retry a run_skill id that returned 'not found' or 'no executable code'.

effectiveness: high
"""
