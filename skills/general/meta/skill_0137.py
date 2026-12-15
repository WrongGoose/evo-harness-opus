"""anti_stall_commit_rule

Anti-stall: if you have reasoned for 2+ turns at the same coordinates without a tool call, you MUST emit a concrete action THIS turn. Choose a single probe press, a run_skill, or a solver call. Do not re-derive screen-pixel-to-tile mappings or re-litigate game-memory facts; trust the map data. Evidence: VR1F (7,9) stalled for ~9 turns (steps 8651-8659).

effectiveness: high
"""
