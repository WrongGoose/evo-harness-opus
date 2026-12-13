"""wild_battle_until_overworld

Executable battle loop; use this instead of the non-runnable 'battle_handler' memory entry. Presses A batches (FIGHT -> first move) until get_map_data returns a grid again, i.e. back in the overworld. Stops early and returns if the state text shows a learn-move/forget, nickname or switch prompt, so the agent can decide. Arg max_iters (default 40).

effectiveness: medium
"""
max_iters=int(args.get('max_iters',40))
result=None
seen_battle=False
for i in range(max_iters):
    md=tools['get_map_data']()
    in_battle=(not isinstance(md,dict)) or ('grid' not in md) or (not md.get('grid'))
    st=tools['get_game_state']()
    txt=str(st.get('state_text','')).lower()
    if in_battle:
        seen_battle=True
    if (not in_battle) and (seen_battle or i>0) and 'battle' not in txt:
        result={'status':'overworld','location':st.get('location'),'pos':st.get('player_position'),'iters':i}
        break
    if ('forget' in txt) or ('nickname' in txt) or ('use next' in txt) or ('delete' in txt):
        result={'status':'prompt','text':txt[:300]}
        break
    tools['press_buttons'](buttons=['A','A','A'],reasoning='battle loop: FIGHT first move / advance text')
if result is None:
    st=tools['get_game_state']()
    result={'status':'max_iters','text':str(st.get('state_text',''))[:300]}
