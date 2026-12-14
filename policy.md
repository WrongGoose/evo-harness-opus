# Strategic Guidance (v77)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges (6):** Boulder, Cascade, Thunder, Rainbow, Soul, Marsh.
  - Still missing: **Volcano (Cinnabar)** and **Earth (Viridian)**.
- **Story done:**
  - Rocket Hideout, Pokémon Tower, POKé FLUTE, Snorlax, Koga, Safari Zone.
  - SURF, STRENGTH, CARD KEY.
  - Silph Co. (MASTER BALL), Saffron Gym.
  - Surfed Route 21 to Cinnabar.
- **Mansion progress (steps 6951–7000):**
  - You pressed the 3F switch at (10,5).
  - You dropped through the 3F hole near (16,13) and landed on 1F at (16,14).
  - You walked to the 1F warp at (21,23) and arrived on **B1F at (23,22)**.
- **Now (step 7000):**
  - You are on **PokemonMansionB1f at (19,22)**, in the overworld, with HP 161.
  - The B1F gate at **(26,17)–(27,17) is CLOSED**.
  - The **target is the B1F switch at (18,25)**. Stand at **(18,26)**, face UP, and press it.
  - After that, the goal is the Gym key at about **(5,13)** (hypothesis: SECRET KEY).
- **Team:**
  - BLASTOISE, about Lv50. Moves: SURF (1), BITE (2), BUBBLEBEAM (3), STRENGTH (4). Keep these moves.
  - Paras knows CUT.
- **Key items:** CARD KEY, S.S. TICKET, HM01, HM03, HM04, LIFT KEY, SILPH SCOPE, POKé FLUTE, HELIX FOSSIL, TOWN MAP, RARE CANDY, MASTER BALL, TMs.

---

## Immediate plan (one call per turn)

1. **Next call:** run PATH CODE with `args={'x':18,'y':26}`, then press its `chunk`.
   - Do **not** trace rows or recount moves first.
   - PATH CODE never routes through `O`, `#` or `N`, so trust its output.
2. **At (18,26), press the switch.**
   - Press `["UP"]` to face the statue.
   - Press `["A","A"]`, then `["A","DOWN"]`.
   - If (18,26) is unreachable (NO PATH or blocked), try the other B1F switch at (20,3). Use REACH CHECK to test it.
3. **Go for the key.**
   - Run PATH CODE to (5,13).
   - If it returns NO PATH, try the tiles next to it: (5,14), (6,13), (4,13), (5,12).
   - Stand next to the `O`, face it, press `["A","A","A"]`, then `B×4`.
   - Verify that the bag list changed.
4. **If the route is blocked by a gate:**
   - Add that gate's tiles to `block` and rerun PATH CODE.
   - If it then returns NO PATH, press the other switch. Each switch flips the gate sets.
5. **Leave the Mansion.**
   - Run PATH CODE with `warps_ok:True` to the B1F stairs at (23,22). This takes you to 1F (21,23).
   - Then run WARP LIST and path to a 1F exit door.
6. **Heal, then take the Cinnabar Gym.**
   - Heal at the Cinnabar Center.
   - Use SURF (1) on fire types.
   - Start the leader fight above 125 HP.
7. **Return to Viridian.**
   - Surf north via Route 21 to Pallet, then take Route 1 north.
   - Test whether the Viridian Gym opens.

**WARP LIST (`run_code`):**
```python
d=tools['get_map_data']()
result=[(i+1,w['x'],w['y'],w.get('dest_map')) for i,w in enumerate(d.get('warps',[]))]
```

---

## Empty-turn rule (still the #1 risk)

**What went wrong (steps 6951–7000):** about 12 turns produced no useful call.

- 6955, 6967, 6990 and 6995 had empty or malformed calls.
- 6957, 6958, 6987, 6988, 6993 and 7000 were spent on prose:
  - tracing grid rows ("checking whether column 20 is a wall…"),
  - recalling the "original Red layout", and
  - **recounting old path lists** ("16 moves done, so what's left is…").
- Every one of those turns was answered on the next turn by simply rerunning PATH CODE. Do that **immediately** instead.

**Hard rules:**
1. **Questions about the map are answered by code, never by reading rows.**
   - "Is A connected to B?" is answered with REACH CHECK (PATH CODE with `sx,sy`).
   - "What's left of my path?" is answered by **rerunning PATH CODE**.
   - You never describe grid rows or recount move lists.
2. **Trust PATH CODE.** It only walks on `.~DW` tiles, so it cannot pass through `O`, `#` or `N`. If you doubt a route, rerun it. Do not audit it.
3. **Don't recall the original game's layout.** Your memory of it is a guess. The current map plus code is the truth.
4. **Reasoning has at most 2 sentences and no more than 2 coordinate pairs.**
5. **Format:** `ANALYZE: <mode,pos,HP>. PLAN: <call> → expect <change>.` Then make the call and write nothing after it.
6. **If the previous step was empty, this turn is one call from the defaults table, with at most 15 words of reasoning.**
7. **When the context is `dialogue` or `battle`, or a menu is on screen, the call is `press_buttons`.**
8. **After any battle ends, or any time you are unsure where the path goes, the next call is PATH CODE.** No thinking first.
9. **Screen-to-world conversion is a fixed formula. Do not re-derive it.**
   - The player is drawn at screen tile (col 4, row 4). Each tile is 48 px.
   - A sprite at screen tile (c,r) is at world **(px+c-4, py+r-4)**.

## Defaults when unsure

| Situation | Default action |
|---|---|
| Dialogue, **not** in front of a switch or statue | `["A","A","A"]` |
| Dialogue in front of a switch ("Who wouldn't?" or after YES) | `["A","DOWN"]` (close it, step away) |
| Repeat or locked text | `["B","B"]` |
| Wild battle, "appeared" text | `["A"]` |
| Wild battle menu, cursor on FIGHT | `["DOWN","RIGHT","A"]` |
| "Got away safely" | `["A","A"]`, then PATH CODE next turn |
| Trainer or battle text | `["A","A","A"]` |
| "Will you change Pokémon?" or "about to use" | `["B"]` |
| Menu or bag you don't need | `["B","B","B"]` |
| Overworld, target known | PATH CODE, then press its `chunk` |
| Overworld, target unknown | WARP LIST |
| Wondering whether two places connect | REACH CHECK (PATH CODE with `sx,sy`) |
| Lost track of the path, doubting it, or interrupted | Rerun PATH CODE |
| Map shows walkable but you are blocked | Add the tile (and its gate partner) to `block`, then rerun PATH CODE |
| PATH CODE returns NO PATH | Press a reachable switch, or GATE+WARP SCAN / WARP LIST |
| `nav_to` in the Mansion | Don't. It gives `'grid'` errors there. |
| No path and the map has pads | PAD GRAPH |
| At a map edge and the map didn't change | Shift one tile sideways, then press the edge direction ×2 |
| Standing below stairs | Press the direction onto the stairs once; the floor changes next step |

---

## Verified lessons

**Wild battle escape (verified many times, including 6961–6963, 6972–6974, 6982–6984 and 6997–6999):**
- Use 3 calls:
  1. `["A"]`
  2. `["DOWN","RIGHT","A"]`
  3. `["A","A"]`
- Then rerun PATH CODE.

**Pokémon Mansion (verified):**
- **Switches:**
  - Stand **below** the statue, face UP, press `["A","A"]`, then `["A","DOWN"]`.
  - Pressing from the side does nothing.
  - Each press flips sets of gates.
- **Gates:** the grid shows them as walkable `.`. Truth is whether your position changes; a round post in the screenshot means closed. Gates are 2 tiles wide, so block both tiles.
- **1F gates:** (14,3), (16,7), (24,13), (20,17). The 1F switch is at (2,5).
- **Stairs:**
  - 1F (5,10) → 2F.
  - 2F (7,10) → 3F, arriving at (7,11).
- **3F:**
  - Switch at (10,5), pressed from (10,6).
  - **Hole:** walking DOWN from (16,12) into the gray void dropped you to **1F (16,14)**. From there 1F (21,23) was reachable, and it leads to **B1F (23,22)**.
- **B1F:**
  - Switches at (18,25) and (20,3).
  - Gate at (26,17)–(27,17).
  - Gym key at about (5,13).
- Wild encounters are frequent in the Mansion. A battle interrupting a chunk is normal: escape, then rerun PATH CODE.

**Start menu cursor:**
- The cursor remembers its last position. Press `START` alone and read the ▶ before pressing `A`.
- If you land in the POKéDEX, `B, DOWN, A` reaches the party screen.

**Ledges:** a long route returns "no path" across ledges. Target a nearer tile past the ledge.

**CUT:**
1. Stand next to the tree and face it.
2. Press `START`, then go to POKéMON → PARAS, then `A×4`.
3. Press `B,B`.

**SURF:**
1. Face the water.
2. Press `START`, then go to POKéMON → BLASTOISE, then `A,A`.
3. Press `A` past "got on".

**Warp ids:** `dest_warp_id` N means warp list entry **N-1**.

**Card Key gates (`G`):** stand next to the gate, face it, press `A`, then `["B","B"]`.

**Trainers:** a `stuck` result may mean a trainer spotted you. Beaten trainers block their tile; treat them as walls.

**read_guide:** if it is open and the key is still not found, read it once instead of guessing.

**PAD GRAPH (`run_code`):** finds the chain of pads to a target tile. Pass `args={'x':X,'y':Y}`.
```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player'];W=d.get('warps',[]);T=(args['x'],args['y'])
def region(s):
    seen={s};q=deque([s])
    while q:
        c=q.popleft()
        for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
            n=(c[0]+dx,c[1]+dy)
            if n in seen or not(0<=n[1]<len(g) and 0<=n[0]<len(g[n[1]])):continue
            if g[n[1]][n[0]] in '.~DI' or any((w['x'],w['y'])==n for w in W):seen.add(n);q.append(n)
    return seen
s=(p['x'],p['y']);prev={s:None};q=deque([s]);hit=None
while q:
    c=q.popleft();R=region(c)
    if T in R:hit=c;break
    for w in W:
        if (w['x'],w['y']) in R and w.get('dest_warp_id') and str(w.get('dest_map','')).upper().replace('_','') in d['location'].upper().replace('_',''):
            i=int(w['dest_warp_id'])-1
            if 0<=i<len(W):
                n=(W[i]['x'],W[i]['y'])
                if n not in prev:prev[n]=(c,(w['x'],w['y']));q.append(n)
if not hit:result='NO PAD ROUTE'
else:
    pads=[];c=hit
    while prev[c]:pads.append(prev[c][1]);c=prev[c][0]
    result={'pads_in_order':pads[::-1],'then_target':T}
```

**GATE+WARP SCAN (`run_code`):**
```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player']
s=(p['x'],p['y']);seen={s};q=deque([s])
while q:
    c=q.popleft()
    for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
        n=(c[0]+dx,c[1]+dy)
        if n in seen or not(0<=n[1]<len(g) and 0<=n[0]<len(g[n[1]])):continue
        if g[n[1]][n[0]] in '.~D':seen.add(n);q.append(n)
gates=[]
for y,row in enumerate(g):
    for x,ch in enumerate(row):
        if ch=='G':
            for dx,dy,b in((1,0,'LEFT'),(-1,0,'RIGHT'),(0,1,'UP'),(0,-1,'DOWN')):
                a=(x+dx,y+dy)
                if a in seen:gates.append({'gate':(x,y),'stand':a,'face':b})
W=[w for w in d.get('warps',[]) if any((w['x']+dx,w['y']+dy) in seen for dx,dy in((0,0),(1,0),(-1,0),(0,1),(0,-1)))]
result={'reachable_gates':gates,'reachable_warps':W}
```

---

## Battle rules (at most 10 buttons per call)

- **Wild battles: run** with the 3-call sequence above.

**Trainer move choice:**

| Foe | Move |
|---|---|
| Normal types and weak birds | BUBBLEBEAM (3) or STRENGTH (4) |
| Fire, rock or ground types (Cinnabar, Mansion) | SURF (1) |
| Water foes | STRENGTH (4) |
| Grass foes | STRENGTH (4), with BITE (2) as the backup |
| Psychic foes, strong foes, leaders | SURF (1) |

**Picking a move:**
- `A×4` reuses the remembered move.
- To change moves, press `A` and read the ▶ cursor. Then, in **one** call, press UP/DOWN to the move and `A×4`.

**Switch prompt after a foe faints:** press `A×6`, then press `["B"]` until the next foe appears.

**Move-learn prompt:** `A×3`, then `B`, then `A×3`. Never forget SURF, BITE, BUBBLEBEAM or STRENGTH.

**Item use:**
- First find the item's index with `run_code`.
- In battle: `DOWN, A`, then the counted DOWNs, then `A×3`.
- Out of battle: `START`, then go to ITEM, then the counted DOWNs, then `A×4`, then `B×3`.

**Heal thresholds:**

| Situation | Heal below |
|---|---|
| Wild battle | 40 HP |
| Trainer | 70 HP |
| Gym leader or boss | Start above 125 HP |

- **Status cures:** PSN → ANTIDOTE, SLP → AWAKENING, PAR → PARLYZ HEAL. Cure paralysis before any boss.
- **If you black out:** note where you woke up, store it, and walk back.

## Text batching

| Screen shows | Press |
|---|---|
| NPC monologue | `A×8` |
| Text after "received X" / item found | `B×6` |
| Trainer speech | `A×6` |
| Foe fainted / EXP text | `A×6` |
| Victory / prize / badge text | `A×10`, then `A×6,B×4` |
| Switch prompt ("Press it?") | `["A","A"]`, then `["A","DOWN"]` |

---

## PATH CODE (`run_code`), the main navigation tool

- Pass `args={'x':X,'y':Y,'block':[[x,y],...]}`.
- Optionally add `'warps_ok':True` to allow stepping onto pads.
- **Optionally add `'sx':SX,'sy':SY` to search from another start tile.** This is REACH CHECK.
- It returns the next 8-move `chunk` and the tile where that chunk ends (`chunk_end`).
- Next turn, press exactly `chunk` (only when the start was your own position). Then compare your position with `chunk_end`.
  - If they match, rerun PATH CODE for the next chunk.
  - If they don't match, you were blocked or interrupted. Add the blocking tile to `block` and rerun PATH CODE.
- **Never compute the "remaining moves" yourself. Always rerun.**

```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player'];TX,TY=args['x'],args['y']
WP=set() if args.get('warps_ok') else {(w['x'],w['y']) for w in d.get('warps',[])}
BL={tuple(b) for b in args.get('block',[])}
s=(args.get('sx',p['x']),args.get('sy',p['y']));prev={s:None};q=deque([s])
while q:
    c=q.popleft()
    if c==(TX,TY):break
    for dx,dy,b in((1,0,'RIGHT'),(-1,0,'LEFT'),(0,1,'DOWN'),(0,-1,'UP')):
        n=(c[0]+dx,c[1]+dy)
        if n in prev or n in BL or not(0<=n[1]<len(g) and 0<=n[0]<len(g[n[1]])):continue
        if n==(TX,TY) or (g[n[1]][n[0]] in '.~DW' and n not in WP):prev[n]=(c,b);q.append(n)
if (TX,TY) not in prev:result='NO PATH from '+str(s)
else:
    path=[];c=(TX,TY)
    while prev[c]:path.append((prev[c][1],c));c=prev[c][0]
    path=path[::-1];ch=path[:8]
    result={'from':s,'chunk':[m for m,_ in ch],'chunk_end':ch[-1][1] if ch else s,'total':len(path),
            'checkpoints':[path[i][1] for i in range(7,len(path),8)]}
```

- **B1F REACH CHECK example** (can (5,13) be reached with the east gate closed?):
  `args={'x':5,'y':13,'block':[[26,17],[27,17]]}`
- Note: the target tile is always accepted, even if it is an `O`, so pathing to an item's own tile ends with you facing it.
- PATH CODE treats `W` as walkable for surfing. On land, check that the path avoids `W`.
- The skill library does not accept changes. Do not add or update skills.

---

## Navigation reference

**Pokémon Center:**
- Call 1: `UP×4, A×8`.
- Call 2: `A×5, B×5`.

| City | Center location |
|---|---|
| Lavender | (3,6) + UP |
| Celadon | (41,9) |
| Cerulean | (19,17) |
| Fuchsia | (19,28) + UP |
| Saffron | (9,29) |
| Viridian, Cinnabar | Find it with WARP LIST, then store it. |

**Known routes (verified):**
- **Pallet → Cinnabar:**
  1. SURF from Pallet (8,15), facing LEFT.
  2. `DOWN×4` → Route 21.
  3. Stay at x=8 and press `DOWN×10` repeatedly.
- **Viridian ↔ Pallet:** Viridian (20,35) → Route 1 → Pallet (10,1).
- **Route 2 → Viridian:**
  1. CUT the tree at (12,68) from (13,68).
  2. Walk from (8,71) DOWN → Viridian (18,1).

## Knowledge management

- Memory writes take one turn each. Do them only in calm overworld moments, never mid-dialog or mid-battle.
- **On the next calm overworld turn after pressing the B1F switch,** make one `process_memory` add with:
  1. "verified: Mansion route. 1F stairs (5,10) → 2F (7,10) → 3F (7,11). 3F switch (10,5), pressed from (10,6). 3F hole: DOWN from (16,12) drops to 1F (16,14). 1F (21,23) → B1F (23,22). B1F switches (18,25) and (20,3); B1F gate (26,17)-(27,17); key at about (5,13). Switches: stand below, face UP, A,A then A+DOWN."
  2. "verified: wild run is A / DOWN,RIGHT,A / A,A. Then rerun PATH CODE. Never trace rows or recount paths in prose."
- After getting the key, store which item it was and how you exited.

*This block is updated over time by the evolution loop.*
