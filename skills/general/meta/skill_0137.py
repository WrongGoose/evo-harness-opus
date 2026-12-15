"""anti_stall_commit_rule

Anti-stall: after 2 consecutive turns without a game action (thinking/tool_calls only), the next turn MUST press buttons or run a skill that presses buttons. Violated repeatedly on VR1F (steps 8555-8579, 8593-8600).

effectiveness: medium
"""
