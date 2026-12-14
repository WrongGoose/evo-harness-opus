"""press_switch_once_and_step_away

Walk-adjacent switch toggle for Pokemon Mansion secret switches (e.g. 1F switch at (2,6), facing UP). args: face (direction toward the switch, default UP) and step_away (direction to step off afterwards, default DOWN). Faces the switch, interacts once, then presses A only while the dialogue is still open (max 4 presses, YES is the default choice). Finally steps away so the switch cannot re-trigger. This avoids the multiple accidental toggles seen at steps 6780-6783.

effectiveness: medium
"""
