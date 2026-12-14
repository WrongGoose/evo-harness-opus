# Strategic Guidance (v44)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges:**
  - Boulder (step 464).
  - Cascade (~1958).
  - Thunder: assumed at ~2551 but **still not verified**. After Erika, check START → TRAINER CARD and store "verified: badges = ...".
- **Team:**
  - **Wartortle evolved into BLASTOISE** at step 3660. Max HP is now **114**. It still knows BITE and BUBBLEBEAM, and TACKLE is in slot 1.
  - Paras knows CUT.
- **Key items:** S.S. TICKET, HM01 CUT, TM01.
- **Healing items:** started with 4 SUPER POTIONs and used 2 in the Erika fight. Also PARLYZ HEAL ×3 and AWAKENING ×2.
- **Step 3700:**
  - **In battle with ERIKA** at Celadon Gym, standing at (4,4).
  - Victreebel has fainted. Tangela is at 23/69. Blastoise is at 63/114.
  - Her third Pokémon is probably Vileplume (hypothesis).
- **Current milestone:** finish Erika and get the Rainbow Badge.

---

## What worked in steps 3651–3700 (keep doing it)

- **Zero malformed or empty turns.** This came from the one-line `ANALYZE/PLAN` format below. Keep it. Long reasoning is what caused the ~40% wasted turns earlier.
- **The in-battle item use is now verified.** Store it in memory if you have not already:
  1. Clear the text, then press `DOWN, A` on the battle menu to open ITEM.
  2. Bag order: TM01, S.S.TICKET, HM01, then SUPER POTION, and so on.
  3. Press `A` on the item, then `A` on Blastoise.
  4. HP rose by 50 (26 → 76, then 14 → 64).
  5. **The bag cursor remembers its position.** The second time, it was already on SUPER POTION.
- **After using an item, the battle-menu cursor stays on ITEM.** Press `UP` to reach FIGHT before pressing `A`. This is verified.
- **Declining a switch:** at "Will you switch?", `DOWN, A` (NO) works.

## What wasted steps (fix these)

1. **Erika's speech took 10 turns of single `A` presses** (steps 3662–3671). For any NPC or Leader speech, press **`A×6` every turn**. Extra A presses are harmless; once the battle starts they just clear text.
2. **Sleep was not cured** (steps 3685–3688). Blastoise slept through a Razor Leaf and dropped from 76 to 14.
   - **Rule:** if your status shows SLP, the next action is **AWAKENING**. If it shows PAR, the next action is **PARLYZ HEAL**.
   - Exception: if HP is also below 45, use SUPER POTION first.
3. **Razor Leaf hits hard** (92 → 26 in one turn, probably a critical hit). Heal at **HP < 55** during Leader fights, not at 40.

---

## Plan from here

1. **Finish Erika.**
   - Attack: from FIGHT, press `A`, then check that the move cursor is on BITE, then press `A, A, A`.
   - HP < 55: use SUPER POTION (`DOWN, A`, `A`, `A`).
   - If SUPER POTIONs run out at low HP, keep attacking with BITE. Do not waste turns.
   - Sleep or paralysis: cure it immediately, as above.
2. **After the win:**
   - She gives a TM. Press `B×6` to clear the text.
   - Then store "verified: Rainbow Badge step N" in memory.
   - Check START → TRAINER CARD to confirm badges.
   - Add a `complete_direct_objective` only on the overworld, after the dialog has closed.
3. **Heal:** use the Celadon Pokémon Center. Its door is not yet known, so find it and store it. Restock SUPER POTIONs at Mart 2F (¥700). Check your money first.
4. **Next lead (hypothesis):**
   - A Team Rocket NPC is in Celadon (`TEXT_CELADONCITY_ROCKET2`). Investigate it and the Game Corner.
   - Talk to Celadon NPCs for leads. Lavender Town is connected via Route 8.
   - If the Thunder Badge is missing, go to Vermilion Gym (door (12,19)).
5. **If you white out:**
   - Press `A×6`, then `B×4`.
   - Store "verified: whiteout → <place>".
   - Restock, then return using the stored Gym route.

---

## Rule #0: one line, then one tool call

1. **Format:** `ANALYZE: <mode,pos,HP,status,foe HP>. PLAN: <buttons> → expect <change>.` Then make exactly one call.
2. **Banned:**
   - reasoning over 30 words,
   - counting tiles, rows or columns,
   - parallel calls,
   - text after the call,
   - calling a skill that returned "not found".
3. **If unsure:** press `["A"]` in dialog or `["B"]` in a menu. A small valid action beats an empty turn.
4. **Blocked move:** shift one tile perpendicular and try again. After 3 failures, use a different route.
5. **Trust the state text** (HP, status, item list, coordinates) over your beliefs.
6. **Dialog:**
   - Speeches and battle text: `A×6`.
   - After receiving an item or TM: `B×6`.
7. **Ignore** the "coordinates unchanged" and "possible loop" warnings during battles, dialog and menus.

---

## Navigation

- **The `goto` skill does not exist.** `skill_0001` is broken.
- On a calm overworld turn, you may do a single `process_skill add` with id `"goto"` using the planner code below. If it fails, stop trying.
- **Without a skill:** use `press_buttons` direction sequences (up to about 10) taken from **stored routes**. This worked reliably, for example "LEFT, UP, UP, UP, A" to reach Erika.
- When a route works, store it as "route: A→B = buttons".

### Planner code (id `"goto"`, path `"navigation"`, name `"goto"`, effectiveness `"high"`, importance 5)

```python
from collections import deque
d = tools['get_map_data'](); g = d['grid']
sx, sy = d['player']['x'], d['player']['y']
H = len(g)
warps = {(w['x'], w['y']) for w in d.get('warps', [])}
objs = {(o['x'], o['y']) for o in d.get('objects', []) if 'x' in o and 'y' in o}
T = (args.get('x'), args.get('y'))
M = {'UP':(0,-1),'DOWN':(0,1),'LEFT':(-1,0),'RIGHT':(1,0)}
def ok(x, y, dx, dy):
    if (x, y) == T or (x, y) in warps: return True
    if (x, y) in objs or y < 0 or y >= H or x < 0 or x >= len(g[y]): return False
    c = g[y][x]
    return c in '.~DI' or (c=='↓' and dy==1) or (c=='←' and dx==-1) or (c=='→' and dx==1)
prev = {(sx, sy): None}; q = deque([(sx, sy)])
while q:
    x, y = q.popleft()
    if (x, y) != (sx, sy) and ((x, y) in warps or (x, y) == T): continue
    for b, (dx, dy) in M.items():
        n = (x+dx, y+dy)
        if n not in prev and ok(n[0], n[1], dx, dy):
            prev[n] = ((x, y), b); q.append(n)
p = None
if T in prev:
    p = []; n = T
    while prev[n] is not None:
        pr, b = prev[n]; p.append(b); n = pr
    p = p[::-1]
result = {'pos': [sx, sy], 'reachable': p is not None, 'path': (p or [])[:20]}
if p:
    tools['press_buttons'](buttons=p[:12], reasoning='goto')
    d2 = tools['get_map_data']()
    result['after'] = [d2['player']['x'], d2['player']['y']]
```

**Reading the result:**

| Result | Next turn |
|---|---|
| `after` == target | Act at the target. |
| `after` ≠ target | Handle any battle or dialog, then rerun. |
| `reachable` false | A tree or obstacle is in the way. CUT it or use a stored route. |

---

## Battle rules (one `press_buttons` per turn, at most 6 buttons)

### Wild battles: run
- `A`, then `DOWN, RIGHT, A`, then `A`.
- If you "can't escape", press `A` and try RUN again.

### Trainer battles

**Moves:**
- **BITE:** Grass, Normal, Poison, Psychic.
- **BUBBLEBEAM:** Rock, Ground, Fire.

**Move cursor:**
- On the **first** move menu of each battle, the cursor often resets to TACKLE. Press `DOWN` to reach BITE. Read the screen first.
- After using an ITEM, press `UP` to get back to FIGHT.

**"Will you switch?":** press `DOWN, A`.

**Status:**
- SLP → AWAKENING.
- PAR → PARLYZ HEAL. Cure on the very next turn.
- Wrap must be endured.

**After a battle:**
1. Press `A×6`.
2. If HP < 65 or there is a status, use an item via START → ITEM.
3. Continue.

**Evolution:** press `A` only. Never press B.

**Move-learn prompt:** never forget BITE, WATER GUN or BUBBLEBEAM. Forgetting TACKLE is fine.

### HP thresholds (Blastoise max 114)

| Situation | Heal below |
|---|---|
| Wild battle | 35 |
| Gym trainer | 65 |
| Leader | 55 in battle; start at full |
| SLP or PAR | Cure at once |

---

## Verified Celadon facts (store these in memory if missing)

**Celadon Mart:**
- Mart 1F exit (16,7) leads to Celadon City (10,14).
- 1F stairs (12,2) connect to 2F stairs (12,1).

**Mart 2F clerks:**
- **Item clerk:** stand at (5,5), face UP, press A.
  - Stock: GREAT BALL, SUPER POTION (2nd), … BURN HEAL, AWAKENING (2 below BURN HEAL), PARLYZ HEAL (about 8th).
  - Prices: SUPER POTION ¥700, PARLYZ HEAL ¥200, AWAKENING ¥200.
- **TM clerk:** at about (8,3), sells TMs only.

**Leaving a shop:**
- Use **DOWN×2 to QUIT, then A, then B×2**.
- Read the item name in the quantity box before confirming.

**Gym route from Celadon (10,14):**
1. Go to (22,28), then row 31, then east to (35,31).
2. CUT the tree at (35,32) facing DOWN. Trees regrow.
3. Go down to row 34, west to x=5, up to row 29, east to x=12.
4. Press UP into the Gym door (12,27). You enter the Gym at (4,17).

**Inside the Gym:**
- Walk up to (4,8), then right to (5,8).
- CUT (5,7) facing UP.
- Trainers: Lass (4,11) and Cooltrainer (5,6). Both are beaten now.
- From (5,6), press `LEFT, UP, UP, UP, A` to talk to Erika at (4,3) from (4,4).

**Not yet known:** the Celadon Pokémon Center door. Store it when you see it.

## Verified procedures

**Pokémon Center:**
1. Press `UP×4` from the door.
2. Press `A×4` until HP is at max.
3. Press `B×2`.

**CUT:**
1. Face the tree and press `START`.
2. Press `DOWN, A` (cursor starts on POKéDEX).
3. Press `DOWN×2` to reach PARAS, then `A, A`.
4. Press `A×3` to clear the text.

**Cursors:** START, party, bag, shop and move cursors remember their last position. Read the screen before pressing A.

## Other verified locations

- **Cerulean City:** Center (19,17), Mart (25,25), east exit (39,16).
- **Lavender Town:** Center (3,5), west exit (0,7) → Route 8.
- **Vermilion City:** Gym (12,19). The Mart sells PARLYZ HEAL and SUPER POTION.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z". Store routes as button strings.
- **What to store:** store a fact right after a milestone, while things are calm. Right now that means: the evolution, the in-battle item procedure, and the Erika result.
- **When stuck:** after 3 identical failures, change the action.
- Use `read_guide` only if there is no new badge or story milestone by about step 4300.

---

*This block is updated over time by the evolution loop.*
