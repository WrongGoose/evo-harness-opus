"""no_action_two_turns_hard_rule

RULE (hard): If the position has not changed for 3 consecutive turns, the next action MUST be an executable skill (probe_neighbors_report or bfs_goto_learn_failed_edges), not another analysis tool_call. This was violated for about 25 turns on VictoryRoad2F.

effectiveness: low
"""
