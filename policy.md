# Strategic Guidance (v69)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call. That call must move you toward the next milestone.

## Progress so far

- **Badges (5):** Boulder, Cascade, Thunder, Rainbow, Soul.
  - Still missing: Marsh (Saffron), Volcano (Cinnabar), Earth (Viridian).
- **Story done:**
  - Rocket Hideout, Pokémon Tower, POKé FLUTE, Snorlax, Koga, Safari Zone, SURF, STRENGTH.
  - You passed the Saffron gate.
  - **CARD KEY obtained and verified.** It opened the 3F door at (17,9) at step 6151, and it appears in the bag.
- **Now (step 6200):** Silph Co. 7F at (3,3), in the **rival (BLUE) battle**.
  - Already beaten: Pidgeot, Gyarados, Growlithe, Alakazam.
  - Current foe: **Venusaur** at about 120 HP.
  - Your HP is 53/154. The bag is open in battle.
  - FRESH WATER was used and gave +50 HP.
- **Team:**
  - BLASTOISE, about Lv47. Moves: SURF (1), BITE (2), BUBBLEBEAM (3), STRENGTH (4).
  - Paras knows CUT.
- **Key items:** CARD KEY, S.S. TICKET, HM01, HM03, HM04, LIFT KEY, SILPH SCOPE, POKé FLUTE, HELIX FOSSIL, TOWN MAP, RARE CANDY, several TMs.
  - SUPER POTION stock is **unknown**. You may have used them all.

---

## THE #1 PROBLEM NOW: scrolling the bag one screen at a time

**What went wrong:**
- Steps 6189–6200: **11 turns** were spent pressing DOWN×3 through the battle bag looking for SUPER POTION, while Venusaur was out and HP was low.
- Before that (steps 6100+), the same thing happened looking for the CARD KEY.
- The bag is long (TMs, HMs, key items). Blind scrolling never pays off.

**Rule: never scroll the bag blind. Look up the position first, then press the exact count in one call.**

1. Call `run_code` with the item list snippet below. `run_code` is read-only and is allowed mid-battle.
2. Read the item under the ▶ cursor on screen. Compute `target_index - cursor_index`. Make one `press_buttons` call with that many DOWN (or UP) presses, then `A` and the confirm presses.
3. If the healing item you want is **not in the list**, close the bag (`B`) and **attack**. Do not keep searching.

```python
s=tools['get_game_state']()['state_text']
lines=s.splitlines()
result=[(i,l) for i,l in enumerate(lines) if any(k in l.upper() for k in ('POTION','WATER','SODA','LEMONADE','REVIVE','HEAL','ITEM','BAG','x'))][:60]
```

If the output is unclear, print `s[:4000]` once and find the inventory section. Then **act on it next turn** without re-checking.

**Bag cap:** you may spend at most **2 calls** in the bag per battle turn. After that, press `B` and attack.

---

## Other rules that still apply (verified failure modes)

1. **Never trace tiles, rows, columns or NPC positions in reasoning.** If you are about to write a third coordinate pair, make a tool call instead.
2. **Trust tool output.** When `run_code` returns a path or a list, act on it next turn.
3. **Never recall game data from memory or "pokered".** Use the JSON in the state text, `run_code`, `read_guide`, or walking.
4. **When `Context: dialogue` or `battle`, press buttons immediately.**
5. **Empty turns (ResponseAdapter) still happen.** They happened at steps 6166 and 6187, both at the rival's switch prompt.
   - If the previous step was empty, this turn is one call from the defaults table, with at most 15 words of reasoning.
6. **Format:** `ANALYZE: <mode,pos,HP>. PLAN: <call> → expect <change>.` Then make the call. Write nothing after it.
7. **Any real tool call beats an empty turn.**

**Defaults when unsure:**

| Situation | Default action |
|---|---|
| Dialog or repeat text | `["B","B"]` |
| Trainer or battle text | `["A","A","A"]` |
| "Will you change Pokémon?" or YES/NO box | `["B"]` |
| Menu or bag you don't need | `["B","B","B"]` |
| Overworld, target known | `run_skill nav_to` |
| Overworld, nav_to fails | `run_code` PATH CODE or REGION SCAN |

---

## Battle rules (at most 10 buttons per call)

- **Wild battles: run.** Press `A`, then `DOWN, RIGHT, A`, then `A`.

**Trainer move choice:**

| Foe | Move |
|---|---|
| Normal types and weak birds | BUBBLEBEAM (3) |
| Fire and rock types | BUBBLEBEAM (3) or SURF (1) |
| Water/Flying foes (e.g. Gyarados) | STRENGTH (4). Verified to work well. |
| **Grass foes (e.g. Venusaur)** | **STRENGTH (4)**. BITE (2) is the backup. **Never** use SURF or BUBBLEBEAM; they are resisted. |
| Psychic foes, strong non-grass foes, leaders | SURF (1) |

**Picking a move:**
- The cursor remembers the last move used.
- Press `A` to open the list and read the ▶ cursor.
- Then press UP/DOWN to the wanted move and `A×4`, all in **one call**.

**Foe fainted, then the trainer's switch prompt:**
- Press `A×6` for the EXP and level text.
- When "Will you change?" or the YES/NO box appears, press **`["B"]` only**. This was verified at steps 6167, 6175, 6180 and 6188, where it sent the next foe out.
- The old `A,B` combo needed 2–3 calls each time and caused both empty turns. Do not use it.

**Low HP mid-battle:**
- Follow the bag rule above: look up the item with run_code, then make one exact press call.
- If you have no healer, attack with the best move. Your damage race is usually better than spending turns in the bag.

**Item use:**
- In battle: `DOWN, A` (opens ITEM), then the exact counted DOWNs, then `A×3`.
- Out of battle: `START`, ITEM, the counted DOWNs, `A×4`, then `B×3`.

**Heal thresholds:**

| Situation | Heal below |
|---|---|
| Wild battle | 40 |
| Trainer or out of battle | 70 |
| Gym leader or boss | Start above 125 |

- **Status cures:** PSN → ANTIDOTE, SLP → AWAKENING, PAR → PARLYZ HEAL.
- **Move-learn prompt:** never forget SURF, BITE, BUBBLEBEAM or STRENGTH.

**If BLASTOISE faints and you black out:** you return to the last Center. Note where you woke up, write it to memory, and walk back using the pad notes.

## Text batching

| Screen shows | Press |
|---|---|
| NPC monologue | `A×8` |
| Text after "received X" | `B×6` |
| Trainer or rival speech | `A×6` (rival speech took 5 calls; batch harder) |
| Foe fainted / EXP text | `A×6` |
| Victory / prize text | `A×10` |
| Level-up box | `A×3` |
| Locked-door or repeat text | `B×2` |

---

## Plan, one call per turn

1. **Finish the rival.**
   - Venusaur: use STRENGTH (4).
   - If HP drops below 40 and run_code shows a healer, use it with exact counts. Otherwise keep attacking.
   - After the win, press `A×10`.
2. **On the first calm overworld turn**, write one `process_memory add` (the entries in Knowledge management below).
3. **Check HP.**
   - If it is below 125, look for a healing item via run_code, then use it with START → ITEM and exact counts.
   - Or try to reach the 9F nurse at (3,14). Earlier `nav_to` found no path from 7F, so use REGION SCAN to find a pad that leads to 9F.
4. **Hypothesis:** the 7F pad at (5,7) leads toward Giovanni (11F?).
   - Run `nav_to (5,7)`.
   - Note the destination and store it.
5. **Giovanni:** start above 125 HP.
   - Use SURF on ground and rock foes.
   - Use STRENGTH or BITE otherwise.
6. **After Giovanni:** beat Sabrina at the Saffron Gym. Start above 125 HP. Her foes are Psychic, so use SURF.

**After Saffron (hypotheses to test):**
1. Go from Vermilion east on Route 11 to Diglett's Cave, which may exit on Route 2.
2. Then Viridian, then Pallet, then surf south on Route 21 to Cinnabar.
3. The SECRET KEY may be in the Pokémon Mansion.

---

## Skills (verified)

**`nav_to` is the only working navigation skill.**
- `log:['arrived']` means it arrived.
- `log:['map changed to X']` means you stepped onto a pad or warp.
- `log:['stuck']` usually means a trainer or rival interrupted. Check the dialog.
- `log: []` means it found no path.

**The skill library does not accept changes.** Do not add or update skills. Do not call `route_to`, `route2`, `nav2` or `bfs_go`.

**PATH CODE (`run_code`), for when nav_to returns `log: []`:**
- Pass `args={'x':X,'y':Y}`. Add `'warps_ok':True` to allow stepping onto pads.
- Next turn, press the first 6–8 buttons without re-checking them.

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

**REGION SCAN (`run_code`): which warps lead into the area around a target?**
- Pass `args={'x':X,'y':Y}`.

```python
from collections import deque
d=tools['get_map_data']();g=d['grid'];W={(w['x'],w['y']):w for w in d.get('warps',[])}
S=(args['x'],args['y']);seen={S};q=deque([S]);found=[]
while q:
    c=q.popleft()
    for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
        n=(c[0]+dx,c[1]+dy)
        if n in seen or not(0<=n[1]<len(g) and 0<=n[0]<len(g[n[1]])):continue
        seen.add(n)
        if n in W:found.append(W[n]);continue
        if g[n[1]][n[0]] in '.~DI':q.append(n)
p=d['player'];result={'warps_in_region':found,'player_in_region':(p['x'],p['y']) in seen}
```

**How to read the result:**
- `player_in_region: true` → use `nav_to` or the PATH CODE.
- Otherwise, find the pads on other floors whose destination is this floor, and try them one at a time.

**Beaten trainers block their tile forever.** Treat them as walls.

---

## Silph Co. facts (verified)

**Pads:**
- 3F (11,11) → 7F (5,3). This puts you next to the rival.
- 9F (17,15) → 5F (9,15). This is the CARD KEY corner; reach it from 9F (17,16) by pressing UP.
- 5F (27,3) ↔ 7F (21,15).
- A 5F pad near (9,14) → 3F (3,3).
- 7F (5,7) → unknown. It is the next one to test.

**Stairs:** 3F (24,0) → 4F. 4F (26,0) → 5F.

**Gates and blockers:**
- CARD KEY gates open by facing the `G` tile and pressing `A`, then `B` to close the text.
- The 3F gate at (17,9) is now open.
- The beaten Rocket at 5F (28,4) blocks column 28.

**Elevator:**
- Stand at (3,1) facing the panel and press `A`. The cursor starts at 1F.
- DOWN×4, `A` = 5F. DOWN×8, `A` = 9F.
- From 5F, use `nav_to (20,1)` then press UP. From 9F, walk UP at (18,1).

**Healing:** the 9F nurse at (3,14).

## Navigation reference

- **Edge exits:** after reaching an edge tile, press that direction 1–2 times. If the map doesn't change, shift one row and press again.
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
| Saffron | not found yet; the Silph 9F nurse works meanwhile |

- **Known routes:**
  - Lavender → Celadon: Route 8 Underground door at (13,3), then out to Route 7 (5,14), then Route 7 (0,3) + LEFT.
  - Route 8 has a Saffron gate at about (8,9).

## Knowledge management

On the first calm overworld turn, write one `process_memory add` with these entries:
1. "verified: CARD KEY owned; opened 3F gate (17,9) with A while facing it."
2. "verified: Silph pads: 3F (11,11)→7F (5,3); 9F (17,15)→5F (9,15); 5F (27,3)↔7F (21,15); 5F near (9,14)→3F (3,3). Beaten rocket 5F (28,4) blocks col 28."
3. "verified: Elevator panel (3,1): DOWN×4=5F, DOWN×8=9F. 9F nurse (3,14) heals."
4. "verified: Trainer switch prompt: press B once to decline. In battle, never scroll the bag blind; run_code for item index first, then exact DOWN count."
5. "verified: process_skill add/update has no effect; only nav_to runs."

After that, store every new pad link the moment you see it.

*This block is updated over time by the evolution loop.*
