"""push_boulder_verify

Pushes the boulder adjacent to the player in args['dir'] up to args['times'] times (Strength must already be active). After each push it checks map objects to confirm the boulder moved and returns the boulder positions before and after. It stops early if neither the boulder nor the player moves. Use this to solve switch puzzles step by step rather than reasoning from memory.

effectiveness: medium
"""
