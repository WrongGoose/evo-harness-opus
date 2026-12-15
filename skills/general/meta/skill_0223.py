"""no_action_two_turns_hard_rule

Hard rule: no two consecutive non-action turns. This was frequently violated in Victory Road (6 or more consecutive analysis tool_calls). Enforce it: after one analysis step, the next must press buttons or run a navigation skill.

effectiveness: medium
"""
