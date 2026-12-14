"""goto

goto: BFS-walk to (x,y) on the current map one step at a time, replanning after every step. Args: x, y, optional max_steps (default 40), optional extra_walkable (string of grid chars). Stops on battle/dialogue context, map change (warp taken), arrival, no path, or 3 consecutive blocked moves. A blocked target tile (door/warp) is still allowed as the final step. Returns status, pos, location and a log. NOTE: update this skill using id skill_0082, not 'goto'.

effectiveness: medium
"""
from collections import deque
tx, ty = int(args['x']), int(args['y'])
maxs = int(args.get('max_steps', 40))
BLOCK = set('#XTW~|NOBM^')
for ch in str(args.get('extra_walkable', '')):
    BLOCK.discard(ch)
DIRS = {'UP': (0, -1), 'DOWN': (0, 1), 'LEFT': (-1, 0), 'RIGHT': (1, 0)}
log = []
status = 'max_steps'
fails = 0
start_loc = None
pos = None
loc = None
for it in range(maxs):
    s = tools['get_game_state']()
    p = s.get('player_position')
    if isinstance(p, dict):
        pos = (int(p.get('x')), int(p.get('y')))
    else:
        pos = (int(p[0]), int(p[1]))
    loc = s.get('location')
    if start_loc is None:
        start_loc = loc
    txt = str(s.get('state_text', '')).lower()
    if loc != start_loc:
        status = 'map_changed'
        break
    if 'context: battle' in txt or 'in battle' in txt:
        status = 'battle'
        break
    if 'context: dialog' in txt:
        status = 'dialogue'
        break
    if pos == (tx, ty):
        status = 'arrived'
        break
    d = tools['get_map_data']()
    g = d.get('grid', [])
    H = len(g)
    W = max(len(r) for r in g) if g else 0
    occ = set()
    for o in d.get('objects', []) or []:
        try:
            if isinstance(o, dict):
                occ.add((int(o.get('x')), int(o.get('y'))))
            else:
                occ.add((int(o[0]), int(o[1])))
        except Exception:
            pass
    def ok(x, y):
        if (x, y) == (tx, ty):
            return 0 <= y < H and 0 <= x < len(g[y])
        if not (0 <= y < H and 0 <= x < len(g[y])):
            return False
        if (x, y) in occ:
            return False
        return g[y][x] not in BLOCK
    prev = {pos: None}
    q = deque([pos])
    while q:
        c = q.popleft()
        if c == (tx, ty):
            break
        for dn, (dx, dy) in DIRS.items():
            n = (c[0] + dx, c[1] + dy)
            if n not in prev and ok(n[0], n[1]):
                prev[n] = (c, dn)
                q.append(n)
    if (tx, ty) not in prev:
        status = 'no_path'
        break
    c = (tx, ty)
    first = None
    while prev[c] is not None:
        pc, dn = prev[c]
        first = dn
        c = pc
    tools['press_buttons'](buttons=[first], reasoning='goto step %s toward (%d,%d)' % (first, tx, ty))
    s2 = tools['get_game_state']()
    p2 = s2.get('player_position')
    if isinstance(p2, dict):
        np2 = (int(p2.get('x')), int(p2.get('y')))
    else:
        np2 = (int(p2[0]), int(p2[1]))
    log.append((first, np2))
    if np2 == pos and s2.get('location') == start_loc:
        fails += 1
        if fails == 1:
            tools['press_buttons'](buttons=[first], reasoning='retry after turn')
        if fails >= 3:
            status = 'blocked'
            break
    else:
        fails = 0
result = {'status': status, 'pos': pos, 'location': loc, 'target': [tx, ty], 'log': log[-15:]}
