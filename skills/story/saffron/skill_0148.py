"""card_key_gate_open

Silph Co: opens a CARD KEY gate next to the player. args: dir ('UP','DOWN','LEFT','RIGHT'), the direction of the gate tile from the player. The skill faces the gate, presses A, then closes the 'Bingo! CARD KEY' text with B presses. Verified on 9F: gate (3,9) opened from (2,9) facing RIGHT; the row-12 gate opened facing RIGHT. Retry nav_to afterwards. Use it when nav_to returns 'stuck' or 'no path' beside a gate bar.

effectiveness: high
"""
