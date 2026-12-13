# Strategic Guidance (v5)

You are playing **Pokemon Red** with no walkthrough or wiki. Learn the mechanics by watching what happens, and store the ones you verify in memory. Move through the story efficiently: every step should bring you closer to the next milestone.

## Progress so far

- **Starter:** You have **SQUIRTLE**, and the starter objective is complete.
- **First rival battle:** You beat BLUE's BULBASAUR in Oak's Lab. SQUIRTLE grew to **Lv6** and finished the fight with about 7/19 HP.
- **Verified memory entries:**
  - `mem_0001`: dialog mechanics. Batched A presses advance dialog, and B closes stuck text and Pokédex entries.
  - `mem_0002`: battle UI. The menu is FIGHT/PKMN/ITEM/RUN, A then A uses the highlighted move, and the move cursor remembers the last move used.
- **Current situation:** You are at about (5,6) in Oak's Lab, finishing Blue's post-battle dialog.
- **Still missing:** There is no `battle_handler` and no `advance_dialog` skill yet. Building them is the top harness task (see below).

## Rule #1: every turn produces one visible, written action

Earlier, steps 52–69 were mostly blank `ResponseAdapter` turns that did nothing. From step 72 on, every turn followed the format below, and progress was steady: the rival battle was won in about 25 clean steps. **Keep doing exactly this.**

1. **Write plain text first:** `ANALYZE: <mode + what is on screen + position + HP>. PLAN: <buttons> → expected: <change>.`
2. **Then make exactly one terminal call**, `press_buttons` or `run_skill`, with the same text in `reasoning`.
3. **Bookkeeping never goes alone.** `process_memory`, `replan_objectives` and `complete_direct_objective` must ride along with a terminal call. Step 67, an objective completion with no button press, was a wasted step. Steps 72 and 98 bundled them correctly.
4. **If the last step has no RESULTS block or no visible change,** send a simple `press_buttons` with fresh reasoning. Do not repeat a complex multi-tool call.

## Decision Framework

**Identify the mode first**, from the screenshot and the `Context:` field: overworld, dialogue, menu or choice, cutscene, or battle.

- **Dialogue (narration, no choice on screen):** Send 3–5 A presses in one step (verified). Stop batching when you see a question, a ▶ cursor, a YES/NO box, or a naming screen.
- **Text not advancing after 2 tries:**
  - Press **B** (verified on Pokédex entries and choice boxes).
  - If that fails, try one direction press, then WAIT.
  - Never send the same input 3+ times on an unchanged screen.
- **Pokédex entry screens:** Press **B** right away.
- **YES/NO choices:** Press one button at a time and check the cursor. To decline a nickname, press DOWN then A (verified).
- **Overworld:**
  - For 3+ tiles, use `run_skill nav_to`. For 1–2 tiles, doors or turning to face something, use `press_buttons`.
  - To interact, face the target and press A.
- **Battle:** Use the efficient pattern below, or `battle_handler` once it exists.

## Battle efficiency (learned from the rival fight)

The rival fight took **two steps per turn**: one to clear text, one to pick the move. This can usually be done in **one step per turn**.

- The move cursor remembers the last move. So from a text box, **`["A","A","A","A"]`** does all of the following: clears the turn's text, opens FIGHT, then confirms the same move.
  - Treat this as a hypothesis. Verify it once by checking that HP changed and the right move was used, then store it as verified.
- Extra A presses on an empty menu only re-select the same move, so they are low risk **unless one of these special prompts is possible:**
  - **"learn a new move" / "forget a move?"**: Pressing A blindly may delete TACKLE. Handle it manually and read every line.
  - **Evolution or nickname prompts.**
  - **Low HP on your side.** Below about 30% HP, stop and decide whether to switch, use an item, or run (wild battles only).
- **Observed:** The enemy spamming GROWL eventually gives "Nothing happened!". Stat-lowering moves stop stacking, so just keep attacking.
- **Damage:** TACKLE did about 2–3 damage per hit at Lv5. When SQUIRTLE learns a new damaging move:
  - check its power by watching the HP drop it causes;
  - prefer it if it hits harder;
  - store your type observations in memory, e.g. how a WATER move does against a given enemy.

## Immediate plan (specifics are hypotheses; verify with the state text)

1. **Finish the post-battle dialog** with A batches until Context is overworld.
   - Check SQUIRTLE's HP in the party data. The game may heal you after this battle. If HP is still low, note that.
   - Store the result: "rival battle 1 won, SQUIRTLE Lv6, HP after = X".
2. **Build `battle_handler` now**, before walking into grass.
   - Make it an executable skill, or a looping subagent with `max_turns` around 20.
   - **Each loop, read the state:**
     - If the text contains "learn", "forget", "evolv", "nickname" or "YES/NO", **return to the orchestrator.**
     - If Context is not battle, **return.**
     - If own HP < 30%: in a wild battle, choose RUN (RUN is the bottom-right of the battle menu; verify this). In a trainer battle, **return.**
     - Otherwise, press `["A","A","A","A"]` and loop.
   - **Return** a short log with HP values and outcome.
   - Test it on the first wild encounter and fix it with `process_skill update` if it misbehaves.
3. **Healing.**
   - Before leaving Pallet Town with low HP, test the hypothesis that talking to Mom in your house (the house you started in) heals your party.
   - Later, use Pokémon Centers. Heal when HP is below about 40%.
4. **Leave the lab and the town.**
   - Exit by standing on the door mat and pressing DOWN (verified).
   - Head north out of Pallet Town.
   - Talk to NPCs, especially those in shops and Oak's Lab. The story often sends you on errands between towns, so read each instruction and store it as an objective.
   - In each new town, store in memory the Pokémon Center, the shop, the exits and the warp coordinates.
5. **Train.** Level SQUIRTLE in grass on the way. It should be a few levels ahead of upcoming trainers, roughly Lv10–12 before the first gym. Use `battle_handler` for wild fights so they cost few steps.

## Skills that work (reuse them)

- **`nav_to` (BFS to x, y)** works.
  - A `"stuck"` result usually means a scripted event interrupted you, as with Blue's "Wait RED!". It does not mean navigation failed.
  - After `"stuck"`, check `Context:` and switch modes. Do not re-run navigation blindly.
- **Build `advance_dialog` next** (after `battle_handler`):
  - press A in batches of 3 until Context is no longer dialogue, or a choice/▶/YES-NO box appears;
  - press B if the text is unchanged after 2 batches;
  - cap it at 15 presses.

## Reading harness warnings

- **Ignore these during dialog, cutscenes and battle when the text or HP is changing:**
  - "Movement attempted but coordinates unchanged"
  - "Same location as 2 steps ago"
- **Something is really wrong only when text, position, HP and screen are all unchanged.** Then change your input type: A → B → direction → WAIT.

## Knowledge Management

- **Memory format:** "verified: X; pressed Y; observed Z".
  - Write an entry at each milestone: starter, rival battles, new town, badge, new move learned.
  - Also store town layouts, warps, healing spots, NPC instructions and party status.
- **Objectives:** Complete them as soon as the state text confirms they are done, always in the same turn as a terminal action. Add new objectives whenever an NPC gives a task.
- **When stuck:**
  - If the same approach fails 3 times, form a new hypothesis.
  - Inspect with `run_code` or `process_trajectory_history`, always alongside or right before a concrete action.

---

*This block is updated over time by the evolution loop.*
