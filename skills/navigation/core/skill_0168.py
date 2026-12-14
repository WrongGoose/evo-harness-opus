"""region_reachability_report

Flood-fills from the player's tile, treating walls, NPCs and item balls as obstacles. Reports which of the given args['targets'] ([[x,y],...]) are reachable, or have a reachable neighbour tile, from the current region. Use it to check whether a mansion switch or stairs can be reached before walking, instead of tracing grid rows by hand.

effectiveness: medium
"""
