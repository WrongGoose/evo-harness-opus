# Strategic Guidance (v91)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## The most important rule: every turn ends in one tool call

**Steps 8352–8370: 15 of 19 turns produced no action.** Several turns logged only `ResponseAdapter object`. The agent stood at Victory Road 1F (8,17) and kept doing two things:
- hand-tracing boulder pushes cell by cell ("push (2,10) up to (2,9), but (2,8) is a wall, so check row 10…");
- comparing the screenshot with the reported coordinates.

The puzzle was then hand-solved badly. The boulder at (2,10) was pushed into a dead corner at (2,9), and it is now useless.

**Banned thinking.** These are never allowed:
- Screen-tile or pixel math, or doubting the Coords because of the screenshot.
- Recalling map layouts, switches or coordinates from memory of the real game.
- Reading the ASCII grid row by row, or simulating boulder pushes in your head.
- Writing your own new search code. The tools below already exist and work.

If you notice yourself doing any of these, **stop and call SOKOBAN CODE, REACH CODE or PATH CODE.**

How to avoid empty turns:
- Write reasoning in this form, **2 sentences at most**: `ANALYZE: <mode,pos,HP>. PLAN: <call> → expect <change>.`
- Then emit **exactly one tool call**. A long reasoning block with no call is the failure you must avoid.
- **If you have a computed path or push plan, press its next chunk now.** Do not re-plan.
- **Boulder puzzle, or the target is unreachable:** call SOKOBAN CODE. Do not reason about pushes yourself.
- **If you are unsure:** use the "Defaults when unsure" table.

### Pre-decided questions (do not debate these)

| Question | Answer |
|---|---|
| Heal at a Center or use a potion? | Walk to the Center if one is on this map or the next. Otherwise use a HYPER POTION below the threshold. |
| Buy something? | Only at Indigo Plateau (Step 4). |
| Write memory now? | Only from the list at the bottom, one per calm turn. Never while a path or push plan is half-done. |
| How do I solve the boulder puzzle? | Run SOKOBAN CODE and follow its `plan`. Never trace pushes by hand. |
| Are the Coords right even though the screenshot looks different? | Yes. Trust the Coords. |

---

## Progress so far

- **Badges:** 8 of 8.
- **Rival:** beaten.
- **Route 23:** done. The Victory Road entrance is the door at **Route 23 (4,31)**.
- **Victory Road 1F:** you arrive at (8,17).
  - **Target:** the ladder at **(1,1)**, top-left. It is not reachable yet.
  - **Verified dead end:** the plateau around (5,9)–(5,13). Moving UP from (5,9) does nothing. Keep **(5,8) in `block`** on this floor.
- **Step 8400:** at VR1F **(5,14)**, full HP, STRENGTH active.
  - The boulder at **(2,9)** is wedged against a wall and is useless.
  - Another boulder was pushed from (5,15) to **(5,16)**.
  - The last plan was to push (5,16) RIGHT from (4,16). **Run SOKOBAN CODE first instead** of guessing.
- **If SOKOBAN CODE returns NO SOLUTION** (probably because of the wedged boulder): leave VR1F through the entrance warp, re-enter, and check `objects`. **Hypothesis:** this resets the boulders. Then re-activate STRENGTH and run SOKOBAN CODE again.
- **Last Center used:** Viridian.
- **Team:**
  - BLASTOISE Lv58, 183 HP. Moves: SURF (1), BITE (2), BUBBLEBEAM (3), STRENGTH (4).
  - Weedle Lv3 and Paras Lv9 (knows CUT). Neither is useful in battle.
- **Bag:** full, with about 10 HYPER POTIONs. Money is about $5–8k.

### Verified facts

- **Activating STRENGTH (verified at step 8386):**
  1. Press `START` and check the cursor. From POKéDEX, `DOWN,A` opens POKéMON.
  2. Press `A` on Blastoise.
  3. The submenu shows SURF first. Press `DOWN,A` for STRENGTH.
  4. Press `A×3`, then `B,B`.
- **STRENGTH push (verified):** once STRENGTH is active, walk into the boulder.
  - One press moves it one tile, and you stay on your tile. Your next press steps you forward.
  - A push into a wall does nothing.
  - (2,10)→(2,9) moved with UP, and (5,15)→(5,16) moved with DOWN.
- **STRENGTH wore off between step 8300 and step 8380.** The cause is unknown; it may be a map change or a battle. **If a push does nothing and the far side is open, re-activate STRENGTH and try once more.**
- **Wild battle run:** `["A","DOWN","RIGHT","A","A","A"]`. If you are still in battle, press `["DOWN","RIGHT","A"]`, then `A` to close "Got away safely".
- **Switch prompt** ("Will RED change POKéMON?"): press `A` until YES/NO appears, then `DOWN,A`.
- **Move cursor:** it remembers the last move used. `A×5` repeats that move.
- **Badge guards:** `A×8`, then `A×6`.
- **SURF out of battle:** face the water, press `START`, choose POKéMON, then `A,A,A`.
- **Center heal:** `UP×4, A×6`, then `A×5, B×5`, then `B,B`.
- **Cinnabar Mart:** HYPER POTION is row 3 of BUY at $1500. A full bag blocks purchases; SELL junk first.
- **"Same location as 2 steps ago" warnings** after `run_code` steps are normal.
- **The grid marks your own tile `I`.** Any code you write must treat `I` as floor. This bug broke the agent's homemade search at step 8351.

---

## Immediate plan

### Step 3 (now): Victory Road

1. **Run SOKOBAN CODE** with `{'x':1,'y':1,'block':[[5,8]]}`.
   - If `state_text` or the JSON lists a floor switch tile, you may also try `{'bgoal':[sx,sy], ...}` to get a boulder onto it.
2. **If it returns a `plan`:** do one push per turn.
   1. Run PATH CODE to the push's `stand` tile.
   2. Press its `press` direction **once**.
   3. Check that the boulder in `objects` moved to `to`. The next PATH CODE or REACH CODE result shows this.
   4. If the boulder did not move: re-activate STRENGTH and press once more. If it still does not move, add the `to` tile to `block` and re-run SOKOBAN CODE.
3. **After the last push:** run PATH CODE to (1,1) with `warps_ok:True`.
4. **If it returns NO SOLUTION:** first try SOKOBAN CODE with `bgoal` for any switch-like tile. Otherwise do the floor reset (see Progress), then run it again.
5. **If a move is blocked where the grid shows walkable** (an elevation edge): add the tile to `block` and re-run the tool.
6. **On every new floor:**
   1. Re-activate STRENGTH.
   2. Run REACH CODE.
   3. If an up or down warp other than the one you came in by is reachable, take it.
   4. If not, run SOKOBAN CODE to that warp.
7. **Trainers:** fight them. Heal below 70 HP.
8. **Wild Pokémon:** run.

### Step 4: Indigo Plateau

1. Heal at the Center.
2. Sell junk if the bag is full.
3. Buy REVIVEs and HYPER POTIONs with all your money.
4. Fight the Elite Four. Heal below 90 HP.

---

## Battle rules (at most 10 buttons per call)

- **Reuse the last move:** `A×5`. To pick another, use UP or DOWN from the remembered slot.
- **Heal in battle:** press `DOWN,A` (ITEM), then DOWN (slot − 1) times to reach HYPER POTION, then `A`, then `A` on Blastoise, then `A×3`.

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
| Only Weedle or Paras are left | `A×6` until the blackout, then heal. |
| NPC or trainer speech | `A×8` |
| Item received | `A,A,B×4` |
| Faint, EXP or level-up text | `A×6` |
| Victory | `A×10`, then `B×8` |
| Bag full | `B×4`, then sell or toss junk |

---

## General turn rules

1. **Overworld or cave:** the call is PATH CODE, the next chunk, REACH CODE or SOKOBAN CODE.
2. **Battle or dialog:** the call is `press_buttons`.
3. **Position:** use `Coords` only.
4. **If the same failure happens 3 times:** change the target, the block list or the method.
5. **After a location change or blackout:** run REACH CODE.

## Defaults when unsure

| Situation | Default action |
|---|---|
| In battle | Attack using the table |
| In dialog | `A×6` |
| Target known and reachable | PATH CODE with `n:10` |
| Target not reachable, or boulders in the way | SOKOBAN CODE |
| Just warped, or no target | REACH CODE |
| Unneeded menu | `["B","B","B"]` |

---

## PATH CODE (`run_code`)

**Args:** `{'x':X,'y':Y,'block':[[x,y],...],'n':10}`
- `'warps_ok':True` lets the path use doors, stairs and ladders.
- Objects are blocked automatically. The target tile is always allowed.

```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player'];TX,TY=args['x'],args['y'];N=args.get('n',10)
WP=set() if args.get('warps_ok') else {(w['x'],w['y']) for w in d.get('warps',[])}
BL={tuple(b) for b in args.get('block',[])}|{(o.get('x'),o.get('y')) for o in d.get('objects',[])}
BL.discard((TX,TY))
LD={'↓':(0,1),'←':(-1,0),'→':(1,0)}
s=(args.get('sx',p['x']),args.get('sy',p['y']));prev={s:None};q=deque([s])
while q:
    c=q.popleft()
    if c==(TX,TY):break
    for dx,dy,b in((1,0,'RIGHT'),(-1,0,'LEFT'),(0,1,'DOWN'),(0,-1,'UP')):
        n=(c[0]+dx,c[1]+dy)
        if n in prev or n in BL or not(0<=n[1]<len(g) and 0<=n[0]<len(g[n[1]])):continue
        t=g[n[1]][n[0]]
        if t in LD and LD[t]==(dx,dy):
            n2=(n[0]+dx,n[1]+dy)
            if n2 not in prev and 0<=n2[1]<len(g) and 0<=n2[0]<len(g[n2[1]]) and g[n2[1]][n2[0]] in '.~D':
                prev[n2]=(c,b+','+b);q.append(n2)
            continue
        if n==(TX,TY) or (t in '.~DW*I' and n not in WP):prev[n]=(c,b);q.append(n)
if (TX,TY) not in prev:result='NO PATH from '+str(s)+' -> run REACH or SOKOBAN CODE'
else:
    path=[];c=(TX,TY)
    while prev[c]:path.append((prev[c][1],c));c=prev[c][0]
    path=path[::-1];mv=[]
    for m,_ in path:mv+=m.split(',')
    result={'from':s,'chunk':mv[:N],'total_presses':len(mv),'end':path[-1][1] if path else s}
```

Press the `chunk` exactly, then run PATH CODE again. On land, add `W` tiles to `block`.

## REACH CODE (`run_code`)

**Args:** `{'block':[[x,y],...]}`. On VR1F, always include `[5,8]`.

```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player']
BL={tuple(b) for b in args.get('block',[])}
obj=[(o.get('x'),o.get('y'),str(o.get('sprite',o.get('name',o.get('type',''))))) for o in d.get('objects',[])]
OB={(x,y) for x,y,_ in obj}
ok=lambda t:0<=t[1]<len(g) and 0<=t[0]<len(g[t[1]])
s=(p['x'],p['y']);seen={s};q=deque([s])
while q:
    c=q.popleft()
    for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
        n=(c[0]+dx,c[1]+dy)
        if n in seen or n in BL or n in OB or not ok(n):continue
        if g[n[1]][n[0]] in '.~D*WI':seen.add(n);q.append(n)
adj=lambda t:any((t[0]+a,t[1]+b) in seen for a,b in((1,0),(-1,0),(0,1),(0,-1)))
warps=[(w['x'],w['y'],w.get('dest_map')) for w in d.get('warps',[]) if (w['x'],w['y']) in seen or adj((w['x'],w['y']))]
result={'pos':s,'reach_count':len(seen),'warps_reachable':warps,'objects':obj}
```

## SOKOBAN CODE (`run_code`): solves boulder puzzles

**Args:**
- `{'x':TX,'y':TY,'block':[[5,8]]}` finds pushes that make tile (TX,TY) reachable.
- Add `'bgoal':[sx,sy]` to find pushes that put any boulder on (sx,sy) instead.

It returns `plan`, a list of `{boulder, stand, press, to}`, in order.

```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player']
T=(args.get('x',-1),args.get('y',-1));BG=tuple(args['bgoal']) if args.get('bgoal') else None
BL={tuple(b) for b in args.get('block',[])}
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
            if n in seen or n in bs or not fl(n) and n!=T:continue
            if n in W and n!=T:continue
            seen.add(n);q.append(n)
    return seen
s=(p['x'],p['y']);r0=reach(s,set(B0));k0=(min(r0),B0)
prev={k0:None};q=deque([(s,B0,k0)]);goal=None;cnt=0
while q and cnt<args.get('max',30000):
    pos,bs,k=q.popleft();cnt+=1;bset=set(bs);r=reach(pos,bset)
    if (BG and BG in bset) or (not BG and T in r):goal=k;break
    for b in bs:
        for (dx,dy),nm in D.items():
            st=(b[0]-dx,b[1]-dy);to=(b[0]+dx,b[1]+dy)
            if st in r and fl(to) and to not in bset and to not in W:
                nb=tuple(sorted([c for c in bs if c!=b]+[to]))
                nk=(min(reach(st,set(nb))),nb)
                if nk in prev:continue
                prev[nk]=(k,{'boulder':b,'stand':st,'press':nm,'to':to})
                q.append((st,nb,nk))
if goal is None:result={'result':'NO SOLUTION','states':cnt,'boulders':B0,'hint':'try bgoal on a switch tile, or exit+re-enter floor to reset boulders'}
else:
    plan=[];k=goal
    while prev[k]:plan.append(prev[k][1]);k=prev[k][0]
    result={'plan':plan[::-1],'pushes':len(plan),'boulders_now':B0}
```

How to use it:
- Do one push per turn. Run PATH CODE to `stand`, press `press` once, and verify the boulder moved to `to`.
- If the result deviates from the plan, re-run SOKOBAN CODE from the new state.
- If the grid ever shows no boulders in `objects`, the boulder sprite name may differ. Run `result=tools['get_map_data']()['objects']` once and look at the names.

**The skill library does not accept changes. Do not add or update skills.**

## Other tools

**BAG ACTIONS:**
1. Press `START`, then ITEM, then `A`.
2. Press DOWN (slot − 1) times, then `A`.
3. **USE:** `A`, then `A` on BLASTOISE, then `A×4`, then `B×3`.
4. **TOSS:** press `DOWN,A`, set the full stack, press `A,A`, then `B×3`. Never toss HMs, key items, MASTER BALL, POKé FLUTE or SILPH SCOPE.

**Mart:**
- **BUY:** face the clerk, press `A`, choose BUY, select the item, set the quantity with UP, press `A`, then `A`.
- **SELL:** choose SELL with `DOWN,A`.

## Verified lessons

- The START menu and the move cursor remember their last position. Check where the ▶ is before pressing `A`.
- Beaten trainers and guards block their tile.
- **The cave grid does not show elevation.** A blocked "walkable" tile goes into `block`.
- **A boulder pushed against a wall in a 1-wide corridor is lost** (for example (2,9)). Only push what SOKOBAN CODE's plan says.
- **Hand-tracing, pixel math, screenshot doubts and homemade search code cost 40+ empty turns. The provided tools are always the answer.**

## Knowledge management

Write memory only in calm moments, one entry per turn, and never store the same fact twice.

Store these next:
1. "verified: STRENGTH activation and push". Use the sequence and push behaviour from the Verified facts section.
2. "VR1F solution: pushes …; ladder (1,1) → 2F", once it works.
3. "verified or false: re-entering a floor resets boulders", once tested.
4. The VR floor warps you used.
5. The HYPER POTION bag slot.

*This block is updated over time by the evolution loop.*
