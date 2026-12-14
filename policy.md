# Strategic Guidance (v65)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges:** 5 badges: Boulder, Cascade, Thunder, Rainbow and Soul.
  - Still missing: Marsh (Saffron), Volcano (Cinnabar) and Earth (Viridian).
- **Story done:**
  - Rocket Hideout, Pokémon Tower, POKé FLUTE, Snorlax, Koga, Safari Zone, SURF, STRENGTH.
  - FRESH WATER bought.
  - The Saffron gate was passed.
- **Now:** inside **Silph Co. (Saffron), on 5F**, hunting the **CARD KEY**.
  - At step 5800 you were at (28,3).
  - The beaten Rocket at (28,4) is still standing there and blocks column 28.
- **Team:**
  - BLASTOISE, about Lv45, max HP 151, at 132 HP at step 5800.
  - Moves: SURF (slot 1), BITE (slot 2), BUBBLEBEAM (slot 3), STRENGTH (slot 4).
  - Paras knows CUT.
- **Key items:** S.S. TICKET, HM01, HM03, HM04, LIFT KEY, SILPH SCOPE, POKé FLUTE, SUPER POTIONs, HELIX FOSSIL, TOWN MAP.

---

## THE #1 PROBLEM: you stopped acting

From step 5753 to 5800, about **30 of 48 turns were wasted**. They were empty `tool_calls` or "ResponseAdapter" outputs, spent hand-tracing grid rows, columns, Rockets and warps. You cannot read the grid reliably by eye, but code can.

**ABSOLUTE RULES:**
1. **Never trace tiles, rows, columns or NPC positions in your reasoning.** Any thought like "column 8 row 3 has an N…" is banned. Run `route_to` instead.
2. **If your previous step shows `Action: tool_calls` with no result, or a ResponseAdapter output, this turn must be a `press_buttons` or `run_skill` call.**
   - Write at most 15 words of reasoning.
   - Use the defaults table below.
3. **Pathfinding is never done in `run_code` and never done mentally.** Use the `route_to` skill. It finds the path and walks it in one call.
4. **Format:** `ANALYZE: <mode,pos,HP>. PLAN: <call> → expect <change>.` Then make one call. Write nothing after the call.

**Defaults when unsure:**

| Situation | Default action |
|---|---|
| Dialog, battle or transition text | `["A","A","A"]` |
| Text from a defeated trainer that repeats | `["B","B"]` |
| YES/NO box | `["B"]` |
| Overworld | `run_skill route_to` to the current target |
| Menu you don't need | `["B"]` |

---

## FIRST ACTION if the `route_to` skill does not exist yet

Create it with one `process_skill` call (`action: "add"`, id `route_to`, path `navigation/route_to`) using this code. It is BFS that **avoids warp tiles unless a warp is the target**. It walks the path in chunks of 6 and stops on a map change, battle or blockage. If the target tile is blocked (an item ball, NPC or sign), it ends facing that tile, so you then press `A`.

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
        tools['press_buttons'](buttons=ch,reasoning='route_to')
        for b in ch:
            nx=x+{'RIGHT':1,'LEFT':-1}.get(b,0);ny=y+{'DOWN':1,'UP':-1}.get(b,0)
            if not((nx,ny)==(TX,TY) and tb):x,y=nx,ny
        st=tools['get_game_state']();pp=st.get('player_position',{})
        if st.get('location')!=loc0:res='map changed to '+str(st.get('location'));break
        if (pp.get('x'),pp.get('y'))!=(x,y):res='interrupted (battle/dialog/blocked)';break
    result={'status':res,'pos':st.get('player_position'),'target_blocked_facing':tb}
```

**Usage:** `run_skill route_to {"x":X,"y":Y}`. Add `"water":true` when surfing, and `"warps_ok":true` only if you want to cross pads.

| Result | Next action |
|---|---|
| `arrived` with `target_blocked_facing: true` | Press `["A","A","A"]` to pick up the item or talk. |
| `interrupted` | Handle the battle or dialog, then re-run the **same** target. |
| `map changed` | You hit a warp. Read the new location and store the pad link in memory. |
| `NO PATH` | Read `reachable_warps` and step onto the nearest **untried** one. Record where it leads. |

**If the skill errors:** fall back to `nav_to`, then fix the skill with one `process_skill update`. Don't debug by hand-tracing.

---

## Silph Co. (current leg)

**Verified facts:**
- `nav_to` **walks onto teleport pads**. At step 5788 it was sent to 5F (20,16), stepped onto a pad, and landed on 7F.
  - Inside Silph, always use `route_to`, which avoids warps.
- Teleport pad: **5F (27,3) ↔ 7F (21,15)**.
- Stairs:
  - 3F → 4F: stairs at (24,0).
  - 4F → 5F: stairs at (26,0).
- **Beaten trainers stay on their tile and keep blocking it.** Talking to them again repeats their text; close it with `B`, not `A`.

**Finding the CARD KEY:**
- Read its coordinates from the `objects` JSON in the state text. Do not use your memory: you used both (21,16) and (19,15) earlier.
- Run `route_to` with **the item's own tile** as the target. You end up facing it; then press `A×3`.
- Confirm that CARD KEY appears in the bag. If it does not, face the ball and press `A` again.

**If `route_to` says NO PATH on a floor:**
1. Try each reachable pad or stairs one at a time.
2. Store each link right after you cross it, as `process_memory add` "verified: Silph XF (x,y) pad → YF (x,y)".
3. Do not repeat a pad you have already recorded.

**After you have the CARD KEY:**
- `G` tiles are Card Key gates. Walk into one, face it and press `A` to open it.
- Climb toward the top floors, where Giovanni is expected. Use SURF on strong foes.
- **Heal if HP is below 70, or SURF PP is 5 or less.** Use a SUPER POTION, or the Saffron Center.

**Then:** beat Sabrina (psychic). Start above 125 HP and use SURF.

**After Saffron:**
1. Go to Vermilion, then east on Route 11 to Diglett's Cave. Hypothesis: it exits on Route 2.
2. Then Viridian, then Pallet, then surf south on Route 21 to Cinnabar.
3. Hypothesis: the SECRET KEY is in the Pokémon Mansion.

**When stuck:** if one leg fails 3 times, test a different exit. After 6 turns stuck on one obstacle, call `read_guide`.

---

## Battle rules (at most 10 buttons per call)

- **Wild battles: run.** Press `A`, then `DOWN, RIGHT, A`, then `A`.
- **Trainer move choice:**

| Foe | Move |
|---|---|
| Weak birds and normal types | BUBBLEBEAM (slot 3) |
| Grass and water types | BITE (slot 2) |
| Psychic foes, strong foes and leaders | SURF (slot 1). It took about 70% of a Hypno's HP. |

- **Picking a move:** the FIGHT cursor remembers the last move used.
  - Press `A` to open the move list and read the ▶ cursor.
  - If it is already on the wanted move, press `A×4`.
  - Otherwise press `UP`/`DOWN` to reach the move, then `A×4`.
- **Trainer switch prompt:** press `A×6` after the foe faints. If the YES/NO box shows, press `B` only.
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

---

## Navigation reference

- **Outdoors on land:** `nav_to` works. If it stops early or returns `log []`, use `route_to`.
- **Indoors, near pads, ledges or water:** always use `route_to`.
- **Edge exits:** after arriving on an edge tile, press that direction 1–2 times. If the map doesn't change, step one row over and press again.
- **Field moves:**
  - SURF: face the water, then `START` → POKéMON → BLASTOISE → `A, A` → `A`.
  - STRENGTH: same menu path; choose STRENGTH, then walk into the boulder.
  - CUT: face the tree, then `START` → POKéMON → PARAS → `A, A` → `A×3`.
- **Pokémon Center:**
  - Call 1: `UP×4, A×8`.
  - Call 2: `A×5, B×5`.
  - If the dialog is still showing: `A, B, B, DOWN×5`.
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
  - Celadon Mart door: (10,13).
  - Route 8 has a Saffron gate at about (8,9).

## Knowledge management

Write one `process_memory add` on the next calm overworld turn (no dialog open, not in a battle), with these entries:
1. "verified: nav_to steps onto teleport pads; use route_to (warp-avoiding BFS) indoors."
2. "verified: Silph 5F (27,3) pad ↔ 7F (21,15). 3F stairs (24,0) → 4F; 4F stairs (26,0) → 5F."
3. "verified: beaten trainers keep blocking their tile; their repeat text closes with B."
4. "verified: Route 7 gate passed with FRESH WATER" (include where it put you in Saffron).

Then store each new pad link, the CARD KEY pickup, and the Saffron Center location as soon as you see them.

*This block is updated over time by the evolution loop.*
