"""poison_aware_walk_check

Before a long overworld walk while poisoned, estimate the HP drain (1 HP per 4 steps). If HP minus the drain falls below a margin, use skill_0040 overworld_use_potion first. Verified on Route 25: 31 HP fell to 25 over about 25 steps. In Gen 1, poison can make the lead faint in the overworld.

effectiveness: medium
"""
