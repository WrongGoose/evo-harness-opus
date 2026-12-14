"""vermilion_gym_surge_strategy

Lt. Surge (VermilionGym, talk at [5,2] area after the trash-can switches). His team: Voltorb L21, Pikachu L18, Raichu L24 (Raichu uses X SPEED, Thunderbolt and paralysis). Observed: a Wartortle with 79 max HP using BITE beats Voltorb and Pikachu easily but loses to Raichu. Thunderbolt is super effective, does ~30 dmg, and paralysis causes skipped turns. The weak bench (PARAS, WEEDLE) can't finish Raichu. Prep before retrying: (1) Wartortle L28+ or catch Diglett (Diglett's Cave east of Vermilion via Route 11), since Ground is immune to Electric. (2) Carry 5+ Potions/Super Potions and Parlyz Heals. (3) During Raichu, heal when HP < 50%, not at 25%. (4) Answer NO (DOWN,A or B) to the switch prompt. The code loops B,A,A with the remembered move and stops when the player's HP falls below a fraction so the agent can heal.

effectiveness: medium
"""
