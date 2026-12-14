# Strategic Guidance (v64)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** non-empty tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges (verified on the TRAINER CARD at step 5171):** 5 badges: Boulder, Cascade, Thunder, Rainbow and Soul.
  - Still missing: Marsh (Saffron), Volcano (Cinnabar) and Earth (Viridian).
- **Story done:** Rocket Hideout (Giovanni), Pokémon Tower and POKé FLUTE, Route 12 Snorlax, Koga, Safari Zone, HM03 SURF, HM04 STRENGTH. Seafoam was explored and skipped because its west side is a dead pocket.
- **Team:**
  - BLASTOISE, about Lv45, **max HP 151**. It was healed to full at the Lavender Center at step 5660.
  - Moves: **SURF (slot 1), BITE (slot 2), BUBBLEBEAM (slot 3), STRENGTH (slot 4)**.
  - Paras knows CUT.
- **Key items:** S.S. TICKET, HM01, HM03, HM04, LIFT KEY, SILPH SCOPE, POKé FLUTE, SUPER POTIONs, HELIX FOSSIL, TOWN MAP.
- **Current position (step 5700):**
  - You are on the **Celadon Mart Roof at (12,3)**, facing the vending machine.
  - The vending menu is open with the cursor on FRESH WATER, and you just pressed A to buy it.

---

## THE ROUTE PLAN IS DECIDED. Do not reopen it.

1. ~~Go from Fuchsia to Lavender, heal, then take the Underground Path to Celadon.~~ **DONE.**
2. **Buy FRESH WATER at the Celadon Mart roof (IN PROGRESS):**
   - Finish the purchase text with `A×3`.
   - **Check that the bag now lists FRESH WATER.** If it doesn't, interact again: face UP and press `A`, `A`, `A`.
   - Buy a **second** drink the same way if money allows. This is a spare.
   - Then leave the roof: `nav_to` the 5F stairs, or take the elevator down to 1F, then exit through the Mart door.
3. **Go to Saffron through the Route 7 east gate:**
   - Celadon east edge → Route 7 → the gate building on the Route 7 east side.
   - Find the warp to the Route 7 gate in `warp_events`, then use the Route finder to reach it.
   - Inside, walk toward the guard and talk to him.
   - Hypothesis: the guard takes the drink and lets you pass. Expect drink dialog and FRESH WATER to leave the bag.
   - **Fallback if the guard still blocks you:** try the Route 8 gate at about (8,9), the Route 5 gate, or the Route 6 gate.
4. **In Saffron:**
   - Go to the Pokémon Center first and store its door in memory.
   - Silph Co. probably needs a CARD KEY found inside. `G` tiles on the map are Card Key gates.
   - Sabrina is a psychic type. Use SURF against her and start the fight with HP above 125.
5. **Then Cinnabar:**
   - Route 6 to Vermilion, then Route 11 east to Diglett's Cave. Hypothesis: it comes out on Route 2.
   - Then Viridian, then Route 1 to Pallet, then **surf south on Route 21** to Cinnabar.
   - The gym is probably locked. Hypothesis: the SECRET KEY is in the Pokémon Mansion.

If a leg fails 3 times, test a different exit. After 6 turns stuck on one leg, call `read_guide`.

---

## Rule #0: one line, then one tool call

**Format:** `ANALYZE: <mode,pos,HP>. PLAN: <buttons/args> → expect <change>.` Then make exactly **one** call with a non-empty `buttons`, `args` or `code`.

**Recent waste to avoid:**

| Step(s) | What happened | Cost |
|---|---|---|
| 5696–5697 | Malformed or empty tool calls (a "ResponseAdapter object") | 2 turns lost |
| 5686 | Tracing Route 7 rows and ledges by hand before running the finder | Long reasoning |

- If you are unsure what to do, still send a real call. Use the defaults table below.

**Banned:**
- Reasoning over 30 words.
- Listing tiles, rows, columns or ledges.
- Recalling Gen 1 geography from memory.
- Weighing alternative routes.
- Empty, malformed or parallel calls.
- Text after the call.

**HARD RULE for navigation failures:** if `nav_to` returns `log []`, stops early, or the path crosses ledges or water, **your very next call is the Route finder** with TX,TY set to the target. It worked first try at steps 5665 and 5686.

**Defaults when unsure:**

| Situation | Default action |
|---|---|
| Battle text or transition screen | `["A","A","A"]` |
| YES/NO box | `["B"]` (NO), unless you want YES |
| Overworld on land | `nav_to` the next target |
| `nav_to` failed, or ledges or water are involved | Route finder |
| Menu you don't need | `["B"]` |

**Other rules:**
- When the same press fails twice, change it.
- Trust the state text.
- Call `complete_direct_objective` only after the dialog has closed.

---

## Battle rules (at most 10 buttons per call)

- **Wild battles: run.** Press `A`, then `DOWN, RIGHT, A`, then `A`. This is verified.
- **Trainer move choice:**

| Foe | Move |
|---|---|
| Weak birds and normal types | **BUBBLEBEAM** (slot 3). Verified: it one-shots them. |
| Grass types and water types like Poliwag/Poliwhirl | **BITE** (slot 2). Verified at step 5670: one hit per Poliwag. |
| Strong foes and gym leaders | SURF (slot 1) |

- **Picking a move:** the FIGHT cursor **remembers the last move used** (verified).
  - Press `A` to open the move list, then read the ▶ cursor.
  - If the cursor is already on the wanted move, press `A, A, A, A`.
  - Otherwise use `UP`/`DOWN` to reach the move, then `A`, then `A×3`.
- **Trainer switch prompt** ("Will RED change POKéMON?"): **press `B` only** (NO).
  - **`A,B,B` is disproven.** At steps 5672 and 5676 it left the prompt open and needed an extra call.
  - The verified sequence: after the foe faints, press `A×6`. If the YES/NO box shows, press `B`, and you land on the battle menu.
- **Status cures:**
  - PSN: ANTIDOTE, or the nearest Center.
  - SLP: AWAKENING.
  - PAR: PARLYZ HEAL.
- **Item use:**
  - In battle: `DOWN, A`, the counted DOWNs, then `A, A, A`.
  - Out of battle: `START`, ITEM, the counted DOWNs, `A×4`, then `B×3`.
- **Heal thresholds (max HP 151):**

| Situation | Heal below |
|---|---|
| Wild battle | 40 |
| Trainer, mid-battle | 70 |
| Out of battle | 70 |
| Gym leader | Start above 125 |

- **Heal at a Center in either case:** SURF PP is 5 or less, or you pass a Center anyway.
- **Move-learn prompt:** never forget SURF, BITE, BUBBLEBEAM or STRENGTH.

## Text batching (one turn each)

| Screen shows | Press |
|---|---|
| NPC monologue | `A×8` |
| NPC text after "received X" | `B×6` |
| Trainer speech | `A×6` |
| Foe fainted / EXP text | `A×6` |
| Victory / prize / defeat text | `A×10` |
| Level-up box | `A×3` |
| Vending "popped out" text | `A×3` |

---

## Navigation

- **On land, use `run_skill nav_to {"x":X,"y":Y}`.** It does not cross water or ledges, and it can stall near NPCs or trainers.

| Result | Meaning / next action |
|---|---|
| `log ["arrived"]` | Done. On an edge tile, press that direction 1–2 times. |
| `"map changed to X"` | You went through a warp. Read the new position. |
| Edge press doesn't change the map | That row is fenced. Step one row DOWN or UP and press again. Verified: Lavender west worked on row 8, not row 7, and Route 14 worked on row 10, not row 12. |
| `error "'grid'"` | A wild battle started. Run, then retry the **same** target. |
| `log []` or stopped early | **Route finder now.** |
| `"stuck"` with dialog | A trainer spotted you. Battle, then re-run. |
| `"no path"` | Use the Route finder. If it also says NO PATH, use a warp or another edge. |

- **Gates:** they warp you to new coordinates. Read the new position, then `nav_to` the opposite side.
- **Doors and stairs:** `nav_to` the door tile directly. It usually enters the warp itself (verified at the Celadon Mart and the Mart stairs).
- **Field SURF:** face the water, then `START` → POKéMON → BLASTOISE → `A, A` → `A`.
- **STRENGTH:** `START` → POKéMON → BLASTOISE → STRENGTH, then walk into the boulder.
- **CUT:** face the tree, then `START` → POKéMON → PARAS → `A, A` → `A×3`.

## Route finder (one `run_code` call; change only TX,TY)

```python
TX,TY=0,0
d=tools['get_map_data']();g=d['grid'];p=d['player']
ok=set('.~DIW')
from collections import deque
s=(p['x'],p['y']);prev={s:None};q=deque([s])
while q:
    c=q.popleft()
    if c==(TX,TY):break
    for dx,dy,b in((1,0,'RIGHT'),(-1,0,'LEFT'),(0,1,'DOWN'),(0,-1,'UP')):
        n=(c[0]+dx,c[1]+dy)
        if 0<=n[1]<len(g) and 0<=n[0]<len(g[n[1]]) and n not in prev and g[n[1]][n[0]] in ok:
            prev[n]=(c,b);q.append(n)
path=[];c=(TX,TY)
while prev.get(c):path.append(prev[c][1]);c=prev[c][0]
print(path[::-1] if (TX,TY) in prev else 'NO PATH')
```

- **If it prints moves:** press them in chunks of 8 or fewer, and check your coordinates after each chunk.
- **If a trainer interrupts:** battle, then re-run the finder from your new position.
- **If it prints `NO PATH`:** pick another edge tile, a warp, or a `t` tree (CUT it, then re-run).

---

## Verified locations and routes

**Pokémon Center procedure (verified at Lavender):**
- Call 1: `UP×4, A×8`.
- Call 2: `A×5, B×5`.
- If "We hope to see you again" is still showing, call 3: `A, B, B, DOWN×5`.

**Centers:**

| City | Location |
|---|---|
| Lavender | (3,5); stand at (3,6) and press UP |
| Celadon | (41,9) |
| Cerulean | (19,17) |
| Fuchsia | stand at (19,28) and press UP |

**Fuchsia → Lavender (verified):**
- Fuchsia (39,17) + RIGHT → Route 15 → Route 14.
- Route 14 (19,10) + RIGHT → Route 13 (1,10).
- Route 13 → Route 12 gate. In Gate1F at (4,7), press UP×8 to reach Route 12 (10,15).
- `nav_to (9,0)`, then UP → Lavender (9,17).

**Lavender → Celadon (verified):**
1. Lavender: `nav_to (0,7)`, then DOWN, then LEFT×2 → Route 8.
2. Route 8: the Underground door is at (13,3). Stand at (13,4) and press UP. A Gambler stands near (13,8) and has been beaten.
3. Inside UndergroundPathRoute8, the stairs are at (4,4).
4. In UndergroundPathWestEast, `nav_to (2,5)` → UndergroundPathRoute7 (4,4).
5. Press DOWN×4 → Route 7 (5,14).
6. Run the Route finder to (0,3), then press LEFT → Celadon (48,11).

**Celadon Mart (verified):**
- The door is at (10,13).
- 1F elevator: `nav_to (1,1)`.
- Elevator panel: stand at (3,1), face it and press A. 5F is DOWN×4, then A. Exit with LEFT, DOWN×3.
- 5F roof stairs: `nav_to (12,1)`.
- Roof vending machine: stand at (12,3) and face UP.

**Other:**
- Route 20 west of x=62 is a closed pocket.
- Route 8 has a Saffron gate at about (8,9).
- **TRAINER CARD:** `START`, RED, `A`. Close it with `B×3`.

## Knowledge management

- Memory is current through step 5684 (entries mem_0022–mem_0024).
- **Next memory write** goes on the first overworld turn after the purchase. Add one `process_memory add` with these entries:
  1. "verified: Celadon Mart roof vending machine at (12,2), stand (12,3) facing UP; FRESH WATER bought (state the bag count you saw)."
  2. "verified: the trainer switch prompt is cleared with a single B; A,B,B fails."
  3. "verified: Lavender west exit is row 8, not row 7. Center exit needed A,B,B,DOWN×5 when the dialog lingered."
- Add each new map connection on the turn right after you cross it, especially the Saffron gate result.
- **When stuck:** after 2 identical failures, change the action. After 6 turns on one obstacle, call `read_guide` if it is open.

---

*This block is updated over time by the evolution loop.*
