"""trainer_battle_auto_decline_switch_hp_stop

Run a multi-Pokemon trainer battle automatically. It advances text, answers the 'Will <player> change POKeMON?' YES/NO prompt with NO (DOWN,A), and attacks with the remembered move (A,A at the FIGHT menu). It stops and returns control when the player's HP fraction drops below args.hp_stop (default 0.35), so the agent can heal with an item. It also stops when the battle ends.

effectiveness: medium
"""
