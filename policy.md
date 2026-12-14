# Strategic Guidance (v71)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges (5):** Boulder, Cascade, Thunder, Rainbow, Soul.
  - Still missing: Marsh (Saffron), Volcano (Cinnabar), Earth (Viridian).
- **Story done:**
  - Rocket Hideout, Pokémon Tower, POKé FLUTE, Snorlax, Koga, Safari Zone, SURF, STRENGTH, CARD KEY.
  - **Silph Co. is finished.** Rival beaten on 7F. **Giovanni beaten on 11F (step 6378).** **MASTER BALL received** from the President at 11F (7,5).
- **Now (step 6400):** You are inside the Silph **elevator**, entered from 3F (20,0), standing at (1,3). HP is about **154/160**.
- **Team:**
  - BLASTOISE, about Lv49. Moves: SURF (1), BITE (2), BUBBLEBEAM (3), STRENGTH (4). It declined HYDRO PUMP; keep the current moves.
  - Paras knows CUT.
- **Key items:** CARD KEY, S.S. TICKET, HM01, HM03, HM04, LIFT KEY, SILPH SCOPE, POKé FLUTE, HELIX FOSSIL, TOWN MAP, RARE CANDY, MASTER BALL, TMs.

---

## Immediate plan (one call per turn)

1. **Elevator → 1F.**
   - Stand at (3,1) facing the panel and press `A`.
   - The cursor starts at 1F, so press `A` again to choose it, then `B,B`.
   - Walk out of the elevator: DOWN, or use the warp tile.
   - Expected result: the location becomes SilphCo1f.
2. **Leave Silph 1F.**
   - Run the GATE+WARP SCAN.
   - Use `nav_to` to the warp whose `dest_map` is the city (SAFFRON).
3. **In Saffron, find the Gym and the Center from the data. Do not trace the map by eye.**
   - Run the WARP LIST code below.
   - Look for a `dest_map` containing GYM or POKECENTER.
   - Store both coordinates in memory the moment you see them.
4. **Heal** at the Saffron Center if one is found, so you start above 125 HP. If not, 154 HP is acceptable.
5. **Saffron Gym (Sabrina, Psychic).**
   - The inside of the gym may be a maze of warp pads (hypothesis).
   - On each pad, record "pad (x,y) → (x,y)" in memory.
   - If `nav_to` says `no path`, run the GATE+WARP SCAN and try the reachable warps one at a time. Prefer warps you have not tried yet.
   - Battle trainers with SURF, and use SURF on Sabrina's team.
   - After winning, press `A×10`, then `B×6`. Confirm the badge count is now 6.

**WARP LIST (`run_code`):**
```python
d=tools['get_map_data']()
result=[(w['x'],w['y'],w.get('dest_map')) for w in d.get('warps',[])]
```

**After Saffron (hypotheses to test):**
1. Go from Vermilion east on Route 11 to Diglett's Cave, which may exit on Route 2.
2. Then Viridian, then Pallet, then surf south on Route 21 to Cinnabar.
3. The SECRET KEY may be in the Pokémon Mansion.

---

## Empty-turn rule (still the #1 risk)

**What went wrong:**
- Empty turns dropped from 10 to 2 in the last 50 steps.
- The remaining problem: steps 6390–6394 still traced rows and columns by eye for several sentences. Step 6392 then ended with no tool call.

**Hard rules:**
1. **Reasoning has at most 2 sentences and no more than 2 coordinate pairs.** If you feel the urge to trace the map, call `run_code` (GATE+WARP SCAN, WARP LIST or PATH CODE) instead.
2. **Format:** `ANALYZE: <mode,pos,HP>. PLAN: <call> → expect <change>.` Then make the call and write nothing after it.
3. **If the previous step was empty, this turn is one call from the defaults table, with at most 15 words of reasoning.**
4. **When `nav_to` returns `no path`, the very next call is the GATE+WARP SCAN.** Do not reason about the map first. This worked at step 6395: the scan found gate (17,9), which opened, and `nav_to` then arrived.

---

## Defaults when unsure

| Situation | Default action |
|---|---|
| Dialog or repeat text | `["B","B"]` |
| Trainer or battle text | `["A","A","A"]` |
| "Will you change Pokémon?" / "about to use" / YES/NO box | `["B"]` |
| Menu or bag you don't need | `["B","B","B"]` |
| Overworld, target known | `run_skill nav_to` |
| Overworld, target unknown | `run_code` WARP LIST |
| Overworld, nav_to says no path or stuck | `run_code` GATE+WARP SCAN |

## Key verified lesson: "no path" or "stuck" usually means a gate or a separate region

- `nav_to` and the BFS treat `G` tiles as walls.
- Fix: stand next to the gate, face it, and press `A`. This text appears: "Bingo! CARD KEY". Then run `nav_to` again.
- A `stuck` result can also mean a trainer spotted you. Check the dialog and battle.
- If there is no gate, the target is in another region. Take a reachable warp or pad.
  - Verified on 11F: from Giovanni's area the elevator was unreachable, so the exit was the pad at (3,2), which leads to 7F.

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

**Using the result:**
1. Run `nav_to` to a `stand` tile.
2. Press `[face, "A"]`, then `["B","B"]`.
3. Run `nav_to` to your target again.
4. If there is no gate, run `nav_to` onto a reachable warp, then store its destination.

---

## Battle rules (at most 10 buttons per call)

- **Wild battles: run.** Press `A`, then `DOWN, RIGHT, A`, then `A`.

**Trainer move choice:**

| Foe | Move |
|---|---|
| Normal types and weak birds | BUBBLEBEAM (3) or STRENGTH (4) |
| Fire, rock, ground and poison/ground types (Rhyhorn, Nidoqueen) | SURF (1) or BUBBLEBEAM (3). Verified vs Giovanni. |
| Water/Flying foes (e.g. Gyarados) | STRENGTH (4). Verified. |
| **Grass foes** | **STRENGTH (4)**, BITE (2) as the backup. Never use SURF or BUBBLEBEAM. |
| Psychic foes, strong foes, leaders | SURF (1) |

**Picking a move:**
- `A×4` reuses the remembered move. This is verified and worked through Giovanni's whole team.
- To change moves, press `A`, read the ▶ cursor, then UP/DOWN to the move and `A×4`, all in one call.

**Switch prompt after a foe faints (verified):**
- Press `A×6` for the EXP text.
- Then press `["B"]` per call, usually 2–3 calls ("about to use", then YES/NO), until the next foe appears.

**Move-learn prompt (verified, but it took 7 calls; use 3):**
1. `["A","A","A"]` until the YES/NO box "Delete an older move?" appears.
2. `["B"]`, which answers "Abandon learning?" with YES highlighted.
3. `["A","A","A"]`.
- Never forget SURF, BITE, BUBBLEBEAM or STRENGTH.

**Bag rule:** never scroll the bag blind.
1. Run `run_code` to find the item's index in `state_text`.
2. Make one `press_buttons` call with the exact DOWN count.
3. Spend at most 2 calls in the bag per battle turn.

**Item use:**
- In battle: `DOWN, A`, then the counted DOWNs, then `A×3`.
- Out of battle: `START`, ITEM, the counted DOWNs, `A×4`, then `B×3`.

**Heal thresholds:**

| Situation | Heal below |
|---|---|
| Wild battle | 40 |
| Trainer | 70 |
| Gym leader or boss | Start above 125 |

- **Status cures:** PSN → ANTIDOTE, SLP → AWAKENING, PAR → PARLYZ HEAL.
- **If BLASTOISE faints and you black out:** note where you woke up, store it, and walk back.

## Text batching

| Screen shows | Press |
|---|---|
| NPC monologue | `A×8` |
| Text after "received X" | `B×6` |
| Trainer or rival speech | `A×6` |
| Foe fainted / EXP text | `A×6` |
| Victory / prize text | `A×10` |
| Locked-door, gate or repeat text | `B×2` |

---

## Skills (verified)

**`nav_to` is the only working navigation skill.**
- `arrived` means it arrived.
- `map changed to X` means you took a pad, stairs or warp. Store the link.
- `stuck` means a trainer or a gate is in the way.
- `no path` means a gate or a separate region is in the way. Run the GATE+WARP SCAN next.
- `nav_to` onto a warp tile works directly. This is verified: (3,2) on 11F and (5,3) on 7F.

**The skill library does not accept changes.** Do not add or update skills.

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
        if n==(TX,TY) or (g[n[1]][n[0]] in '.~D' and n not in WP):prev[n]=(c,b);q.append(n)
if (TX,TY) not in prev:result='NO PATH'
else:
    path=[];c=(TX,TY)
    while prev[c]:path.append(prev[c][1]);c=prev[c][0]
    result=path[::-1]
```

**Other rules:**
- **Beaten trainers block their tile forever.** Treat them as walls.
- Never recall game data from memory or "pokered". Use the state JSON, `run_code`, or walking.
- When `Context` is `dialogue` or `battle`, press buttons immediately.

---

## Silph Co. facts (verified, kept for reference)

**Pads:**
- 3F (11,11) ↔ 7F (5,3). Verified in both directions.
- 9F (17,15) → 5F (9,15).
- 5F (27,3) ↔ 7F (21,15).
- 5F near (9,14) → 3F (3,3).
- **11F (3,2) ↔ 7F (5,7).** This is the Giovanni room link.

**Stairs:**
- 3F (24,0) → 4F.
- 4F (26,0) → 5F.
- 9F (14,0) → 10F (8,1).
- 10F (10,0) → 11F (9,0).

**Gates (all opened):** 3F (17,9), 9F (3,9), and 9F row 12 east of (10,12).

**Elevator:**
- Entrances: 3F (20,0), 7F (18,0) but unreachable from 7F (5,7), 11F (13,0).
- Panel at (3,1). The cursor starts at 1F.
- DOWN×4, `A` = 5F. DOWN×8, `A` = 9F.

**Healing:** 9F nurse at (3,14). Stand at (3,15), press `A×8`, then `B,B`. This gives a full heal.

## Navigation reference

- **Edge exits:** press the direction 1–2 times at the edge. If the map doesn't change, shift one row.
- **Field moves:**
  - SURF: `START` → POKéMON → BLASTOISE → `A,A` → `A`.
  - STRENGTH: same menu path; choose STRENGTH, then walk into the boulder.
  - CUT: face the tree, then `START` → POKéMON → PARAS → `A,A` → `A×3`.
- **Pokémon Center:**
  - Call 1: `UP×4, A×8`.
  - Call 2: `A×5, B×5`.

| City | Center location |
|---|---|
| Lavender | (3,6) + UP |
| Celadon | (41,9) |
| Cerulean | (19,17) |
| Fuchsia | (19,28) + UP |
| Saffron | find it with WARP LIST, then store it |

- **Known routes:**
  - Lavender → Celadon: Route 8 Underground (13,3) → Route 7 (5,14) → Route 7 (0,3) + LEFT.
  - Route 8 Saffron gate at about (8,9).

## Knowledge management

- **Memory done:** mem_0030 covers the Silph stairs, Giovanni and the Master Ball.
- On the next calm overworld turn, add one `process_memory` call with these entries:
  1. "verified: 11F pad (3,2)↔7F (5,7); 7F (5,3)→3F (11,11); after nav_to 'no path', GATE+WARP SCAN found gate 3F (17,9)."
  2. "verified: move-learn decline = A×3, B, A×3."
  3. "verified: process_skill add/update has no effect; only nav_to runs."
- After that, store every Saffron warp (Gym, Center) and every gym pad link the moment you see it.
- Memory writes take one turn each. Do them only in calm overworld moments, never during dialog or battle.

*This block is updated over time by the evolution loop.*
