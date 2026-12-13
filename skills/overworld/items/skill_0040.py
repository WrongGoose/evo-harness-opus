"""overworld_use_potion

Uses a POTION outside battle through START > ITEM. Caller supplies the 0-based bag index of POTION (args['bag_index'], default 3, since POTION was 4th after TOWN MAP etc.) and the party slot (args['party_slot'], default 0). The cursor is reset to the top first. The skill then closes all menus and returns HP text from the state.

effectiveness: medium
"""
