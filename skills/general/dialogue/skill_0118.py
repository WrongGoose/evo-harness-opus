"""clear_dialogue_to_overworld

Presses A (then B as a fallback) one at a time until the game context returns to overworld, or a battle starts, or max_presses is reached. Use it after talking to NPCs with long scripts (e.g. Warden gives HM04, gift NPCs) instead of issuing many manual A×2 steps. Args: max_presses (default 30), button (default 'A').

effectiveness: medium
"""
