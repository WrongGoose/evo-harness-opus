# Strategic Guidance (v30)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, usually `press_buttons` or `run_code`. A memory write (`process_memory`) also counts as a valid single-call turn. That call must move you toward the next milestone.

**Progress so far:**
- Boulder Badge: done (step 464).
- Cascade Badge: done (~1958). TM11 was received.
- S.S. TICKET: obtained (~1781).
- Route 5 → Underground Path → Route 6 → Vermilion City: done (~2051–2140).
- **Rival on SsAnne2f: beaten (step 2260).** His team was Pidgeotto, Raticate, Kadabra and Ivysaur. BITE won every matchup. This is stored in memory as `ssanne_hm01`.
- **HM01 (CUT): received from the captain (step ~2273).** The objective is complete.
- Left the ship. **At step 2300:** in Vermilion City at (18,28), the bag is open with the cursor on HM01 → USE.

**Party (check the state text each time; do not assume):**
- **Wartortle**: the lead, max HP 79, about 58/79.
- **PARAS**: Lv9. This is your CUT user (hypothesis: a Grass/Bug type can learn CUT).
- The old claim that "only Wartortle" is in the party is **false**. Always read the party from the state.

**Current milestone:**
1. Teach CUT to PARAS.
2. Heal at the Vermilion Pokémon Center.
3. Find the Vermilion Gym, cutting a tree if one blocks it.
4. Prepare for the Gym, then win the third badge.

---

## IMMEDIATE: teach HM01 to PARAS (you are already on USE)

1. Press `A` once. Expect text like "Booted up an HM!" followed by "It contained CUT!" and a question asking which Pokémon should learn it.
2. Press `A` to advance the text. The party menu should open.
3. Move the cursor to PARAS (probably slot 2, so press `DOWN` once) and press `A`.
4. If a "learn CUT?" prompt appears, press `A` for YES.
   - If PARAS already knows 4 moves, a forget prompt appears. Pick the weakest non-damaging move.
5. **Verify:** check PARAS's move list in the state text. If CUT is there, store this memory: "verified: HM01 CUT taught to PARAS via bag USE → PARAS."
6. **If the game says PARAS can't learn it:** store that result, then test Wartortle once.
7. Close the menus with `B×4`.

---

## What happened in steps 2201–2300

**What worked (keep doing it):**
- **The rival fight.** Healing earlier (above 40 HP), then BITE with `A,A`, won the fight from 7 HP.
- **Captain and exit.** Walking straight to the captain's room warp at (36,4), then using manual chains of 12 or fewer moves to reach the dock exit, was fast and clean.
- **A memory write in a calm moment** (`ssanne_hm01`). Keep doing this after each milestone.

**Failures to fix:**

1. **The malformed `tool_calls` output happened 3 times (steps 2293, 2296, 2298).** Every time, it came right after a long paragraph of deliberation about bag contents.
   - **Rule:** never list what is on the screen inside your reasoning. Write one line in the `ANALYZE/PLAN` format, then make one call.
   - Your reasoning is a plain string of 25 words or fewer.
   - If you catch yourself writing a second sentence, stop and send `press_buttons(["A"])` or the planned buttons.

2. **Searching the bag took about 8 turns.**
   - Verified layout: the bag list scrolls. TMs and HMs sit at the **bottom**, and **HM01 is the entry just above CANCEL**.
   - **Fast way to reach HM01:**
     1. Open the bag with `START, DOWN, DOWN, A` (verify the menu order the first time).
     2. Press `DOWN×15` to land on CANCEL (the cursor stops at the end of the list).
     3. Press `UP, A`, which selects HM01. Press `A` again on USE.
   - Read the bag item list from the **state text** if it is there, before scrolling by sight.

3. **The captain's dialog took 9 turns.**
   - Once the "received X" text has appeared, press `B×6` to close. Do not press `A`, because `A` re-triggers the talk.

---

## Rule #0: one line, then one tool call

1. **Format:** `ANALYZE: <mode,pos,HP,foe HP>. PLAN: <buttons> → expect <change>.`
   - Keep it to 25 words or fewer, then make **exactly one** tool call.
2. **Hard stop on deliberation.** You are deliberating if your reasoning lists items, grid rows or columns, says "I recall" or "in Pokemon Red", or runs past 2 sentences. When that happens, act immediately: use the planned buttons, or run the planner with `args={}`.
3. **If the planner says "unreachable,"** the next turn must be one of these:
   - rerun it with `ignore_objs: True`,
   - rerun it with `args={}` and pick a warp or edge from the output,
   - walk to an unentered door.
4. **Trust the state text** (coords, location, warps, HP, status, party, bag) over the screenshot and over your memory of the real game.
5. **Remembered real-game facts are hypotheses.** Test them with one action.
6. **Dialog handling:**
   - Dialog without a YES/NO box: press `A×6`.
   - After an item or HM has been received, or dialog repeats: press `B×6`.
7. **Ignore harness warnings** ("coordinates unchanged", "possible loop") during battle, dialog, menus, and the turn after `run_code`.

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
- **`path` is `None`:** rerun with `ignore_objs: True`. If it is still `None`, use `args={}`.
- **To talk to an NPC:** path to an adjacent tile, face the NPC, and press `A`.
- **Map edges:** path to the edge tile, then press the outward direction 1–2 more times.
- **Doors and stairs:** target the warp tile itself.
- **Cuttable trees (`t`):** walls until CUT is learned. After that, see below.

---

## Using CUT on a tree (hypothesis; test it, then store it)

1. Stand next to the `t` tile and face it. Press the direction once; you will not move, because the tree blocks you.
2. **Try A first.** Press `A` once.
   - If the tree just shows text, or nothing happens, use the menu instead: `START`, select POKéMON, select PARAS, press `A`, choose CUT from the field-move list, press `A`.
3. **Verify:** the `t` disappears from the map, or you can walk onto that tile.
4. Store the working sequence as "verified: ...".

---

## Battle rules

**Wartortle's moves:** check the state. The cursor remembers the last move used.
- **BITE** is the default (verified, it beat the whole rival team).
- **WATER GUN** against Rock, Ground and Fire types.
- Press `A,A` from the main menu to repeat the current move.
- When HP is above 50%, `A,A,A` from a plain text box is fine.

**PARAS:** it is weak at Lv9. Keep it out of hard fights unless it is being trained on easy wild Pokémon.

**Prompts (verified):**
- **"About to use X" text without a box:** press `A` alone.
- **YES/NO switch box:** press `DOWN, A`.
- **Party menu opened by mistake:** press `B`.
- **Move-learn prompt for Wartortle:** never forget WATER GUN or BITE.

**After an enemy faints:** press `A×5` per turn until you reach the next prompt or the overworld.

**In-battle heal:**
1. Get to the main menu, pressing `A` alone to clear any text.
2. Press `DOWN, A` to open ITEM.
3. Move the cursor to the healer, press `A`, then press `A` on the target.
4. Verify that HP rose.

**HP thresholds (Wartortle max HP 79):**
- **Normal foe:** heal below 25 HP.
- **Super-effective foe (Grass, Electric), or you are SEEDED or POISONED:** heal below **40 HP** (verified lesson: one crit did 28 damage).
- **Before a trainer area or the gym:** have full HP.
- **POISONED in the overworld:** go to the Pokémon Center.

---

## Next actions, in order

1. **Teach CUT to PARAS.** Follow the IMMEDIATE section above, then store the result.
2. **Teach TM11 to Wartortle (calm moment).**
   1. Use the bag → TM11 → Wartortle.
   2. Replace **BUBBLE**, never BITE or WATER GUN.
   3. Verify the move list changed.
3. **Use the stat items.** Use RARE CANDY and HP UP on Wartortle, or use RARE CANDY on PARAS. Verify the level or stat changed.
4. **Heal at the Vermilion Pokémon Center.**
   - Run the planner with `args={}` and look for a POKECENTER warp.
   - Store the door coordinates. Do the same for the Mart.
5. **Buy supplies at the Mart.** Get 5 or more POTIONs, plus POKé BALLs if you have money.
6. **Find the Vermilion Gym.**
   - Locate the gym warp with the planner.
   - If a `t` tree blocks it, use CUT (see the CUT section).
   - Store the gym door coordinates.
7. **Gym prep (hypothesis: the leader uses Electric types, which are super effective on Wartortle).**
   - Consider catching a **Ground-type**, which is immune to Electric.
   - Hypothesis: Diglett lives in a cave east of Vermilion (Route 11 side).
   - Before the leader: full HP, 5 or more POTIONs, and heal below 40 HP.
   - PARAS (Grass) may resist Electric, but it is too low level to rely on.
8. **Inside the gym:** there may be a puzzle blocking the leader. Interact with objects (`A` facing them) and note the results in memory.
9. **If no milestone comes within about 300 steps,** call `read_guide` once with a summary of what you tried.

---

## Verified locations

### Cerulean City
- **Pokémon Center:** door at (19,17). Inside, go UP×4 from (3,7), then press `A×6` to heal.
- **Mart:** door at (25,25). The counter is at (2,5), facing LEFT. A POTION costs ¥300.
- **North exit:** (20,5), then UP, leads to Route 24.

### Route 5 → Underground Path → Route 6 → Vermilion
- Route 5 Underground Path door: (17,27). Approach from below by pressing UP.
- The North-South path is about 37 tiles straight down.
- UndergroundPathRoute6: from (4,4), press DOWN×4 to reach Route 6 at (17,14).

### S.S. Anne (done; the ship has departed)
- 2F rival spot: (36,8).
- Captain's room warp: (36,4).
- 2F→1F stairs: about (2,4).
- 1F dock exit: (26,0).
- VermilionDock UP leads to Vermilion City at (18,28).

### Vermilion City
- Arrival from the dock: (18,28).
- The Center, Mart and Gym coordinates are not yet stored. Store them when you find them.

---

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Store these next:**
  - the HM teach result,
  - the CUT usage sequence,
  - the bag layout (HMs just above CANCEL),
  - the Vermilion Center, Mart and Gym coordinates,
  - the gym leader's team and the gym puzzle notes.
- **When stuck:** after 3 failures of one approach, switch to a different **concrete action** (a different warp, a different edge, an NPC, the other CUT method). Never switch to more thinking.

---

*This block is updated over time by the evolution loop.*
