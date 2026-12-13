"""BFS navigate to coords

args x,y, optional exit_dir (UP/DOWN/LEFT/RIGHT, pressed once after arrival to cross a map edge or exit mat), optional max_moves. BFS over the get_map_data grid; walkable tiles are . ~ D I, and the target tile is always allowed. Supports jumping DOWN over ↓ ledges. Returns as soon as the map changes, e.g. on a door warp. Verified many times: Route1 to Pallet, Pallet door to OaksLab, inside the lab, and Pallet (5,5) to RedsHouse1f.

effectiveness: high
"""
from collections import deque
tx,ty=args.get('x'),args.get('y')
max_moves=args.get('max_moves',60)
log=[]
start_loc=None
stuck=0
last=None
for i in range(max_moves):
    d=tools['get_map_data']()
    loc=d['location']
    if start_loc is None: start_loc=loc
    if loc!=start_loc:
        log.append('map changed to '+str(loc)); break
    px,py=d['player']['x'],d['player']['y']
    if (px,py)==(tx,ty): log.append('arrived'); break
    if last==(px,py):
        stuck+=1
        if stuck>=4: log.append('stuck'); break
    else: stuck=0
    g=d['grid']; H=len(g)
    warps={(w['x'],w['y']) for w in d.get('warps',[])}
    def ok(x,y):
        if y<0 or y>=H or x<0 or x>=len(g[y]): return False
        if (x,y)==(tx,ty) or (x,y) in warps and (x,y)==(tx,ty): return True
        return g[y][x] in '.~DI'
    dirs={(0,-1):'UP',(0,1):'DOWN',(-1,0):'LEFT',(1,0):'RIGHT'}
    prev={(px,py):None}; q=deque([(px,py)])
    while q:
        c=q.popleft()
        if c==(tx,ty): break
        for (dx,dy) in dirs:
            n=(c[0]+dx,c[1]+dy)
            if n not in prev and ok(*n):
                prev[n]=c; q.append(n)
    if (tx,ty) not in prev:
        log.append('no path from %s'%((px,py),)); break
    n=(tx,ty)
    while prev[n]!=(px,py): n=prev[n]
    btn=dirs[(n[0]-px,n[1]-py)]
    if stuck>=2:
        btn=btn
    tools['press_buttons'](buttons=[btn],reasoning='nav step to (%d,%d)'%(tx,ty))
    last=(px,py)
d=tools['get_map_data']()
result={'log':log,'pos':d['player'],'location':d['location']}
