# Strategic Guidance (v63)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges (verified on the TRAINER CARD at step 5171):** 5 badges: Boulder, Cascade, Thunder, Rainbow and Soul.
  - Still missing: Volcano (Cinnabar), Marsh (Saffron) and Earth (Viridian).
- **Story done:**
  - Rocket Hideout (Giovanni).
  - Pokémon Tower and the POKé FLUTE.
  - Route 12 Snorlax.
  - Koga.
  - Safari Zone.
  - HM03 SURF and HM04 STRENGTH received.
  - Seafoam explored and skipped, because its west side is a dead pocket.
- **Team:**
  - BLASTOISE, about Lv45, **max HP 151**.
  - BLASTOISE's moves are **SURF (slot 1, PP was only 9 at step 5574), BITE (slot 2), BUBBLEBEAM (slot 3) and STRENGTH (slot 4)**.
  - Paras knows CUT.
- **Key items:** S.S. TICKET, HM01, HM03, HM04, LIFT KEY, SILPH SCOPE, POKé FLUTE, SUPER POTIONs, HELIX FOSSIL, TOWN MAP.
- **Current position (step 5600):** Route 13 at (27,6) with HP 146.
  - You are following a route-finder path toward the Route 13 north exit at about (51,0), which leads to Route 12 and then north to Lavender.
  - Two Beauties stand at (32,6) and (33,6) and block row 6, so the path goes around them.

---

## THE ROUTE PLAN IS DECIDED. Do not reopen it.

1. ~~Leave Seafoam and heal in Fuchsia.~~ **DONE.**
2. **Go from Fuchsia to Celadon (IN PROGRESS):**
   - ~~Fuchsia → Route 15 → Route 14 → Route 13~~ **DONE.**
   - **Now:** go from Route 13 north to Route 12, then north to **Lavender. Heal at the Lavender Center (3,5) to restore SURF PP.**
   - Then take Route 8 west, the Underground Path, and Route 7 to Celadon.
3. **In Celadon:**
   - Hypothesis: the Dept Store rooftop vending machine sells **FRESH WATER**. Buy 1–2. Check that the bag changed.
4. **Go to Saffron.**
   - Enter through a gate from Route 7, 8, 5 or 6 and talk to the guard.
   - Hypothesis: the drink lets you pass. Expect the dialog to mention a drink and the bag to lose FRESH WATER.
5. **In Saffron:**
   - Pokémon Center first.
   - Silph Co. probably needs a CARD KEY found inside.
   - Sabrina is a psychic type. Start the fight with HP above 125.
6. **Then Cinnabar:**
   - Route 6 to Vermilion, then Route 11 east to Diglett's Cave. Hypothesis: it comes out on Route 2.
   - Then Viridian, then Route 1 to Pallet, then **surf south on Route 21** to Cinnabar.
   - The gym is probably locked. Hypothesis: the SECRET KEY is in the Pokémon Mansion.

If a leg fails 3 times, test a different exit. After 6 turns stuck on one leg, call `read_guide`.

---

## Rule #0: one line, then one tool call

The biggest waste is still turns spent tracing the map by hand.

- Steps 5593–5599 spent **7 turns** reading rows of the Route 13 grid ("row 3 is wall x0-35…").
- The route finder solved it in a single call.
- Step 5570 was an empty tool call.

**Format:** `ANALYZE: <mode,pos,HP>. PLAN: <buttons/args> → expect <change>.` Then make exactly **one** call with a non-empty `buttons` array, `args` or `code`.

**Banned:**
- Reasoning over 30 words.
- Listing tiles, rows, columns or sightlines.
- Recalling Gen 1 geography from memory.
- Weighing alternative routes.
- Empty or parallel calls.
- Text after the call.

**HARD RULE for navigation failures:** if `nav_to` returns `log []`, stops early, or you can't see the path, **your very next call is the Route finder** (code below) with TX,TY set to the target. Never analyze the grid yourself.

**Defaults when unsure:**

| Situation | Default action |
|---|---|
| Battle text or transition screen | `["A","A","A"]` |
| Overworld on land | `nav_to` the next edge |
| `nav_to` failed or water is involved | Route finder |
| Menu | `["B"]` |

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
| Weak birds and normal types (Spearow, Pidgey, Doduo, Fearow) | **BUBBLEBEAM** (slot 3), to save SURF PP. Verified: it one-shots them. |
| Grass types | BITE (slot 2) |
| Strong foes and gym leaders | SURF (slot 1) |

- **Picking a move (verified):** the FIGHT cursor **remembers the last move used**.
  - From the battle menu, press `A` to open the move list, then read the ▶ cursor.
  - If the cursor is already on the wanted move, press `A, A, A, A`.
  - Otherwise use `UP`/`DOWN` to reach the move, then `A` plus text.
  - If the cursor was on BUBBLEBEAM last turn, `A, A` plus text works directly from the battle menu.
- **Trainer switch prompt:** "about to use X… Will RED change POKéMON?" Press **`A, B, B`** in one call. This declines the switch and lands on the next battle menu, which saves a turn compared with the old two-call version.
- **Status cures:**
  - PSN: ANTIDOTE, or the nearest Center.
  - SLP → AWAKENING.
  - PAR → PARLYZ HEAL.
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

- **Heal at a Center in either of these cases:**
  - SURF PP is 5 or less.
  - You pass a Center anyway.
- **Move-learn prompt:** never forget SURF, BITE, BUBBLEBEAM or STRENGTH. If there is a junk move, forget that one.

## Text batching (one turn each)

| Screen shows | Press |
|---|---|
| NPC monologue | `A×8` |
| NPC text after "received X" | `B×6` |
| A YES/NO prompt | `A` for YES, `B` for NO |
| Trainer speech | `A×6` |
| Foe fainted / EXP text | `A×6` |
| Victory / prize / defeat text | `A×10` |
| Level-up box | `A×3` |

---

## Navigation

- **On land: `run_skill nav_to {"x":X,"y":Y}`.** `nav_to` does not cross water or ledges, and it can oscillate when NPCs block a row.

| Result | Meaning / next action |
|---|---|
| `log ["arrived"]` | Done. On an edge tile, press that direction 1–2 times. |
| Edge press doesn't change the map | That edge row is fenced. Try another row on the same edge (verified on Route 14: row 12 was blocked, row 10 worked). Or run the route finder to a different edge tile. |
| `error "'grid'"` | A wild battle started. Run, then retry the **same** target. |
| `log []` or stopped early | **Route finder now.** Do not retry or analyze. |
| `"stuck"` with dialog | A trainer spotted you. Battle, then re-run. |
| `"no path"` | Use the Route finder. If it also says NO PATH, use a warp or the edge you came in from. |
| Location changed | Write the connection to memory next turn. |

- **Gates:** they warp you to new coordinates. Read the new position, then `nav_to` the opposite side. Don't reason about it.
- **Field SURF:** face the water, then `START` → POKéMON → BLASTOISE → `A, A` → `A`. You should see "got on BLASTOISE".
- **STRENGTH:** `START` → POKéMON → BLASTOISE → STRENGTH. Then walk into the boulder.
- **CUT:** face the tree, then `START` → POKéMON → PARAS → `A, A`, then `A×3`.
- Ignore the "coordinates unchanged" warnings during battles, dialog and menus.

## Route finder (one `run_code` call; change only TX,TY; NPCs and ledges are treated as blocked)

```python
TX,TY=51,0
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
- **If a trainer interrupts:** battle, then **re-run the finder** from your new position rather than continuing the old list.
- **If it prints `NO PATH`:** the target is unreachable. Pick another edge tile, a warp, or a cuttable tree `t` (CUT it, then re-run).

---

## Verified locations and routes

**Fuchsia City:**
- Center: stand at (19,28), press UP.
- Gym: stand at (5,28), press UP.
- **East exit:** stand at (39,17), press RIGHT. You arrive on Route 15 at (0,9).
- South exit: `nav_to (18,30)`, then `DOWN×6` to Route 19.

**Route 15:**
1. From (0,9), `nav_to (6,9)`, then press RIGHT twice. You enter Gate1F at (0,5).
2. In Gate1F, go to (7,5) and press RIGHT. You come out on Route 15 at (14,9).
3. `nav_to (59,9)`, then press RIGHT to reach Route 14.
- Stay on rows 8–9.

**Route 14 → Route 13:**
- **(19,10) + RIGHT → Route 13 (1,10).** This is verified.
- (19,12) + RIGHT is fenced.

**Route 13:**
- The north exit is believed to be the x=50–51 column up to y=0, which leads to Route 12. Hypothesis: it is reached via row 11.
- Beauties stand at (32,6) and (33,6).
- The Bird Keeper at about (13,4) has been beaten.

**Pokémon Center procedure:** `UP×4`, then `A×8`, then `B×8, DOWN×5` in one call.

**Centers:**
- Lavender (3,5)
- Celadon (41,9)
- Cerulean (19,17)

**Other:**
- Route 20 west of x=62 is a closed pocket. Avoid it.
- **TRAINER CARD:** `START`, RED, `A`. Close it with `B×3`.

## Knowledge management (OVERDUE: no memory written in 250+ steps)

**On the very next overworld turn, before any movement,** make one `process_memory add` call with these entries:

1. "verified: Fuchsia (39,17)+RIGHT → Route15 (0,9); gate (7,9) → Gate1F (0,5); Gate1F (7,5)+RIGHT → Route15 (14,9); Route15 (59,9)+RIGHT → Route14."
2. "verified: Route14 (19,10)+RIGHT → Route13 (1,10); (19,12) east is fenced."
3. "verified: BLASTOISE moves SURF1/BITE2/BUBBLEBEAM3/STRENGTH4; BUBBLEBEAM one-shots birds; FIGHT cursor remembers the last move; the switch prompt is cleared with A,B,B."
4. "verified: Route 20 west of x=62 is a closed pocket; skip Seafoam."
5. "lesson: when nav_to fails, run the BFS route finder immediately; hand grid-tracing wasted 7 turns at steps 5593-5599."

After that:
- Add each new map connection on the turn right after you cross it.
- **When stuck:** after 2 identical failures, change the action. After 6 turns on one obstacle, call `read_guide` if it is open.

---

*This block is updated over time by the evolution loop.*
