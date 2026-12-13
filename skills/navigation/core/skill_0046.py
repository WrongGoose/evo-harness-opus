"""plan_walk_full

Use this instead of a run_code planner plus manual chunk presses. args: x, y (target on the current map), optional chunk (default 10), max_rounds (default 15), blocked (string of extra blocked grid chars), stop_adjacent (bool; walk to a tile next to the target, e.g. an NPC or Misty). It runs a BFS over get_map_data's grid and treats objects/NPCs as walls. Ledges (v/↓, >/→, </←) are passable only in their arrow direction and land 2 tiles away. It walks in chunks and re-plans whenever the position deviates. It stops and reports if a battle starts or the map changes, so it works for exits and doors. result: {status, pos, location, steps}.

effectiveness: high
"""
