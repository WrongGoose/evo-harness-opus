"""pokecenter_heal_from_door

Heal from the Pokecenter door. Walk up to (3,3), press UP+A at the nurse, A through the text with HEAL selected, then walk down to (3,7) and press DOWN to exit.

effectiveness: medium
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
