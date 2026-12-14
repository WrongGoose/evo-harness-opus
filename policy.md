# Strategic Guidance (v55)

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
- **Team:**
  - **BLASTOISE Lv42-ish**, max HP **138**.
  - Moves, in slot order: 1 SKULL BASH, 2 BITE, 3 BUBBLEBEAM, 4 WATER GUN.
  - **BUBBLEBEAM and WATER GUN PP are LOW.** Use BITE on weak foes, and save BUBBLEBEAM for Poison or Rock foes and for the gym.
  - Paras knows CUT.
- **Key items (verified):** S.S. TICKET, HM01, LIFT KEY, SILPH SCOPE, POKé FLUTE, SUPER POTIONs.
- **Step 4800:**
  - On **Route 14 at (6,45)**, in a Bird Keeper battle (Fearow next), HP 98/138.
  - Next, head for the **west edge, rows 44–49**. Route 15 is expected to the west, then Fuchsia.
- **Current milestone:** reach **Fuchsia City**, heal (to restore PP), and win the 5th badge.

---

## Lessons from steps 4751–4800

1. **The skills `nav` and `nav2` DO NOT EXIST, even if you think you see them listed.**
   - `run_skill nav` returned "Skill nav not found" **7 times**, and `nav2` failed twice. About 10 turns were wasted.
   - **`nav_to` WORKS.** Call it with `run_skill nav_to {"x":X,"y":Y}`.
     - It walks toward the target.
     - It returns `{"log":["stuck"], "pos":...}` when it is stopped, usually by a trainer spotting you.
   - **Rule:** If any skill returns "not found", never call that id again. Use `nav_to`.
2. **Malformed or empty calls happened 4 times** (reasoning showed "ResponseAdapter object" or a single letter). Always keep your text short and make exactly one well-formed call.
3. **Route 14 was solved by switching rows, not by fighting the blocker.**
   - The Route 13 west edge at (0,8) leads to Route 14 at (19,8).
   - From there, go left along row 8 to (7,8), down to row 10, right to (13,10), then down column 13.
   - Lesson: **if an edge connection is blocked, try the same edge on another row.**
4. **"About to use X" prompt (verified):**
   - Pressing `B×4` advances the text but leaves the **YES/NO box visible**.
   - Then press `DOWN, A` to decline. The FIGHT menu returns with Blastoise still out.
   - This is a 2-turn procedure. Accept it.
5. **Muk used DISABLE on BITE.** If a move is disabled, pick another move. Do not retry the disabled one.
6. **No memory was written for 150+ steps.** Write entries now (see the backlog below).

---

## FIRST THINGS TO DO NOW

1. **Finish the current battle.**
   - Fearow: use BITE (`A, DOWN, A` from a fresh battle, or `A, A` if the cursor is already on BITE).
   - Then press `A×10` and `A×5` until you are back in the overworld.
2. **On the first calm overworld turn**, write memory with `process_memory` add, in one call with several entries:
   - "verified: Route13 west (0,8) → Route14 (19,8); Route14 path: row8 west to (7,8), down to row10, right to (13,10), down col 13 to (13,30)".
   - "verified: skills nav/nav2 do not exist; use nav_to {x,y}, returns 'stuck' when a trainer stops you".
   - "verified: about-to-use → B×4 leaves YES/NO visible, then DOWN,A declines".
3. **Run `run_skill nav_to {"x":0,"y":45}`.**
   - Then press `LEFT` at the edge. Expect Route 15.
   - If it returns stuck **without dialog**:
     1. Try `{"x":0,"y":46}`, then 47, then 48.
     2. Then try targets 2–3 tiles away to get around the obstacle.
4. **On Route 15**, keep going west with `nav_to` (for example x=0 at the current row, varied if stuck) until you reach Fuchsia City.
5. **In Fuchsia, heal at the Pokémon Center FIRST.** This is where PP gets restored.

---

## Navigation

- **Primary tool: `run_skill nav_to {"x":X,"y":Y}`.** Read the result next turn:

| Result | Meaning / next action |
|---|---|
| `pos` == target | Done. If it is an edge tile, press the edge direction once. |
| `"stuck"` with dialog on screen | A trainer spotted you. Battle, then re-run `nav_to`. |
| `"stuck"` with no dialog | Change the target: a different row or column, or an intermediate tile 3–6 tiles away. Do not repeat the identical target more than twice. |
| Location changed | Store the connection in memory. |

- **Optional upgrade:** if you want a BFS planner, save it under a **new unique id** (for example `bfs_go`).
  - Run `process_skill read` on that id to confirm it exists before you ever `run_skill` it.
  - If the read fails, forget it and keep using `nav_to`.
- **Short moves (1–2 tiles), or when nav fails twice:** use `press_buttons` with up to 8 directions, then check the coordinates.
- **Edges:** when an edge is blocked on one row, try the same edge on other rows. Connections usually span many rows.
- **Talking to an NPC:** reach the adjacent tile, press the direction that faces them, then press `A×8`.
- **Brief row-reading is allowed** only to pick a `nav_to` target. Limit it to one sentence and never spend more than one turn on it.
- The "same location" and "coordinates unchanged" warnings during battles, dialog and menus are expected. Ignore them.

---

## Rule #0: one line, then one tool call

1. **Format:** `ANALYZE: <mode,pos,HP,foe HP>. PLAN: <buttons or args> → expect <change>.` Then make exactly **one** well-formed call, with a non-empty `buttons` array or `args`.
2. **Banned:**
   - reasoning over 30 words,
   - multi-turn map tracing,
   - calling a skill id that returned "not found",
   - parallel calls,
   - text after the call,
   - empty or malformed calls.
3. **Defaults when unsure:**
   - Battle, dialog or a transition screen: `press_buttons ["A"]`.
   - Overworld: `run_skill nav_to`.
   - Menu: `["B"]`.
4. **When an action fails the same way twice, change it.**
5. **Trust the state text** (HP, PP, item list, coordinates, move names).
6. **`complete_direct_objective`:** call it only after the dialog has closed.

---

## Text batching (one turn each)

| Screen shows | Press |
|---|---|
| Trainer pre-battle speech | `A×6` |
| "X wants to fight" / "Go! BLASTOISE!" | `A, A, A` |
| FIGHT menu, cursor already on the wanted move | `A, A` |
| Enemy-move text, then attack again with the remembered move | `A, A, A` |
| "Foe X fainted!" / EXP text (trainer battle) | `A×3` |
| **"Trainer is about to use X!"** | `B×4`, then next turn **`DOWN, A`** at the YES/NO box (verified) |
| "Foe X fainted!" (wild battle) | `A×6` |
| Victory / prize text | `A×10`, then `A×5` if text remains |
| NPC or story speech | `A×8`, then `B×4` if an item was received |
| Level-up stats box | `A×3` |

**Move-learn prompt:**
- Never forget BUBBLEBEAM or BITE.
- SKULL BASH (slot 1) may be forgotten.

---

## Battle rules (one `press_buttons` per turn, at most 10 buttons)

### Wild battles: run
- Press `A`, then `DOWN, RIGHT, A`, then `A`.
- If you "can't escape", try RUN again.

### Trainer battles

In a fresh battle the cursor is on slot 1 (SKULL BASH). The move cursor is remembered within a battle.

| Foe | Move | Inputs from a fresh battle |
|---|---|---|
| Weak birds, Rattata, Farfetch'd, etc. (PP saver) | **BITE** | `A, DOWN, A` |
| Poison (Koffing, Muk), Rock, Ground, Fire, gym Pokémon | **BUBBLEBEAM** | `A, DOWN, DOWN, A` |
| When BITE is disabled | **WATER GUN** | `A, DOWN, DOWN, DOWN, A` |

- From BUBBLEBEAM: `UP` gives BITE, `DOWN` gives WATER GUN.
- If a move shows **0 PP**, use the next move. If all are low, use SKULL BASH (it takes 2 turns).
- **Choose a move only when the FIGHT/PKMN/ITEM/RUN menu is visible.**
- "Missed" is bad luck. Use the same move again.
- Voltorb and Electrode may Selfdestruct. Keep HP above 65.

### Status
- SLP → AWAKENING.
- PAR → PARLYZ HEAL, on the very next turn.
- PSN → ANTIDOTE, or a Pokémon Center.

### Item use
- **In battle:** `DOWN, A` (ITEM), scroll to the item, `A` on the item, `A` on Blastoise.
- **Out of battle:** `START`, ITEM, scroll, `A, A, A, A`, then `B, B, B`.

### HP thresholds (max 138)

| Situation | Heal below |
|---|---|
| Wild battle | 40 |
| Trainer, mid-battle | 60 |
| Out of battle, before walking on | 70 |
| Boss or gym | 60 in battle; start above 110 with full PP |

---

## Plan from here

1. **Route 14:** finish the Bird Keeper battle, then go to the west edge (rows 44–49) and on to Route 15.
2. **Route 15:** go west, battling trainers as they appear. Store the connection.
3. **Fuchsia City:**
   - Heal at the Center right away (this restores PP).
   - Store the Center and Gym coordinates.
   - Gym leader: Poison is expected, so use BUBBLEBEAM.
4. **On a calm turn, check START → TRAINER CARD for the Thunder Badge.**
   - If it is missing, it is in the Vermilion Gym at (12,19), behind a CUT tree.
5. **If you white out:** press `A×6`, then `B×4`, and store where you woke up.

---

## Verified locations and routes

**Celadon → Lavender:**
1. Route 7.
2. Underground Path along row 4, then row 2, to (47,2).
3. Route 8.
4. Lavender (0,8).

**Lavender Town:**
- Center (3,5).
- Mr. Fuji's house: exit by walking DOWN to (2,7).
- Tower door: walk UP from (14,6).
- South exit leads to Route 12 (9,0).

**Route 12:**
- From (9,0), the gate warp is at (10,15). Go through Gate 1F with `DOWN`, then `DOWN×8` to come out at (10,22).
- Snorlax: gone.
- The south part leads to Route 13.

**Route 13:**
- Runs west. Trainers near (51,10), (48,11) and (27,10) are beaten.
- An NPC stands at (12,4).
- **West edge:**
  - (0,6) leads to Route 14 (19,6). This is a dead end, blocked by the Bird Keeper at (15,6).
  - **(0,8) leads to Route 14 (19,8). Use this row.**

**Route 14:**
- Entry at (19,8).
- Path: west along row 8 to (7,8), down to row 10, right to (13,10), then down column 13.
- Beaten trainers: Biker near (13,30), Bird Keeper near (15,31), Bird Keeper near (6,45). The last one is in progress at step 4800.
- West edge rows 44–49 lead to Route 15 (hypothesis).

**Pokémon Tower:**

| Floor | Stairs / notes |
|---|---|
| 1F | Stairs at (18,9) |
| 3F | Stairs at (18,9) |
| 4F | Stairs at (3,9) |
| 5F | Stairs at (18,9). Heal tile at (11,9). |
| 6F | Stairs at (9,16) |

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

**Cursors:** START, party, bag, shop and move cursors remember their last position.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
- **Backlog to write now** (one `process_memory` add call, several entries):
  1. The Route 13 ↔ 14 row-8 connection and the Route 14 path.
  2. That `nav` / `nav2` are missing and `nav_to` is the working navigation skill.
  3. The about-to-use procedure: `B×4`, then `DOWN, A`.
  4. The Route 14 ↔ 15 connection, once crossed.
  5. The Fuchsia Center and Gym coordinates.
- **When stuck:** after 2 identical failures, change the action (a different target, row or approach). After 6 turns on one obstacle, call `read_guide` and describe what you tried.

---

*This block is updated over time by the evolution loop.*
