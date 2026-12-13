"""dialogue_until_free

Advances long scripted dialogues, such as the Oak parcel and Pokedex scene, by pressing A repeatedly. It stops once the player has had a movable overworld state for 2 consecutive checks, or after max_iters. Check the screen first so you don't press A at a YES/NO choice you care about. Args: max_iters (default 25).

effectiveness: medium
"""
