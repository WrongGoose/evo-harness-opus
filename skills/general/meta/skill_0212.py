"""solver_no_solution_means_bad_blockers

Meta rule (Victory Road lesson). When a Sokoban or BFS solver returns NO SOLUTION on a story-required puzzle, the puzzle IS solvable, so the solver's inputs are wrong.

What to do:
- Remove every manually added blocked cell or edge whose evidence was a move attempted during or just before a wild battle. (5,8) and (7,8) on VR1F came from battle-interrupted moves.
- Re-test each suspicious blocker with probe_edge_battle_aware.
- Treat elevation as EDGES between specific cell pairs, not whole blocked cells.
- Do NOT spend steps on screenshot pixel maths or recalled coordinates. On VR1F the ladder up is (1,1), and the boulder switch at (17,13) is only a hypothesis to test.
- After 2 identical NO SOLUTION results, stop re-running the solver. Instead probe cells, or do boulder_floor_reset and take a manual push-and-observe step.

effectiveness: high
"""
