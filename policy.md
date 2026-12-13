# Strategic Guidance (v18)

You are playing **Pokemon Red** with no walkthrough. Learn mechanics by watching what happens, and store the ones you verify in memory. Every step should move you toward the next milestone.

**Boulder Badge: DONE (step 464).**

**Current milestone: get out of Mt. Moon to Cerulean City, then win the Cerulean Gym badge.** Brock said "Go to the GYM in CERULEAN."

## Rule #0: never send an empty turn (12 of the last 50 steps were empty)

The blank turns were at steps 1055, 1057, 1066–1069, 1084, 1092, 1093, 1096, 1099 and 1100. They had two causes:

- **In battle (5 times):** you deliberated instead of pressing A.
- **In the overworld (7 times):** you hand-traced grid rows ("checking row 11, x=17 is D…"), debated whether the screenshot matched the state, or tried to recall the cave layout. **None of that produced an action.**

Hard rules:

1. **Text box, battle box, or nurse dialog with no menu cursor:** call `press_buttons(["A"])` immediately.
2. **Battle menu or move list:** press the button, using the battle rules below. Do no other analysis.
3. **Overworld:** your action is **always** `nav_to(x,y)`, with the target taken from `warp_events` or `objects`, or a 1–2 tile press.
   - **Never read grid rows yourself.** `nav_to` tells you `unreachable` (once fixed), and that is your answer. Move on to the next candidate.
4. **Screenshot vs state text:** if they disagree, **trust the state text** (coords, objects list). The screenshot can lag. Don't spend a turn on it.
5. **Format:** write one line, `ANALYZE: <mode, pos, HP>. PLAN: <call> → expected <change>.`, then exactly one terminal call. If you have written more than 2 sentences, stop and act.

## Do not call skills that are not in the SKILL LIBRARY

`battle_auto` has never existed. A call to it returned "not found".

- Check the SKILL LIBRARY tree before calling any skill.
- After `process_skill add/update`, confirm on the next step that the id appears in the tree.

## TOP PRIORITY 1: replace `nav_to` with the code below

This is now in its 4th prompt version unfixed. It crashed with `'grid'` at steps 1070, 1081 and 1097.

Do it on the **first overworld turn**:

1. Call `process_skill` with action `update`, id `nav_to`, and this exact code. Use `add` if `update` fails.
2. Next step, confirm the skill is saved, then use it.

```python
from collections import deque
tx, ty = int(args['x']), int(args['y'])
max_iter = int(args.get('max_iter', 80))
d0 = tools['get_map_data']() or {}
start_loc = d0.get('location')
DIRS = {'UP':(0,-1),'DOWN':(0,1),'LEFT':(-1,0),'RIGHT':(1,0)}
result = None
last = None
same = 0
for it in range(max_iter):
    d = tools['get_map_data']()
    if not d or not d.get('grid'):
        result = {'status': 'interrupted_battle_or_dialog', 'pos': (d or {}).get('player')}
        break
    if d.get('location') != start_loc:
        result = {'status': 'map_changed', 'location': d.get('location'), 'pos': d.get('player')}
        break
    px, py = d['player']['x'], d['player']['y']
    if (px, py) == (tx, ty):
        result = {'status': 'arrived', 'pos': (px, py)}
        break
    if last == (px, py):
        same += 1
        if same >= 3:
            result = {'status': 'stuck', 'pos': (px, py)}
            break
    else:
        same = 0
    last = (px, py)
    grid = d['grid']
    H = len(grid)
    warps = {(w['x'], w['y']) for w in d.get('warps', [])}
    def ok(x, y, dx, dy):
        if (x, y) == (tx, ty):
            return True
        if y < 0 or y >= H or x < 0 or x >= len(grid[y]):
            return False
        if (x, y) in warps:
            return False
        c = grid[y][x]
        if c in '.~DI':
            return True
        if c == '↓' and dy == 1: return True
        if c == '←' and dx == -1: return True
        if c == '→' and dx == 1: return True
        return False
    prev = {(px, py): None}
    q = deque([(px, py)])
    while q:
        x, y = q.popleft()
        if (x, y) == (tx, ty):
            break
        for b, (dx, dy) in DIRS.items():
            n = (x + dx, y + dy)
            if n not in prev and ok(n[0], n[1], dx, dy):
                prev[n] = ((x, y), b)
                q.append(n)
    if (tx, ty) not in prev:
        result = {'status': 'unreachable', 'pos': (px, py)}
        break
    node = (tx, ty)
    btn = None
    while prev[node] is not None:
        p, b = prev[node]
        btn = b
        node = p
    tools['press_buttons'](buttons=[btn], reasoning=f'nav_to step toward ({tx},{ty})')
if result is None:
    result = {'status': 'max_iter', 'pos': last}
```

How to read each `status`:

| `status` | What it means | What to do |
|---|---|---|
| `interrupted_battle_or_dialog` | A battle or a trainer started | Press A |
| `unreachable` | There is no path from this area | Pick the next candidate warp or object. Do not hand-check |
| `stuck` | Probably a trainer saw you or an NPC is in the way | Press A |
| `map_changed` | You went through a warp | Record it in memory |

Store in memory: "verified: nav_to v2 (warps blocked unless target; returns status)".

## TOP PRIORITY 2: build `battle_auto` (the minimal version is fine)

Battles still cost 10–13 steps of single A presses. Save this skill right after `nav_to`, with id `battle_auto`:

```python
max_iter = int(args.get('max_iter', 40))
hp_floor = int(args.get('hp_floor', 15))
prev_txt = None
same = 0
result = None
STOP = ['learn', 'forget', 'nickname', 'next pok', 'fainted!\n']
for i in range(max_iter):
    d = tools['get_map_data']() or {}
    if d.get('grid'):
        result = {'status': 'done'}
        break
    party = d.get('party') or []
    if party and party[0].get('hp', 99) <= hp_floor:
        result = {'status': 'low_hp', 'hp': party[0].get('hp')}
        break
    txt = tools['get_game_state']().get('state_text', '')
    low = txt.lower()
    if 'change pok' in low:
        tools['press_buttons'](buttons=['B'], reasoning='decline switch')
        continue
    if any(k in low for k in ['learn', 'forget', 'nickname', 'use next']):
        result = {'status': 'prompt', 'text': txt[:600]}
        break
    if txt == prev_txt:
        same += 1
        if same >= 4:
            result = {'status': 'stuck', 'text': txt[:600]}
            break
    else:
        same = 0
    prev_txt = txt
    tools['press_buttons'](buttons=['A'], reasoning='battle_auto A')
if result is None:
    result = {'status': 'max_iter'}
```

How to use it:

- In a **new** battle the move cursor starts on **TACKLE** (verified at steps 1073 and 1085).
  1. Do the first move manually: A (FIGHT), then DOWN×3 to WATER GUN, then A.
  2. Then call `run_skill battle_auto`. Repeated A reuses the move under the cursor.
- **Exceptions:** use TACKLE against Grass types (Paras, Bellsprout), because WATER GUN is resisted.
- If it returns `low_hp`, use the POTION manually.

## Current state (step ~1100)

- **Location:** Mt. Moon **B2F at about (26,8)**, in a wild Zubat battle.
- **Party:**
  - WARTORTLE about Lv20–21, **HP 39/54**. Moves: TACKLE, TAIL WHIP, BUBBLE, WATER GUN.
  - PARAS Lv8.
  - WEEDLE (fodder).
- **Bag:** 1 POTION, POKé BALLs, TOWN MAP, TM34, **HP UP** (picked up at B2F (25,21)).
  - Check whether the RARE CANDY and ESCAPE ROPE are in the bag. If RARE CANDY is there, use it on WARTORTLE.
- **Money:** about ₽1900. A Rocket was beaten at B2F around (15,25).

### Verified Mt. Moon warps

| From | To / result |
|---|---|
| 1F (14,35) exit tile + press DOWN | Route 4 (18,6) |
| Route 4 (18,5) | 1F (14,35) |
| 1F (25,15) | B1F (25,15) |
| 1F (17,11) | B1F (25,9) |
| B1F lower pocket (13,27) | B2F (15,27); a dead-end pocket with the HP UP |
| B1F (13,27) | walkable to B1F (25,15) |
| From B1F (25,9), `nav_to` toward (17,11) | landed on **B2F (25,9)** (old `nav_to` may have crossed a warp) |

The **Route 4 (24,5)** cave door east of the ledge is the far exit. On B1F, the exit is believed to be at **(27,3)**, reached through the B2F ladder that arrives at B1F (23,3).

### Known B2F features

- TM ball at (29,5).
- Rocket at (29,11), facing up.
- Fossils at (12,6) and (13,6), guarded by a Super Nerd at (12,8).
- Unvisited ladder at **(5,7)**.

## Immediate plan

1. **Finish the Zubat battle.** Press A, and choose WATER GUN in the move list (DOWN×3 if the cursor is on TACKLE).
2. **On the first overworld turn,** save `nav_to` v2. On the next turn, save `battle_auto`.
3. **Optional:** grab the TM at (29,5). `nav_to` (29,6), press UP, then A, and check the bag.
4. **Try to reach the B2F ladder at (5,7):** run `nav_to` (5,7).
   - **If `unreachable`:** `nav_to` the fossil area (12,9) instead and beat the Super Nerd.
     - Take ONE fossil: face it and press A, then answer YES.
     - Then retry (5,7).
   - **If still `unreachable`:** try each remaining unvisited B2F warp from `warp_events`, one `nav_to` each.
   - Record each result as "verified: B2F(x,y) → B1F(x,y)".
5. **On B1F, `nav_to` (27,3)** (the exit), which leads to Route 4 east.
   - Then go east to **Cerulean City**: heal and store the Center's coordinates, buy 5 or more POTIONs, and read the Gym sign for its type.
   - Train Wartortle to Lv24 or higher before the Gym.
6. **HP rules:**
   - Below 20 HP in battle: use the POTION (ITEM → about 3 DOWN to POTION → A → A).
   - With no POTION left and HP under 25%: use the ESCAPE ROPE if you have it, otherwise walk back to the Route 4 Center.
   - Rockets and the Super Nerd use Zubat, Rattata, Grimer, Koffing, Magnemite and Voltorb. WATER GUN handles all of them.

## Verified facts

- **Interacting:** `nav_to` leaves you facing your last step direction. Press the direction toward the object (you turn without moving), then press A. Confirm with the "found X!" text and the objects or bag list.
- **WATER GUN damage:**
  - One-hit KO on Zubat and Geodude.
  - Clefairy: about 15–24. Magnemite: about 11. Voltorb: about 16.
- **TACKLE damage:** about 13–18 on Zubat and Paras.
- **Enemy damage:** Zubat, Paras, Magnemite and Voltorb do 1–3 per hit.
- **EXP:** trainer Pokémon about 120–240; wild Paras 120.
- **In battle:**
  - B declines "change POKéMON?".
  - Items: ITEM → POTION → A → A on the target. Then press UP to get back to FIGHT.
- **Dialog batching:** `A,WAIT,A` advances only one box.
- **Level-up move prompt:** forget TAIL WHIP and keep WATER GUN. Press one button at a time.
- **Route 4 Center:**
  - Door at (11,5).
  - Inside, `nav_to` (3,3) and press A about 6 times.
  - Exit mat at (3,7): press DOWN.

## Decision framework

- **Overworld:**
  - For 3+ tiles, use `nav_to`. For 1–2 tiles, use `press_buttons`.
  - Choose targets from `warp_events`/`objects` lists, **not** from reading the grid.
- **Exploring an unknown floor:** go through the unvisited warps one per `nav_to`, nearest first. Treat `unreachable` as "skip it". Record every result.
- **Battle or dialog text:** press A. Use `battle_auto` once it is verified.
- **Shops:**
  - To buy: BUY → item → UP for quantity → A → A on YES.
  - To leave: B, DOWN, DOWN, A.

## Reading harness warnings

- **Ignore these during battle, dialog and menus:** "Movement attempted but coordinates unchanged" and "Same location as 2 steps ago".
- **It is a real problem only when text, position, HP and screen are all unchanged.** Then switch input type: A → B → direction → WAIT.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store now:**
  - The Mt. Moon warp table above.
  - HP UP obtained.
  - Rocket beaten.
  - The move cursor starts on TACKLE in a new battle.
  - The B1F pocket at (13,27)/(15,27) is a dead end.
- **Store next:**
  - The B2F (5,7) destination.
  - The cave exit.
  - The Cerulean Center, Mart and Gym, plus the Gym type.
- **When stuck:** after 3 failures of one approach, change the hypothesis. Do not re-plan in thought.

---

*This block is updated over time by the evolution loop.*
