"""BFS navigate to coords

args x,y, optional exit_dir (UP/DOWN/LEFT/RIGHT pressed once after arrival to cross map edge), max_moves. BFS over get_map_data grid; walkable . ~ D I, target tile always allowed; supports jumping DOWN over ↓ ledges. Returns status interrupted if grid missing (battle/dialog started). Never crashes (try/except).

effectiveness: medium
"""
from collections import deque
tx,ty=args.get('x'),args.get('y')
max_moves=args.get('max_moves',60)
exit_dir=args.get('exit_dir')
log=[];start_loc=None;stuck=0;last=None;status='running'
try:
    for i in range(max_moves):
        d=tools['get_map_data']()
        g=d.get('grid') if isinstance(d,dict) else None
        if not g:
            status='interrupted';log.append('no grid - battle/dialog?');break
        loc=d.get('location')
        if start_loc is None: start_loc=loc
        if loc!=start_loc:
            status='map_changed';log.append('map changed to '+str(loc));break
        px,py=d['player']['x'],d['player']['y']
        if (px,py)==(tx,ty):
            status='arrived'
            if exit_dir:
                tools['press_buttons'](buttons=[exit_dir],reasoning='cross edge '+exit_dir)
            break
        if last==(px,py):
            stuck+=1
            if stuck>=4: status='stuck';break
        else: stuck=0
        H=len(g)
        def tile(x,y):
            if y<0 or y>=H or x<0 or x>=len(g[y]): return None
            return g[y][x]
        def ok(x,y):
            t=tile(x,y)
            if t is None: return False
            if (x,y)==(tx,ty): return True
            return t in '.~DI'
        dirs={(0,-1):'UP',(0,1):'DOWN',(-1,0):'LEFT',(1,0):'RIGHT'}
        prev={(px,py):None};q=deque([(px,py)])
        while q:
            c=q.popleft()
            if c==(tx,ty): break
            for (dx,dy),b in dirs.items():
                n=(c[0]+dx,c[1]+dy)
                if dy==1 and tile(*n)=='↓':
                    n=(c[0],c[1]+2)
                    if n not in prev and ok(*n):
                        prev[n]=(c,b);q.append(n)
                    continue
                if n not in prev and ok(*n):
                    prev[n]=(c,b);q.append(n)
        if (tx,ty) not in prev:
            status='no_path';log.append('no path from %s'%((px,py),));break
        n=(tx,ty)
        while prev[n][0]!=(px,py): n=prev[n][0]
        btn=prev[n][1]
        tools['press_buttons'](buttons=[btn],reasoning='nav step to (%d,%d)'%(tx,ty))
        last=(px,py)
except Exception as e:
    status='error';log.append(repr(e))
pos=None
try:
    d=tools['get_map_data']();pos=(d['player']['x'],d['player']['y'],d.get('location'))
except Exception as e:
    log.append('final '+repr(e))
result={'status':status,'log':log,'pos':pos}
