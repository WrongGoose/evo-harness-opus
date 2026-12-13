"""dialogue_until_free

Optional arg max_presses (default 60). Presses A repeatedly until the game context is no longer dialogue, so control is back in the overworld. Use it after the first A that starts a long NPC speech or cutscene. Stops if a battle starts. Returns the number of presses and the final context.

effectiveness: medium
"""
import re
def _ctx(st):
    for k in ('context','game_context','mode'):
        v = st.get(k)
        if isinstance(v, str) and v:
            return v.lower()
    t = str(st.get('state_text','')).lower()
    m = re.search(r'context[^a-z]*([a-z_]+)', t)
    if m:
        return m.group(1)
    if 'battle' in t:
        return 'battle'
    if 'dialog' in t:
        return 'dialogue'
    return 'overworld'
maxp = int(args.get('max_presses', 60))
st = tools['get_game_state']()
c = _ctx(st)
n = 0
while n < maxp and 'dialog' in c:
    tools['press_buttons'](buttons=['A'], reasoning='advance dialogue')
    n += 1
    st = tools['get_game_state']()
    c = _ctx(st)
    if 'battle' in c:
        break
result = {'presses': n, 'context': c, 'pos': st.get('player_position'), 'location': st.get('location')}
