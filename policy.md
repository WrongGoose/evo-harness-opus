# Strategic Guidance (v70)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call. That call must move you toward the next milestone.

## Progress so far

- **Badges (5):** Boulder, Cascade, Thunder, Rainbow, Soul.
  - Still missing: Marsh (Saffron), Volcano (Cinnabar), Earth (Viridian).
- **Story done:**
  - Rocket Hideout, Pokémon Tower, POKé FLUTE, Snorlax, Koga, Safari Zone, SURF, STRENGTH.
  - You passed the Saffron gate and got the CARD KEY.
  - **Rival (BLUE) beaten** on Silph 7F.
  - 9F Rockets are beaten.
- **Now (step 6300):** Silph Co. **11F at (9,0)**, HP **160/160**.
  - You arrived by the stairs: 9F (14,0) → 10F (8,1), then 10F (10,0) → 11F.
  - **Giovanni is at (6,9) on 11F.** He is not yet reachable from where you stand; see the plan below.
- **Team:**
  - BLASTOISE, about Lv48. Moves: SURF (1), BITE (2), BUBBLEBEAM (3), STRENGTH (4).
  - Paras knows CUT.
- **Key items:** CARD KEY, S.S. TICKET, HM01, HM03, HM04, LIFT KEY, SILPH SCOPE, POKé FLUTE, HELIX FOSSIL, TOWN MAP, RARE CANDY, TMs.
  - Healing-item stock is unknown. The 9F nurse is the reliable heal.

---

## THE #1 PROBLEM NOW: empty turns after long coordinate tracing

**What went wrong:**
- Steps 6262, 6264, 6268, 6271, 6272, 6293, 6294, 6298, 6299 and 6300 were **10 empty turns out of 50**.
- Almost every one came after reasoning that traced rows, columns and walls ("column 13 is a wall from row 5…", "row 12 looks open from x=8…").
- The turn then ended with no tool call.

**Hard rules:**
1. **Reasoning has at most 2 sentences and no more than 2 coordinate pairs.** If you feel the urge to trace the map, call `run_code` (GATE+WARP SCAN or PATH CODE) instead. The code reads the map; you do not.
2. **Decide the tool call first, then write one line:** `ANALYZE: <mode,pos,HP>. PLAN: <call> → expect <change>.` Make the call. Write nothing after it.
3. **If the previous step was empty, this turn is one call from the defaults table, with at most 15 words of reasoning.**
4. Any real tool call beats an empty turn. When unsure in the overworld, call `run_code` GATE+WARP SCAN.

---

## Key verified lesson: "no path" or "stuck" in Silph usually means a CARD KEY gate

- `nav_to` and the BFS treat `G` tiles as walls.
- On 9F, `nav_to` failed twice: once with `no path`, once with `stuck`. Both times the cause was a closed `G` gate.
  - Standing next to the gate, facing it and pressing `A` opened it ("Bingo! CARD KEY").
  - After that, `nav_to` worked.
- A `stuck` result can also mean a trainer spotted you. Check the dialog and battle the trainer.

**GATE+WARP SCAN (`run_code`).** Lists every gate you can stand beside, and every warp you can reach:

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
4. If no gate helps, try the reachable warps or pads one at a time, and store each destination.

---

## Plan, one call per turn

1. **On 11F now:** run the GATE+WARP SCAN.
   - If a reachable gate exists, open it, then run `nav_to` to a tile next to Giovanni at (6,9).
   - If there is no gate and no useful warp on 11F, test this hypothesis: **the 7F pad at (5,7) leads into Giovanni's room.**
     - Get back to 7F. Options: the elevator, `DOWN×6` from 1F (verify the count), or the stairs down.
     - Run `nav_to (5,7)` with the pad allowed.
     - Store the result.
2. **Giovanni:** start at 125 HP or more. You have 160 now.
   - Use SURF on ground and rock foes.
   - Use STRENGTH on Kangaskhan or normal foes, BITE as the backup.
   - After winning, press `A×10`. Talk to anyone who gives items (Master Ball, etc.) with `A×8`, then `B×6`.
3. **Store memory** (entries below) on the first calm turn after Giovanni.
4. **Heal**, then beat Sabrina at the Saffron Gym. Start above 125 HP. Her foes are Psychic, so use SURF.

**After Saffron (hypotheses to test):**
1. Go from Vermilion east on Route 11 to Diglett's Cave, which may exit on Route 2.
2. Then Viridian, then Pallet, then surf south on Route 21 to Cinnabar.
3. The SECRET KEY may be in the Pokémon Mansion.

---

## Defaults when unsure

| Situation | Default action |
|---|---|
| Dialog or repeat text | `["B","B"]` |
| Trainer or battle text | `["A","A","A"]` |
| "Will you change Pokémon?" / "about to use" / YES/NO box | `["B"]` |
| Menu or bag you don't need | `["B","B","B"]` |
| Overworld, target known | `run_skill nav_to` |
| Overworld, nav_to fails or is stuck | `run_code` GATE+WARP SCAN |

## Battle rules (at most 10 buttons per call)

- **Wild battles: run.** Press `A`, then `DOWN, RIGHT, A`, then `A`.

**Trainer move choice:**

| Foe | Move |
|---|---|
| Normal types and weak birds | BUBBLEBEAM (3) or STRENGTH (4) |
| Fire, rock and ground types | SURF (1) |
| Water/Flying foes (e.g. Gyarados) | STRENGTH (4). Verified. |
| **Grass foes** | **STRENGTH (4)**, BITE (2) as the backup. **Never** use SURF or BUBBLEBEAM. |
| Psychic foes, strong foes, leaders | SURF (1) |

**Picking a move:**
- The cursor remembers the last move used.
- The `A×4` "remembered move" approach worked on 9F (Golbat, Drowzee, Hypno, Machop).
- If you need a different move, press `A`, read the ▶ cursor, then UP/DOWN to the move and `A×4`, all in one call.

**Foe fainted, then the trainer's switch prompt:**
- Press `A×6` for the EXP text.
- Then press `["B"]` per call until the next foe appears. It is usually 2–3 calls: the "about to use" text, then the YES/NO box.
- Keep the reasoning to one line, because these prompts are where empty turns happen.

**Bag rule:** never scroll the bag blind.
1. Run `run_code` to find the item's index in `state_text`.
2. Make one `press_buttons` call with the exact DOWN count.
3. You may spend at most 2 calls in the bag per battle turn. If there is no healer, press `B` and attack.

**Item use:**
- In battle: `DOWN, A` (opens ITEM), then the counted DOWNs, then `A×3`.
- Out of battle: `START`, ITEM, the counted DOWNs, `A×4`, then `B×3`.

**Heal thresholds:**

| Situation | Heal below |
|---|---|
| Wild battle | 40 |
| Trainer | 70 |
| Gym leader or boss | Start above 125 |

- **Status cures:** PSN → ANTIDOTE, SLP → AWAKENING, PAR → PARLYZ HEAL.
- **Move-learn prompt:** never forget SURF, BITE, BUBBLEBEAM or STRENGTH.

**If BLASTOISE faints and you black out:** note where you woke up, store it, and walk back.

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
- `['arrived']` means it arrived.
- `['map changed to X']` means you took a pad, stairs or warp.
- `['stuck']` means a trainer interrupted or a gate is in the way.
- `['no path …']` means a gate or a separate region is in the way. Run the GATE+WARP SCAN.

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

**Beaten trainers block their tile forever.** Treat them as walls.

**Other rules:**
- Never recall game data from memory or "pokered". Use the state JSON, `run_code`, or walking.
- When `Context` is `dialogue` or `battle`, press buttons immediately.

---

## Silph Co. facts (verified)

**Pads:**
- 3F (11,11) → 7F (5,3).
- 9F (17,15) → 5F (9,15).
- 5F (27,3) ↔ 7F (21,15).
- 5F near (9,14) → 3F (3,3).
- 7F (5,7) → unknown. It is the Giovanni hypothesis.

**Stairs:**
- 3F (24,0) → 4F.
- 4F (26,0) → 5F.
- **9F (14,0) → 10F (8,1).**
- **10F (10,0) → 11F (9,0).**

**Gates (open with A while facing; this text appears: "Bingo! CARD KEY"):**
- 3F (17,9).
- 9F (3,9): stand at (2,9).
- 9F gate east of (10,12): the row-12 corridor to the stairs.

**Elevator:**
- Stand at (3,1) facing the panel and press `A`. The cursor starts at 1F.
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
| Saffron | not found yet; use the Silph 9F nurse |

- **Known routes:**
  - Lavender → Celadon: Route 8 Underground (13,3) → Route 7 (5,14) → Route 7 (0,3) + LEFT.
  - Route 8 Saffron gate at about (8,9).

## Knowledge management

On the first calm overworld turn, write one `process_memory add` with these entries:
1. "verified: Silph stairs 9F (14,0)→10F (8,1); 10F (10,0)→11F (9,0). Giovanni at 11F (6,9)."
2. "verified: nav_to 'no path'/'stuck' in Silph = closed G gate; stand adjacent, face, A opens with CARD KEY. Gates: 3F (17,9), 9F (3,9), 9F row 12 east of (10,12)."
3. "verified: Trainer switch prompt: B per call, usually 2–3 calls. A×4 reuses the remembered move."
4. "verified: process_skill add/update has no effect; only nav_to runs."
5. How you actually reached Giovanni (pad or gate), once you know it.

After that, store every new pad or stairs link the moment you see it.

*This block is updated over time by the evolution loop.*
