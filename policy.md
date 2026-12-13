# Strategic Guidance (v9)

You are playing **Pokemon Red** with no walkthrough. Learn mechanics by watching what happens, and store the ones you verify in memory. Every step should move you toward the next milestone.

## Progress so far

- **Starter:** SQUIRTLE, **Lv7, 23/23 HP** (healed by Mom). Moves include TACKLE and TAIL WHIP.
- **Done:**
  - Rival battle 1 won.
  - OAK's PARCEL fetched from the Viridian Mart and delivered (step 167).
  - **POKéDEX received** (step 180, stored in `milestone_pokedex`). There was no BLUE battle in the lab.
  - **Mom heal verified** (step 197, stored in `heal_mom`). Stand at (5,5) in RedsHouse1f, press UP, then A. HP went from 13/23 to 23/23. It is free.
- **Current situation:** RedsHouse1f at (5,5), finishing Mom's dialog ("Take care now!").
  - BLUE mentioned borrowing a **TOWN MAP** from his sister. Hypothesis: someone in Pallet (BLUE's house) may give you one. Test it once.
  - Oak's task is to fill the Pokédex, so catching Pokémon is now a goal.
- **Verified memories:**
  - `mem_0001`: dialog.
  - `mem_0002`: battle UI.
  - `route_pallet_viridian`: Pallet (10,0) → Route 1 → Viridian (20,35). The Mart door is at (29,19).
  - `battle_batch_A`.
  - `milestone_pokedex`.
  - `heal_mom`.
  - **Pallet doors:** Oak's Lab is at (12,11). Red's house is at (5,5).
- **Route 1 wild Pokémon:** RATTATA Lv3, 15 HP. It takes about 3 TACKLEs. Each fight costs about 5–6 HP.

## What worked last window (keep doing it)

- **`nav_to` is reliable.** It handles ledges, door warps, and `exit_dir` map crossings. Every navigation call in steps 157–195 succeeded in one call. Keep using it for every move of 3+ tiles.
- **NPC talk:** `nav_to` the adjacent tile, press the facing direction, then A. This worked for OAK and Mom.
- **Dialog:** one-line reasoning plus an A batch every step. The 20-box Oak scene ran smoothly.
- **Hypothesis testing:** "Mom heals" was tested once, verified by the HP change, and stored immediately. Do this for every belief.

## Rule #1: every turn produces one visible, written action (still failing)

Blank `ResponseAdapter` turns happened at steps **154, 155, 156** (right after a large `process_skill update`) and **172, 173** (mid-dialog). That is 5 wasted steps out of 50.

**Every turn:**

1. **Write one short line:** `ANALYZE: <mode + screen text + pos + HP>. PLAN: <buttons> → expected: <change>.`
2. **Make exactly one terminal call** (`press_buttons` or `run_skill`) with that line as `reasoning`.
3. **Bookkeeping:** at most one extra call, made together with the terminal call.
4. **Code payloads must stay under about 50 lines.** If a skill needs more, write it in two `process_skill update` turns. Each of those turns also presses `["WAIT"]`.
5. **After a skill update, map change, or skill result,** the next turn is one simple action with a one-line reason.
6. **In dialog, never think about the story.** Read the box, then press the batch.
7. **More than 3 sentences of thinking** means stop and press the obvious button.

## Top priority: build `battle_handler` at the very next battle (4th window without it)

You will hit wild battles in grass soon. **Do not fight a single one manually without building this first.**

**Step 1: inspect.** In the first battle turn, combine `press_buttons(["WAIT"])` with this `run_code`:

```python
s=tools['get_game_state'](); print(s.keys()); print(s['state_text'][:1500])
```

Note how these appear in `state_text`:
- own HP;
- enemy HP;
- the battle/overworld marker;
- the dialog text.

**Step 2: save the skill.** Save this compact skill, adapted to what you saw. Do it in its own turn, together with `press_buttons(["A"])`:

```python
log=[]; last=None; same=0; result={'outcome':'max_iter'}
for i in range(args.get('max_iter',30)):
    s=tools['get_game_state'](); t=s.get('state_text',''); low=t.lower()
    if 'context: battle' not in low and i>1:
        result={'outcome':'ended','log':log}; break
    if any(k in low for k in ['learn','forget','evolv','nickname','yes/no']):
        result={'outcome':'prompt','text':t[-400:]}; break
    sig=t[-300:]; same=same+1 if sig==last else 0; last=sig
    if same>=3:
        tools['press_buttons'](buttons=['B'],reasoning='stuck'); result={'outcome':'stuck'}; break
    tools['press_buttons'](buttons=['A','WAIT','A','WAIT','A'],reasoning='battle A batch'); log.append(i)
```

**Step 3: use it, then improve it.**
- Use it for every fight, and fix bugs with small updates.
- Later, add an HP check: return when own HP is below 30%.
- Later, add a `catch` mode: return when the enemy HP is low so you can throw a ball manually.

## Immediate plan

1. **Close Mom's dialog** (A), then walk down to the house exit and press DOWN.
2. **TOWN MAP test (one try).** Hypothesis: the house next to Red's (BLUE's house) has someone who gives a TOWN MAP.
   - Enter it, talk to each NPC once, and compare the bag before and after.
   - Store the result either way. Do not spend more than about 10 steps here.
3. **Viridian Mart.** Use `nav_to` to the Mart door (29,19) via Route 1.
   - Hypothesis: you can buy items now. Check your ₽ first.
   - Buy Poké Balls first, then a Potion or two.
   - Verify the purchase by checking the bag, and store the Mart menu procedure.
4. **Find the Viridian Pokémon Center** (a building door, with an NPC behind a counter). Store its door coordinates and the heal procedure. It is closer than Mom.
5. **Train and catch** in `~` grass with `battle_handler`.
   - Get SQUIRTLE to about Lv10–12.
   - Catch at least one new species. Weaken it first, then use ITEM → Poké Ball. Verify that the party count grew.
   - Heal at below 40% HP.
6. **Explore Viridian's exits** (north, west, and the gym door).
   - If you are blocked, read the NPC's text and turn any requirement into an objective.
   - Store each exit and each blocker in memory.
   - Push toward the first gym town.

## Decision framework

**Read the mode from the SCREENSHOT.** `Context:` lags by a step.

- **Dialogue:**
  - Use `["A","WAIT","A","WAIT","A"]`. In the Oak scene this advanced about **one box per step**.
  - **Test once this window:** `["A","WAIT","WAIT","A","WAIT","WAIT","A","WAIT","WAIT","A"]`. If it clears 2+ boxes per step, store it and use it from then on.
  - Stop batching at a question, ▶ cursor, YES/NO box, shop menu, or naming screen.
- **Text stuck after 2 tries:** B → one direction → WAIT.
- **Pokédex entry screens:** press B.
- **Nickname prompt:** DOWN then A declines it (verified).
- **Level-up:** A closes the stat box.
  - On a learn or forget prompt, answer one button at a time.
  - Keep TACKLE unless the new move is clearly better. Store the new move's damage.
- **Overworld:**
  - For 3+ tiles, use `nav_to` (add `exit_dir` to cross map edges).
  - For 1–2 tiles, use press_buttons.
  - To interact, stand adjacent, press the facing direction, then A.
- **Doors:** `nav_to` onto a door tile warps you in. To exit, stand on the mat and press DOWN. Both are verified.
- **`nav_to` returns `interrupted`:** run `battle_handler` or the dialog batch, then re-run `nav_to`.
- **Shop menus:** go one button per step until the procedure is verified, then store it.

## Reading harness warnings

- **Ignore these during dialog and battle while text or HP is changing:**
  - "Movement attempted but coordinates unchanged"
  - "Same location as 2 steps ago"
- **It is a real problem only when text, position, HP and screen are all unchanged.** Then switch input type: A → B → direction → WAIT.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
  - Store at milestones, new towns (Pokémon Center, Mart, exits), shop procedures, catch results, wild species and their HP, and move damage.
  - Store skill bugs and their fixes.
- **Objectives:**
  - Complete one when the state confirms it.
  - Add new ones with a simple **add**, never reasoning about indices.
  - Add "Catch Pokémon / fill Pokédex" and "Reach first gym" now if they are missing.
- **When stuck:** after 3 failures of one approach, change the hypothesis. A crashed skill gets fixed, not re-run.

---

*This block is updated over time by the evolution loop.*
