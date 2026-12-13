"""cross_map_edge

Crosses a map edge. Not used recently, because nav_to/nav_to_robust with exit_dir now covers this (verified: Route1 (10,35) + DOWN leads to Pallet Town (10,0)).

effectiveness: medium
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
