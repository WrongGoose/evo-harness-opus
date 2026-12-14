"""pokemon_mansion_switch_strategy

Pokemon Mansion gates (the round post tiles) toggle globally when any statue switch is pressed. Observed gate cells on 1F: (14,3), (15,3), (16,7), (17,7), (24,13), (25,13), (20,17). Pressing a switch flips the whole set: closed gates open and open gates close. Workflow: 1) Call nav_to_dynamic_gates_flee_press with face='UP' and press_a=True, standing on the tile below the switch (for example the 3F switch at (10,5) means standing at (10,6)). 2) After every toggle, pass the previous run's 'blocked' list into the next call only for gates that are still visually closed. The skill relearns closed gates automatically when it gets stuck. 3) The 1F stairs at (5,10) lead to 2F, and the 2F stairs at (7,10) lead to 3F. 4) Do not spend turns on analysis-only tool calls; if one replan fails, toggle a switch and retry.

effectiveness: medium
"""
