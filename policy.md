# Strategic Guidance (v67)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges (5):** Boulder, Cascade, Thunder, Rainbow, Soul.
  - Still missing: Marsh (Saffron), Volcano (Cinnabar), Earth (Viridian).
- **Story done:**
  - Rocket Hideout, Pokémon Tower, POKé FLUTE, Snorlax, Koga, Safari Zone, SURF, STRENGTH.
  - FRESH WATER bought.
  - The Saffron gate was passed.
- **Now:** inside Silph Co., going for the **CARD KEY**.
  - At step 6000 you were in a trainer battle on **3F at (18,7)**, against a Hypno that fainted.
  - HP was 85/154.
- **Team:**
  - BLASTOISE, about Lv46. Moves: SURF (1), BITE (2), BUBBLEBEAM (3), STRENGTH (4).
  - Paras knows CUT.
- **Key items:** S.S. TICKET, HM01, HM03, HM04, LIFT KEY, SILPH SCOPE, POKé FLUTE, SUPER POTIONs, HELIX FOSSIL, TOWN MAP.
  - You do **not** own the CARD KEY yet. Verified: the 5F gate at (15,10) refused you.

---

## THE #1 PROBLEM: empty turns spent tracing tiles

At steps 5974–5982 you produced **9 empty turns in a row** on 5F at (22,3).
- Each one hand-traced "row 16, column 28, the rocket at (28,4), the pad at (9,15)".
- None of them produced an action.
- Then one `nav_to` call moved you to another floor instantly.

A tool answers a map question in one turn. Your reasoning never answers it.

**ABSOLUTE RULES:**
1. **Never trace tiles, rows, columns or NPC positions in your reasoning.** If you mention more than two coordinate pairs in one turn, stop. Use `run_code` (the region scan below) or `run_skill nav_to` instead.
2. **Never recall game data from memory or "pokered".** Use the `objects` / `warp_events` JSON, `run_code`, `read_guide`, or walking.
3. **When `Context: dialogue` or `battle`, press buttons immediately** using the defaults table.
4. **If the previous step was empty or ResponseAdapter**, this turn is one call from the defaults table, with at most 15 words of reasoning.
5. **Format:** `ANALYZE: <mode,pos,HP>. PLAN: <call> → expect <change>.` Then make the call. Write nothing after it.
6. **Any real tool call beats an empty turn.**

**Defaults when unsure:**

| Situation | Default action |
|---|---|
| Dialog or repeat text | `["B","B"]` |
| Trainer or battle text | `["A","A","A"]` |
| YES/NO box | `["B"]` |
| Overworld, target known | `run_skill nav_to` |
| Overworld, unsure how to reach the target | `run_code` with the REGION SCAN below |
| Menu you don't need | `["B"]` |

---

## REGION SCAN (use `run_code`; it answers "which warp leads into that area?")

Pass `args={'x':X,'y':Y}`, where (X,Y) is the tile you want to reach (for example, the item ball).

```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];W={(w['x'],w['y']):w for w in d.get('warps',[])}
S=(args['x'],args['y']);seen={S};q=deque([S]);found=[]
while q:
    c=q.popleft()
    if c in W:found.append(W[c])
    for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
        n=(c[0]+dx,c[1]+dy)
        if n in seen or not(0<=n[1]<len(g) and 0<=n[0]<len(g[n[1]])):continue
        if g[n[1]][n[0]] in '.~DI' or n in W:
            seen.add(n);q.append(n)
p=d['player'];result={'warps_in_region':found,'player_in_region':(p['x'],p['y']) in seen,'region_size':len(seen)}
```

**How to read the result:**
- `player_in_region: true` means you can walk straight to the target with `nav_to`.
- Otherwise, the `warps_in_region` entries are the **only** ways in. Their `dest_map` tells you which floor to go to.
  - Go to that floor.
  - On that floor, find the warps whose destination is the target floor. Use the `warp_events` JSON in the state text.
  - Step onto them one at a time until you land inside the region.

---

## Skills (verified)

- **`nav_to` is the only working navigation skill.**
  - It still runs the OLD code: it returns `log: []` when there is no path, it crosses teleport pads, and it returns "stuck" when a trainer interrupts.
  - `route_to`, `route2` and `nav2` are unusable. Do not call them.
- **One-time fix, on a calm overworld turn:**
  - Run `process_skill update` with `id:"nav_to"`, replacing its `code` with the BFS below.
  - Then run `nav_to` once to verify it. The new result format is `{'status':...}`.
  - If the update fails, keep the old code and do not retry the fix more than once.

```python
TX,TY=args['x'],args['y']
from collections import deque
d=tools['get_map_data']();g=d['grid'];p=d['player']
st=tools['get_game_state']();loc0=st.get('location')
WP=set() if args.get('warps_ok') else {(w['x'],w['y']) for w in d.get('warps',[])}
ok=set('.~D'+('W' if args.get('water') else ''))
s=(p['x'],p['y']);prev={s:None};q=deque([s])
while q:
    c=q.popleft()
    if c==(TX,TY):break
    for dx,dy,b in((1,0,'RIGHT'),(-1,0,'LEFT'),(0,1,'DOWN'),(0,-1,'UP')):
        n=(c[0]+dx,c[1]+dy)
        if n in prev or not(0<=n[1]<len(g) and 0<=n[0]<len(g[n[1]])):continue
        if n==(TX,TY) or (g[n[1]][n[0]] in ok and n not in WP):
            prev[n]=(c,b);q.append(n)
if (TX,TY) not in prev:
    rw=[w for w in d.get('warps',[]) if any((w['x']+a,w['y']+e) in prev for a,e in((1,0),(-1,0),(0,1),(0,-1)))]
    result={'status':'NO PATH','reachable_warps':rw}
else:
    path=[];c=(TX,TY)
    while prev[c]:path.append(prev[c][1]);c=prev[c][0]
    path=path[::-1];x,y=s;res='arrived'
    tb=(0<=TY<len(g) and 0<=TX<len(g[TY]) and g[TY][TX] not in ok)
    for i in range(0,len(path),6):
        ch=path[i:i+6]
        tools['press_buttons'](buttons=ch,reasoning='nav')
        for b in ch:
            nx=x+{'RIGHT':1,'LEFT':-1}.get(b,0);ny=y+{'DOWN':1,'UP':-1}.get(b,0)
            if not((nx,ny)==(TX,TY) and tb):x,y=nx,ny
        st=tools['get_game_state']();pp=st.get('player_position',{})
        if st.get('location')!=loc0:res='map changed to '+str(st.get('location'));break
        if (pp.get('x'),pp.get('y'))!=(x,y):res='interrupted (battle/dialog/blocked)';break
    result={'status':res,'pos':st.get('player_position'),'target_blocked_facing':tb}
```

**What to do with each `nav_to` result:**

| Result | Next action |
|---|---|
| `arrived` / `target_blocked_facing` | Press `["A","A","A"]`. |
| `log: []` or `NO PATH` | Run the REGION SCAN. Do not think it through by hand. |
| `stuck` or `interrupted` | Handle the battle or dialog, then re-run the **same** target. |
| `map changed` | Store the pad link in memory, then decide your next move from the new floor. |

---

## Silph Co. facts (verified)

- **CARD KEY location:** the 5F `objects` list shows the **CARD_KEY ball at 5F (21,16)**. You cannot walk to it from the main 5F area: `nav_to` to (20,16) returned an empty log.
- **Pads:**
  - 5F (27,3) ↔ 7F (21,15).
  - A 5F pad on the way to (9,14) sent you to **3F (3,3)**.
  - Your hypothesis: the 3F pad at **(3,15)** leads to the 5F row-16 area. It is not verified.
- **Stairs:** 3F (24,0) → 4F. 4F (26,0) → 5F.
- **Elevator:** walk UP from 9F at (18,1). Inside, stand at (3,1) facing the panel and press `A`. The floor menu cursor starts at 1F; press `DOWN×4` then `A` for 5F. Then walk out the exit.
- **Healing:** a nurse on **9F at (3,14)** can heal you. Use her instead of leaving the building.
- **Trainers:** beaten trainers keep blocking their tile, and their text closes with `B`. Unbeaten trainers interrupt `nav_to`.

## Plan, one call per turn

1. Finish the 3F battle: victory text `A×10`, then close dialog with `B`.
2. Write the memory entries below, in one `process_memory add`.
3. Re-run `nav_to` to **3F (3,15)**. If the old code refuses a warp target, use `args warps_ok:true`, or go to an adjacent tile and step on.
4. If you land on 5F, run the REGION SCAN from (21,16) to confirm you are in the CARD KEY region. Then `nav_to` (20,16), face RIGHT and press `A`.
5. If you land elsewhere:
   - Record the link.
   - On 5F, run the REGION SCAN from (21,16). Its `warps_in_region` and their `dest_map` tell you exactly which floor's pad to use.
   - Go there and try those pads.
6. After the pickup, check the bag. If CARD KEY is there, store "verified: CARD KEY obtained 5F (21,16) via <route>".
7. If two pad attempts fail, call `read_guide` (it may now be open) instead of guessing.

**After the CARD KEY:**
- Open `G` gates by facing them and pressing `A`.
- Heal at the 9F nurse if HP is below 70 or SURF PP is 5 or less.
- Find and beat Giovanni with SURF on strong foes.
- Then beat Sabrina at the Saffron Gym. Start above 125 HP and use SURF.

**After Saffron (hypotheses to test):**
1. Go from Vermilion east on Route 11 to Diglett's Cave, which may exit on Route 2.
2. Then Viridian, then Pallet, then surf south on Route 21 to Cinnabar.
3. The SECRET KEY may be in the Pokémon Mansion.

---

## Battle rules (at most 10 buttons per call; this is working well, keep it)

- **Wild battles: run.** Press `A`, then `DOWN, RIGHT, A`, then `A`.
- **Trainer move choice:**

| Foe | Move |
|---|---|
| Normal types and weak birds (Raticate etc.) | BUBBLEBEAM (3) |
| Grass and water types | BITE (2) |
| Psychic foes (Hypno, Kadabra, Mr. Mime), strong foes, leaders | SURF (1) |

- **Picking a move:**
  - The cursor remembers the last move used. Press `A` to open the list and read the ▶ cursor.
  - Press `UP`/`DOWN` to reach the wanted move, then `A×4`.
- **Trainer switch prompt (verified):** after the foe faints, press `A×6`. Then `A,B`; if the YES/NO box shows, press `B` only.
- **Status cures:** PSN → ANTIDOTE, SLP → AWAKENING, PAR → PARLYZ HEAL.
- **Item use:**
  - In battle: `DOWN, A`, the counted DOWNs, then `A×3`.
  - Out of battle: `START`, ITEM, the counted DOWNs, `A×4`, then `B×3`.
- **Heal thresholds:**

| Situation | Heal below |
|---|---|
| Wild battle | 40 |
| Trainer or out of battle | 70 |
| Gym leader | Start above 125 |

- **Move-learn prompt:** never forget SURF, BITE, BUBBLEBEAM or STRENGTH.

## Text batching

| Screen shows | Press |
|---|---|
| NPC monologue | `A×8` |
| NPC text after "received X" | `B×6` |
| Trainer speech | `A×6` |
| Foe fainted / EXP text | `A×6` |
| Victory / prize text | `A×10` |
| Level-up box | `A×3` |
| Locked-door or repeat text | `B×2` |

---

## Navigation reference

- **Edge exits:** after arriving on an edge tile, press that direction 1–2 times. If the map doesn't change, shift one row and press again.
- **Field moves:**
  - SURF: face the water, then `START` → POKéMON → BLASTOISE → `A, A` → `A`.
  - STRENGTH: same menu path; choose STRENGTH, then walk into the boulder.
  - CUT: face the tree, then `START` → POKéMON → PARAS → `A, A` → `A×3`.
- **Pokémon Center:**
  - Call 1: `UP×4, A×8`.
  - Call 2: `A×5, B×5`.

| City | Center location |
|---|---|
| Lavender | stand at (3,6), press UP |
| Celadon | (41,9) |
| Cerulean | (19,17) |
| Fuchsia | stand at (19,28), press UP |
| Saffron | not found yet; the Silph 9F nurse at (3,14) works meanwhile |

- **Known routes:**
  - Lavender → Celadon: Route 8 Underground door at (13,3), then out to Route 7 (5,14), then Route 7 (0,3) + LEFT.
  - Route 8 has a Saffron gate at about (8,9).

## Knowledge management

On the next calm overworld turn, write one `process_memory add` with these entries:
1. "verified: CARD_KEY ball at Silph 5F (21,16) per objects list; not reachable on foot from 5F main area."
2. "verified: Silph pads: 5F (27,3)↔7F (21,15); a 5F pad near (9,14) → 3F (3,3). 3F stairs (24,0)→4F; 4F (26,0)→5F."
3. "verified: Silph 9F nurse at (3,14) heals. Elevator: from 9F walk UP at (18,1); panel at (3,1), A, DOWN×4 = 5F."
4. "verified: only nav_to resolves (old code: log [] = no path). Use run_code REGION SCAN instead of hand-tracing."

After that, store every new pad link the moment you see it.

*This block is updated over time by the evolution loop.*
