"""wild_flee_until_overworld

Single-call escape from a wild battle in Gen 1. It repeatedly clears text with B and puts the cursor on RUN with DOWN,RIGHT; this works from any cursor position because the 2x2 menu has no wrap. It then presses A and clears the result, looping until the context is no longer battle (max 10 tries). Use it instead of manual 'wild run sequence' plus 'fallback run' calls. Returns the final position and context.

effectiveness: medium
"""
