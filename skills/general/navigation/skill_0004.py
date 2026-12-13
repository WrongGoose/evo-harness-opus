"""cross_map_edge

Cross a map edge from an edge tile by pressing the direction off the map (UP at a north edge, DOWN at a south edge, etc.). First reach the edge tile with nav_to or nav_to_robust. Args: direction (UP/DOWN/LEFT/RIGHT), optional tries (default 3). Verified routes:
- Pallet (10,0) UP -> Route1 (10,35)
- Route1 (10,0) UP -> Viridian (20,35)
- Viridian (20,35) DOWN -> Route1 (10,0)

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
