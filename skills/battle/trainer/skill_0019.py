"""trainer_decline_switch_prompt

Use when a trainer is about to send out its next Pokemon. Advances the 'X is about to use Y' text, answers NO to 'Will RED change POKéMON?' (DOWN, A), then advances the send-out text until the battle menu appears. Check lead HP afterwards and run battle_use_potion if it is low.

effectiveness: medium
"""
