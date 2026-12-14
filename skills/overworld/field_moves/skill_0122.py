"""overworld_start_surf_from_land

Start Surfing from a land tile next to water. The macro turns to face the water, then opens START > POKéMON > party slot > SURF and closes the dialog. Args: direction (facing water), party_slot (0-based, default 0 = Blastoise), field_move_index (0-based position of SURF in the field submenu, default 0), start_menu_downs (DOWN presses from the top of the start menu to reach POKéMON, default 1). The skill presses UP 6 times first to reset the start-menu cursor to the top, so it assumes the menu does not wrap. It checks success by whether the player's position changed onto water.

effectiveness: medium
"""
