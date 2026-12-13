"""face_and_talk

args dir (UP/DOWN/LEFT/RIGHT), optional max_presses (default 60). Assumes you are standing next to the NPC or object. Turns toward it with dir, presses A, then presses A until the dialogue closes and the overworld returns. Replaces 20+ manual A-batch steps for long cutscenes such as Oak's parcel/Pokedex speech or Mom's heal. Returns the number of presses, the final context and the last text seen. Stops early if a battle starts.

effectiveness: medium
"""
