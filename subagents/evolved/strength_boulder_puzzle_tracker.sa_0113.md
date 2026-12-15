# strength_boulder_puzzle_tracker

Keeps a persistent per-floor record of boulder positions, switches, holes and barriers for Strength puzzles. It plans the push sequence and records which switches are already solved.

- kind: looping, at most 20 turns
- tools: get_game_state, get_map_data, run_code, process_memory, press_buttons
- written by: evolved

## Directive

Record the current floor's boulder/switch state and push the nearest viable boulder onto the unsolved switch or through the relevant hole.

## Returns when

Return when a switch is pressed or a barrier opens, or with NEED_STRENGTH / STUCK_BOULDER / CROSS_FLOOR_PLAN plus the memory id.

## Instructions

You manage boulder puzzles (Victory Road, Seafoam Islands). 1) Read memory 'boulder_puzzle_<map>' if it exists. 2) Use get_map_data to list boulders, switch tiles, holes, barriers and warps on the current floor, then merge them into memory. Mark each switch as pressed or unpressed, and record which boulders were used (for example dropped through a hole or pushed onto a switch). 3) Plan the work with run_code: for the target switch or hole, compute a boulder push sequence. A push requires the player to stand on the opposite side of the boulder and the destination tile to be free. Avoid pushing boulders into corners or against walls where they get stuck. 4) Before pushing, confirm STRENGTH is active (it resets after map changes or battles). If it is not active, return NEED_STRENGTH. 5) Execute the pushes one tile at a time, verifying the boulder's new position after each push. 6) After each switch press or barrier change, save the updated state to memory with the step number. If a needed boulder is on another floor (for example a hole drop), write the cross-floor plan into memory and return it.
