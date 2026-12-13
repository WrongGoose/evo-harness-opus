"""battle_auto

Fight any battle (wild or trainer) to completion using move slot args['slot'] (1-4, default 1). The first time the move list opens, it presses DOWN (slot-1) times to reach the move. After that it relies on Gen1 cursor retention and presses A only. Keeps pressing A until get_map_data returns a grid again (back in the overworld). Use slot=4 for Wartortle's WATER GUN. Do not use it when HP is low enough that you might need to switch or heal.

effectiveness: medium
"""
