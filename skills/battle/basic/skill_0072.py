"""flee_wild_battle_persistent

Repeatedly tries RUN in a wild battle until back in the overworld. Clears 'Can't escape!' text and retries. On 'Use next POKéMON?' it picks NO (DOWN,A) so it can keep trying to run instead of sending a weak Pokémon out. Returns 'escaped', 'whiteout', or 'stuck'. Use when the party is weak and a fight is pointless, e.g. Geodude vs a Weedle lead.

effectiveness: medium
"""
