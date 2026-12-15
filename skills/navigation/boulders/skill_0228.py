"""boulder_push_sequence_flee

Executes a list of boulder pushes. args: pushes=[[bx,by,'LEFT'|'RIGHT'|'UP'|'DOWN',n],...] and optional floor (walkable grid chars, default '.~D*IN?'). For each push it computes the stand cell opposite the push direction and BFS-walks there, treating objects as blocked and replanning each chunk. It flees wild battles automatically, then presses the direction n+1 times (one step to face and push, then further pushes) and reports where the player ended. Strength must already be active.

effectiveness: medium
"""
