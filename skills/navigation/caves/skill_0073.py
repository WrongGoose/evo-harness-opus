"""cave_readiness_check_before_push

Decision rule, run before every new leg in a cave or route with trainers. If the lead is below about 35% HP or has a status (PAR/PSN), or only weak backups (L<20) remain, AND there are no potions: retreat to the nearest Pokémon Center now rather than continue. Use the bag (skill_0057/0040) if potions exist. Hikers' Geodude/Graveler can Selfdestruct, which killed a 22/88 Wartortle in Rock Tunnel. Pushing on with a Weedle/Paras backline led to 'Can't escape' from Geodude and a near-wipe. A whiteout costs half your money (~$3700 here), which is far more than walking back costs.

effectiveness: high
"""
