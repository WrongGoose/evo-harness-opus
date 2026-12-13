"""cave_pocket_escape_protocol

Use when stuck in a multi-floor cave (Mt Moon B1F/B2F, later Rock Tunnel) and nav reports no path. Follow the steps in order. (1) Run nav_bfs_diagnostic with scan_only=True on any target. Read reachable_warps; these are the ONLY exits from your pocket. (2) If blocked_only_by_npc is true, the NPC (e.g. a Team Rocket grunt) is in the way: walk into the tile next to it, face it and press A to battle (use face_and_talk and battle_auto). Otherwise leave through a reachable warp. (3) Mt Moon floors are disconnected pockets joined by ladders. If none of your warps leads toward the goal, take each reachable warp in turn and scan again on the new floor. Do not hand-parse grid rows. (4) Trust the state text for location and coords over the screenshot, which can lag. (5) Anti-loop rules: at most 2 consecutive turns without press_buttons or run_skill. Do not re-register or re-update a skill more than once. If a newly added skill id returns 'not found', drop it and use existing skills or manual 1–3-button press sequences.

effectiveness: medium
"""
