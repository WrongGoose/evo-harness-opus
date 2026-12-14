"""mansion_press_switch

Presses a Pokemon Mansion switch statue the player is standing next to. Args: face (UP/DOWN/LEFT/RIGHT, default UP). Faces the statue, presses A to open the switch dialog, advances to the 'Press it?' prompt, picks YES, then closes the 'Who wouldn't?' text. Each press flips all gates on the floor (open gates close, closed gates open). After pressing, re-run navigation with the old gate cells removed from the blocked list.

effectiveness: medium
"""
