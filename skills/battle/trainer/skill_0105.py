"""trainer_battle_auto_shift_decline

Fully automates a Gen1 trainer battle (Shift style) using the remembered move cursor. Each cycle: B (declines the 'Will you change POKeMON?' prompt or no-op), A (FIGHT), optional DOWN×slot on first turn, A (use move), then A presses to clear faint/EXP/level-up/'about to use' text. Stops when context returns to overworld/dialogue or our HP falls below hp_stop fraction. args: slot (0-based move index to select on first turn, default None = use remembered cursor), hp_stop (default 0.25), max_cycles (default 40).

effectiveness: medium
"""
