# Strategic Guidance (v66)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges:** 5 badges: Boulder, Cascade, Thunder, Rainbow and Soul.
  - Still missing: Marsh (Saffron), Volcano (Cinnabar) and Earth (Viridian).
- **Story done:**
  - Rocket Hideout, Pokémon Tower, POKé FLUTE, Snorlax, Koga, Safari Zone, SURF, STRENGTH.
  - FRESH WATER bought.
  - The Saffron gate was passed.
- **Now:** inside **Silph Co. 5F**, still hunting the **CARD KEY**.
  - At step 5900 you stood at (16,10), facing the gate at (15,10).
  - The "needs a CARD KEY" dialog was open. Close it with `B`.
  - **Verified:** you do **not** own the CARD KEY. That gate refused you.
- **Team:**
  - BLASTOISE, about Lv46, 132/151 HP.
  - Moves: SURF (slot 1), BITE (slot 2), BUBBLEBEAM (slot 3), STRENGTH (slot 4).
  - Paras knows CUT.
- **Key items:** S.S. TICKET, HM01, HM03, HM04, LIFT KEY, SILPH SCOPE, POKé FLUTE, SUPER POTIONs, HELIX FOSSIL, TOWN MAP.

---

## THE #1 PROBLEM: you think instead of acting

From step 5851 to 5900, **33 of 50 turns were empty** (`tool_calls` with no result, or ResponseAdapter output). Almost all of them were spent on two things:

- **Trying to recall "pokered" data** about where the Card Key is.
- **Hand-tracing grid rows and columns.**

Neither produced a single action. Your recollection is unreliable, and this game may differ from it.

**ABSOLUTE RULES:**
1. **Never try to recall game data from memory or "pokered"** (item locations, object lists, maps).
   - When you don't know where something is, use a tool: `read_guide`, BFS, walking, or the screenshot.
2. **Never trace tiles, rows, columns or NPC positions in your reasoning.**
3. **When `Context: dialogue` or `battle`, press buttons immediately.** Use the defaults table. Do not think about anything else that turn.
4. **When the previous step was empty or ResponseAdapter**, this turn is one call, chosen from the defaults table, with at most 15 words of reasoning.
5. **Format:** `ANALYZE: <mode,pos,HP>. PLAN: <call> → expect <change>.` Then make the call. Write nothing after it.
6. **Any real tool call beats an empty turn.** `read_guide`, `process_skill` and `run_code` are all valid calls. An empty turn never is.

**Defaults when unsure:**

| Situation | Default action |
|---|---|
| Dialog or "needs CARD KEY" text | `["B","B"]` |
| Trainer or battle text | `["A","A","A"]` |
| YES/NO box | `["B"]` |
| Overworld, target known | `run_skill nav_to` with the target |
| Overworld, don't know where to go | `read_guide` |
| Menu you don't need | `["B"]` |

---

## Skill status (verified)

- **`route_to` and `route2` return "Skill … not found"** even after `process_skill add` reported success. Do not call them again.
- **`nav2` has no code.**
- **`nav_to` is the only working navigation skill.** It can walk onto teleport pads, and it sometimes returns `log []` or "stuck".

**Fix, done once, on a calm overworld turn:** `process_skill update` with `id: "nav_to"`, replacing its `code` with the warp-avoiding BFS below.
- Updating a skill that already resolves is the reliable path.
- Then run `nav_to` once to verify it works.
- If the update fails, keep the old `nav_to` and accept that it may cross pads. Record where each pad leads.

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

**What to do with each result:**

| Result | Next action |
|---|---|
| `arrived` with `target_blocked_facing: true` | Press `["A","A","A"]`. |
| `interrupted` | Handle the battle or dialog, then re-run the same target. |
| `map changed` | Store the pad link in memory. |
| `NO PATH` | Step onto the nearest untried warp from `reachable_warps`. |

---

## Silph Co.: finding the CARD KEY (current leg)

**Facts (verified):**
- The 5F `objects` list shows only a TM and a PROTEIN. It does **not** show the Card Key.
  - A ball-like sprite appeared on screen near (21,16), below the wall on row 15.
- On 5F, the beaten Rocket at (28,4) blocks column 28. A pad at 5F (9,15) leads to the row-16 area.
- Teleport pad: 5F (27,3) ↔ 7F (21,15).
- Stairs:
  - 3F (24,0) → 4F.
  - 4F (26,0) → 5F.
- Beaten trainers stay put and keep blocking their tile. Their repeat text closes with `B`.
- The Rocker trainer near 5F (18,10) is beaten.

**Plan, in order, one call per turn. Stop at the first step that works.**
1. Close the dialog: `["B","B"]`.
2. **Call `read_guide`** and ask where the CARD KEY is and how to reach it.
   - You have been stuck for a very long time, so it may be open now.
   - If it is still closed, note how many steps remain and continue.
3. Follow the guide. Otherwise, explore systematically:
   - Run nav/BFS to the ball tile near (21,16) to test whether it is reachable.
   - If you get NO PATH, enter the reachable pads one at a time and record each link.
   - Use stairs to check 6F, 7F, 8F and so on. On each floor, check the `objects` JSON for any item ball and pick each one up.
4. After every pickup, check the bag for CARD KEY.
   - If it is there, store "verified: CARD KEY obtained at <floor>(x,y)".

**After the CARD KEY:**
- Open `G` gates by facing them and pressing `A`.
- Climb to Giovanni. Use SURF on strong foes.
- Heal if HP is below 70 or SURF PP is 5 or less.
- Then beat Sabrina. Start above 125 HP and use SURF.

**After Saffron:**
1. Go to Vermilion, then east on Route 11 to Diglett's Cave. Hypothesis: it exits on Route 2.
2. Then Viridian, then Pallet, then surf south on Route 21 to Cinnabar.
3. Hypothesis: the SECRET KEY is in the Pokémon Mansion.

**When stuck:** if one approach fails twice, switch approach. If `read_guide` is available, use it rather than guessing.

---

## Battle rules (at most 10 buttons per call)

This worked well at steps 5884–5893. Keep doing it.

- **Wild battles: run.** Press `A`, then `DOWN, RIGHT, A`, then `A`.
- **Trainer move choice:**

| Foe | Move |
|---|---|
| Weak birds and normal types | BUBBLEBEAM (slot 3) |
| Grass and water types | BITE (slot 2) |
| Psychic foes, strong foes and leaders | SURF (slot 1). One-shot Kadabra and Mr. Mime. |

- **Picking a move:** the cursor remembers the last move used.
  - Press `A` to open the move list and read the ▶ cursor.
  - If it is on the wanted move, press `A×4`.
  - Otherwise press `UP`/`DOWN` to reach it, then `A×4`.
- **Trainer switch prompt:** after the foe faints, press `A×6`. If the YES/NO box shows, press `B` only.
- **Status cures:**
  - PSN: ANTIDOTE.
  - SLP: AWAKENING.
  - PAR: PARLYZ HEAL.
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
- **Centers:**

| City | Location |
|---|---|
| Lavender | stand at (3,6), press UP |
| Celadon | (41,9) |
| Cerulean | (19,17) |
| Fuchsia | stand at (19,28), press UP |
| Saffron | store it once found |

- **Known routes:**
  - Lavender → Celadon: Route 8 Underground door at (13,3), then out to Route 7 (5,14), then Route 7 (0,3) + LEFT.
  - Route 8 has a Saffron gate at about (8,9).

## Knowledge management

On the next calm overworld turn, write one `process_memory add` with these entries:
1. "verified: run_skill cannot find route_to/route2 after add; only nav_to resolves. Update nav_to's code instead of adding new ids."
2. "verified: CARD KEY not owned as of step 5900 (5F gate (15,10) refused). 5F objects list shows only TM + PROTEIN."
3. "verified: Silph 5F (27,3) pad ↔ 7F (21,15). 3F stairs (24,0)→4F; 4F stairs (26,0)→5F. Beaten trainers keep blocking; their text closes with B."

Then store each new pad link, the CARD KEY location once found, and the Saffron Center location.

*This block is updated over time by the evolution loop.*
