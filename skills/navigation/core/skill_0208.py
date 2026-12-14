"""probe_edge_battle_aware

Physically tests whether one step in direction args['dir'] from the current tile is passable. It also covers elevation and ledge edges.
- If a wild battle interrupts, it flees (DOWN,RIGHT,A then A) and retries, so a battle-caused 'no movement' is never recorded as a wall.
- It reports 'blocked' only after args['tries'] (default 2) clean attempts with no battle and no movement.
- Use it BEFORE adding any cell or edge to a solver's blocked list.

Returns {from, dir, outcome: moved|blocked|warped, to, battles_fled}.

effectiveness: high
"""
