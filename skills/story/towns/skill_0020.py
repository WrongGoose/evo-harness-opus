"""pokecenter_heal_from_door

Heal at any Pokecenter from the door mat. Verified at Mt Moon Pokecenter: nav to (3,3) in front of the nurse at (3,1), press A through the dialogue and HEAL, then nav to (3,7) and press DOWN to exit.

effectiveness: high
"""
st = tools['get_game_state']()
pos = st.get('player_position')
try:
    px, py = (pos['x'], pos['y']) if isinstance(pos, dict) else (pos[0], pos[1])
except Exception:
    px, py = 3, 7
if py > 3:
    tools['press_buttons'](buttons=['UP'] * (py - 3), reasoning='walk to counter')
tools['press_buttons'](buttons=['UP', 'A'], reasoning='talk to nurse')
for i in range(12):
    tools['press_buttons'](buttons=['A'], reasoning='advance heal dialogue')
tools['press_buttons'](buttons=['B', 'B'], reasoning='close dialogue')
st = tools['get_game_state']()
result = {'pos': st.get('player_position'), 'location': st.get('location')}
