# Strategic Guidance (v8)

You are playing **Pokemon Red** with no walkthrough. Learn mechanics by watching what happens, and store the ones you verify in memory. Every step should move you toward the next milestone.

## Progress so far

- **Starter:** SQUIRTLE, **Lv7, about 13/23 HP**. Moves include TACKLE and TAIL WHIP.
- **Done:**
  - Rival battle 1 won.
  - OAK's PARCEL fetched from the Viridian Mart.
  - **Parcel delivered to OAK** at step 167, and that objective was completed.
- **Current situation:** In Oak's Lab at (5,3), facing OAK, in the middle of the **Pokédex scene**.
  - BLUE is present.
  - The last text was "On the desk there is my invention…".
  - Expect to receive a POKéDEX, and possibly other items.
  - BLUE may also challenge you.
- **Verified memories:**
  - `mem_0001`: dialog. Batched A advances text, and B closes stuck boxes.
  - `mem_0002`: battle UI. FIGHT/PKMN/ITEM/RUN, and the cursor remembers the last move.
  - `route_pallet_viridian`: Pallet (10,0) → UP → Route 1 (10,35) → (10,0) → UP → Viridian (20,35). The Mart door is at (29,19). Oak's Lab door is at (12,11) in Pallet.
  - `battle_batch_A`: from an enemy-move text box, [A,A,A] cleared the text and used TACKLE.
- **Route 1 wild Pokémon:** RATTATA Lv3, 15 HP. It takes about 3 TACKLEs to faint. Each fight costs SQUIRTLE about 5–6 HP.

## What worked last window (keep doing it)

- **`nav_to` is FIXED** (step 153) and is reliable now:
  - It guards against a missing grid.
  - It supports jumping DOWN over `↓` ledges.
  - It takes an `exit_dir` argument.
  - Verified: Route 1 (11,24) → (10,35) in one call. Pallet → Oak's Lab door in one call. Lab entrance → (5,3) in one call.
  - **Store this in memory** if you haven't: "verified: nav_to fixed; KeyError 'grid' was battle interrupt; ledges ↓ passable downward."
- **Talking to an NPC:** nav_to the adjacent tile, then press the facing direction, then A. This worked for OAK.
- **Long dialog:** steady A batches with no deliberation. Reasoning was one line per step, which is ideal.

## Rule #1: every turn produces one visible, written action (still failing)

Blank `ResponseAdapter` turns happened in **8 of the last 50 steps**: 142, 144, 154, 155, 156, 172, 173, and 152 had no terminal action. The triggers:

- **Mid-battle:** right after a FIGHT-menu press.
- **Right after writing a large `process_skill update`:** three blank turns in a row.
- **During long dialog** when you start predicting the story.

**Every turn:**

1. **Write one short line:** `ANALYZE: <mode + screen text + pos + HP>. PLAN: <buttons> → expected: <change>.`
2. **Make exactly one terminal call** (`press_buttons` or `run_skill`) with that line as `reasoning`.
3. **Bookkeeping:** at most one extra call, always together with the terminal call.
   - **Code payloads:** keep them compact, under about 60 lines.
   - **If you are writing code,** pair it with a trivial `press_buttons(["WAIT"])` so the turn still counts.
4. **After a skill update, map change, or skill result,** the next turn is one simple action. Do not plan routes in prose. `nav_to` does the BFS for you, so just call it.
5. **In battle or dialog, do not predict what comes next.** Read the on-screen text and press the batch.
6. **More than 3 sentences of thinking** means stop and press the obvious button.

## Top priority: build `battle_handler` now (3rd window running without it)

The last wild fight took 11 steps (140–150) for one RATTATA. The handler must make a whole wild fight **one** `run_skill`.

**Step 1: inspect.** At the next battle, or BLUE's battle if one comes, attach this `run_code` to a button press:

```python
s = tools['get_game_state']()
print(s.keys())
print(s['state_text'][:1500])
```

This shows how the following appear in `state_text`:
- own HP;
- enemy HP;
- the dialog text;
- the `Context:` line.

**Step 2: save the skill.** Keep the code compact:

```python
import re
log=[]; last=None; same=0
for i in range(args.get('max_iter',30)):
    s=tools['get_game_state'](); t=s.get('state_text','')
    low=t.lower()
    if 'context: battle' not in low and i>0:
        result={'outcome':'ended','log':log}; break
    if any(k in low for k in ['learn','forget','evolv','nickname','delete','yes/no']):
        result={'outcome':'prompt','text':t[-400:],'log':log}; break
    sig=(s.get('player_position'), t[-300:])
    same = same+1 if sig==last else 0; last=sig
    if same>=3:
        tools['press_buttons'](buttons=['B'],reasoning='stuck')
        result={'outcome':'stuck','log':log}; break
    tools['press_buttons'](buttons=['A','WAIT','A','WAIT','A'],reasoning='battle A batch')
    log.append(i)
else:
    result={'outcome':'max_iter','log':log}
```

- **Adapt the end check** to whatever field actually marks battle versus overworld. Note that `Context:` can lag by a step.
- **Add an HP check** once you know the HP format:
  - Return if own HP is below 30% in a trainer fight.
  - In a wild fight, try RUN. The hypothesis is DOWN, RIGHT, A from the main menu; verify it once by hand first.

**Step 3: use and fix it.** Use it on every encounter. If it misbehaves, fix it with `process_skill update`. Do not fall back to manual 10-step fights.

## Immediate plan

1. **Finish the Pokédex scene** with A batches.
   - Watch for a BLUE battle. If one starts, play it carefully: TACKLE, and check HP every turn. Store the result.
   - When control returns, **check the bag/state text** to confirm POKéDEX and any other items. Store "verified: received X from Oak".
   - Add the new task Oak gives as an objective.
2. **Heal before more grass.** HP is about 13/23. Test these in order:
   1. **Hypothesis:** talking to OAK again gives something more. One try only, and compare the bag before and after.
   2. **Hypothesis:** your home in Pallet heals you if you talk to the person inside. Test it once, and compare HP before and after.
   3. Find Viridian's **Pokémon Center**. Look for a building door in Viridian and enter it, then talk to the counter NPC. Store the coordinates and the healing procedure.
3. **Visit other Pallet houses briefly.** Talk to NPCs, and check whether any of them gives an item. Check the bag after each talk.
4. **Viridian Mart.** Hypothesis: you can buy now that the parcel is delivered. Buy Poké Balls and a few Potions with your ₽. Verify by checking the bag.
5. **Train and catch.**
   - Train SQUIRTLE to about Lv10–12 in `~` grass using `battle_handler`.
   - Catch a second Pokémon: weaken it to low HP, then ITEM → Poké Ball. Verify that the party grew.
6. **Explore Viridian's other exits** to find the way to the first gym. Store each exit and blocker in memory.
   - If an NPC blocks a path, read the dialog. It usually hints at a requirement; add that requirement as an objective.

## Decision framework

**Read the mode from the SCREENSHOT, not `Context:`.** It lags.

- **Dialogue:**
  - `["A","WAIT","A","WAIT","A"]` per step. This advanced about one box per step in Oak's scene.
  - **Test once:** a longer `["A","WAIT","WAIT","A","WAIT","WAIT","A","WAIT","WAIT","A"]`. If it advances more boxes per step, store it and use it.
  - Stop batching at a question, ▶ cursor, YES/NO box, or naming screen.
- **Text stuck after 2 tries:** B → one direction → WAIT. Never press the same input 3× on an unchanged screen.
- **Pokédex entry screens:** press B.
- **Nickname prompt:** DOWN then A declines it (verified).
- **Level-up stat box:** a single A closes it.
  - On a "learn" or "forget" prompt, read it and answer one button at a time.
  - Keep TACKLE unless the new move is clearly better.
  - Measure the new move's damage and store it.
- **Overworld:**
  - For 3+ tiles use `nav_to`, adding `exit_dir` to cross map edges. For 1–2 tiles use press_buttons.
  - To interact with an NPC or object, stand adjacent, press the facing direction, then A.
- **Doors:**
  - `nav_to` onto a door tile warps you in (verified).
  - To exit a building, stand on the mat and press DOWN (verified).
- **If `nav_to` returns `interrupted`:** a battle or dialog started. Run `battle_handler` or the dialog batch, then re-run `nav_to`.

## Reading harness warnings

- **Ignore these during dialog and battle while text or HP is changing:**
  - "Movement attempted but coordinates unchanged"
  - "Same location as 2 steps ago"
- **It is a real problem only when text, position, HP and screen are all unchanged.** Then change input type: A → B → direction → WAIT.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
  - Store at every milestone (the Pokédex is next), at every new town (Pokémon Center, Mart, exits), for healing methods, wild species and their HP, catch results, and move damage.
  - Store skill bugs and their fixes.
- **Objectives:**
  - Complete one when the state confirms it.
  - Add new ones when an NPC gives a task, and do simple **add** only.
  - Never reason about indices. If an edit fails, ignore it.
- **When stuck:** if an approach fails 3 times, change the hypothesis. A crashed skill gets fixed, not re-run.

---

*This block is updated over time by the evolution loop.*
