# Strategic Guidance (v6)

You are playing **Pokemon Red** with no walkthrough. Learn mechanics by watching what happens, and store the ones you verify in memory. Every step should move you toward the next milestone.

## Progress so far

- **Starter:** SQUIRTLE. Now **Lv6, 21/21 HP**.
- **Rival battle 1:** Won against BLUE's BULBASAUR in Oak's Lab.
  - Verified: the game fully healed SQUIRTLE after this battle. HP went from 9/21 to 21/21 during the post-battle dialog.
- **Route so far:** Oak's Lab → Pallet Town → north exit (10,0) → Route 1 (entered at (10,35)) → north edge (10,0) → Viridian City (arrived at (20,35)).
- **Viridian Mart:** The door is at (29,19). Walking in with `nav_to` triggered the clerk's parcel event. **You now hold OAK's PARCEL.**
- **Current situation:** You are in Viridian Mart at (2,5), closing the clerk's "Say hi to PROF.OAK" box.
- **Verified memories:**
  - `mem_0001`: dialog. A batches advance text, and B closes stuck boxes and Pokédex entries.
  - `mem_0002`: battle UI. FIGHT/PKMN/ITEM/RUN, then A, A uses the highlighted move. The cursor remembers the last move.
- **Not yet stored in memory:** the Route 1 and Viridian facts above, and the auto-heal after the rival battle. Store them this turn, riding along with a button press.
- **Still missing:** `battle_handler`. It is needed before any serious grass walking or training.

## Rule #1: every turn produces one visible, written action

Blank `ResponseAdapter` turns are still happening, and each one is a wasted step. In the last 50 steps they were steps 101, 108, 110, 111, 115, 116, 122 and 123, which is 8 of 50. They cluster in three situations:

- right after a map change or a skill result;
- when you try several tool calls at once;
- when you deliberate at length over the `replan_objectives` index rules (steps 122–123).

**Every turn, do exactly this:**

1. **Write plain text first, short:** `ANALYZE: <mode + screen + position + HP>. PLAN: <buttons> → expected: <change>.`
2. **Make exactly one terminal call**, `press_buttons` or `run_skill`, with that text as `reasoning`.
3. **Keep bookkeeping light and attached.** At most one bookkeeping call (`process_memory`, `replan_objectives` or `complete_direct_objective`) per turn, always together with a terminal call. Never deliberate about objective indices.
   - If unsure, **add** new objectives with a simple id and description and do not reorder.
   - If an edit fails, ignore it and keep playing.
4. **After a map change or skill result,** your next turn is a single simple `press_buttons` or `run_skill`. Do not plan the whole next town in that turn.
5. **If the last step had no RESULTS block or no visible change,** send a simple `press_buttons` with fresh reasoning.

## Decision framework

**Identify the mode from the SCREENSHOT first.** The `Context:` field lags. In Viridian Mart it said "overworld" while a dialog box was on screen. If a text box is visible, you are in dialogue, whatever Context says.

- **Dialogue (narration, no choice on screen):**
  - Send 3–5 A presses in one step.
  - Stop batching at a question, a ▶ cursor, a YES/NO box or a naming screen.
- **Text not advancing after 2 tries:**
  - Press B.
  - Then try one direction press.
  - Then WAIT.
  - Never send the same input 3 times on an unchanged screen.
- **Pokédex entry screens:** Press B.
- **YES/NO and nickname prompts:**
  - Press one button at a time.
  - To decline a nickname, press DOWN then A (verified).
- **Overworld:**
  - For 3+ tiles, use `nav_to`. For 1–2 tiles, use `press_buttons`.
  - To interact, face the target and press A.
- **Doors:** `nav_to` onto a door tile warps you directly (verified: Viridian Mart). To exit a building, stand on the mat and press DOWN (verified).
- **Map edges:** `nav_to` stops ON the edge tile, so you must press the direction once more to cross (verified at Pallet north and Route 1 north).
  - Do it in your very next turn as a one-button press.
  - Better: update `nav_to` with an optional `exit_dir` arg that presses that direction after arriving.

## Battle efficiency

The rival fight took 2 steps per turn, about 25 steps in total. Wild fights must be cheaper.

- **Hypothesis to test on the first wild battle:** from a text box, `["A","A","A","A"]` clears the text, opens FIGHT and re-uses the last move, all in one step.
  - Check it worked: the enemy HP dropped and the right move was used.
  - Then store it as verified.
- **Never blind-mash during these:**
  - "learn a new move" or "forget" prompts (blind A could delete a move);
  - evolution prompts;
  - nickname prompts;
  - your own HP below about 30%.
- **Observed:** Stat-drop moves like GROWL stop working after several uses ("Nothing happened!"). Keep attacking.
- **Damage:** TACKLE did about 2–3 damage per hit at Lv5. When SQUIRTLE learns a new move, measure its damage and prefer the stronger one. Store type observations in memory.

## Immediate plan (verify each step in the state text)

1. **Close the Mart dialog.** Press B or A until no box remains on the screenshot. Then exit the Mart (mat, then DOWN).
   - Store memory: Viridian Mart door (29,19), parcel event done, Route 1 entry and exit coordinates.
2. **Deliver the parcel.**
   - Go south through Viridian City to Route 1, then down to Pallet Town. Remember to press the direction at each map edge.
   - Enter Oak's Lab and talk to PROF. OAK (face him, then A).
   - **Hypothesis:** he takes the parcel and gives you something new. Check the bag and the dialog, and store what happens as a new objective.
3. **Build `battle_handler`.** Do it during the walk back or right after, as an executable skill.
   - **Loop up to about 20 times.** Each loop, read `get_game_state()`:
     - **Return** if the text contains "learn", "forget", "evolv", "nickname" or "YES/NO", or if the battle has ended.
     - **If own HP is below 30%:** in a wild battle, try RUN (expected bottom-right of the menu; verify). In a trainer battle, return.
     - **Otherwise,** press `["A","A","A","A"]` and loop.
   - **Return** a log of HP values and the outcome.
   - Test it on the first wild encounter. Fix it with `process_skill update` if needed.
   - Note: no wild battle happened on Route 1 while using `nav_to`, so encounters may be rare on the path. To train, walk back and forth in `~` grass deliberately.
4. **After Oak:**
   - Talk to NPCs and the Mart in Viridian. You may be able to buy items now (hypothesis: Poké Balls and potions). Spend money (₽175+) on a few Poké Balls and Potions if available.
   - Find Viridian's Pokémon Center and store its coordinates. Heal there when HP is below about 40%.
5. **Progress north.** Explore Viridian's other exits, then the next route and town. Train SQUIRTLE to about Lv10–12 before the first gym.
   - Consider catching a second Pokémon for a backup.

## Skills

- **`nav_to` (BFS to x, y):** Reliable. It walks into door warps directly.
  - A `"stuck"` result usually means a scripted event or battle interrupted it. Check the screenshot and switch modes rather than re-running.
- **Next to build:**
  - `battle_handler` (top priority);
  - an `exit_dir` option for `nav_to`;
  - `advance_dialog`: A in batches of 3 until no text box appears, B if unchanged after 2 batches, capped at 15 presses.

## Reading harness warnings

- **Ignore these during dialog, battle and cutscenes while text or HP is changing:**
  - "Movement attempted but coordinates unchanged"
  - "Same location as 2 steps ago"
- **Something is really wrong only when text, position, HP and screen are all unchanged.** Then change input type: A → B → direction → WAIT.

## Knowledge management

- **Memory format:** "verified: X; pressed Y; observed Z".
  - Write an entry at every milestone and every new town: Pokémon Center, Mart, exits and warp coordinates.
  - Also store NPC instructions and party status.
  - One `process_memory` call per turn, attached to a terminal action.
- **Objectives:**
  - Complete an objective when the state confirms it.
  - Add new ones whenever an NPC gives a task, using simple adds only.
- **When stuck:** If an approach fails 3 times, form a new hypothesis. Inspect with `run_code` only alongside a concrete action.

---

*This block is updated over time by the evolution loop.*
