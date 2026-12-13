"""nav_to_robust

Battle-safe BFS navigation. Use instead of nav_to on routes and in forests with grass. When get_map_data has no 'grid' (wild battle or dialog), it presses A batches to fight with the first move and clear text, then re-plans; the built-in nav_to crashes with 'grid' in that case. Retries when a press only turns the player, marks persistently blocked tiles, and stops on map change. Args: x, y, optional exit_dir ('UP'/'DOWN'/'LEFT'/'RIGHT') pressed after arrival to cross a map edge or door, max_iters, blocked (string of blocked grid chars).

effectiveness: medium
"""
import collections
tx=int(args['x']); ty=int(args['y'])
max_iters=int(args.get('max_iters',300))
blocked_chars=set(args.get('blocked','#XWN~T'))
exit_dir=args.get('exit_dir')
if exit_dir:
    exit_dir=str(exit_dir).upper()
    exit_dir={'NORTH':'UP','SOUTH':'DOWN','WEST':'LEFT','EAST':'RIGHT'}.get(exit_dir,exit_dir)
bad=set()
fails={}
log=[]
start_loc=None
battles=0
result=None
for it in range(max_iters):
    md=tools['get_map_data']()
    if (not isinstance(md,dict)) or ('grid' not in md) or (not md.get('grid')):
        tools['press_buttons'](buttons=['A','A','A'],reasoning='nav_to_robust: battle/dialog active, A to fight/clear')
        battles+=1
        if battles>80:
            result={'status':'stuck_in_battle','log':log[-10:]}
            break
        continue
    st=tools['get_game_state']()
    loc=st.get('location')
    if start_loc is None:
        start_loc=loc
    elif loc!=start_loc:
        result={'status':'map_changed','location':loc,'pos':st.get('player_position'),'log':log[-10:]}
        break
    p=st.get('player_position')
    if isinstance(p,dict):
        px,py=int(p['x']),int(p['y'])
    else:
        px,py=int(p[0]),int(p[1])
    if (px,py)==(tx,ty):
        if exit_dir:
            tools['press_buttons'](buttons=[exit_dir,exit_dir],reasoning='nav_to_robust: cross exit')
            st2=tools['get_game_state']()
            result={'status':'arrived_exit','location':st2.get('location'),'pos':st2.get('player_position')}
        else:
            result={'status':'arrived','pos':[px,py],'location':loc}
        break
    grid=md['grid']
    H=len(grid)
    prev={(px,py):None}
    q=collections.deque([(px,py)])
    found=False
    while q:
        c=q.popleft()
        if c==(tx,ty):
            found=True
            break
        for d in ((0,-1),(0,1),(-1,0),(1,0)):
            n=(c[0]+d[0],c[1]+d[1])
            if n in prev or n in bad:
                continue
            if n[1]<0 or n[1]>=H or n[0]<0 or n[0]>=len(grid[n[1]]):
                continue
            if n!=(tx,ty) and grid[n[1]][n[0]] in blocked_chars:
                continue
            prev[n]=c
            q.append(n)
    if not found:
        result={'status':'no_path','pos':[px,py],'location':loc,'log':log[-10:]}
        break
    node=(tx,ty)
    while prev[node]!=(px,py):
        node=prev[node]
    dx=node[0]-px; dy=node[1]-py
    btn='RIGHT' if dx==1 else 'LEFT' if dx==-1 else 'DOWN' if dy==1 else 'UP'
    tools['press_buttons'](buttons=[btn],reasoning='nav_to_robust step toward (%d,%d)'%(tx,ty))
    st=tools['get_game_state']()
    p2=st.get('player_position')
    if isinstance(p2,dict):
        qx,qy=int(p2['x']),int(p2['y'])
    else:
        qx,qy=int(p2[0]),int(p2[1])
    if (qx,qy)==(px,py) and st.get('location')==loc:
        md2=tools['get_map_data']()
        if isinstance(md2,dict) and md2.get('grid'):
            fails[node]=fails.get(node,0)+1
            if fails[node]>=3:
                bad.add(node)
                log.append('blocked %s'%(node,))
if result is None:
    st=tools['get_game_state']()
    result={'status':'max_iters','pos':st.get('player_position'),'location':st.get('location'),'log':log[-10:]}
