# nav_to 'grid' error on Route 1

The nav_to 'grid' KeyError (seen on Route 1 and repeatedly in Mt Moon) usually means a wild or trainer battle started mid-walk. nav_to still moves the player before failing. Fix: check the context. If it is battle, fight manually. Once back in the overworld, simply rerun nav_to. The skill 'battle_auto' does NOT exist; don't call it.
