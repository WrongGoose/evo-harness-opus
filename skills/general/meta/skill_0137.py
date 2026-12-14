"""anti_stall_commit_rule

Anti-stall rule: if 2 consecutive turns end without a game action (analysis-only tool_calls), the next turn MUST press buttons or run a movement skill. Heal default: if lead HP < 40% and a Pokémon Center is within ~1 map, walk there (free, restores PP); otherwise use a potion immediately. Do not re-deliberate. The rule was violated at steps 8180-8183 (4 stalled turns over potion vs. Center) and again at 8200.

effectiveness: medium
"""
