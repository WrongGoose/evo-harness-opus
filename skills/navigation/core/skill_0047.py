"""route_legs_runner

Runs a multi-map trip as a list of legs, e.g. Route25 -> Route24 -> Cerulean Pokecenter. args: legs = [{x, y, location(optional expected map name), push(optional direction to press after arriving, e.g. 'LEFT' at a map edge or 'UP' into a door)}]. Each leg is walked with a BFS chunked walker. It aborts and returns if a battle or dialogue starts, so you can fight and then call it again with the remaining legs. result: {status, leg_index, location, pos}.

effectiveness: medium
"""
