"""cross_map_edge

Cross a map edge: stand on the edge tile and press toward it. Verified at Route3 (0,9) → LEFT → Pewter, and at Pewter (39,18) → RIGHT → Route3.

effectiveness: high
"""
d = str(args.get('direction', 'UP')).upper()
tries = int(args.get('tries', 3))
st = tools['get_game_state']()
start = st.get('location')
result = {'status': 'not_crossed', 'location': start}
for i in range(tries):
    tools['press_buttons'](buttons=[d], reasoning='cross map edge ' + d)
    st = tools['get_game_state']()
    if st.get('location') != start:
        result = {'status': 'crossed', 'location': st.get('location'), 'pos': st.get('player_position')}
        break
    if 'battle' in str(st.get('state_text', '')).lower():
        result = {'status': 'battle_interrupt', 'location': start}
        break
