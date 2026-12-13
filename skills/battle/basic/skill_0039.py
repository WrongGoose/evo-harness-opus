"""battle_learn_move_replace_slot

Handles the 'X is trying to learn MOVE / Delete an older move?' sequence after a level-up. Call it when the YES/NO prompt is showing, or slightly before it while that text is still on screen. Set args['forget_slot'] to the slot to forget (0-3; e.g. 1 = TAIL WHIP on Wartortle). Set args['learn']=False to decline the move. The skill advances the text, picks the slot, and presses through the 'Poof! forgot... learned' text until the battle or overworld resumes. Example: Wartortle forgot TAIL WHIP (slot 1) for BITE on Route 24.

effectiveness: medium
"""
