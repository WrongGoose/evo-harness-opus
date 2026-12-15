# Strategic Guidance (v94)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## ▶ NEXT ACTION (do this now unless its result is already in RESULTS FROM PREVIOUS STEP)

**State at step 8541:**
- You are on VR1F at (6,9), HP 183/183.
- STRENGTH is active (activated at step 8514, no map change since).
- The boulders are at their original spots: (5,15), (14,2) and (2,10).

**Already done (never redo these):**
- SOKOBAN to (1,1) with ELEV: NO SOLUTION.
- SOKOBAN with `bgoal (17,13)`: NO SOLUTION.
- `evolve_harness` at step 8518.
- The UP probe from (6,9) failed, so the edge (6,9)-(6,8) is confirmed.

**Do these in order, one per turn:**
1. **`read_guide`.** The harness was rewritten at step 8518, so it may be open now. Use this reasoning: "VR1F: edge-model SOKOBAN finds no solution to (1,1) or to switch (17,13)."
   - If it opens, follow its VR1F section and skip the rest of this list.
   - If it is closed, note how many steps remain and go to step 2.
2. **Run DIAG CODE** (below) once. It answers the open questions in one call:
   - What character is at the switch tile.
   - Which tiles each boulder can actually be pushed to.
   - Where the reachable area stops.
3. **Act on DIAG with the matching rule:**
   - **If `switch_char` is not in `.~D*IN`:** the solver could never push onto it. Re-run SOKOBAN with `{'edges':ELEV,'bgoal':[17,13],'floor':'.~D*IN'+switch_char}`.
   - **If some boulder's `btiles` include a tile next to (17,13):** run SOKOBAN with `bgoal` set to that tile. Then push the boulder the last step by hand.
   - **If `near_1_1` is reachable now:** use PATH with `'edges':ELEV` to it. Then press UP or LEFT toward (1,1) one step at a time, and learn edges as you go.
   - **Otherwise:** run the **stairs probe** (below).

**Stairs probe:**
- **Hypothesis:** the plateau has stairs at about (5,13) and (7,7). Treat this as a guess.
- **Test:** PATH with `'edges':ELEV` to (7,8). If that gives NO PATH, try (7,7).
- **Learning edges:** each time a chunk stops early with no battle, append that edge and re-run PATH.
  - After 3 new edges, re-run SOKOBAN rung 1 with the enlarged edge list.

---

## Rule 1: every turn ends in one tool call

**This is the #1 failure.** In steps 8493–8541 more than half the turns emitted **no call**. Those turns logged `tool_calls` or `ResponseAdapter`.

The time went into three things:
- Pixel and screen-tile math ("48px tiles, origin (2,5)").
- Recalling "the real Pokémon Red map".
- Hand-tracing the left column.

None of it produced an action.

**Format, enforced:**
- Reasoning is **1–2 sentences**: `ANALYZE: <mode,pos,HP>. PLAN: <call> → expect <change>.`
- Then emit the call.
- **If your previous turn emitted no call:** this turn's call is the ▶ NEXT ACTION step you are on. Emit it with zero further analysis.
- **If you have named a call:** emit it immediately. Naming a call without emitting it is the costliest error in this run.

**Banned thinking.** If you catch yourself doing any of these, stop mid-sentence and emit the current NEXT ACTION step:
- Screenshot or pixel coordinate conversion of any kind. The screenshot is only for reading menus and dialog. **Coords are truth.**
- "Original game", "real map", "script coordinates" or "what I recall".
- Reading the ASCII grid row by row, or tracing boulder or player routes by hand. DIAG CODE does this for you.
- Writing new search code. Copy the blocks below.
- Running PATH, REACH or SOKOBAN on VR1F without `'edges':ELEV`.

**Limit on code calls:** after 3 `run_code` calls in a row, your next call must be `press_buttons`, `read_guide` or `evolve_harness`.

### Pre-decided questions

| Question | Answer |
|---|---|
| Are the Coords right even though the screenshot looks different? | Yes. Do not analyze the screenshot. |
| How is elevation blocked? | As **edges** (a forbidden move between two tiles). Never as tile blocks. |
| Should I drop ELEV to "test"? | No. Test edges physically with the stairs probe. |
| Heal at a Center or use a potion? | Use a Center if one is on this map or the next. Otherwise use a HYPER POTION below the threshold. |
| Buy something? | Only at Indigo Plateau. |
| Is the guide open? | Unknown since the step 8518 evolve. Try it now (NEXT ACTION step 1). If it is closed, retry every 100 steps. |

---

## Progress so far

- **Badges:** 8 of 8.
- **Rival:** beaten.
- **Victory Road entrance:** Route 23 (4,31).
  - Exiting VR1F puts you at Route 23 (4,32).
  - Pressing UP from there re-enters at VR1F (8,17).
- **VR1F goal:** the ladder at **(1,1)**.

### VR1F facts

- **Edge list:**
  ```
  ELEV = [[5,9,5,8],[6,9,6,8],[7,9,7,8]]
  ```
  - Each entry is `[x1,y1,x2,y2]`, a move forbidden in both directions.
  - (6,9)-(6,8) was verified at step 8529. (5,9)-(5,8) and (7,9)-(7,8) were seen to fail earlier.
- **Learning edges:** whenever a move fails on a tile the grid shows walkable, with no battle and no dialog, append `[from_x,from_y,to_x,to_y]`. Keep the list for the whole floor.
- **Reset (verified):** exiting and re-entering resets all boulders.
- **Wedge:** pushing (2,10) UP onto (2,9) wedges it, because (2,8) is a wall. Do it only if a SOKOBAN plan says so.
- **Switch hypothesis (unverified):** a floor switch at (17,13).
  - The bg_events list is empty and the grid may draw the switch tile oddly. DIAG checks this.
- **Wild encounters are frequent here:** about one battle every 8 steps.
  - If the bag has any REPEL, use it (see BAG ACTIONS).
  - After any battle, **re-run PATH**. Never re-press the old chunk.

---

## Verified facts (general)

- **Activating STRENGTH** (verified at steps 8511–8514). The cursors are remembered.
  1. Press `START`. Check that ▶ is on POKéMON, then press `A`.
  2. In the party, press `UP` until ▶ is on **BLASTOISE** (the top slot; the cursor was left on Weedle). Press `A`.
  3. Press `DOWN,A` to choose STRENGTH (SURF is listed first).
  4. Press `A`, then `B,B`.
  - If a stats screen opens by mistake, press `B×4` and restart.
- **STRENGTH push:** walk into the boulder. One press moves it one tile. A push into a wall does nothing.
- **STRENGTH wears off on a map change.**
- **Wild battle run:** press `["A","DOWN","RIGHT","A"]`, then `A` to close "Got away safely".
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
3. If an up or down warp other than the one you arrived by is reachable, take it with PATH `warps_ok:True`.
4. If not, run DIAG, then SOKOBAN to that warp.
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
| On VR1F with no plan | The current ▶ NEXT ACTION step |
| Unneeded menu | `["B","B","B"]` |

---

## DIAG CODE (`run_code`)

**Args:** `{'edges':ELEV,'sw':[17,13],'goal':[1,1]}`

Returns:
- `switch_char` and the characters around the switch tile.
- `btiles`: every tile each boulder can be pushed to (pushing one boulder at a time; the other boulders stay where they are).
- `near_1_1`: the reachable tiles closest to the goal.

```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player'];EB=set()
for e in args.get('edges',[]):a,b=(e[0],e[1]),(e[2],e[3]);EB|={(a,b),(b,a)}
F=args.get('floor','.~D*IN');ch=lambda t:g[t[1]][t[0]] if 0<=t[1]<len(g) and 0<=t[0]<len(g[t[1]]) else '#'
ob=d.get('objects',[]);isb=lambda o:'BOULDER' in str(o).upper()
B0=[(o['x'],o['y']) for o in ob if isb(o)];ST={(o['x'],o['y']) for o in ob if not isb(o)}
W={(w['x'],w['y']) for w in d.get('warps',[])};D=[(1,0),(-1,0),(0,1),(0,-1)]
fl=lambda t:ch(t) in F and t not in ST
def reach(s,bs):
    seen={s};q=deque([s])
    while q:
        c=q.popleft()
        for dx,dy in D:
            n=(c[0]+dx,c[1]+dy)
            if n in seen or n in bs or (c,n) in EB or not fl(n) or n in W:continue
            seen.add(n);q.append(n)
    return seen
s=(p['x'],p['y']);R=reach(s,set(B0));bt={}
for b in B0:
    others=set(B0)-{b};seen={(b,s)};q=deque([(b,s)]);tiles={b}
    while q and len(seen)<20000:
        bb,pp=q.popleft();r=reach(pp,others|{bb})
        for dx,dy in D:
            st=(bb[0]-dx,bb[1]-dy);to=(bb[0]+dx,bb[1]+dy)
            if st in r and (st,bb) not in EB and (bb,to) not in EB and fl(to) and to not in others and to not in W:
                k=(to,bb)
                if k not in seen:seen.add(k);tiles.add(to);q.append(k)
    bt[str(b)]=sorted(tiles)
sw=tuple(args.get('sw',[17,13]));G=tuple(args.get('goal',[1,1]))
near=sorted(R,key=lambda t:abs(t[0]-G[0])+abs(t[1]-G[1]))[:5]
result={'pos':s,'switch_char':ch(sw),'switch_neighbors':{str((sw[0]+dx,sw[1]+dy)):ch((sw[0]+dx,sw[1]+dy)) for dx,dy in D},
 'btiles':bt,'reach_count':len(R),'near_1_1':near,'goal_reached':G in R}
```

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
if (TX,TY) not in prev:result='NO PATH from '+str(s)+' -> next NEXT ACTION step'
else:
    path=[];c=(TX,TY)
    while prev[c]:path.append((prev[c][1],c));c=prev[c][0]
    path=path[::-1];mv=[]
    for m,_ in path:mv+=m.split(',')
    result={'from':s,'chunk':mv[:N],'total_presses':len(mv),'end':path[-1][1] if path else s}
```

Press the `chunk` exactly, then check whether the coords equal what you expected.
- If the chunk stopped early with no battle, the last attempted move is a new edge. Add it.
- On land, add `W` tiles to `block`.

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
- Optional `'floor':'.~D*IN?'` extends the set of characters a boulder or player may stand on. Use it when DIAG shows the switch tile drawn with another character.

It returns `plan`, a list of `{boulder, stand, press, to}`. On NO SOLUTION it returns `btiles`.

```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player'];FL=args.get('floor','.~D*IN')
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
    return 0<=y<len(g) and 0<=x<len(g[y]) and g[y][x] in FL and t not in BL and t not in ST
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
s=(p['x'],p['y']);r0=reach(s,set(B0));k0=(min(r0),B0);BT=set(B0)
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
                BT.add(to);prev[nk]=(k,{'boulder':b,'stand':st,'press':nm,'to':to})
                q.append((st,nb,nk))
if goal is None:result={'result':'NO SOLUTION','states':cnt,'boulders':B0,'btiles':sorted(BT),'hint':'next NEXT ACTION step'}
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
   - If it still fails, add the edge `[b, to]` and re-run SOKOBAN.
5. If a boulder is wedged, exit and re-enter to reset the boulders, then re-run SOKOBAN.

**The skill library does not accept changes. Do not add or update skills.**

## Other tools

**BAG ACTIONS:**
1. Press `START`, then ITEM, then `A`.
2. Press DOWN (slot − 1) times, then `A`.
3. **USE:**
   - On a potion: `A`, then `A` on BLASTOISE, then `A×4`, then `B×3`.
   - On a REPEL: `A`, then `A×2`, then `B×3`.
4. **TOSS:** press `DOWN,A`, set the quantity, press `A,A`, then `B×3`.
   - Never toss HMs, key items, MASTER BALL, POKé FLUTE or SILPH SCOPE.

**Mart:**
- **BUY:** face the clerk, press `A`, choose BUY, pick the item, set the quantity with UP, press `A`, then `A`.
- **SELL:** choose SELL with `DOWN,A`.

## Verified lessons

- **Not emitting a call is the worst failure.** About 35 of the last 60 turns were lost to it, mostly to screenshot pixel math and "real map" recall. Neither ever produced an action.
- The START menu, the party cursor and the move cursor all remember their last position. Check the ▶ before pressing `A`.
- **Cave elevation is invisible in the grid. Model it as blocked edges, never blocked tiles.** Test edges physically by walking a PATH chunk and seeing where it stops.
- Re-entering a floor resets its boulders.
- A NO SOLUTION result from SOKOBAN means the grid model is wrong; an unusual switch character or an unknown edge are typical causes. Run DIAG instead of hand-tracing.
- **Run the empirical probe after `evolve_harness`.** It produced the only new fact in this window, the confirmed (6,9) edge.

## Knowledge management

Write memory only in calm turns, one entry per turn, and never store the same fact twice. Store these next:

1. "verified: VR1F edge (6,9)-(6,8) blocked (UP probe, step 8529); edges (5,9)-(5,8) and (7,9)-(7,8) also failed".
2. "verified: leaving and re-entering VR1F resets boulders to (5,15),(14,2),(2,10)".
3. "verified: STRENGTH activation = START, POKéMON, UP to Blastoise, A, DOWN,A, A, B,B".
4. The DIAG result (`switch_char`, `btiles` summary).
5. The VR1F solution once it works.

*This block is updated over time by the evolution loop.*
