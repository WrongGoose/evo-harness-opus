"""boulder_state_persistence_rule

RULE: Leaving a map (warp, stairs, exit) resets every boulder on it and deactivates STRENGTH. Never exit and re-enter to 'refresh' after placing a boulder on a switch, because that undoes the progress (this happened on VR1F at step 8662). If a boulder sits on a switch and the grid/REACH shows no change, act on that evidence instead of deliberating: (1) re-check the map for other switch tiles and boulders; (2) run SOKOBAN/REACH from the current state; (3) test the suspected barrier by walking into it; (4) if that fails, try a different boulder/switch pair. Use your hidden-map knowledge only as a hypothesis, then test it with a single press.

effectiveness: high
"""
