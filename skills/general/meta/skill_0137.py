"""anti_stall_commit_rule

Anti-stall rule. If the agent has made more than 3 consecutive analysis tool_calls or run_code calls without pressing a button, it must commit to one physical action or one run_skill call. This rule was violated for about 30 steps on Victory Road 1F. For boulder puzzles, the committed action should be: run boulder_push_planner once, then run boulder_push_execute.

effectiveness: medium
"""
