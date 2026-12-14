# nav_to skill works; 'grid' error = retry

run_skill nav_to {x,y} is the working navigation skill: it returns 'arrived' or 'no path from'. 'no path' means the target is in a disconnected region, so look for another warp or entrance. The error 'grid' happens intermittently, often when a wild battle interrupts the move. If you get it, finish the battle and retry nav_to from the overworld; it succeeded on the retry. In a Safari battle, RUN is the bottom-right option. The cursor may start on BALL or BAIT, so check it first, then press DOWN/RIGHT and A.
