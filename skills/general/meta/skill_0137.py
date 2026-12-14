"""anti_stall_commit_rule

Anti-stall rule: after 2 consecutive empty or analysis-only tool calls, immediately call run_skill with nav_to_dynamic_gates_flee_press (or another executable skill) instead of writing new PATH CODE. It did not prevent the Mansion 1F stalls at steps 6872-6875 and 6885-6886.

effectiveness: low
"""
