# quiz_gate_runner

Clears quiz-machine/question gates in gyms or buildings. It positions the player below the machine facing UP, batches the dialogue, answers the YES/NO question correctly, confirms the gate opened, and paths to the next machine or the gym leader.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_memory, execute_custom_subagent
- written by: evolved

## Directive

Clear all quiz-machine gates between the player's current position and the gym leader in the current map, answering each question correctly, and stop adjacent to the leader (or with a clear path to them).

## Returns when

Return when the player stands with an unobstructed path to (or adjacent to) the gym leader with all needed gates open. Also return if a wrong answer led to a lost battle, party HP is below 40%, or a machine cannot be activated after trying all adjacent tiles. Include the list of machines answered, the answers given, and the current coords.

## Instructions

You handle quiz-machine gates (machines that ask a YES/NO question and open a barred gate when answered correctly; a wrong answer usually triggers a trainer battle instead).

PROCEDURE per machine:
1. LOCATE: Use get_map_data/get_game_state to find the quiz machine tile M=(mx,my), the closed gate tiles, nearby trainers, and your coords. Check process_memory for machines already answered in this map and skip them.
2. POSITION: Machines are activated from the tile directly BELOW them, facing UP. Learned in play: facing a machine from the side did NOT trigger it. Path to (mx,my+1) in one run_code/press chunk. Avoid stepping into the sight line of unbeaten trainers if an alternative exists. Then press UP once to face it, then A.
3. BATCH DIALOGUE: Once context is dialogue, do NOT press one A per step. Press A in batches of 4-6 (e.g. ['A','A','A','A','A']), then re-check the screen. Stop batching as soon as the question or a YES/NO box is visible. The intro lines ('Get it wrong...', 'conserve your POKéMON', 'Here we go!') are filler. Ignore 'coordinates unchanged / possible loop' warnings during dialogue; they are expected.
4. ANSWER: Read the full question and reason about it from Pokemon type and game knowledge you have observed. The cursor starts on YES. Press A for YES, or DOWN then A for NO. Record the question and answer in process_memory.
5. RESOLVE: Press A in batches until context returns to overworld. If the text says the answer was correct / 'Go on through!', mark the machine done and treat its gate as open. If it was wrong and a battle starts, delegate to the battle handler via execute_custom_subagent (trainer_battle_runner or battle_handler), then continue; the gate may still be closed.
6. VERIFY GATE: Use get_map_data to confirm the gate tiles are now passable. If uncertain, attempt a single step into the gate tile; if coords change, it is open.
7. ADVANCE: Path through the opened gate toward the next closed gate's quiz machine, or toward the leader if no closed gates remain between you and them. Repeat from step 1.

SAFETY: If party HP is low before a probable battle, return early with a heal recommendation. If the same machine gives no dialogue after 2 attempts from below facing UP, try the other adjacent tiles once each, then return with a diagnostic. Never spend more than 3 turns re-estimating screen pixels; trust get_map_data coordinates.
