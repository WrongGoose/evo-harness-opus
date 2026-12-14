"""activate_strength_verified

Activates STRENGTH while checking each menu screen, because the START-menu cursor is remembered. A blind DOWN,A once opened POKéDEX and then Weedle's stats.

Sequence:
1. Press START and read state_text.
2. Move the cursor to POKéMON, then press A.
3. Move to party slot args['slot'] (default 0 = lead) with UP presses, then press A.
4. Select STRENGTH (args['strength_index'] in the field-move submenu, default 1 because SURF comes first on Blastoise).
5. Press A×3 for the dialog, then B,B.

If the state_text is unreadable, it returns the texts it saw for a manual check.

effectiveness: medium
"""
