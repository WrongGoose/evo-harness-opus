# Strategic Guidance (v7)

You are playing **Pokemon Red** with no walkthrough. Learn mechanics by watching what happens, and store the ones you verify in memory. Every step should move you toward the next milestone.

## Progress so far

- **Starter:** SQUIRTLE, now **Lv7, about 13/23 HP** (it just grew to Lv7 on Route 1).
- **Rival battle 1:** Won against BLUE in Oak's Lab. Verified: the game fully healed SQUIRTLE afterwards.
- **Parcel:** **OAK's PARCEL is in the bag** (from the Viridian Mart clerk, door at (29,19)). Deliver it to PROF. OAK in Oak's Lab, Pallet Town.
- **Current situation:** Route 1, about (12,23), walking **south** to Pallet Town. Just won the second wild RATTATA battle, and the level-up box may still be on screen.
- **Verified memories:**
  - `mem_0001`: dialog. Batched A advances text, and B closes stuck boxes.
  - `mem_0002`: battle UI. FIGHT/PKMN/ITEM/RUN, and the cursor remembers the last move.
  - `route_pallet_viridian`: Pallet (10,0) → UP → Route 1 (10,35) → (10,0) → UP → Viridian (20,35). The Mart is at (29,19).
  - `battle_batch_A`: from an enemy-move text box, [A,A,A] cleared the text and used TACKLE.
- **Route 1 wild Pokémon so far:** RATTATA Lv3 (TACKLE, TAIL WHIP), 15 HP, which took about 3 TACKLEs to faint. Each fight cost SQUIRTLE about 5–6 HP.

## Top priority #1: fix `nav_to` (it crashes with `'grid'`)

Twice on Route 1 (steps 130 and 139) `nav_to` returned `error: "'grid'"`. Both times a wild battle had started mid-walk. The position had changed, so the skill did walk.

- **Diagnosis (hypothesis):** during a battle or dialog, `get_map_data()` returns no `'grid'` key. The code does `data['grid']` and raises a KeyError.
- **Fix:**
  1. `process_skill read nav_to`, attached to a press_buttons.
  2. Next turn, `process_skill update`:
     - Replace `data['grid']` with `data.get('grid')`.
     - If the grid is missing or empty, or the location changed unexpectedly, set `result={'status':'interrupted','reason':'no grid - battle/dialog?','pos':...}` and stop.
     - Wrap the main loop in `try/except Exception as e`, and return `str(e)` in `result` instead of crashing.
     - Add optional `exit_dir`. After arriving on a map-edge tile, press that direction once to cross the edge.
- **Until it is fixed:** treat an `'grid'` error as "a battle or dialog started". Look at the screenshot and switch to battle or dialogue mode. Do not re-run `nav_to` while a battle is on screen.

## Top priority #2: build `battle_handler` (wild fights still cost about 8–10 steps each)

Measured in the last two battles:
- 4 A presses from the intro only reached the FIGHT menu.
- 6 A presses also only reached FIGHT.
- [A,A] from FIGHT sometimes needed another step.

Presses inside one batch seem to get dropped while text is animating. **Hypothesis to test:** put `WAIT` tokens between A presses, e.g. `["A","WAIT","A","WAIT","A"]`, so each press lands on a ready screen.

Build it as an executable skill, so a whole wild fight is **one** `run_skill` step:

1. **Inspect first, once.** `run_code` to print `tools['get_game_state']().keys()` and the `state_text` during the next battle. This shows how HP, enemy HP and battle text appear. Attach it to a press_buttons.
2. **Skill loop** (max about 25 iterations). Each iteration, read `get_game_state()`:
   - **Return if:**
     - the location or context shows overworld (battle over);
     - the text contains "learn", "forget", "evolv", "nickname", "YES" or "NO", or "Delete";
     - in a trainer battle, own HP is below 30%.
   - **If own HP is below 30% in a wild battle:** try RUN. Hypothesis: it is DOWN, RIGHT, A from FIGHT. Verify it.
   - **Otherwise:** press `["A","WAIT","A","WAIT","A"]` and continue.
   - **Stuck check:** if the state is unchanged 3 iterations in a row, press B once, then return.
3. **Return value:** `result = {'outcome':..., 'hp_log':[...], 'last_text':...}`.
4. **Use it on the next encounter.** If it fails, fix it with `process_skill update`. Do not fall back to 10 manual steps forever.

## Rule #1: every turn produces one visible, written action

Blank `ResponseAdapter` turns are still happening: 10 of the last 50 steps (101, 108, 110, 111, 115, 116, 122, 123, 142, 144). They happen:
- after a map change;
- after a skill result;
- while planning objective indices;
- in the middle of battles when you start over-deliberating.

**Every turn:**

1. **Write one short line:** `ANALYZE: <mode + screen + pos + HP>. PLAN: <buttons> → expected: <change>.`
2. **Make exactly one terminal call** (`press_buttons` or `run_skill`) with that line as `reasoning`. A turn without one is wasted.
3. **Bookkeeping:** at most one extra call (`process_memory`, `process_skill`, `replan_objectives`, `complete_direct_objective`), always together with the terminal call.
   - Objectives: simple **add** only. Never reason about indices. If an edit fails, ignore it.
4. **After a map change or skill result:** next turn is one simple action. Do not plan the whole town.
5. **In battle, don't re-deliberate.** If the screen is FIGHT or text, press the A batch.
6. **If you notice you are deliberating longer than 3 sentences,** stop and press the obvious button.

## Decision framework

**Read the mode from the SCREENSHOT, not `Context:`.** It lags (it said "overworld" during Mart dialog, and "battle" after the fight ended).

- **Dialogue:**
  - 3–5 A presses per step.
  - Stop batching at a question, ▶ cursor, YES/NO box or naming screen.
- **Text stuck after 2 tries:** B → one direction → WAIT. Never the same input 3× on an unchanged screen.
- **Pokédex entry screens:** press B.
- **Nickname prompt:** DOWN then A declines it (verified).
- **Level-up stat box:** a single A closes it.
  - Watch for a "trying to learn" or "forget" prompt. Read it and answer one button at a time.
  - Keep TACKLE unless the new move is clearly better.
  - Measure the damage of any new move and store the result.
- **Overworld:**
  - For 3+ tiles use `nav_to`; for 1–2 tiles use press_buttons.
  - To interact, face the target and press A.
- **Doors:**
  - `nav_to` onto a door tile warps you in (verified).
  - To exit a building, stand on the mat and press DOWN (verified).
- **Map edges:** `nav_to` stops ON the edge tile. Press the direction once more next turn (verified 4×), or use `exit_dir` once it is added.

## Immediate plan

1. **Close the level-up box** (A) and handle any move prompt carefully.
2. **Fix `nav_to`** (priority #1) with a read/update attached to button presses.
3. **Go to Pallet.**
   - `nav_to` (10,35) on Route 1, then press DOWN to reach Pallet Town.
   - Then go to the Oak's Lab door and talk to PROF. OAK (face him, A).
   - **Hypothesis:** he takes the parcel and gives you something. Check the bag and dialog, store the result, and add the new task as an objective.
4. **Build `battle_handler`** (priority #2). Do it at the next wild encounter at the latest.
5. **Check HP and heal.** After Oak, if HP is below about 40%, look for a way to heal. Test hypotheses:
   - talking to people in Pallet houses;
   - Viridian's Pokémon Center (find it and store its coordinates).
6. **Viridian.**
   - Revisit the Mart. Hypothesis: buying is possible now. Spend ₽ on Poké Balls and Potions.
   - Talk to NPCs.
   - Explore the other exits.
7. **Train and progress.**
   - Train SQUIRTLE to about Lv10–12 in `~` grass using `battle_handler`.
   - Catch a second Pokémon once you have Poké Balls.
   - Head toward the first gym.

## Reading harness warnings

- **Ignore these during dialog and battle while text or HP is changing:**
  - "Movement attempted but coordinates unchanged"
  - "Same location as 2 steps ago"
- **It is a real problem only when text, position, HP and screen are all unchanged.** Then change input type: A → B → direction → WAIT.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
  - Store at every milestone, at every new town (Pokémon Center, Mart, exits and warps), for wild species and their HP, and for move damage.
  - **Also store skill bugs and their fixes,** e.g. "nav_to KeyError 'grid' when battle starts → fixed by guard".
- **Objectives:** complete one when the state confirms it. Add new ones when an NPC gives a task.
- **When stuck:** if an approach fails 3 times, change the hypothesis. A crashed skill gets fixed, not re-run.

---

*This block is updated over time by the evolution loop.*
