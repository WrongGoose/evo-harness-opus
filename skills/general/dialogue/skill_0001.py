"""advance_dialogue

Use whenever Context is dialogue and you only need to advance text, such as Oak or rival cutscenes or NPC chatter. Presses A repeatedly, up to args['max'] times (default 20), until the game leaves dialogue context. It stops early at a YES/NO or naming/nickname prompt so the agent can decide manually. Returns the reason it stopped, the number of presses, the final location and position, and the last text seen. Saves many single-A steps.

effectiveness: medium
"""
