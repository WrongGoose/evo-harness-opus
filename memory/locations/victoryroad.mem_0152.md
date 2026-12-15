# VR1F: STOP solver/hand-trace loop - act physically (steps 8458-8517)

DUPLICATE of mem_0150 (STOP solver loop). Rule: on VR1F, after at most ONE code check, take a physical action (press_buttons). Steps 8555-8600 again wasted about 35 steps on grid row tracing and solver reruns at a single position. The grid model is unreliable here: it reported NO PATH for routes the player physically walked.
