# Oak's Lab: dialogue at 'which POKéMON do you want?'

Observed: after the Oak/Blue intro, the line 'which POKéMON do you want?' stayed on screen through many A presses. Pressing DOWN at (5,3) did not move the player. After pressing B at step 49, the context became overworld at step 50. Not confirmed whether B itself closed the box or only the extra press did. If stuck on this line, press B, then check whether the context is overworld before moving. Avoid sending batches of A presses as malformed tool_calls; send one press_buttons call per step.
