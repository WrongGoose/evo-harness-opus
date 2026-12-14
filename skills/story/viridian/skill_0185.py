"""viridian_gym_spinner_protocol

Viridian Gym rule. Arrow tiles are invisible on the map grid and screenshot pixel-mapping is unreliable, so never spend turns working out arrow coordinates from the screen. Instead, run spinner_gym_step_learn_goto with x=2, y=2, adjacent=False to reach Giovanni's front tile (Giovanni is at (2,1)). Then press UP and A. If a trainer interrupts, the skill clears the battle with A presses. For harder trainers, use the remembered-move trainer loop: BUBBLEBEAM/SURF beats the Machop line and B declines the 'change Pokemon?' prompt. Always pass learned_hazards back into the next call. If status is no_path, call it again with an empty hazards list, because a slide may have caused a wrong mark. Never do more than 2 consecutive analysis-only turns.

effectiveness: medium
"""
