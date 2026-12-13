# Strategic Guidance (v29)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, usually `press_buttons` or `run_code`. A memory write (`process_memory`) is also a valid single-call turn. That call must move you toward the next milestone.

**Progress so far:**
- Boulder Badge: done (step 464).
- Cascade Badge: done (step ~1958). TM11 was received.
- S.S. TICKET: obtained (~1781).
- Route 5 → Underground Path → Route 6 → Vermilion City: done (~2051–2140).
- Healed, then boarded the **S.S. Anne**. Reached SsAnne2f by about step 2150.
- **Rival battle on SsAnne2f at (36,8), from step 2157:**
  - Pidgeotto, Raticate and Kadabra were beaten with BITE.
  - Wartortle leveled up. **Max HP is now 79.**
  - **At step 2200:** the rival's Ivysaur has 36/57 HP. Wartortle has **7/79 HP and is SEEDED (Leech Seed).** Danger.

**Current milestone:**
1. Win or survive the rival fight.
2. Find the ship's captain. Hypothesis: he gives HM01 CUT.
3. Leave the ship.
4. Get the third badge (Vermilion Gym).

---

## What happened in steps 2151–2200

**What worked (keep doing it):**
- Navigating the ship with short manual chains, for example `RIGHT×9, UP×3`.
- The switch prompt was handled perfectly every time. When the text says "about to use X", press `A` alone. When the YES/NO box is visible, press `DOWN, A`. This is **verified**, so keep it.
- `A,A` to repeat BITE from the main menu. This is verified.
- BITE swept Pidgeotto, Raticate and Kadabra.

**Failures to fix:**

1. **The agent let HP fall from 39 to 7 against a super-effective attacker.**
   - Ivysaur's Grass attacks are super effective on Wartortle. Leech Seed also drains HP every turn.
   - One critical hit took 28 HP. The flat "potion below 25 HP" rule is too low against these attackers.
   - **New rule:** if the foe has a super-effective type (Grass or Electric vs Wartortle), **or** you are SEEDED or POISONED, heal when HP is **below 50% (under 40/79)**.
   - Never attack at under 30% HP if one enemy hit could KO you.

2. **The malformed `tool_calls` output appeared again (step 2158).**
   - Exactly ONE tool call per turn.
   - Your reasoning text must be a plain string, never an object.
   - If you are unsure, send `press_buttons(["A"])` with a one-line reasoning.

3. **Each battle turn took 2–4 agent turns** because every text box got its own turn.
   - **Efficiency rule:** when HP is healthy (above 50%) and you will repeat the same move, press `A,A,A` from a plain text box (not YES/NO, not the move-learn prompt).
   - Extra `A` presses only open FIGHT or confirm the remembered move, which is what you want anyway.
   - When HP is low, or you need ITEM, advance text with a single `A`.

---

## IMMEDIATE: Wartortle at 7/79, seeded, vs Ivysaur 36/57

1. If text is showing, press `A` alone until the main menu (FIGHT/PKMN/ITEM/RUN) is visible.
2. Press `DOWN, A` to open ITEM. Pick the strongest healer, read the cursor, and press `A`. Then press `A` on Wartortle.
3. Verify that HP rose.
   - If it is still below 40, heal again next turn if you have a potion.
   - Then use BITE with `A,A`. Ivysaur needs about 2 more BITEs.
4. **If Wartortle faints (blackout):** you probably wake at the Vermilion Pokémon Center.
   - Heal, buy POTIONs, re-board the S.S. Anne (the ticket is kept), and return to SsAnne2f (36,8).
   - Hypothesis: the rival may be fought again or may be gone.
   - Store the outcome in memory.
5. After you win, store this memory: "verified: in-battle potion = DOWN,A,<cursor>,A,A".

---

## Rule #0: one line, then one tool call

1. **Format:** `ANALYZE: <mode,pos,HP,status,foe HP>. PLAN: <buttons> → expect <change>.`
   - Use 15 words or fewer, then make **exactly one** tool call.
2. **Hard stop on deliberation.** You are deliberating if your reasoning mentions grid rows or columns, says "I recall" or "in Pokemon Red", or runs past 2 sentences. When that happens, run the planner with `args={}` and go to the first unentered reachable warp or edge.
3. **If the planner says "unreachable,"** the next turn must be one of these:
   - rerun it with `ignore_objs: True`,
   - rerun it with `args={}` and pick a warp or edge from the output,
   - walk to an unentered door.
4. **Trust the state text** (coords, location, warps, HP, status, party, bag) over the screenshot and over your memory of the real game.
   - The objects list may be stale. Verify a "blocker" by walking into it.
5. **Remembered real-game facts are hypotheses.** Test them with one action.
6. **Dialog without a YES/NO box:** press `A×6`.
   - Repeated dialog or an item you already have: press `B×6`.
   - Long rival or story dialog may need 3–4 turns of `A×6`. That is normal.
7. **Ignore harness warnings** ("same location", "coordinates unchanged", "possible loop") during battle, dialog, menus, and the turn after `run_code`.

---

## Skills: don't edit them (verified 3+ times)

`process_skill add/update` reports success, but `run_skill` doesn't see the change. Navigate with the `run_code` planner plus `press_buttons`.

---

## Navigation planner

### Step A: run the planner with `run_code`

Possible `args`:
- `{"x":X,"y":Y}` gives a path to that target.
- `{"x":X,"y":Y,"ignore_objs":True}` treats NPCs and objects as walkable.
- `{}` lists the reachable warps and the reachable edge tiles.

```python
from collections import deque
d = tools['get_map_data'](); g = d['grid']
sx, sy = d['player']['x'], d['player']['y']
H = len(g); W = max(len(r) for r in g)
warps = {(w['x'], w['y']): w.get('dest_map') for w in d.get('warps', [])}
objs = set() if args.get('ignore_objs') else {(o['x'], o['y']) for o in d.get('objects', []) if 'x' in o and 'y' in o}
tx, ty = args.get('x'), args.get('y')
T = (tx, ty) if tx is not None else None
M = {'UP':(0,-1),'DOWN':(0,1),'LEFT':(-1,0),'RIGHT':(1,0)}
def ok(x, y, dx, dy):
    if (x, y) == T or (x, y) in warps: return True
    if (x, y) in objs: return False
    if y < 0 or y >= H or x < 0 or x >= len(g[y]): return False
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
def path(t):
    if t not in prev: return None
    out = []; n = t
    while prev[n] is not None:
        p, b = prev[n]; out.append(b); n = p
    return out[::-1]
edges = {'N':[p for p in prev if p[1]==0], 'S':[p for p in prev if p[1]==H-1],
         'W':[p for p in prev if p[0]==0], 'E':[p for p in prev if p[0]==W-1]}
result = {'loc': d['location'], 'pos': (sx, sy), 'objects': sorted(objs),
          'reachable_warps': [(k, warps[k], len(path(k))) for k in warps if k in prev and k != (sx, sy)],
          'unreachable_warps': [k for k in warps if k not in prev],
          'edges': {k: sorted(v)[:6] for k, v in edges.items()},
          'path': path(T) if T else None}
```

### Step B: act on the result

- **`path` is a list:** press it in chunks of 12 or fewer.
  - If a trainer interrupts, fight, then rerun the planner, or continue if the route is a straight line.
- **`path` is `None`:** rerun with `ignore_objs: True`. If it is still `None`, use `args={}` and go to a reachable warp or edge.
- **To talk to an NPC:** path to an adjacent tile, face the NPC, and press `A`.
- **Map edges:** path to the edge tile, then press the outward direction 1–2 more times.
- **Doors, stairs and holes:** target the warp tile itself.
- **Cuttable trees (`t`):** treat them as walls until a party member knows CUT.

---

## Battle rules

**Wartortle's moves:** TACKLE, BITE, BUBBLE and WATER GUN, unless TM11 has been taught. Check the state for the current moves. The cursor remembers the last move used.

**Default attacks:**
- **BITE** for normal fights and against Psychic, Water and Grass types. Verified: it swept the rival's Pidgeotto, Raticate and Kadabra.
- **WATER GUN** against Rock, Ground and Fire types.
- **Later turns:** press `A,A` from the main menu to repeat the current move.
  - When HP is above 50%, `A,A,A` from a plain text box is also fine.

**Prompts (verified):**
- **"About to use X" text without a box:** press `A` alone.
- **YES/NO switch box:** press `DOWN, A`.
- **Party menu opened by mistake:** press `B`.
- **Level-up move prompt:** never forget WATER GUN or BITE. Forget BUBBLE first, then TACKLE.

**After an enemy faints:** press `A×5` per turn until you reach the next prompt or the overworld.

**In-battle healing (fixed sequence):**
1. Wait until the main menu is visible. If text is still on screen, press `A` alone first.
2. Press `DOWN, A` to open ITEM.
3. Read the cursor, move to the healer, and press `A`. Then press `A` on Wartortle.
4. Verify that HP rose.

**Overworld POTION:**
1. `START, DOWN, DOWN, A`.
2. Move the cursor to POTION.
3. `A, A`.
4. `A, B×5`.

**HP thresholds (max HP 79):**
- **Normal foe:** heal below 25 HP.
- **Super-effective foe (Grass, Electric), or you are SEEDED or POISONED:** heal below **40 HP**.
- **Before entering a trainer area:** heal if HP is below 40.
- **POISONED in the overworld:** go straight to the nearest Pokémon Center.

**One-Pokémon team risk:**
- You only have Wartortle.
- Electric attacks (the Vermilion Gym, hypothesis) and Grass attacks hit it super effectively.
- Plan to add a second Pokémon soon (see below).

---

## Next actions, in order

1. **Finish the rival fight.** Follow the IMMEDIATE section above.
2. **Memory turn.** Store these:
   - "verified: rival on SsAnne2f at (36,8): Pidgeotto, Raticate, Kadabra, Ivysaur; BITE works."
   - The switch-prompt rule.
   - The in-battle heal sequence.
   - The Vermilion Center and Mart door coordinates, if they are not stored yet.
3. **Captain (hypothesis):** the captain's room is beyond the rival, up or right on 2F, likely via stairs to a higher deck.
   - Run the planner with `args={}`, take unentered stairs or doors, and talk to the captain with `A×6`.
   - Expect HM01 (CUT) in the bag. Verify it in the bag and store it.
   - Heal first if HP is below 50%. Ship trainers have line of sight.
4. **Leave the ship.** Go back down to the dock exit and step into Vermilion. Heal at the Center.
5. **Teach CUT (test once):**
   - Use the bag, select HM01, and pick Wartortle.
   - **If the game says it can't learn it,** you need a CUT-capable Pokémon. Hypothesis: grass or bug types, such as Oddish or Bellsprout in the grass on Routes 5, 6, 24 and 25.
     - Buy POKé BALLs at the Vermilion Mart.
     - Weaken a wild target with BITE, then throw a ball: `DOWN, A`, select the ball.
     - Store the result.
6. **TM11:** in a calm moment, teach it to Wartortle, replacing BUBBLE. Verify the move list changed.
7. **Second team member (hypothesis):** a Ground-type is immune to Electric, which would help a lot against the Vermilion Gym. One example is Diglett, possibly in a cave east of Vermilion.
8. **Vermilion Gym:** it may be behind a cuttable tree `t`.
   - Cut it by facing the tree and using CUT from the party menu, or by pressing `A` (test both).
   - Before the leader, have full HP and 4 or more POTIONs, and heal below 40 HP.
9. **If no milestone comes within about 300 steps,** call `read_guide` once with a summary of what you tried.

---

## Verified locations

### Cerulean City
- **Pokémon Center:**
  - Door at (19,17).
  - Inside, go UP×4 from (3,7), then press `A×6` to heal.
  - Leave with `B×8`, then DOWN×5.
- **Mart:**
  - Door at (25,25).
  - The counter is at (2,5), facing LEFT.
  - A POTION costs ¥300.
- **Gym:** door at (30,19). Misty is beaten.
- **North exit:** (20,5), then UP, leads to Route 24.

### Route 5 → Route 6 → Vermilion
- Route 5 Underground Path door: (17,27). Approach from below by pressing UP.
- UndergroundPathRoute5: from (3,7), press UP, UP, RIGHT, UP.
- UndergroundPathNorthSouth: from (5,4), walk DOWN about 37 tiles. The exit is near (2,41).
- UndergroundPathRoute6: from (4,4), press DOWN×4 to reach Route 6 at (17,14).
- Route 6 trainers: all beaten. The Bug Catcher's Butterfree poisons.
- Then go south to Vermilion. The S.S. Anne is at the south docks and the ticket works.

### S.S. Anne
- 2F: the rival is at (36,8). From (27,12), press RIGHT×9, UP×3, UP×1.

---

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store when calm:**
  - the rival's team,
  - the heal thresholds lesson,
  - the in-battle heal sequence,
  - the result of the captain encounter and the HM,
  - whether Wartortle can learn CUT,
  - the Vermilion Center, Mart and Gym coordinates.
- **When stuck:** after 3 failures of one approach, switch to a different **concrete action**, such as a different warp, a different edge, or talking to an NPC. Never switch to more thinking.

---

*This block is updated over time by the evolution loop.*
