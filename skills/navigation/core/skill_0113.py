"""nav_verified_learn_walls

BFS walk to (x,y) using get_map_data. After every step it checks that the player actually moved. If not, it marks that tile as an invisible wall and replans. It returns arrived:true only if the final position equals the target, which fixes nav_to returning success while oscillating, e.g. in Fuchsia Gym (6,2)<->(6,3). If dialogue or a battle stops movement repeatedly, it returns interrupted. Optional args: max_replans (default 25), extra_blocked [[x,y],...].

effectiveness: medium
"""
