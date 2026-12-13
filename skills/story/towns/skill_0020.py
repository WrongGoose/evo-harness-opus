"""pokecenter_heal_from_door

Heal from the Pokecenter door. Use this instead of pressing A manually about 8 times; the manual route cost about 10 steps at the Mt Moon center. The nurse stands at (3,3) facing UP in the Mt Moon / Route 4 center.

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
