"""poisoned_rush_to_pokecenter

When poisoned with no potions or Antidote: budget roughly 1 HP lost per 4 steps (observed 34 HP -> 13 HP over about 65 steps from Route25 to the Cerulean PC). If HP is greater than steps/4 + 5, walk directly with plan_walk_full or route_legs_runner. Otherwise use a potion first. Inside the PC: UP x4 from the door (3,7) to (3,3), then A x6 to heal (this cures poison), then B x2, DOWN x5 to exit.

effectiveness: high
"""
