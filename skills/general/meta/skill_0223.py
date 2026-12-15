"""no_action_two_turns_hard_rule

HARD RULE. If the last 2 turns produced no press_buttons and no run_skill, the next action MUST be one of: run_skill physical_edge_sweep_reachable, a single direction press toward an untested edge, or walking to stairs/ledge tiles and pressing into them. Forbidden while stuck: screenshot pixel-to-tile arithmetic, re-deriving the screen origin, re-running REACH/DIAG without new edge data, and read_guide while it reports locked (check the steps-since-milestone counter first). The coordinates in game state are ground truth. If the screenshot seems to disagree, test by moving instead of debating.

effectiveness: medium
"""
