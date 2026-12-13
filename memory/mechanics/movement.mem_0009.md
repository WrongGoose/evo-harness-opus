# nav_to 'grid' error on Route 1

nav_to sometimes returns error "'grid'". Seen on Route 1 and repeatedly in Mt Moon 1F/B1F/B2F. In Mt Moon it coincided with a wild encounter interrupting the walk, since position changed and a battle started right after. Fix: finish the battle, then simply re-run the same nav_to; it then succeeds. It is not a map-specific bug.
