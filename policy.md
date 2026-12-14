# Strategic Guidance (v73)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges (6):** Boulder, Cascade, Thunder, Rainbow, Soul, Marsh.
  - Still missing: **Volcano (Cinnabar)** and **Earth (Viridian)**.
- **Story done:**
  - Rocket Hideout, Pokémon Tower, POKé FLUTE, Snorlax, Koga, Safari Zone.
  - SURF, STRENGTH, CARD KEY.
  - Silph Co. (MASTER BALL), Saffron Gym.
- **Travel done (steps 6500–6592):** Diglett's Cave → Route2Gate → Route 2 → Viridian → Route 1 → Pallet → surfed onto Route 21.
- **Now (step 6600):**
  - You are on **Route21 (8,71)**, surfing, in a trainer battle with a Swimmer.
  - Staryu has fainted. **WARTORTLE** is next: use **STRENGTH (4)**.
  - HP is full.
- **Team:**
  - BLASTOISE, about Lv50. Moves: SURF (1), BITE (2), BUBBLEBEAM (3), STRENGTH (4). Keep these moves.
  - Paras knows CUT.
- **Key items:** CARD KEY, S.S. TICKET, HM01, HM03, HM04, LIFT KEY, SILPH SCOPE, POKé FLUTE, HELIX FOSSIL, TOWN MAP, RARE CANDY, MASTER BALL, TMs.

---

## Immediate plan (one call per turn)

1. **Finish the Swimmer battle.**
   - Use STRENGTH vs WARTORTLE (water).
   - Then `A×10` through the prize text.
2. **Keep surfing south on Route 21.**
   - Press `DOWN×10` per call (verified efficient).
   - If blocked, run WARP LIST or PATH CODE, shift one tile sideways, and continue DOWN.
   - Expected result: the location becomes CinnabarIsland.
   - Beaten swimmers block their tile, so go around them.
3. **Cinnabar.**
   - Run WARP LIST the moment you arrive, and store all Cinnabar warps in one `process_memory` call.
   - Heal at the Center first.
4. **Hypothesis: the Gym door is locked and the key is in the Pokémon Mansion.**
   - Test by walking to the Gym door once.
   - If the door is locked, explore the Mansion with WARP LIST and PAD GRAPH on each floor.
   - Treat statues or switches as objects to press `A` on (hypothesis: they toggle doors).
5. **Cinnabar Gym.** Use SURF (1) on fire types. Heal to above 125 HP before the leader.
6. **Return to Viridian.**
   - Surf north via Route 21 to Pallet, then take Route 1 north.
   - Test whether the Viridian Gym opens once you have 7 badges.
   - Find and store the Viridian Center with WARP LIST.

**WARP LIST (`run_code`):**
```python
d=tools['get_map_data']()
result=[(i+1,w['x'],w['y'],w.get('dest_map')) for i,w in enumerate(d.get('warps',[]))]
```

---

## Empty-turn rule (still the #1 risk)

**What went wrong (steps 6551–6600):**
- There were 4 empty turns: 6554, 6575, 6577 and 6596.
- Two of them (6554, 6575) came from tracing grid rows or columns in prose.
- Two of them (6577, 6596) came right after a menu or move screen opened. When a menu is open, just press the button.

**Hard rules:**
1. **Reasoning has at most 2 sentences and no more than 2 coordinate pairs.**
   - Never trace rows or columns of the ASCII map in reasoning.
   - Call `run_code` (PATH CODE, WARP LIST, PAD GRAPH or GATE+WARP SCAN) instead.
2. **Format:** `ANALYZE: <mode,pos,HP>. PLAN: <call> → expect <change>.` Then make the call and write nothing after it.
3. **If the previous step was empty, this turn is one call from the defaults table, with at most 15 words of reasoning.**
4. **When a menu, party screen or move list is on screen, the call is `press_buttons`.** Never think at length in a menu.
5. **Route choice is already decided** in the Immediate plan. Do not re-deliberate it.

## Defaults when unsure

| Situation | Default action |
|---|---|
| Dialog or repeat text | `["B","B"]` |
| Trainer or battle text | `["A","A","A"]` |
| Move list open vs a water foe | Read the ▶ cursor, then UP/DOWN to STRENGTH, then `A×4` |
| "Will you change Pokémon?" / "about to use" / YES/NO box | `["B"]` |
| Menu or bag you don't need | `["B","B","B"]` |
| Surfing on a long straight route | `DOWN×10` (or the needed direction) |
| Overworld, target known | `run_skill nav_to` |
| Overworld, target unknown | `run_code` WARP LIST |
| `nav_to` error `'grid'` | Retry `nav_to` once. If it fails again, run PATH CODE, or press counted directions (at most 8 per call). |
| `nav_to` "no path" on a route with ledges (↓) | `nav_to` an intermediate tile just past the ledge, or press DOWN over the ledge |
| `nav_to` says no path, map has pads | `run_code` PAD GRAPH |
| `nav_to` says no path or stuck, no pads | `run_code` GATE+WARP SCAN |
| At a map edge and the map didn't change | Shift one tile sideways, then press the edge direction ×2 |

---

## Verified lessons

**Start menu cursor:**
- The cursor **remembers its last position**.
- At step 6576, `START, A` opened the POKéDEX by mistake.
- Press `START` alone, read the ▶ on the screenshot, then move to POKéMON and press `A`.
- Fix if you land in the POKéDEX: `B, DOWN, A` reached the party screen (verified).

**Ledges:**
- `nav_to` returns `no path` across one-way ledges if the target is far away.
- `nav_to` to a nearer tile past the ledges worked (Route 2, (15,40) → (13,68)).

**CUT:**
1. Stand next to the tree and face it.
2. Press `START`, then go to POKéMON → PARAS, then `A`, `A`, `A`, `A`.
3. Press `B,B`.
- Verified on Route 2 tree (12,68), cut from (13,68).

**SURF:**
1. Face the water.
2. Press `START`, then go to POKéMON → BLASTOISE, then `A,A`.
3. Press `A` past "got on".
- Verified at Pallet (8,15), facing LEFT.

**Warp ids:**
- A `dest_warp_id` N means warp list entry **N-1** (it is 1-based).
- In a pad maze, the destination is a pad on the same map.

**Pad chains:**
- `nav_to` onto a pad returns `no path from (x,y)`. That (x,y) is where you landed. Continue the chain from there.

**Map edges and doors:**
- Shifting one tile sideways fixes a blocked edge or door.

**Gates:**
- `G` tiles are walls to BFS.
- Fix: stand next to the gate, face it, and press `A` ("Bingo! CARD KEY"). Then run `nav_to` again.

**Trainers:**
- A `stuck` result may mean a trainer spotted you.
- Beaten trainers block their tile forever. Treat them as walls.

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
- Then call `nav_to` on each pad in order, one call per pad.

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

**Using the GATE+WARP SCAN result:**
1. Run `nav_to` to a `stand` tile.
2. Press `[face, "A"]`, then `["B","B"]`.
3. Run `nav_to` to your target again.
4. If there is no gate, run `nav_to` onto a reachable warp, then store its destination.

---

## Battle rules (at most 10 buttons per call)

- **Wild battles: run.** Press `A`, then `DOWN, RIGHT, A`, then `A`. This was verified 3 times this window.

**Trainer move choice:**

| Foe | Move |
|---|---|
| Normal types and weak birds | BUBBLEBEAM (3) or STRENGTH (4) |
| Fire, rock or ground types (Cinnabar gym is likely fire) | SURF (1) |
| **Water foes** (Staryu, Wartortle, Tentacool, swimmers) | **STRENGTH (4)**. Verified vs Staryu. |
| **Grass foes** | **STRENGTH (4)**, BITE (2) as the backup. Never use SURF or BUBBLEBEAM. |
| Psychic foes, strong foes, leaders | SURF (1) |

**Picking a move:**
- `A×4` reuses the remembered move.
- To change moves, press `A` and read the ▶ cursor. Then, in **one** call, press UP/DOWN to the move and `A×4`.

**Switch prompt after a foe faints:**
- Press `A×6`.
- Then press `["B"]` per call until the next foe appears.

**Move-learn prompt:**
1. `A×3` until "Delete an older move?" appears.
2. `B`.
3. `A×3`.
- Never forget SURF, BITE, BUBBLEBEAM or STRENGTH.

**Bag rule:** find the item's index with `run_code` first, then make one call with the exact DOWN count.

**Item use:**
- In battle: `DOWN, A`, then the counted DOWNs, then `A×3`.
- Out of battle: `START`, then read the cursor and go to ITEM, then the counted DOWNs, `A×4`, then `B×3`.

**Heal thresholds:**

| Situation | Heal below |
|---|---|
| Wild battle | 40 |
| Trainer | 70 |
| Gym leader or boss | Start above 125 |

- **Status cures:** PSN → ANTIDOTE, SLP → AWAKENING, PAR → PARLYZ HEAL. Cure paralysis before any boss.
- **If you black out:** note where you woke up, store it, and walk back.

## Text batching

| Screen shows | Press |
|---|---|
| NPC monologue | `A×8` |
| Text after "received X" | `B×6` |
| Trainer or rival speech | `A×6` |
| Foe fainted / EXP text | `A×6` |
| Victory / prize / badge text | `A×10`, then `A×6,B×4` |
| Locked-door or repeat text | `B×2` |

---

## Skills (verified)

**`nav_to` is the only working navigation skill.**

| Result | Meaning |
|---|---|
| `arrived` | It arrived. |
| `map changed to X` | You took a warp or pad. Store the link. |
| `no path from (x,y)` with a new position | You took a pad. Continue from there. |
| `no path` and the position is unchanged | Check for ledges first, then run PAD GRAPH or GATE+WARP SCAN. |
| `error: 'grid'` | Map data was missing that call. Retry once, then use PATH CODE or counted presses. |

- `nav_to` onto a door can stop one tile short. Press the 1–2 remaining directions.
- **The skill library does not accept changes.** Do not add or update skills.
- Never recall game data from memory. Use the state JSON, `run_code`, or walking.

**PATH CODE (`run_code`):**
- Pass `args={'x':X,'y':Y}`. Add `'warps_ok':True` to allow stepping onto pads.
- Next turn, press the first 6–8 buttons.

```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player'];TX,TY=args['x'],args['y']
WP=set() if args.get('warps_ok') else {(w['x'],w['y']) for w in d.get('warps',[])}
s=(p['x'],p['y']);prev={s:None};q=deque([s])
while q:
    c=q.popleft()
    if c==(TX,TY):break
    for dx,dy,b in((1,0,'RIGHT'),(-1,0,'LEFT'),(0,1,'DOWN'),(0,-1,'UP')):
        n=(c[0]+dx,c[1]+dy)
        if n in prev or not(0<=n[1]<len(g) and 0<=n[0]<len(g[n[1]])):continue
        if n==(TX,TY) or (g[n[1]][n[0]] in '.~DW' and n not in WP):prev[n]=(c,b);q.append(n)
if (TX,TY) not in prev:result='NO PATH'
else:
    path=[];c=(TX,TY)
    while prev[c]:path.append(prev[c][1]);c=prev[c][0]
    result=path[::-1]
```
- PATH CODE treats `W` as walkable, for use while surfing. On land, check that the path avoids `W`.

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
| Saffron | (9,29). nav_to lands at (10,30), then `LEFT, UP`. |
| Viridian, Cinnabar | Find it with WARP LIST, then store it. |

**Known routes (verified):**
- **Saffron → Vermilion:** south exit (21,35), then `LEFT, DOWN×2` → Route 6 (10,1). Press DOWN into the gate, then `DOWN×6` through Route6Gate.
- **Diglett's Cave → Route2Gate:** from Route2Gate (5,1), press `DOWN×7` → Route 2 (15,40).
- **Route 2:**
  1. `nav_to` (13,68).
  2. CUT the tree at (12,68), facing LEFT.
  3. `nav_to` (8,71), then `DOWN×2` → Viridian (18,1).
- **Viridian → Pallet:**
  1. `nav_to` (20,35), then `DOWN×2` → Route 1 (10,1).
  2. On Route 1, go south (nav_to may give the `'grid'` error). From (10,33), `DOWN×4` → Pallet (10,1).
- **Pallet → Route 21:**
  1. `nav_to` (8,15), face LEFT, and use SURF.
  2. `DOWN×4` → Route 21 (7,1).
  3. Press `DOWN×9, RIGHT` to reach x=8, then `DOWN×10` repeatedly.
  - The Swimmer is at about (8,71).

## Knowledge management

- Memory writes take one turn each. Do them only in calm overworld moments, never during dialog, battle or menus.
- **On the first calm turn after this battle,** make one `process_memory` add with these entries:
  1. "verified: Route2Gate→Route2 (15,40); CUT tree at (12,68) from (13,68); Route2 (8,71) DOWN → Viridian (18,1); Viridian (20,35) DOWN → Route1; Route1 south → Pallet; SURF from Pallet (8,15) facing LEFT → Route21."
  2. "verified: start menu cursor remembers its position — press START alone and read ▶ before A. nav_to `'grid'` error is transient — retry, or use counted presses. Ledges break long nav_to paths — use intermediate targets."
  3. "verified: dest_warp_id is 1-based; move-learn decline = A×3, B, A×3; water foes → STRENGTH."
- On reaching Cinnabar, store every warp (Center, Gym, Mansion, Lab) in a single call.

*This block is updated over time by the evolution loop.*
