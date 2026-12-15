"""boulder_sokoban_solve_execute

Solve a boulder puzzle with SOKOBAN, then execute it. Execute each push segment with boulder_push_dir_flee_verify and walk to stand tiles with a flee-aware nav. Re-solve from the current state after any battle or unexpected position. Remember that a push moves the boulder, not the player. If the result is NO SOLUTION, suspect wrong blockers or a stale grid before assuming the puzzle is impossible.

effectiveness: medium
"""
