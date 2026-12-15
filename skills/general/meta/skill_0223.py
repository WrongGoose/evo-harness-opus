"""no_action_two_turns_hard_rule

Hard rule: never produce a turn without a tool call. This was violated about 8 times in VR2F (empty ResponseAdapter turns); always issue at least run_skill or press_buttons.

effectiveness: medium
"""
