"""overworld_use_cut_on_tree

Use CUT on an adjacent tree. The manual menu sequence worked on Route2 at (12,68). Note that the start-menu cursor remembers its last position, so confirm the cursor is on POKEMON (or use overworld_use_field_move_menu) before pressing A.

effectiveness: medium
"""
import re
name = str(args.get('name','PARAS')).upper()
st = tools['get_game_state']()
txt = str(st.get('state_text',''))
slot = args.get('slot')
if slot is None:
    names = re.findall(r'^\s*(?:\d+[.)]\s*)?([A-Z][A-Z\.\'\-]{2,})\s*\(?L?v?\.?\s*\d+', txt.upper(), re.M)
    seen = []
    for n in names:
        if n not in seen: seen.append(n)
    slot = seen.index(name) if name in seen else 2
slot = int(slot)
tools['press_buttons'](buttons=['START'], reasoning='open start menu')
found = False
for _ in range(8):
    t = str(tools['get_game_state']().get('state_text',''))
    if re.search(r'[\u25b6>\u25ba]\s*POK[\u00c9\u00e9E]MON', t, re.I):
        found = True; break
    tools['press_buttons'](buttons=['DOWN'], reasoning='seek POKEMON in start menu')
if not found:
    tools['press_buttons'](buttons=['B','START','DOWN'], reasoning='fallback: reopen menu, assume POKEDEX then POKEMON')
tools['press_buttons'](buttons=['A'], reasoning='open party')
for _ in range(slot):
    tools['press_buttons'](buttons=['DOWN'], reasoning='move to CUT user')
tools['press_buttons'](buttons=['A'], reasoning='open mon submenu')
t = str(tools['get_game_state']().get('state_text','')).upper()
if 'STATS' in t and 'CUT' not in t:
    result = {'ok': False, 'msg': 'submenu has no CUT; wrong slot', 'slot': slot}
else:
    tools['press_buttons'](buttons=['A'], reasoning='select CUT')
    tools['press_buttons'](buttons=['A','B'], reasoning='clear cut dialog')
    s = tools['get_game_state']()
    result = {'ok': True, 'slot': slot, 'pos': s['player_position'], 'context': s.get('state_text','')[:120]}
