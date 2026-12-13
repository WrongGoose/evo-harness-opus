"""nav_to_robust

Guarded BFS navigation. Args: x, y, exit_dir (optional; pressed once after arriving to cross a map edge), max_moves (default 300), fight_battles (default True). The code never assumes 'grid' exists. If the grid is missing because of a battle or dialogue, it presses A,A,A until the grid returns, then replans. It walks . ~ D I tiles and always allows the target tile. It jumps DOWN over ↓ ledges and lands 2 tiles down. It replans every 6 steps and detects being stuck. Returns status: arrived, map_changed, no_path, stuck, battle or max_moves.

effectiveness: high
"""
import collections
tx = int(args['x']); ty = int(args['y'])
exit_dir = args.get('exit_dir')
max_moves = int(args.get('max_moves', 300))
fight = args.get('fight_battles', True)
D = {'UP': (0, -1), 'DOWN': (0, 1), 'LEFT': (-1, 0), 'RIGHT': (1, 0)}
WALK = '.~DI'
log = []; moves = 0; status = 'max_moves'; stuck = 0; loc0 = None; last = None
for it in range(100):
    st = tools['get_game_state']()
    pp = st.get('player_position')
    if isinstance(pp, dict):
        px, py = int(pp['x']), int(pp['y'])
    else:
        px, py = int(pp[0]), int(pp[1])
    loc = st.get('location')
    if loc0 is None:
        loc0 = loc
    if loc != loc0:
        status = 'map_changed'; log.append('map changed to ' + str(loc)); break
    if (px, py) == (tx, ty):
        status = 'arrived'; break
    if moves >= max_moves:
        break
    if last == (px, py):
        stuck += 1
        if stuck >= 4:
            status = 'stuck'; break
    else:
        stuck = 0
    last = (px, py)
    try:
        md = tools['get_map_data']()
    except Exception:
        md = None
    grid = md.get('grid') if isinstance(md, dict) else None
    if not grid:
        if not fight:
            status = 'battle'; break
        for k in range(25):
            tools['press_buttons'](buttons=['A', 'A', 'A'], reasoning='nav: clear battle/dialog interrupt')
            try:
                m2 = tools['get_map_data']()
            except Exception:
                m2 = None
            if isinstance(m2, dict) and m2.get('grid'):
                break
        log.append('interrupt handled')
        last = None
        continue
    H = len(grid)
    prev = {(px, py): None}
    q = collections.deque([(px, py)])
    found = False
    while q:
        cx, cy = q.popleft()
        if (cx, cy) == (tx, ty):
            found = True; break
        for dn, (dx, dy) in D.items():
            nx, ny = cx + dx, cy + dy
            if not (0 <= ny < H and 0 <= nx < len(grid[ny])):
                continue
            c = grid[ny][nx]
            if c == '↓':
                if dn != 'DOWN':
                    continue
                ny2 = ny + 1
                if not (0 <= ny2 < H and nx < len(grid[ny2])):
                    continue
                if grid[ny2][nx] not in WALK and (nx, ny2) != (tx, ty):
                    continue
                ny = ny2
            elif (nx, ny) != (tx, ty) and c not in WALK:
                continue
            if (nx, ny) in prev:
                continue
            prev[(nx, ny)] = ((cx, cy), dn)
            q.append((nx, ny))
    if not found:
        status = 'no_path'; break
    path = []
    node = (tx, ty)
    while prev[node] is not None:
        p, dn = prev[node]
        path.append(dn)
        node = p
    path.reverse()
    for dn in path[:6]:
        tools['press_buttons'](buttons=[dn], reasoning='nav step')
        moves += 1
        s2 = tools['get_game_state']()
        if s2.get('location') != loc0:
            break
if status == 'arrived' and exit_dir:
    tools['press_buttons'](buttons=[exit_dir], reasoning='cross map edge')
    log.append('exit ' + exit_dir)
st = tools['get_game_state']()
result = {'status': status, 'log': log, 'moves': moves, 'pos': st.get('player_position'), 'location': st.get('location')}
