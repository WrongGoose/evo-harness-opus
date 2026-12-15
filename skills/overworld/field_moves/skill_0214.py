"""activate_strength_verified

Activates STRENGTH one press at a time and checks state_text at each stage instead of firing a blind macro, which previously opened Weedle's stats. It closes menus, opens START, then moves the cursor to POKéMON (2nd entry) by pressing UP several times to reach the top and DOWN once. It opens the party, moves to args['slot'] (0-based, default 0) the same way, and presses A to open the field-move submenu. It then presses DOWN args['move_index'] times (STRENGTH is index 1 when SURF is listed first), presses A, and clears the dialog. The skill succeeds when 'boulder' or 'strength' appears in the text. Run it after every map re-entry, since STRENGTH resets.

effectiveness: medium
"""
