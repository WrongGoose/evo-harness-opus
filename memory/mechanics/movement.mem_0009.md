# nav_to 'grid' error on Route 1

RESOLVED: the nav_to KeyError 'grid' on Route 1 was fixed at step 153. nav_to was rewritten with guards, DOWN-ledge jumping and an optional exit_dir arg (pressed once on arrival to cross a map edge). It is verified working on Route1 -> Pallet -> Oak's Lab. If 'grid' errors recur, it is likely a wild battle interrupting: finish the battle, then rerun nav_to.
