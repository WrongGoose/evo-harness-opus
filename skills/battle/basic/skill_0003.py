"""battle_spam_first_move

Auto-fight the current battle by repeatedly pressing A, which uses the highlighted move. The cursor remembers the last move used, so the agent should pick the move manually once first. Stops when the battle ends, when party HP is low per state_text (args.min_hp_frac, default 0.3), or when a learn-move or nickname prompt appears. args: max_iters (default 60), min_hp_frac.

effectiveness: medium
"""
