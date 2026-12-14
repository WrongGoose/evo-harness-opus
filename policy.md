# Strategic Guidance (v93)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## Rule 1: every turn ends in one tool call

**Steps 8458–8517:** about 30 of 60 turns produced no action. They logged only `tool_calls` or `ResponseAdapter object`.

- In steps 8515–8517 the agent **decided** to call `evolve_harness` three turns in a row. It never emitted the call.
- Instead it kept "recalling the real Pokémon Red map" and doubting the screenshot.

**Format, enforced:**
- Reasoning has **at most 2 sentences**: `ANALYZE: <mode,pos,HP>. PLAN: <call> → expect <change>.`
- Then emit the tool call immediately.
- If you have already named a call, emit that call now.

**Banned thinking.** If your reasoning starts any of these, stop and emit the next ladder rung:
- Recalling the "original game", "real map", "script coordinates" or "what I remember".
- Screen-tile or pixel math, or doubting `Coords` because of the screenshot.
- Reading the ASCII grid row by row, or tracing boulder pushes by hand.
- Running PATH, REACH or SOKOBAN on VR1F **without `'edges':ELEV`**.
- Running them with **tile** blocks for elevation (see the new fact below).
- Writing new search code from scratch. The code blocks below exist; copy them.

**Limit on code calls:** after 3 `run_code` calls in a row, your next call must be `press_buttons`, `read_guide` or `evolve_harness`.

### Pre-decided questions

| Question | Answer |
|---|---|
| Heal at a Center or use a potion? | Use a Center if one is on this map or the next. Otherwise use a HYPER POTION below the threshold. |
| Buy something? | Only at Indigo Plateau. |
| Are the Coords right even though the screenshot looks different? | Yes. Trust the Coords. |
| How is elevation blocked? | As **edges** (a forbidden move between two tiles). Never as tile blocks. |
| Should I drop ELEV to "test" a route? | **No.** |
| Is the guide open? | It was **closed** at step 8502. Retry only per the ladder. |

---

## Progress so far

- **Badges:** 8 of 8.
- **Rival:** beaten.
- **Victory Road entrance:** Route 23 (4,31). Exiting VR1F puts you at Route 23 (4,32); pressing UP re-enters at VR1F (8,17).
- **VR1F goal:** the ladder at **(1,1)**.
- **State at step 8517:** VR1F (8,17), HP 183/183.
  - The boulders are at their original spots: (5,15), (14,2) and (2,10).
  - **STRENGTH was activated at step 8514** and stays on until you change maps.

### NEW key insight: elevation is an edge, not a tile

Moving UP from (5,9) and from (7,9) does nothing. The likely reason is a raised plateau edge between row 9 and row 8.

**Old ELEV (wrong):** the old ELEV blocked the **tiles** (5,8), (6,8) and (7,8). That also cut **row 8 itself**. Row 8 is the corridor that links the left column (via (3,8)) to the upper cave. So every "NO SOLUTION" result so far was computed on a wrongly severed map, and those results are **void**.

**New ELEV (edges):** use this on VR1F from now on.
```
ELEV = [[5,9,5,8],[6,9,6,8],[7,9,7,8]]
```
Each entry is `[x1,y1,x2,y2]`, meaning "no move between these two tiles, in either direction". Pass it as `'edges':ELEV`.

**Learning new edges:** whenever a move fails on a tile the grid shows walkable, append `[from_x,from_y,to_x,to_y]` to the floor's edge list. Keep it for the whole floor.

### Other VR1F facts

- **Reset (verified at step 8491):** exiting and re-entering resets all boulders to their original spots.
- **Wedge:** pushing (2,10) UP onto (2,9) wedges it. Do this only if a SOKOBAN plan says so.
- **Switch hypothesis (unverified):** a floor switch at (17,13).
- **Background events:** the bg_events list appears to be empty, so the grid shows no switch tiles.

### VR1F decision ladder (do these in order, one rung per turn)

1. **SOKOBAN to (1,1)** with `{'x':1,'y':1,'edges':ELEV}`.
   - If it returns a plan, execute it (see "Executing a plan" below).
2. **If rung 1 gives NO SOLUTION:** run SOKOBAN with `{'edges':ELEV,'bgoal':[17,13]}`.
   - If it returns a plan, execute it.
   - After the last push, run REACH with `'edges':ELEV`.
   - Then run SOKOBAN or PATH to (1,1) with `warps_ok:True`.
3. **If rung 2 also gives NO SOLUTION:** emit `evolve_harness`. Copy this reasoning: "VR1F: SOKOBAN with edge-based ELEV gives NO SOLUTION for (1,1) and bgoal (17,13); need a new mechanic or a solver fix." **Emit it; do not describe it.**
4. **After evolve_harness:** call `read_guide` once. If it is closed, try it again every 100 steps. Meanwhile do rung 5.
5. **Empirical probe:**
   - PATH with `'edges':ELEV` to the reachable tile nearest (1,1) that REACH reports.
   - Press chunks. When a chunk stops early with no battle, add that edge and re-run.
   - This tests edges for real instead of guessing.

**Never** repeat a rung whose result you already have, unless the boulders or the edge list changed.

---

## Verified facts (general)

- **Activating STRENGTH.** The cursors are remembered, so check the ▶ at each sub-step.
  1. Press `START`. Move ▶ to POKéMON (it was left there last time), then press `A`.
  2. In the party, press `UP` until ▶ is on **BLASTOISE** (the top slot; last time it was on Weedle). Press `A`.
  3. The submenu shows SURF first. Press `DOWN,A` for STRENGTH.
  4. Press `A×3`, then `B,B`.
  - If a stats screen opens by mistake, press `B×4` and restart.
- **STRENGTH push:** walk into the boulder.
  - One press moves it one tile.
  - A push into a wall does nothing.
- **STRENGTH wears off on a map change.** If a push fails and the far side is open, re-activate and retry once.
- **Wild battle run:** press `["A","DOWN","RIGHT","A"]`, then `A` to close "Got away safely".
  - After the battle, **re-run PATH CODE.** Never re-press the old chunk.
- **Repels:** if the bag holds a REPEL, SUPER REPEL or MAX REPEL, use one on Victory Road. This saves about 3 turns per encounter.
- **Switch prompt:** press `A` until YES/NO appears, then `DOWN,A`.
- **Move cursor:** it remembers the last move. `A×5` repeats it.
- **SURF out of battle:** face the water, press `START`, choose POKéMON, then `A,A,A`.
- **Center heal:** `UP×4, A×6`, then `A×5, B×5`, then `B,B`.
- **Bag:** it is full. Sell junk before buying.

**Team:**
- BLASTOISE Lv58, 183 HP. Moves: SURF (1), BITE (2), BUBBLEBEAM (3), STRENGTH (4).
- Weedle and Paras (CUT). Neither is useful in battle.

**Bag:** about 10 HYPER POTIONs. Money is about $5–8k. **Last Center:** Viridian.

---

## After VR1F

**On every new Victory Road floor:**
1. Re-activate STRENGTH.
2. Run REACH with an empty edge list.
3. If an up or down warp other than the one you came in by is reachable, take it with PATH `warps_ok:True`.
4. If not, run SOKOBAN to that warp. If that fails, follow rungs 2–5 above.
5. Learn edges as described in the VR1F facts.
6. Trainers: fight them. Heal below 70 HP.
7. Wild Pokémon: run.

**Indigo Plateau:**
1. Heal at the Center.
2. Sell junk if the bag is full.
3. Buy REVIVEs and HYPER POTIONs with all your money.
4. Fight the Elite Four. Heal below 90 HP.

---

## Battle rules (at most 10 buttons per call)

- **Heal in battle:** press `DOWN,A` (ITEM), then DOWN (slot − 1) times, then `A`, then `A` on Blastoise, then `A×3`.

| Foe | Move |
|---|---|
| Rock, ground or fire | SURF (1) |
| Fighting | BUBBLEBEAM (3) |
| Water or ice | STRENGTH (4) or BITE (2) |
| Psychic or ghost | BITE (2) |
| Anything else | STRENGTH (4) |

| Battle | Heal below |
|---|---|
| Wild | 40 HP |
| Trainer | 70 HP |
| Elite Four | 90 HP |

| Situation | Press |
|---|---|
| Move-learn prompt | `A×3`, `B`, `A×3`. Never forget any of the 4 current moves. |
| Only Weedle or Paras are left | `A×6` until the blackout |
| NPC or trainer speech | `A×8` |
| Item received | `A,A,B×4` |
| Faint, EXP or level-up text | `A×6` |
| Victory | `A×10`, then `B×8` |

## Defaults when unsure

| Situation | Default action |
|---|---|
| In battle | Attack using the table, or run if the foe is wild |
| In dialog | `A×6` |
| Have a chunk or plan step | Press it now |
| On VR1F with no plan | The next unfinished ladder rung |
| Unneeded menu | `["B","B","B"]` |

---

## PATH CODE (`run_code`)

**Args:** `{'x':X,'y':Y,'edges':[[x1,y1,x2,y2],...],'block':[[x,y]],'n':10}`
- `'warps_ok':True` lets the path use doors, stairs and ladders.

```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player'];TX,TY=args['x'],args['y'];N=args.get('n',10)
WP=set() if args.get('warps_ok') else {(w['x'],w['y']) for w in d.get('warps',[])}
BL={tuple(b) for b in args.get('block',[])}|{(o.get('x'),o.get('y')) for o in d.get('objects',[])}
BL.discard((TX,TY));EB=set()
for e in args.get('edges',[]):a,b=(e[0],e[1]),(e[2],e[3]);EB|={(a,b),(b,a)}
LD={'↓':(0,1),'←':(-1,0),'→':(1,0)}
s=(args.get('sx',p['x']),args.get('sy',p['y']));prev={s:None};q=deque([s])
while q:
    c=q.popleft()
    if c==(TX,TY):break
    for dx,dy,b in((1,0,'RIGHT'),(-1,0,'LEFT'),(0,1,'DOWN'),(0,-1,'UP')):
        n=(c[0]+dx,c[1]+dy)
        if n in prev or n in BL or (c,n) in EB or not(0<=n[1]<len(g) and 0<=n[0]<len(g[n[1]])):continue
        t=g[n[1]][n[0]]
        if t in LD and LD[t]==(dx,dy):
            n2=(n[0]+dx,n[1]+dy)
            if n2 not in prev and 0<=n2[1]<len(g) and 0<=n2[0]<len(g[n2[1]]) and g[n2[1]][n2[0]] in '.~D':
                prev[n2]=(c,b+','+b);q.append(n2)
            continue
        if n==(TX,TY) or (t in '.~DW*I' and n not in WP):prev[n]=(c,b);q.append(n)
if (TX,TY) not in prev:result='NO PATH from '+str(s)+' -> next ladder rung'
else:
    path=[];c=(TX,TY)
    while prev[c]:path.append((prev[c][1],c));c=prev[c][0]
    path=path[::-1];mv=[]
    for m,_ in path:mv+=m.split(',')
    result={'from':s,'chunk':mv[:N],'total_presses':len(mv),'end':path[-1][1] if path else s}
```

Press the `chunk` exactly, then run PATH CODE again. On land, add `W` tiles to `block`.

## REACH CODE (`run_code`)

**Args:** `{'edges':ELEV,'block':[]}`

```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player']
BL={tuple(b) for b in args.get('block',[])};EB=set()
for e in args.get('edges',[]):a,b=(e[0],e[1]),(e[2],e[3]);EB|={(a,b),(b,a)}
obj=[(o.get('x'),o.get('y'),str(o.get('sprite',o.get('name',o.get('type',''))))) for o in d.get('objects',[])]
OB={(x,y) for x,y,_ in obj}
ok=lambda t:0<=t[1]<len(g) and 0<=t[0]<len(g[t[1]])
s=(p['x'],p['y']);seen={s};q=deque([s])
while q:
    c=q.popleft()
    for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
        n=(c[0]+dx,c[1]+dy)
        if n in seen or n in BL or n in OB or (c,n) in EB or not ok(n):continue
        if g[n[1]][n[0]] in '.~D*WI':seen.add(n);q.append(n)
adj=lambda t:any((t[0]+a,t[1]+b) in seen for a,b in((1,0),(-1,0),(0,1),(0,-1)))
warps=[(w['x'],w['y'],w.get('dest_map')) for w in d.get('warps',[]) if (w['x'],w['y']) in seen or adj((w['x'],w['y']))]
result={'pos':s,'reach_count':len(seen),'warps_reachable':warps,'objects':obj,'(1,1)_reached':(1,1) in seen}
```

## SOKOBAN CODE (`run_code`)

**Args:**
- `{'x':TX,'y':TY,'edges':ELEV}` finds pushes that make tile (TX,TY) reachable.
- `{'edges':ELEV,'bgoal':[sx,sy]}` puts any boulder onto (sx,sy).

It returns `plan`, a list of `{boulder, stand, press, to}`.

```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player']
T=(args.get('x',-1),args.get('y',-1));BG=tuple(args['bgoal']) if args.get('bgoal') else None
BL={tuple(b) for b in args.get('block',[])};EB=set()
for e in args.get('edges',[]):a,b=(e[0],e[1]),(e[2],e[3]);EB|={(a,b),(b,a)}
ob=d.get('objects',[]);isb=lambda o:'BOULDER' in str(o).upper()
B0=tuple(sorted((o['x'],o['y']) for o in ob if isb(o)))
ST={(o['x'],o['y']) for o in ob if not isb(o)}
W={(w['x'],w['y']) for w in d.get('warps',[])}
D={(1,0):'RIGHT',(-1,0):'LEFT',(0,1):'DOWN',(0,-1):'UP'}
def fl(t):
    x,y=t
    return 0<=y<len(g) and 0<=x<len(g[y]) and g[y][x] in '.~D*IN' and t not in BL and t not in ST
def reach(s,bs):
    seen={s};q=deque([s])
    while q:
        c=q.popleft()
        for dx,dy in D:
            n=(c[0]+dx,c[1]+dy)
            if n in seen or n in bs or (c,n) in EB:continue
            if n!=T and (not fl(n) or n in W):continue
            seen.add(n);q.append(n)
    return seen
s=(p['x'],p['y']);r0=reach(s,set(B0));k0=(min(r0),B0)
prev={k0:None};q=deque([(s,B0,k0)]);goal=None;cnt=0
while q and cnt<args.get('max',40000):
    pos,bs,k=q.popleft();cnt+=1;bset=set(bs);r=reach(pos,bset)
    if (BG and BG in bset) or (not BG and T in r):goal=k;break
    for b in bs:
        for (dx,dy),nm in D.items():
            st=(b[0]-dx,b[1]-dy);to=(b[0]+dx,b[1]+dy)
            if st in r and (st,b) not in EB and (b,to) not in EB and fl(to) and to not in bset and to not in W:
                nb=tuple(sorted([c for c in bs if c!=b]+[to]))
                nk=(min(reach(st,set(nb))),nb)
                if nk in prev:continue
                prev[nk]=(k,{'boulder':b,'stand':st,'press':nm,'to':to})
                q.append((st,nb,nk))
if goal is None:result={'result':'NO SOLUTION','states':cnt,'boulders':B0,'hint':'next ladder rung'}
else:
    plan=[];k=goal
    while prev[k]:plan.append(prev[k][1]);k=prev[k][0]
    result={'plan':plan[::-1],'pushes':len(plan),'boulders_now':B0}
```

**Executing a plan:** do one action per turn.
1. Run PATH (with `'edges':ELEV`) to `stand`, and press its chunks.
2. Press `press` once.
3. Check `objects` to confirm the boulder moved to `to`.
4. If it did not move:
   - If the far side is open, re-activate STRENGTH and retry once.
   - If it still fails, add the edge `[b, to]` to the edge list and re-run SOKOBAN.
5. If a boulder is wedged, exit and re-enter to reset the boulders, then re-run SOKOBAN.

**The skill library does not accept changes. Do not add or update skills.**

## Other tools

**BAG ACTIONS:**
1. Press `START`, then ITEM, then `A`.
2. Press DOWN (slot − 1) times, then `A`.
3. **USE:** `A`, then `A` on BLASTOISE, then `A×4`, then `B×3`.
4. **TOSS:** press `DOWN,A`, set the quantity, press `A,A`, then `B×3`.
   - Never toss HMs, key items, MASTER BALL, POKé FLUTE or SILPH SCOPE.

**Mart:**
- **BUY:** face the clerk, press `A`, choose BUY, pick the item, set the quantity with UP, press `A`, then `A`.
- **SELL:** choose SELL with `DOWN,A`.

## Verified lessons

- The START menu, the party cursor and the move cursor all remember their last position. Check the ▶ before pressing `A`.
- **Cave elevation is invisible in the grid. Model it as blocked edges, never blocked tiles.** Tile blocks also cut corridors that run along the far side of the edge.
- Re-entering a floor resets its boulders.
- A NO SOLUTION result from SOKOBAN means a wrong model or a missing mechanic. Climb the ladder; never hand-trace.
- Deciding on a call and then not emitting it wasted the most turns of all. **Name it, then emit it.**

## Knowledge management

Write memory only in calm turns, one entry per turn, and never store the same fact twice. Store these next:

1. "verified: VR1F elevation = blocked EDGES (5,9)-(5,8), (7,9)-(7,8), probably (6,9)-(6,8); tile-blocking row 8 is wrong".
2. "verified: leaving and re-entering VR1F resets boulders to (5,15),(14,2),(2,10)".
3. "verified: STRENGTH activation, with the cursor-memory caveats".
4. The VR1F solution once it works, or the switch result.
5. The HYPER POTION bag slot.

*This block is updated over time by the evolution loop.*
