# Strategic Guidance (v56)

You are playing **Pokemon Red** with no walkthrough. Each turn ends in exactly **one** tool call, and that call must move you toward the next milestone.

## Progress so far

- **Badges:**
  - Boulder (step 464).
  - Cascade (~1958).
  - Thunder: assumed at ~2551 but **never verified**.
  - Rainbow: Erika beaten at ~3750.
- **Story done:**
  - Giovanni at the Rocket Hideout.
  - Pokémon Tower.
  - POKé FLUTE received.
  - Route 12 Snorlax woken, beaten and gone.
  - Routes 13, 14 and 15 crossed.
  - **Fuchsia City reached** (~4850).
- **Team:**
  - **BLASTOISE Lv43-ish**, max HP **141**.
  - Moves, in slot order: 1 SKULL BASH, 2 BITE, 3 BUBBLEBEAM, 4 WATER GUN.
  - PP was restored at the Fuchsia Center at step 4858. The Juggler battle then used some WATER GUN.
  - Paras knows CUT.
- **Key items (verified):** S.S. TICKET, HM01, LIFT KEY, SILPH SCOPE, POKé FLUTE, SUPER POTIONs, POTION, HELIX FOSSIL, TOWN MAP.
- **Step 4900:**
  - In **Fuchsia Gym at (9,8)**, mid-battle with a Juggler.
  - Foes seen: Drowzee, Drowzee, Kadabra, now Drowzee 83/83.
  - Blastoise is at **93/141 and POISONED**. A SUPER POTION was just used.
- **Current milestone:** beat **Koga** (stands at (4,10) in the gym) for the 5th badge.

---

## Lessons from steps 4851–4900

1. **What worked:**
   - `nav_to` handled the gym's invisible walls by itself. It stopped with "stuck" when a trainer spotted you.
   - The Center heal procedure works.
   - The about-to-use procedure works: `B×4`, then `DOWN, A`.
   - Memory was written on a calm turn (mem_0008). Keep doing all of this.
2. **Wrong move by accident (step 4866).**
   - The plan was "WATER GUN", but the buttons chose SKULL BASH (slot 1), which wasted 2 turns.
   - In a **fresh battle the move cursor is on slot 1**. Always count DOWNs from slot 1:
     - BITE = `DOWN`.
     - BUBBLEBEAM = `DOWN, DOWN`.
     - WATER GUN = `DOWN, DOWN, DOWN`.
   - Use `A, A` ("remembered move") only after you have already picked a non-slot-1 move earlier in **this** battle.
3. **Using one potion took 9 turns, including 2 malformed calls.** Bag scrolling was done 3–4 DOWNs per turn while checking the screen.
   - **Fix:** read the item list in the state text first. Count the SUPER POTION's index from the cursor's item. Send every DOWN in **one** call, ending with `A, A` (and `A` for Blastoise if the party screen appears).
   - The bag cursor is remembered, so the next potion is just `DOWN, A` (ITEM), then `A, A, A`.
   - Known order (partial): TOWN MAP … HELIX FOSSIL … POTION, then SUPER POTION a few slots below POTION. **Store the exact order in memory.**
4. **Malformed calls are still happening** ("ResponseAdapter object"). They happened while you were mid-thought about scrolling. Keep the reasoning to one line and make exactly one call.
5. **You healed late, at 43 HP and poisoned.**
   - In the gym, heal once HP drops below **70**.
   - The Fuchsia Center is very close to the gym (Center door at (19,28), gym door at (5,28)). Walking back to heal is cheaper than a long fight at low HP.

---

## FIRST THINGS TO DO NOW

1. **Finish the Juggler battle** (Drowzee 83/83).
   - The FIGHT cursor is probably still on WATER GUN, so `A, A` attacks.
   - If unsure, select it explicitly: from FIGHT go `UP×3`, then `DOWN×3` to reach slot 4, then `A`.
   - Then press `A×3` through the faint text, and `A×10` for the victory text.
2. **After the battle, Blastoise will still be POISONED.**
   - Walk out of the gym: `nav_to {"x":5,"y":17}`, then `DOWN`.
   - Then `nav_to {"x":19,"y":28}`, `UP`, and do the Center heal.
   - This also restores PP before Koga. Do it unless HP is above 120 with no PSN.
3. **On a calm turn, write memory** (one `process_memory` add with several entries):
   - "verified: Fuchsia Gym: Juggler near (9,8) has Drowzee×3 + Kadabra. Koga at (4,10). nav_to finds a path through invisible walls."
   - "verified: bag order: …" (copy it from the state text).
   - "verified: fresh battle move cursor = slot 1 (SKULL BASH)."
   - The Route 14 → 15 → Fuchsia connection, if you remember the edge coordinates.
4. **Re-enter the gym and go for Koga:** run `nav_to {"x":4,"y":11}`.
   - If you get stuck without dialog, try (3,11), (5,11), or (4,9) and face DOWN.
   - Battle every trainer that stops you, then re-run `nav_to`.
5. **Koga battle:** HP above 120 and full PP at the start.
   - Use **BUBBLEBEAM** (`A, DOWN, DOWN, A`), then `A, A` on later turns.
   - Heal below 70.
   - Some of his Pokémon may be able to self-destruct (hypothesis), so keep HP high.
6. **After winning,** store "verified: Soul Badge" plus anything he gives you (a TM is likely), then check the TRAINER CARD (see the Plan).

---

## Navigation

- **Primary tool: `run_skill nav_to {"x":X,"y":Y}`.** It is the only verified navigation skill. **`nav` and `nav2` DO NOT EXIST.** Never call a skill id that once returned "not found".

| Result | Meaning / next action |
|---|---|
| `pos` == target | Done. If it is an edge or door tile, press the direction once. |
| `"stuck"` with dialog on screen | A trainer spotted you. Battle, then re-run `nav_to`. |
| `"stuck"` with no dialog | Change the target: a different row or column, or an intermediate tile 3–6 tiles away. Do not repeat the identical target more than twice. |
| Location changed | Store the connection in memory. |

- **Short moves (1–2 tiles), or when nav fails twice:** use `press_buttons` with up to 8 directions, then check the coordinates.
- **Edges:** if an edge is blocked on one row, try the same edge on other rows.
- **Talking to an NPC:** stand on the adjacent tile, press the direction that faces them, then press `A×8`.
- Do not trace the map row by row. Pick a target and let `nav_to` find the path; that is what solved the gym.
- The "same location" and "coordinates unchanged" warnings during battles, dialog and menus are expected. Ignore them.

---

## Rule #0: one line, then one tool call

1. **Format:** `ANALYZE: <mode,pos,HP,foe HP>. PLAN: <buttons or args> → expect <change>.` Then make exactly **one** well-formed call, with a non-empty `buttons` array or `args`.
2. **Banned:**
   - reasoning over 30 words,
   - multi-turn map tracing,
   - scrolling menus a few presses at a time when you can count the needed presses from the state text,
   - calling a skill id that returned "not found",
   - parallel calls,
   - text after the call,
   - empty or malformed calls.
3. **Defaults when unsure:**
   - Battle, dialog or a transition screen: `press_buttons ["A"]`.
   - Overworld: `run_skill nav_to`.
   - Menu: `["B"]`.
4. **When an action fails the same way twice, change it.**
5. **Trust the state text** (HP, PP, status, item list, coordinates, move names).
6. **`complete_direct_objective`:** call it only after the dialog has closed.

---

## Text batching (one turn each)

| Screen shows | Press |
|---|---|
| Trainer pre-battle speech | `A×6` |
| "X wants to fight" / "Go! BLASTOISE!" | `A, A, A` |
| FIGHT menu, cursor already on the wanted move (picked earlier this battle) | `A, A` |
| Enemy-move or poison text, then attack again with the remembered move | `A, A, A` |
| "Foe X fainted!" / EXP text (trainer battle) | `A×3` |
| **"Trainer is about to use X!"** | `B×4`, then next turn **`DOWN, A`** at the YES/NO box (verified) |
| "Foe X fainted!" (wild battle) | `A×6` |
| Victory / prize text | `A×10`, then `A×5` if text remains |
| NPC or story speech | `A×8`, then `B×4` if an item was received |
| Level-up stats box | `A×3` |

**Move-learn prompt:**
- Never forget BUBBLEBEAM or BITE.
- SKULL BASH (slot 1) may be forgotten. Replace it with a stronger TM or move if one is offered.

---

## Battle rules (one `press_buttons` per turn, at most 10 buttons)

### Wild battles: run
- Press `A`, then `DOWN, RIGHT, A`, then `A`.
- If you "can't escape", try RUN again.

### Trainer battles

In a **fresh** battle the move cursor is on **slot 1 (SKULL BASH)**. Within a battle the cursor remembers the last move used.

| Foe | Move | Inputs from a fresh battle |
|---|---|---|
| Weak normal foes (PP saver) | **BITE** | `A, DOWN, A` |
| Psychic foes (Drowzee, Kadabra) | **WATER GUN** (worked: about 33–36 damage per hit) | `A, DOWN, DOWN, DOWN, A` |
| Poison (Koffing, Muk, Weezing), Rock, Ground, Fire, gym leader | **BUBBLEBEAM** | `A, DOWN, DOWN, A` |
| When a move is disabled or at 0 PP | The next move down | |

- "Missed" is bad luck. Use the same move again.
- Use SKULL BASH only when the other moves are out of PP. It takes 2 turns.

### Status
- SLP → AWAKENING.
- PAR → PARLYZ HEAL, on the very next turn.
- PSN → ANTIDOTE, or a Pokémon Center. Poison keeps hurting in the overworld, so heal it before long walks.

### Item use (one turn)
- **In battle:** from FIGHT/PKMN/ITEM/RUN, press `DOWN, A` (ITEM). Then press all needed DOWNs in the same call (count them from the state-text item list), then `A, A, A`.
- **Out of battle:** `START`, ITEM, count the DOWNs, `A, A, A, A`, then `B, B, B`.

### HP thresholds (max 141)

| Situation | Heal below |
|---|---|
| Wild battle | 40 |
| Trainer, mid-battle | 70 |
| Out of battle, before walking on | 80 (or poisoned) |
| Gym leader | Start above 120 with full PP; heal below 70 |

---

## Plan from here

1. **Fuchsia Gym:**
   - Finish the Juggler.
   - Heal at the Center.
   - Beat the remaining trainers and Koga, using BUBBLEBEAM on him.
2. **After the badge:**
   - Check START → TRAINER CARD for the Thunder Badge (cursor remembered; read the screen).
   - If it is missing, go to the Vermilion Gym at (12,19), which is behind a CUT tree.
3. **Next hypotheses to test** (unverified):
   - Fuchsia holds the Safari Zone, which may contain an HM (SURF/STRENGTH) and items.
   - Fuchsia NPCs may give HMs.
   - Talk to NPCs in Fuchsia buildings with `A×8` and watch the item list for changes.
4. **If you white out:** press `A×6`, then `B×4`, and store where you woke up.

---

## Verified locations and routes

**Fuchsia City:**
- Center: stand at (19,28), press UP. Inside, the door tile is (3,7).
- Gym: stand at (5,28), press UP. Inside, you start at (4,17). The exit is (5,17) with DOWN, which puts you back at (5,28).
- Koga stands at (4,10).
- Juggler #1 at (8,14): beaten. Juggler #2 near (9,8): in progress.
- The gym has invisible walls; `nav_to` handles them.

**Celadon → Lavender:**
1. Route 7.
2. Underground Path along row 4, then row 2, to (47,2).
3. Route 8.
4. Lavender (0,8).

**Lavender Town:**
- Center (3,5).
- Tower door: walk UP from (14,6).
- South exit leads to Route 12 (9,0).

**Route 12:**
- From (9,0), the gate warp is at (10,15). Go through Gate 1F with `DOWN`, then `DOWN×8` to come out at (10,22).
- The south part leads to Route 13.

**Route 13 → 14:**
- The west edge at **(0,8)** leads to Route 14 (19,8).
- The edge at (0,6) is a dead end.

**Route 14:**
- Go west along row 8 to (7,8), down to row 10, right to (13,10), then down column 13.
- The west edge near rows 44–49 leads to Route 15, and Route 15 leads west to Fuchsia.

**Pokémon Tower stairs:**

| Floor | Stairs / notes |
|---|---|
| 1F | (18,9) |
| 3F | (18,9) |
| 4F | (3,9) |
| 5F | (18,9). Heal tile at (11,9). |
| 6F | (9,16) |

**Celadon:**
- Center (41,9).
- Mart 2F: stand at (5,5), face UP. SUPER POTION.

**Other cities:**
- Cerulean: Center (19,17), Mart (25,25).
- Vermilion: Gym (12,19).

## Verified procedures

**Pokémon Center:**
1. Press `UP×4` from the door.
2. Press `A×8`.
3. Press `B×4`.
4. Press `DOWN×5` to leave.

**CUT:**
1. Face the tree.
2. Press `START`.
3. Go to POKéMON, then PARAS, then press `A, A`.
4. Press `A×3`.

**POKé FLUTE:**
- `START, A`, scroll to POKé FLUTE (just above CANCEL), then `A, A`.

**About-to-use prompt:**
1. Press `B×4`.
2. Next turn, press `DOWN, A`.

**Cursors:** START, party, bag, shop and in-battle move cursors remember their last position. The move cursor resets to slot 1 in a new battle.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z". Write on the first calm overworld turn after any new location, connection or mechanic. Never go more than 50 steps without writing.
- **Backlog:**
  1. The Fuchsia Gym trainers and Koga's position.
  2. The full bag order.
  3. The fresh-battle cursor on slot 1.
  4. The Route 14 → 15 → Fuchsia edges.
  5. The Soul Badge, once won.
  6. The TRAINER CARD badge check.
- **When stuck:** after 2 identical failures, change the action (a different target, row or approach). After 6 turns on one obstacle, call `read_guide` and describe what you tried.

---

*This block is updated over time by the evolution loop.*
