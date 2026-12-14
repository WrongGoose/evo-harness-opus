"""trainer_route_walk_and_battle

Walks toward a target on a trainer-dense route such as Route 12 or 13. It runs goto (skill_0082) or another planner via the provided walk_skill. Whenever a trainer's sight-line stops the walk and starts a battle, it runs trainer_battle_slot_auto_shift_no and then replans. This reproduces the agent's manual loop from steps 4360-4400 (plan, then walk, then Fisherman interrupt, then BITE, then replan) without a separate step for each action. args: x, y, slot (default 2), max_legs (default 8).

effectiveness: medium
"""
