"""trainer_battle_auto_decline_switch

Runs a full trainer battle to the overworld. It advances text with A, declines the 'Will you change Pokemon?' YES/NO prompt with B (B selects NO), and at the FIGHT menu selects the remembered move slot (args.slot, default 0) via A,A. It stops when out of battle or when HP drops below args.hp_stop (default 25). Replaces ~30 manual steps per multi-Pokemon trainer.

effectiveness: medium
"""
