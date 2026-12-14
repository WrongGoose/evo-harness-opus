# Strategic Guidance (v61)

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
  - Route 19 crossed.
  - Route 20 Swimmer (Cloyster) beaten.
- **Team:**
  - BLASTOISE, about Lv44, max HP 144, HP 84. SURF is in slot 1. BLASTOISE **already knows STRENGTH** (verified at step 5362: "BLASTOISE knows STRENGTH!").
  - Paras knows CUT.
- **Key items:** S.S. TICKET, HM01, HM03, HM04, LIFT KEY, SILPH SCOPE, POKé FLUTE, SUPER POTIONs, HELIX FOSSIL, TOWN MAP.
- **Current position (step 5400):** Seafoam Islands 1F, around (4,13), finishing a run from a wild Horsea.

---

## THE ROUTE DECISION IS MADE. Do not reopen it.

**Verified at steps 5371–5398:**
- The Route 20 area west of Seafoam, reached from (48,6) and the x=44 channel, is an **enclosed pool**. The route finder returned NO PATH to the west sea.
- The Seafoam 1F west exit (5,17) leads back to that same Route 20 pocket at (48,6).
- B2F (5,3) is a dead-end pocket. Crossing Seafoam would need a multi-floor boulder puzzle.

**Decision: skip Seafoam entirely.** Do not try the boulder puzzle. Do not debate Seafoam, Route 21, currents, Fly or bike routes again. That debate cost **about 35 empty turns** (steps 5351–5376 and 5388–5399).

**The plan, in order:**
1. **Leave Seafoam and return to Fuchsia.**
   - Take the 1F exit at (5,17). Press `DOWN` until you reach Route 20 (48,6).
   - From there, `nav_to (57,4)`, then `nav_to (63,4)`.
   - Then use the field-SURF procedure and surf east and south. Use the route finder with a target at the east edge.
   - Go back through Route 19, heading north, to Fuchsia.
   - Heal at the Fuchsia Center: stand at (19,28) and press UP.
2. **Go from Fuchsia to Celadon.** Reverse the way you came:
   - Take the Fuchsia west exit to Route 15, then Routes 14 and 13, then Route 12 north to Lavender.
   - From Lavender, take Route 8, then the Underground Path, then Route 7 to Celadon.
   - Use `nav_to` for every land leg. Store every new connection in memory.
3. **In Celadon:**
   - Hypothesis: the Dept Store rooftop vending machine sells **FRESH WATER**. Buy 1–2. Check that the bag changed.
4. **Go to Saffron.**
   - Enter through a gate from Route 7, 8, 5 or 6 and talk to the guard.
   - Hypothesis: the drink gets you through. Expect the dialog to mention a drink and the bag to lose FRESH WATER.
5. **In Saffron:**
   - Pokémon Center first.
   - Silph Co. probably needs a CARD KEY found inside. Use the LIFT KEY knowledge as a pattern.
   - Sabrina is a psychic type. Heal above 125 before facing her.
6. **Then Cinnabar, by way of Pallet:**
   - Saffron, then Route 6 to Vermilion.
   - Route 11 east, then Diglett's Cave, which is a hypothesis: it should come out on Route 2.
   - Viridian, then Route 1 to Pallet.
   - **Surf south on Route 21** to Cinnabar.
   - The Cinnabar Gym is probably locked. Hypothesis: the SECRET KEY is in the Pokémon Mansion.

If a leg fails 3 times, test a different exit. Only after 6 turns stuck on one leg should you call `read_guide`.

---

## Rule #0: one line, then one tool call

The biggest failure is **empty turns**. In 50 steps, about 35 turns produced a tool call with no action, or a malformed `ResponseAdapter` output, because you wrote paragraphs.

1. **Format:** `ANALYZE: <mode,pos,HP>. PLAN: <buttons/args> → expect <change>.` Then make exactly **one** call with a non-empty `buttons` array, `args` or `code`.
2. **Banned:**
   - Reasoning over 30 words.
   - Listing tiles, rows or columns.
   - Recalling Gen 1 geography from memory.
   - Weighing alternative routes.
   - Re-deciding the route plan above.
   - Empty or parallel calls.
   - Text after the call.
3. **If you notice you are thinking about which route to take, stop.** Execute the next numbered step of the plan above.
4. **Defaults when unsure:**

| Situation | Default action |
|---|---|
| Battle, dialog or transition screen | `["A","A","A"]` |
| Overworld on land | `nav_to` |
| Overworld on water | Route finder |
| Menu | `["B"]` |
| Unclear in the overworld | The next plan step's `nav_to` |

5. **When the same failure happens twice, change the action.**
6. **Trust the state text.**
7. **`complete_direct_objective`:** call it only after the dialog has closed.

---

## Route finder (use instead of tracing; works on land and water)

Use it in one turn, and change only `TX,TY`.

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
- **If it prints `NO PATH`:** that area is truly unreachable from here. **Accept it.** Do not re-trace by hand. Use a warp or exit instead.
- **Water and land:**
  - Stepping from water onto land happens on its own when you press toward the land.
  - Going from land onto water needs the field-SURF procedure.

---

## Navigation

- **On land: `run_skill nav_to {"x":X,"y":Y}`.** `nav` and `nav2` do not exist. `nav_to` does not cross water or ledges.

| Result | Meaning / next action |
|---|---|
| `log ["arrived"]` | Done. On an edge or door tile, press that direction 1–2 times. |
| `error "'grid'"` | A wild battle started. This is very common in caves. Run, then retry the **same** target. |
| `"no path"` with ledges or water in the way | Hop the ledges manually (8 presses or fewer), or use the route finder or SURF. |
| `"no path"` otherwise | You are in a closed pocket. Take the warp you are on or near (step off and back on), or leave by the edge you entered from. |
| `"stuck"` with dialog | A trainer spotted you. Battle, then re-run. |
| `"stuck"` with no dialog | Pick another row or column 3–6 tiles away. |
| Location changed | Store the connection in memory. |

- **Field SURF:** stand on the shore facing water. Press `START` → POKéMON → BLASTOISE → `A, A` → `A`. You should see "got on BLASTOISE".
- **STRENGTH (if ever needed):** `START` → POKéMON → BLASTOISE → select STRENGTH. Then walk into the boulder.
- **Talking to an NPC:** stand next to them, face them, press `A`.
- Ignore the "same location" and "coordinates unchanged" warnings during battles, dialog and menus.

---

## Text batching (one turn each)

| Screen shows | Press |
|---|---|
| NPC monologue, no YES/NO | `A×8` |
| NPC text after "received X" | `B×6`, then move away |
| A YES/NO prompt | `A` for YES, `B` for NO |
| A shop or vending machine | Pick the item, then `A`, then `A` for YES. Check the bag. |
| Trainer or leader speech | `A×6` |
| "X wants to fight" | `A, A, A` |
| FIGHT menu, cursor on the wanted move | `A, A` |
| Enemy-move, status or confusion text | `A, A, A` |
| Foe fainted / EXP text | `A×6` |
| Victory / prize text | `A×10` |
| Level-up box | `A×3` |

**Move-learn prompt:** never forget SURF, BUBBLEBEAM, BITE or STRENGTH. Forget SKULL BASH.

---

## Battle rules (at most 10 buttons per call)

- **Wild battles: run.** Press `A`, then `DOWN, RIGHT, A`, then `A`. This was verified many times.
- **Trainers:** SURF (slot 1) is the default. Use BITE on weak normal foes. Confusion just means you keep pressing `A`.
- **Status cures:**
  - SLP → AWAKENING.
  - PAR → PARLYZ HEAL.
  - PSN → ANTIDOTE, or a Pokémon Center.
- **Item use:**
  - In battle: `DOWN, A`, then the counted DOWNs, then `A, A, A`.
  - Out of battle: `START`, ITEM, the counted DOWNs, `A×4`, then `B×3`.
- **Bag:** the HMs are near the end. From ITEM, press `DOWN×15` to reach CANCEL. Then `UP×2` selects HM03 and `UP×1` selects HM04.
- **Heal thresholds (max HP 144):**

| Situation | Heal below |
|---|---|
| Wild battle | 40 |
| Trainer, mid-battle | 70 |
| Out of battle | 70 |
| Gym leader | Start above 125 |

- **Prefer a Pokémon Center over potions whenever you pass one.**

---

## Verified locations and routes

**Fuchsia City:**
- Center: stand at (19,28), press UP.
- Gym: stand at (5,28), press UP.
- **South exit:** `nav_to (18,30)`, then `DOWN×6` to Route 19 (8,0).

**Route 19:** from (8,0), go `DOWN×4`, then `LEFT×2, DOWN×2`, then surf south. Route 19 connects to Route 20 (east part).

**Route 20:**
- From the east, surf north to row 4, then land west of x=62.
- Walk west along (63,4), (57,4), (46,6).
- The area west of x=62, including the x=44 channel and (48,6), is a **closed pocket** that only connects to Seafoam.
- Seafoam 1F west exit: 1F (5,17) leads to Route 20 (48,6).

**Seafoam:**
- 1F (7,5) leads to B1F.
- B1F has a warp to B2F (5,3), which is a dead-end pocket.
- **Do not use Seafoam.**

**Safari Zone:**
- East (2,5) + LEFT → North.
- North (3,34) + DOWN → West.

**Celadon → Lavender:** Route 7 → Underground Path → Route 8.

**Other cities:**
- Lavender: Center (3,5).
- Celadon: Center (41,9).
- Cerulean: Center (19,17).
- Vermilion: Gym (12,19).

## Verified procedures

- **Pokémon Center:** `UP×4`, `A×8`, `B×4`, `DOWN×5`.
- **CUT:** face the tree, `START` → POKéMON → PARAS → `A, A`, then `A×3`.
- **Teach an HM:**
  1. Select the HM, then `A`, `A`.
  2. Press `A×2`, then `A` for YES.
  3. Pick the Pokémon.
- **TRAINER CARD:** `START`, then RED, `A`. Close it with `B×3`.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
  - Writing memory is its own whole turn.
  - Never go more than 50 steps without writing.
  - You wrote nothing in the last 100 steps. Fix that now.
- **First calm turn: write one memory call** with these entries:
  1. "verified: BLASTOISE knows STRENGTH and SURF (slot 1)."
  2. "verified: Route 20 west of x=62 and the x=44 channel is a closed pocket; Seafoam 1F (5,17) ↔ Route20 (48,6); route finder NO PATH west."
  3. "decision: skip Seafoam; go Fuchsia → Celadon drink → Saffron → Vermilion → Diglett's → Pallet → Route 21 → Cinnabar."
  4. "verified: field surf = face water, START, POKéMON, BLASTOISE, A, A."
- **Optional, on a calm turn:** save the route finder as skill `surf_route`, reading `TX`/`TY` from `args`.
- **When stuck:** after 2 identical failures, change the action. After 6 turns on one obstacle, `read_guide` if it is open.

---

*This block is updated over time by the evolution loop.*
