# Strategic Guidance (v62)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges (verified on the TRAINER CARD at step 5171):** 5 badges: Boulder, Cascade, Thunder, Rainbow and Soul. Still missing: Volcano (Cinnabar), Marsh (Saffron) and Earth (Viridian).
- **Story done:**
  - Rocket Hideout (Giovanni).
  - Pokémon Tower and the POKé FLUTE.
  - Route 12 Snorlax.
  - Koga.
  - Safari Zone.
  - HM03 SURF and HM04 STRENGTH received.
  - Seafoam explored. Its west side is a dead pocket, so it is skipped.
- **Team:**
  - BLASTOISE, about Lv44, max HP 148. Full HP after the Fuchsia heal at step 5483.
  - BLASTOISE's moves are SURF (slot 1), BITE (slot 2) and STRENGTH.
  - Paras knows CUT.
- **Key items:** S.S. TICKET, HM01, HM03, HM04, LIFT KEY, SILPH SCOPE, POKé FLUTE, SUPER POTIONs, HELIX FOSSIL, TOWN MAP.
- **Current position (step 5500):** Route 15 at (33,8). You are walking east toward the Route 15 east edge, which leads to Route 14. Plan step 2 is in progress.

---

## THE ROUTE PLAN IS DECIDED. Do not reopen it.

1. ~~Leave Seafoam and heal in Fuchsia.~~ **DONE.**
2. **Go from Fuchsia to Celadon (IN PROGRESS):**
   - **Route 15 is EAST of Fuchsia.** This was verified. The old plan wrongly said west.
   - Take Route 15 east to Route 14. From there, Route 14 and Route 13 lead to Route 12 north, then to Lavender.
   - From Lavender, take Route 8 west, then the Underground Path, then Route 7 to Celadon.
   - Use `nav_to` toward each map's far edge, then press that direction 1–2 times.
   - Store every new connection in memory.
3. **In Celadon:**
   - Hypothesis: the Dept Store rooftop vending machine sells **FRESH WATER**. Buy 1–2. Check that the bag changed.
4. **Go to Saffron.**
   - Enter through a gate from Route 7, 8, 5 or 6 and talk to the guard.
   - Hypothesis: the drink gets you past him. Expect the dialog to mention a drink and the bag to lose FRESH WATER.
5. **In Saffron:**
   - Pokémon Center first.
   - Silph Co. probably needs a CARD KEY found inside.
   - Sabrina is a psychic type. Start the fight with HP above 125.
6. **Then Cinnabar:**
   - Route 6 to Vermilion, then Route 11 east to Diglett's Cave. Hypothesis: it comes out on Route 2.
   - Then Viridian, then Route 1 to Pallet.
   - **Surf south on Route 21** to Cinnabar.
   - The gym is probably locked. Hypothesis: the SECRET KEY is in the Pokémon Mansion.

If a leg fails 3 times, test a different exit. After 6 turns stuck on one leg, call `read_guide`.

---

## Rule #0: one line, then one tool call

Empty or long-reasoning turns are still the main waste. Steps 5470, 5485 and 5488 were paragraphs of route debate.

1. **Format:** `ANALYZE: <mode,pos,HP>. PLAN: <buttons/args> → expect <change>.` Then make exactly **one** call with a non-empty `buttons` array, `args` or `code`.
2. **Banned:**
   - Reasoning over 30 words.
   - Listing tiles, rows, columns or trainer sightlines.
   - Recalling Gen 1 geography from memory.
   - Weighing alternative routes.
   - Empty or parallel calls.
   - Text after the call.
3. **If you notice you are deciding which way to go, stop.** Run `nav_to` toward the far edge of the current map, as listed in the plan.
4. **Defaults when unsure:**

| Situation | Default action |
|---|---|
| Battle text or transition screen | `["A","A","A"]` |
| Overworld on land | `nav_to` the next edge |
| Overworld on water | Route finder |
| Menu | `["B"]` |

5. **When the same press fails twice, change it.**
6. **Trust the state text.**
7. **`complete_direct_objective`:** call it only after the dialog has closed.

---

## Battle rules (at most 10 buttons per call)

- **Wild battles: run.** Press `A`, then `DOWN, RIGHT, A`, then `A`. This works reliably and was verified again at steps 5494–5500.
- **Trainers:** SURF (slot 1) is the default. BITE (slot 2) is for grass-type or normal-type foes where SURF is not very effective, such as Oddish or Tangela.
- **Picking a move (verified fix):** steps 5460–5465 wasted 6 turns by pressing `A,A` blindly from the FIGHT menu. Do it this way instead:
  1. In the main battle menu, press `A`. The move list opens.
  2. **Next turn:** read which move the cursor (▶) is on in the screenshot. Press `UP` or `DOWN` to reach the wanted move, then `A`, then `A, A, A` for the text.
  - Alternatively, press `A`, then `UP×3` (cursor at the top = SURF), then `A`. For BITE, press `A`, `UP×3`, `DOWN`, `A`.
- **"Will RED change POKéMON?":** press `B` (NO).
- **Status cures:**
  - PSN: use an ANTIDOTE right after the battle if there is one. Otherwise go to the nearest Center. Poison drains 1 HP per step.
  - SLP → AWAKENING.
  - PAR → PARLYZ HEAL.
- **Item use:**
  - In battle: `DOWN, A`, then the counted DOWNs, then `A, A, A`.
  - Out of battle: `START`, ITEM, the counted DOWNs, `A×4`, then `B×3`.
- **Heal thresholds (max HP 148):**

| Situation | Heal below |
|---|---|
| Wild battle | 40 |
| Trainer, mid-battle | 70 |
| Out of battle | 70 |
| Gym leader | Start above 125 |

- Prefer a Pokémon Center over potions whenever you pass one.
- **Move-learn prompt:** never forget SURF, BITE or STRENGTH. Forget SKULL BASH.

## Text batching (one turn each)

| Screen shows | Press |
|---|---|
| NPC monologue | `A×8` |
| NPC text after "received X" | `B×6` |
| A YES/NO prompt | `A` for YES, `B` for NO |
| Trainer speech | `A×6` |
| Foe fainted / EXP text | `A×6` |
| Victory / prize text | `A×10` |
| Level-up box | `A×3` |

---

## Navigation

- **On land: `run_skill nav_to {"x":X,"y":Y}`.** `nav_to` does not cross water or ledges.

| Result | Meaning / next action |
|---|---|
| `log ["arrived"]` | Done. On an edge or door tile, press that direction 1–2 times. |
| `error "'grid'"` | A wild battle started. This is very common in grass. Run, then retry the **same** target. |
| `log []` and stopped early | Retry the same target once. If it stops again, step 3–6 tiles to the side. |
| `"no path"` with ledges or water in the way | Hop the ledges manually (8 presses or fewer), or use the route finder or SURF. |
| `"no path"` otherwise | Closed pocket. Use the nearby warp, or leave by the edge you entered from. |
| `"stuck"` with dialog | A trainer spotted you. Battle, then re-run. |
| Location changed | Store the connection in memory. |

- **Gates:** gate buildings warp you to a different coordinate system. After you enter, read the new location and coordinates and `nav_to` the opposite side of the gate. Do not reason about why you ended up there.
- **Field SURF:** face the water, then `START` → POKéMON → BLASTOISE → `A, A` → `A`. You should see "got on BLASTOISE".
- **STRENGTH:** `START` → POKéMON → BLASTOISE → STRENGTH. Then walk into the boulder.
- **Talking to an NPC:** stand next to them, face them, press `A`.
- Ignore the "coordinates unchanged" warnings during battles, dialog and menus.

## Route finder (works on land and water; change only TX,TY)

```python
TX,TY=63,4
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

- **If it prints moves,** press them in chunks of 8 or fewer, and check your coordinates after each chunk.
- **If it prints `NO PATH`,** the target is truly unreachable from here. Accept it and use a warp or exit instead.

---

## Verified locations and routes

**Fuchsia City:**
- Center: stand at (19,28), press UP.
- Gym: stand at (5,28), press UP.
- **East exit:** stand at (39,17), press RIGHT. You arrive on Route 15 at (0,9).
- South exit: `nav_to (18,30)`, then `DOWN×6` to Route 19.
- If `nav_to` drops you at (8,32) below the ledges, press `UP×2` through the gap at x=8.

**Route 15, from west to east:**
1. Start at (0,9). `nav_to (6,9)`, then press RIGHT twice to enter the gate at (7,9). You appear in Gate1F at (0,5).
2. In Gate1F, `nav_to (7,5)`, then press RIGHT. You come out on Route 15 at (14,9).
3. `nav_to (59,9)`, then press RIGHT to reach Route 14.
- Trainers stand on row 10. Stay on rows 8–9.

**Pokémon Center procedure:** `UP×4`, then `A×8`. Then **`B×8, DOWN×5` in one call**, which closes the nurse dialog fully.

**Other locations:**
- Route 19 → Route 20 (east). The Route 20 area west of x=62 is a closed pocket connected only to Seafoam. Avoid it.
- **Celadon → Lavender:** Route 7 → Underground Path → Route 8.
- Centers: Lavender (3,5), Celadon (41,9), Cerulean (19,17).
- Vermilion Gym (12,19).
- **CUT:** face the tree, `START` → POKéMON → PARAS → `A, A`, then `A×3`.
- **TRAINER CARD:** `START`, RED, `A`. Close it with `B×3`.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
  - Writing memory is its own whole turn.
  - **You have written nothing in more than 150 steps. Do it on the very next overworld turn, before any further movement.**
- **Write one memory call with these entries:**
  1. "verified: Route 15 is EAST of Fuchsia; Fuchsia (39,17)+RIGHT → Route15 (0,9); gate (7,9) → Gate1F (0,5); Gate1F (7,5)+RIGHT → Route15 (14,9); east edge (59,9) → Route14."
  2. "verified: BLASTOISE moves SURF slot 1, BITE slot 2, STRENGTH; FIGHT cursor remembers the last move — open the list and read the cursor before confirming."
  3. "verified: Route 20 west of x=62 is a closed pocket; skip Seafoam."
  4. "plan: Route14 → 13 → 12 north → Lavender → Route 8 → Underground → Route 7 → Celadon drink → Saffron."
- Add each new map connection right after you cross it.
- **When stuck:** after 2 identical failures, change the action. After 6 turns on one obstacle, call `read_guide` if it is open.

---

*This block is updated over time by the evolution loop.*
