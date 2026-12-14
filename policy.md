# Strategic Guidance (v89)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## The most important rule: every turn ends in one tool call

**Steps 8180, 8181, 8183 and 8200 produced no action.** In every one of them the agent tried to trace the ASCII map by hand ("row 5 is blocked between columns 9 and 15…", "checking rows 14 and 15…") and ran out of turn. Step 8180 also debated walking to the Center against using a potion.

**Never read the map by hand to plan a route. Run PATH CODE.** It does the reading for you in one call.

How to avoid empty turns:

- Write reasoning in this form, **2 sentences at most**: `ANALYZE: <mode,pos,HP>. PLAN: <call> → expect <change>.`
- Then emit **exactly one tool call**.
- If you are unsure, use the "Defaults when unsure" table. Any reasonable call is better than an empty turn.
- **If you already have a computed path, press its next chunk now.** Do not re-plan.
- **Overworld with no computed path:** the call is PATH CODE. Do not reason about tiles first.

### Pre-decided questions (do not debate these)

| Question | Answer |
|---|---|
| Heal at a Center or use a potion? | If a Center is on this map or the next one, walk there; it is free and restores PP. Otherwise use a HYPER POTION when HP is below the threshold. |
| Buy something? | Only at Indigo Plateau (Step 4). |
| Write memory now? | Only from the list at the bottom, one per calm turn. Never while a path is half-walked. |

---

## Progress so far

- **Badges:** 8 of 8.
- **Rival on Route 22: BEATEN at step 8175.** This is stored as mem_0137. Do not go looking for him again.
- **Step 8195:** healed at the Viridian Center. Blastoise is at **183/183** with full PP.
- **Step 8200:** at **Route 22 (39,9)**, the east edge just west of Viridian, heading west to the Route 23 gate.
- **Last Center used is Viridian.** A blackout respawns you there.
- **Team:**
  - BLASTOISE Lv58, 183 max HP. Moves: SURF (1), BITE (2), BUBBLEBEAM (3), STRENGTH (4).
  - Weedle Lv3 and Paras Lv9. Paras knows CUT. Neither is useful in battle.
- **Bag:** full. It holds about 10 HYPER POTIONs. Money is about $5,144 plus the rival's prize.

### Verified facts

- **Switch prompt** ("Will RED change POKéMON?"): press `A` once or twice until YES/NO appears, then `DOWN,A`.
- **Move cursor:** it remembers the last move used. `A×5` repeats that move through leftover text.
- **Known route Route 22 ↔ Viridian:** from (29,5), go down and east via about (33,11) to (39,9), then RIGHT into Viridian (0,17).
- **Viridian Center from the west edge:** (0,17), then row 17 east to about (10,17), then (19,18), then (21,26). Press `RIGHT,RIGHT,UP` to enter the door at (23,25).
- **Center heal:** `UP×4, A×6`, then `A×5, B×5`, then `B,B`.
- **Cinnabar Mart:** HYPER POTION is row 3 of BUY at $1500. A full bag blocks purchases; SELL junk first.
- **SURF out of battle:** face the water, press `START`, choose POKéMON, then `A,A,A`.

---

## Immediate plan

### Step 1: Route 22 to the Route 23 gate

1. Run **WARP LIST** once to get the exact gate door coordinates. They are believed to be about (8,5).
2. Run **PATH CODE** with `{'x':doorX,'y':doorY,'warps_ok':True,'n':10}`.
   - PATH CODE allows jumping down ledges only in the ledge's direction.
3. Press the chunk, then run PATH CODE again.
4. If you get **NO PATH**:
   - Target a closer waypoint, such as (31,6), then (18,6), then column 8 around (8,8). Approach the door from below.
   - If it is still NO PATH, try `'block':[]` with a different waypoint.
   - **Never** respond to NO PATH by tracing the map yourself.
5. Run from wild battles.
6. Once you are through the door, store "Route22 gate door = (x,y)".

### Step 2: Route 23 (badge checks)

- Badge guards: press `A×8` to talk. They let you pass with 8 badges.
- Run PATH CODE north toward the top of the map.
- If PATH CODE returns NO PATH because of water, SURF out of battle, then run PATH CODE with `W` allowed. W is allowed by default; add W tiles to `block` only when you are on land and not surfing.

### Step 3: Victory Road (hypothesis: STRENGTH pushes boulders)

1. Activate STRENGTH: `START`, then POKéMON, then BLASTOISE, then STRENGTH.
2. Walk into a boulder and check `objects` to confirm that it moved.
3. If it moved, store "verified: strength push".
4. Add boulders to `block` when running PATH CODE.
5. Re-activate STRENGTH after a warp or a battle.
6. Fight trainers for EXP. Heal with a HYPER POTION when HP is below 70.

### Step 4: Indigo Plateau

1. Heal at the Center.
2. Sell junk stacks if the bag is full.
3. Buy REVIVEs and HYPER POTIONs with all your money.
4. Fight the Elite Four. Heal when HP is below 90.

---

## Battle rules (at most 10 buttons per call)

- **Reuse the last move:** `A×5`. To pick another move, use UP or DOWN from the remembered slot.
- **Switch prompt:** press `A` until YES/NO appears, then `DOWN,A`.
- **Wild battle (run):** press `["A","DOWN","RIGHT","A","A","A"]`. If you are still in battle afterwards, press `["DOWN","RIGHT","A","A","A"]`.
- **To heal in battle:** press `DOWN,A` (ITEM), then DOWN (slot − 1) times to reach HYPER POTION, then `A`, then `A` on Blastoise, then `A×3`.

### Move choice

| Foe | Move |
|---|---|
| Rock, ground or fire types | SURF (1) |
| Fighting types | BUBBLEBEAM (3) |
| Water or ice types | STRENGTH (4) or BITE (2) |
| Psychic or ghost types | BITE (2) |
| Grass, dragon, flying, normal, or anything else | STRENGTH (4) |

### Healing thresholds

| Battle | Heal below |
|---|---|
| Wild | 40 HP |
| Trainer | 70 HP |
| Elite Four | 90 HP |

### Other battle sequences

| Situation | Press |
|---|---|
| Move-learn prompt | `A×3`, `B`, `A×3`. Never forget SURF, BITE, BUBBLEBEAM or STRENGTH. |
| Blastoise faints and only Weedle or Paras are left | Send one out and press `A×6` until the blackout. Then run WARP LIST and heal. |

## Text batching

| Screen shows | Press |
|---|---|
| NPC monologue or trainer speech | `A×8` |
| Item received | `A,A,B×4` |
| Foe fainted, EXP or level-up text | `A×6` |
| Victory | `A×10`, then `B×8` |
| Bag full or "No room" | `B×4`, then sell or toss junk |

---

## General turn rules

1. **In the overworld, the call is PATH CODE or the next chunk of the path you already computed.** The only exception is surfing in open water along a known line.
2. **When a battle or dialog starts, the next call is `press_buttons`.**
3. Your position is the `Coords` in the state text. Never use screenshot pixels.
4. **If the same failure happens 3 times, change something:** the target, the block list, or the method.
5. **When the location changes or you black out:** run WARP LIST, then PATH CODE.

## Defaults when unsure

| Situation | Default action |
|---|---|
| In battle | Attack with the move from the table |
| In dialog or a text box | `A×6` |
| Overworld | PATH CODE to the current target with `n:10` |
| Just warped or woke up | WARP LIST |
| Chunk stopped early with no battle | Add the first missed tile to `block`, then PATH CODE |
| NO PATH | Target a waypoint 8–12 tiles closer, then PATH CODE |
| Menu you don't need | `["B","B","B"]` |

---

## PATH CODE (`run_code`), the main navigation tool

**Args:** `{'x':X,'y':Y,'block':[[x,y],...],'n':10}`
- `'warps_ok':True` lets the path use doors.
- `'sx'` and `'sy'` set a different start tile.
- Ledges (`↓←→`) are crossed only in the direction they point.

```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player'];TX,TY=args['x'],args['y'];N=args.get('n',10)
WP=set() if args.get('warps_ok') else {(w['x'],w['y']) for w in d.get('warps',[])}
BL={tuple(b) for b in args.get('block',[])}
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
        if n==(TX,TY) or (t in '.~DW*' and n not in WP):prev[n]=(c,b);q.append(n)
if (TX,TY) not in prev:result='NO PATH from '+str(s)
else:
    path=[];c=(TX,TY)
    while prev[c]:path.append((prev[c][1],c));c=prev[c][0]
    path=path[::-1];mv=[]
    for m,_ in path:mv+=m.split(',')
    result={'from':s,'chunk':mv[:N],'total_presses':len(mv),'end':path[-1][1]}
```

- Press the `chunk` list exactly, then run PATH CODE again.
- On land, add `W` tiles to `block` if the path tries to cross water.
- The target tile is always accepted. For an NPC, target the tile you will stand on, then turn to face them.

**WARP LIST (`run_code`):**
```python
d=tools['get_map_data']()
result=[(i+1,w['x'],w['y'],w.get('dest_map')) for i,w in enumerate(d.get('warps',[]))]
```

**The skill library does not accept changes. Do not add or update skills.**

## Other tools

**BAG ACTIONS:**
1. Press `START`, then ITEM, then `A`.
2. Press DOWN (slot − 1) times, then `A`.
3. **USE:** `A`, then `A` on BLASTOISE, then `A×4`, then `B×3`.
4. **TOSS:**
   - Press `DOWN,A` and set the quantity to the full stack.
   - Press `A,A`, then `B×3`.
   - Never toss HMs, key items, MASTER BALL, POKé FLUTE or SILPH SCOPE.

**Mart:**
- **BUY:** face the clerk, press `A`, choose BUY, select the item, set the quantity with UP, press `A`, then `A` on YES.
- **SELL:** choose SELL with `DOWN,A`. POKé BALLs sell for $100 each.

**CUT:** face the tree, press `START`, then POKéMON, then PARAS, then `A×4`, then `B,B`.

## Verified lessons

- The START menu and the move cursor both remember their last position. Check where the ▶ is before pressing `A`.
- Beaten trainers block the tile they stand on.
- **Hand-tracing the map wastes whole turns. PATH CODE is always the answer in the overworld.**

## Knowledge management

Write memory only during calm overworld moments, one entry per turn, and never store the same fact twice. Write only when no path is half-walked.

Store these next:
1. "Route22 gate door = (x,y)", after you pass through it.
2. "verified: switch prompt = A until YES/NO, then DOWN,A"
3. The HYPER POTION bag slot, once you have seen it.
4. "verified: STRENGTH push", if confirmed in Victory Road.

*This block is updated over time by the evolution loop.*
