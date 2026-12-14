# nav_to skill works; 'grid' error = retry

The nav_to skill works. Watch for two quirks:
1. Error 'grid': usually means a wild battle interrupted the walk. Handle the battle (RUN is DOWN, RIGHT, A), then retry nav_to.
2. success:true with an empty log: nav_to stopped short. Always compare the returned pos with your target, and retry if they differ.
After a door/warp, do not assume your exit coordinates. Read your position first.
