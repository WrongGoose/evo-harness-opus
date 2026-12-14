"""advance_dialogue_until_overworld

Mashes A, with B as a fallback every 3rd press batch, until the context returns to overworld or max_iter (default 15) is reached. Use it after gym badge or TM-gift text (including 'bag full' failures) and after NPC speeches. It replaces repeated manual A x3 steps.

effectiveness: medium
"""
