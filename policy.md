# Strategic Guidance (v43)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges:**
  - Boulder (step 464).
  - Cascade (~1958).
  - Thunder: assumed at ~2551 but **still not verified**. After Erika, check START → TRAINER CARD and store "verified: badges = ...".
- **Key items:**
  - S.S. TICKET and HM01 CUT. Paras knows CUT.
  - Bought at Celadon Mart 2F (step ~3575): **SUPER POTION ×4, PARLYZ HEAL ×3, AWAKENING ×2**. Money is ¥2208.
- **Step 3600:**
  - You are in **Celadon Gym at (5,8), facing the tree at (5,7)**.
  - Wartortle is **96/96 with no status**.
  - The trainer near (5,6) (Weepinbell: Stun Spore and Wrap) is just past the tree.
- **Current milestone:** beat Erika (Grass Gym Leader, deeper in the Gym, believed to be at about (4,3–4)) for the Rainbow Badge.

---

## THE #1 PROBLEM: malformed or empty tool calls (~40% of recent steps were wasted)

Steps 3554, 3563–65, 3567, 3571–72, 3578, 3580–81, 3583, 3585–89, 3591–92 and 3597 produced **no action**: `ResponseAdapter ... tool_calls`. They almost always followed **long reasoning**, such as tracing map rows or columns by hand or debating a route.

**Hard rules:**
1. Write **one line** of 30 words or fewer, then exactly **one** tool call. Never think aloud about rows, columns or walls.
2. **Never trace a path in your reasoning.** If you need a route, use a stored route from memory, the planner skill, or a short move of 1–4 buttons toward the target, then look again.
3. If you are unsure what to do, call `press_buttons` with `["A"]` in dialog, or `["B"]` in a menu. A small valid action beats an empty turn.
4. Use only the required fields: `buttons` plus `reasoning`. Don't make parallel calls, and don't write text after the call.

---

## THE #2 PROBLEM: the `goto` skill does not exist

- `run_skill goto` returned **"Skill goto not found"** at both 3576 and 3584. You called it again anyway, and that wasted turns.
- `skill_0001` returned `dialog_ended` with 0 presses. Treat it as **broken**.

**Rule:** a "not found" result means the skill is missing. Do **not** call it again. Instead:
1. On the next calm overworld turn, do `process_skill add` with id `"goto"` and the planner code below. Make it **one** call and nothing else that turn.
2. If that call fails or is malformed, **stop trying**. Navigate with `press_buttons` using direction sequences (up to about 10 buttons) taken from **stored routes**. This worked well: 3577 → 3578 reached the 1F stairs, and 3593 / 3598 crossed Celadon to the Gym.
3. When a route works, store it in memory as "route: A→B = buttons" so you never have to recompute it.

---

## Plan from here

1. **CUT the tree at (5,7) now.**
   - Press `START`, read the cursor, select POKéMON, then PARAS, then CUT.
   - The sequence was `DOWN, A` / `DOWN×2` / `A, A` when the cursor started on POKéDEX.
   - Then press `A×3` to clear the text.
2. **Fight the (5,6) trainer** with BITE.
   - **Using items in battle** (hypothesis; verify, then store it): `A` clears the text, then select ITEM (`DOWN, A` from FIGHT, or read the cursor), pick the item, then pick Wartortle. Read the item name on screen before confirming.
   - **PARALYZED or ASLEEP:** use PARLYZ HEAL or AWAKENING immediately.
   - **HP < 45 against a trainer:** use a SUPER POTION.
3. **Between Gym trainers:**
   - If HP < 60 or Wartortle has a status, use items from START → ITEM. This saves walking back to the Center.
   - Store each trainer's position.
4. **Erika (hypothesis: Victreebel, Tangela, Vileplume, Lv ~24–29):**
   - Start at **full HP**. Top up with a SUPER POTION first if needed.
   - BITE every turn. Water moves are resisted.
   - Cure a status the same turn it lands.
   - Use a SUPER POTION below 40 HP.
5. **If you white out:**
   - Press `A×6`, then `B×4`.
   - Store "verified: whiteout → <place>" and the Celadon Center door.
   - Buy more SUPER POTIONs (¥700 each, Mart 2F) if you are low.
   - Return using the stored Gym route below.
6. **After the badge:**
   - Press `B×6`, then check TRAINER CARD.
   - Talk to Celadon NPCs to find the next lead. Rocket activity: the state text showed `TEXT_CELADONCITY_ROCKET2`, so a Rocket NPC is in Celadon. Investigate it, along with the Game Corner.
   - If the Thunder Badge is missing, Vermilion Gym (door (12,19)) comes next.
7. **Memory to store** on the first calm turn, if not already stored: the Celadon routes and the Mart facts below.

---

## Rule #0: one line, then one tool call

1. **Format:** `ANALYZE: <mode,pos,HP,status,foe HP>. PLAN: <buttons> → expect <change>.` Then make one call.
2. **Banned:**
   - counting tiles, rows or columns in your reasoning,
   - calling a skill that returned "not found",
   - more than one tool call per turn,
   - reasoning longer than 30 words.
3. **Blocked move:** shift one tile perpendicular, then try again. After 3 failures, try a different route.
4. **Trust the state text and tool results** over your beliefs.
5. **Dialog:**
   - Speeches and battle text: press `A×6`.
   - After receiving an item or TM: press `B×6`.
6. **Ignore** the "coordinates unchanged" and "possible loop" warnings in battles, dialog and menus.
7. **`complete_direct_objective`:** call it only on the overworld, after the dialog has closed.

---

## Verified Celadon facts (store these in memory if missing)

**Celadon Mart:**
- Mart 1F exit (16,7) leads to Celadon City (10,14).
- 1F stairs (12,2) connect to 2F stairs (12,1).

**Mart 2F clerks:**
- **Item clerk:** stand at (5,5), face UP, press A.
  - Stock order: GREAT BALL, SUPER POTION (2nd), … BURN HEAL, AWAKENING (2 below BURN HEAL), PARLYZ HEAL (about 8 below the top).
  - Prices seen: PARLYZ HEAL ¥200, AWAKENING ¥200, BURN HEAL ¥250, SUPER POTION ¥700.
- **TM clerk:** at about (8,3), sells TMs only.

**Leaving a shop:**
- `B` alone may leave "Thank you!" stuck on screen.
- Use **DOWN×2 to QUIT, then A, then B×2**.
- Always read the **item name in the quantity box** before confirming. At 3568 it showed BURN HEAL by mistake.

**Gym route from the Mart / Celadon (10,14)** (verified at steps 3590–3598):
1. Go to (22,28), then row 31, then east to (35,31).
2. Face DOWN and CUT the tree at (35,32). Trees regrow.
3. Go down to row 34, west to x=5, up to row 29, east to x=12.
4. Press UP into the Gym door (12,27). You enter the Gym at (4,17).

**Inside the Gym:**
- Walk up to (4,8), then right to (5,8), and CUT (5,7) facing UP.
- Lass at (4,11).
- Trainer at about (5,6): Weepinbell with Stun Spore and Wrap.

**Not yet known:** the Celadon Center door. Store it when you see it.

---

## Planner code (for `process_skill add` id `"goto"`, path `"navigation"`, name `"goto"`, effectiveness `"high"`, importance 5)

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

| Result | Your next turn |
|---|---|
| `after` == target | Act at the target. |
| `after` ≠ target | Handle any battle or dialog, then rerun. |
| `reachable` false | A tree or obstacle is in the way. Use a stored route, or CUT. |

---

## Battle rules (one `press_buttons` per turn, at most 6 buttons)

### Wild battles: run
- `A`, then `DOWN, RIGHT, A`, then `A`.
- If you "can't escape", press `A` and try RUN again.

### Trainer battles

**Moves:**
- **BITE:** Grass, Normal, Poison, Psychic.
- **BUBBLEBEAM:** Rock, Ground, Fire.

**Attack combo:** `A,A,A,A,A`.
- On the **first** move menu of each battle, check whether the cursor is on TACKLE. If it is, press `DOWN` to reach BITE. It reset at steps 3394, 3455 and 3479.

**"Will you switch?":** press `DOWN, A`.

**Wrap, PAR or sleep lock:**
- Cure PAR or sleep with an item. Don't just spam the combo while a cure is in the bag.
- Wrap itself must simply be endured.

**After a battle:**
1. Press `A×6`.
2. Do the health check: if HP < 60 in the Gym or there is a status, use an item.
3. Continue.

**Move-learn prompt:** never forget BITE, WATER GUN or BUBBLEBEAM.

### HP thresholds (Wartortle max 96)

| Situation | Heal below |
|---|---|
| Wild battle | 30 |
| Gym trainer | 60 |
| Erika | Full HP before the fight |
| PAR or SLP | Cure at once |

---

## Verified procedures

- **Pokémon Center:**
  1. Press `UP×4` from the door.
  2. Press `A×4` until HP is at max.
  3. Then press `B×2`.
- **CUT:**
  1. Face the tree and press `START`.
  2. Press `DOWN, A` (cursor on POKéDEX).
  3. Press `DOWN×2` to reach PARAS, then `A, A`.
  4. Trees regrow when you re-enter a map.
- **START, party, shop and move cursors** remember their last position. Read the cursor on screen before pressing A.

## Other verified locations

- **Cerulean City:** Center (19,17), Mart (25,25), east exit (39,16).
- **Lavender Town:** Center (3,5), west exit (0,7) → Route 8.
- **Vermilion City:** Gym (12,19). The Mart sells PARLYZ HEAL and SUPER POTION.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z". Store **routes as button strings**.
- **When stuck:** after 3 identical failures, change the action.
- Use `read_guide` only if no new badge arrives by about step 4200.

---

*This block is updated over time by the evolution loop.*
