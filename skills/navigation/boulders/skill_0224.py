"""boulder_push_verify

Push the boulder adjacent to the player in direction args['dir'] (UP/DOWN/LEFT/RIGHT), at most args.get('tries',2) presses. It reads boulder positions from map objects and the grid before and after each press. It reports 'pushed' with the new boulder position, 'walked' if there was no boulder, or 'wedged' if the boulder and player did not move. On 'wedged', add the edge (boulder_cell->beyond_cell) to the solver blockers and NEVER retry the same push.

effectiveness: medium
"""
