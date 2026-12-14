# Strategic Guidance (v92)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## The most important rule: every turn ends in one tool call

**Steps 8451–8500: 20 of 50 turns produced no action.** They logged only `tool_calls` or `ResponseAdapter object`. In those turns the agent did these things instead of acting:
- converted screenshot pixels into tiles ("10x9 at 16px scaled to 48px…");
- hand-traced the left column of the grid;
- re-ran the solvers **with no block list**. That gives a fake "reachable, 0 pushes" answer, because the route goes through the elevation wall at (5,8).

**Banned thinking.** These are never allowed:
- Screen-tile or pixel math, or doubting the Coords because of the screenshot.
- Reading the ASCII grid row by row, or simulating boulder pushes in your head.
- Running PATH, REACH or SOKOBAN CODE on VR1F **without the elevation block list**.
- Writing your own new search code. The tools below already exist and work.

How to avoid empty turns:
- Write reasoning in this form, **2 sentences at most**: `ANALYZE: <mode,pos,HP>. PLAN: <call> → expect <change>.`
- Then emit **exactly one tool call**.
- **Limit on code calls:** after **3 `run_code` calls in a row** without a `press_buttons`, your next call **must** be `press_buttons` or `read_guide`.
- **If you have a computed path or push plan, press its next chunk now.** Do not re-plan.
- **If you are unsure:** follow the "VR1F decision ladder" below, rung by rung.

### Pre-decided questions (do not debate these)

| Question | Answer |
|---|---|
| Heal at a Center or use a potion? | Walk to the Center if one is on this map or the next. Otherwise use a HYPER POTION below the threshold. |
| Buy something? | Only at Indigo Plateau (Step 4). |
| Write memory now? | Only from the list at the bottom, one per calm turn. |
| How do I solve the boulder puzzle? | Follow the VR1F decision ladder. Never trace pushes by hand. |
| Are the Coords right even though the screenshot looks different? | Yes. Trust the Coords. |
| Should I drop the elevation block list to "test" something? | **No.** That was already tested. It gives a fake route through (5,8). |

---

## Progress so far

- **Badges:** 8 of 8.
- **Rival:** beaten.
- **Route 23:** done. The Victory Road entrance door is at **Route 23 (4,31)**. Exiting VR1F puts you at Route 23 (4,32); pressing UP re-enters at VR1F (8,17).
- **Victory Road 1F target:** the ladder at **(1,1)**.
- **Step 8500:** at VR1F **(8,17)**, full HP.
  - The boulders were **just reset** to their original spots: (5,15), (14,2) and (2,10).
  - STRENGTH is probably **off**, because the map changed.

### VR1F verified facts

- **Elevation walls.** Moving UP from (5,9) and from (7,9) does nothing.
  - Always use **`ELEV = [[5,8],[6,8],[7,8]]`** as the block list on VR1F.
  - The plateau around (5,9)–(7,9) is a **dead end**. Do not walk there again.
- **Plain pushing fails.** SOKOBAN CODE to (1,1) with ELEV returns **NO SOLUTION** (about 3070 states). No order of plain pushes reaches (1,1).
- **Hypothesis to test now:** a **floor switch** opens a barrier somewhere.
  - The grid does not mark switch tiles.
  - Prior belief, which is **unverified**: the switch is at **(17,13)**.
  - Test it with `bgoal`. This is one cheap test, not a fact.
- **Verified at step 8491:** exiting and re-entering VR1F **resets all boulders**. Use this whenever a boulder gets wedged.
- **Wedged-boulder risk:** pushing (2,10) UP wedges it at (2,9). Never do this unless the plan says so.

### VR1F decision ladder (do these in order and do not skip)

1. **Re-activate STRENGTH** (sequence below). Then go to rung 2.
2. **Find the switch tile:** run SOKOBAN CODE with `{'x':1,'y':1,'block':ELEV,'bgoal':[17,13]}`.
   - **If it returns a plan:** do one push per turn. After the last push, run **REACH CODE** with ELEV.
   - If `reach_count` grew, or a new warp appeared, run PATH CODE to (1,1) with `warps_ok:True`.
   - Store memory: "verified: switch (17,13) opens VR1F".
3. **If rung 2 returns NO SOLUTION, or the switch did nothing:** run this code once to look for switch hints.
   ```python
   s=tools['get_game_state']()['state_text'];result=[l for l in s.split('\n') if any(k in l.upper() for k in ('BG_EVENT','SWITCH','COORD','SCRIPT'))][:15]
   ```
   Try `bgoal` on any candidate tile it lists, one candidate per turn.
4. **If you still have nothing:** call **`read_guide`**. VR1F has now cost more than 150 steps, which is exactly what the guide is for. Do what it says. Translate any coordinates it gives into PATH or SOKOBAN args.
5. **If the guide is closed:** run **`evolve_harness`**. Its reasoning must say: "VR1F: plain pushes unsolvable, switch location unknown."

**Never** repeat a rung whose result you already have, unless the boulder positions have changed.

---

## Verified facts (general)

- **Activating STRENGTH (verified):**
  1. Press `START` and check the cursor. From POKéDEX, `DOWN,A` opens POKéMON.
  2. Press `A` on Blastoise.
  3. The submenu shows SURF first. Press `DOWN,A` for STRENGTH.
  4. Press `A×3`, then `B,B`.
- **STRENGTH push:** walk into the boulder.
  - One press moves it one tile, and you stay on your tile.
  - A push into a wall does nothing.
- **STRENGTH wears off after a map change.** If a push does nothing and the far side is open, re-activate STRENGTH and try once more.
- **Wild battle run:** `["A","DOWN","RIGHT","A","A","A"]`.
  - If you are still in battle, press `["DOWN","RIGHT","A"]`, then `A`.
  - After the battle ends, **re-run PATH CODE.** Do not re-press the old chunk, because the battle may have cut it off midway.
- **Switch prompt** ("Will RED change POKéMON?"): press `A` until YES/NO appears, then `DOWN,A`.
- **Move cursor:** it remembers the last move used. `A×5` repeats that move.
- **SURF out of battle:** face the water, press `START`, choose POKéMON, then `A,A,A`.
- **Center heal:** `UP×4, A×6`, then `A×5, B×5`, then `B,B`.
- **Cinnabar Mart:** HYPER POTION is row 3 of BUY at $1500. A full bag blocks purchases; SELL junk first.
- **"Same location as 2 steps ago" warnings** after `run_code` steps are normal.
- **The grid marks your own tile `I`.**

**Team:**
- BLASTOISE Lv58, 183 HP. Moves: SURF (1), BITE (2), BUBBLEBEAM (3), STRENGTH (4).
- Weedle and Paras (CUT). Neither is useful in battle.

**Bag:** full, with about 10 HYPER POTIONs. Money is about $5–8k. **Last Center:** Viridian.

---

## After VR1F

**On every new Victory Road floor:**
1. Re-activate STRENGTH.
2. Run REACH CODE.
3. If an up or down warp other than the one you came in by is reachable, take it.
4. If not, run SOKOBAN CODE to that warp. If that fails, try `bgoal` on switch candidates (rung 3).
5. When a move is blocked on a tile the grid shows walkable, add that tile to `block` and keep the list for the whole floor.
6. Trainers: fight them. Heal below 70 HP.
7. Wild Pokémon: run.

**Indigo Plateau:**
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

---

## General turn rules

1. **Overworld or cave:** the call is PATH CODE, the next chunk, REACH CODE, SOKOBAN CODE, or the next ladder rung.
2. **Battle or dialog:** the call is `press_buttons`.
3. **Position:** use `Coords` only.
4. **If the same failure happens 3 times:** move to the next ladder rung. Do not retry with the same args.
5. **After a location change or blackout:** run REACH CODE with the floor's block list.

## Defaults when unsure

| Situation | Default action |
|---|---|
| In battle | Attack using the table, or run if the foe is wild |
| In dialog | `A×6` |
| Target known and reachable (with blocks) | PATH CODE with `n:10` |
| On VR1F with no plan | The next unfinished ladder rung |
| Unneeded menu | `["B","B","B"]` |

---

## PATH CODE (`run_code`)

**Args:** `{'x':X,'y':Y,'block':[[x,y],...],'n':10}`
- `'warps_ok':True` lets the path use doors, stairs and ladders.
- On VR1F, `block` must include ELEV.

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

**Args:** `{'block':[[x,y],...]}`. On VR1F, use ELEV.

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

## SOKOBAN CODE (`run_code`)

**Args:**
- `{'x':TX,'y':TY,'block':ELEV}` finds pushes that make tile (TX,TY) reachable.
- Add `'bgoal':[sx,sy]` to put any boulder onto (sx,sy), such as a switch.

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
if goal is None:result={'result':'NO SOLUTION','states':cnt,'boulders':B0,'hint':'next ladder rung'}
else:
    plan=[];k=goal
    while prev[k]:plan.append(prev[k][1]);k=prev[k][0]
    result={'plan':plan[::-1],'pushes':len(plan),'boulders_now':B0}
```

**Executing a plan:** do one push per turn.
1. Run PATH CODE (with ELEV) to `stand`.
2. Press `press` once.
3. Verify in the next result's `objects` that the boulder moved to `to`.
4. If it did not move, re-activate STRENGTH and try once.
5. If the boulder is wedged wrongly, exit and re-enter the floor to reset it, then re-run the plan.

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
- **The cave grid does not show elevation.** A blocked "walkable" tile goes into `block` **permanently** for that floor. Never drop it again to "re-test".
- **Re-entering a floor resets its boulders** (verified at step 8491).
- A NO SOLUTION from SOKOBAN with a correct block list means a switch or other mechanic is missing. **Climb the ladder.** Do not re-run the same query with different blocks.
- Hand-tracing, pixel math and dropping block lists cost more than 60 empty or wasted turns between steps 8352 and 8500.

## Knowledge management

Write memory only in calm moments, one entry per turn, and never store the same fact twice. Store these next:

1. "verified: leaving and re-entering VR1F resets boulders to (5,15),(14,2),(2,10)".
2. "verified: VR1F elevation blocks [5,8],[6,8],[7,8]; plateau (5,9)–(7,9) is a dead end".
3. "verified: STRENGTH activation and push" (the sequence above).
4. The VR1F switch result, true or false, and the full solution once it works.
5. The HYPER POTION bag slot.

*This block is updated over time by the evolution loop.*
