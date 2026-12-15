"""anti_stall_commit_rule

Anti-stall: no more than 2 consecutive tool_calls without a game action or run_skill. In steps 8493-8506 and 8530-8541 the agent spent roughly 25 calls hand-tracing the grid and screen pixels. After any probe result, the next call must be run_skill (a solver or nav skill) or press_buttons. Save solver code as a skill instead of rewriting it in run_code.

effectiveness: medium
"""
