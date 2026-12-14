"""anti_stall_commit_rule

Anti-stall rule: after 2 consecutive reasoning-only tool calls with no movement, commit to a concrete test action. Example from Silph 5F, steps 5975-5982: 8 calls were spent theorizing about warp pads. Instead, step on a candidate pad and record the result as 'floor/pad -> destination floor/pad'. Never trust a nav result that reports success unless the final pos equals the target.

effectiveness: medium
"""
