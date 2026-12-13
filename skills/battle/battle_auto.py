"""battle_auto

Auto-fight battle with A batches (uses first move). Returns outcome ended/prompt/stuck/max_iter.

effectiveness: medium
"""
log=[]; last=None; same=0; result={'outcome':'max_iter'}
for i in range(args.get('max_iter',30)):
    s=tools['get_game_state'](); t=s.get('state_text',''); low=t.lower()
    if 'game state: battle' not in low and 'context: battle' not in low and i>1:
        result={'outcome':'ended','log':log}; break
    if any(k in low for k in ['learn','forget','evolv','nickname','yes/no']):
        result={'outcome':'prompt','text':t[-400:]}; break
    sig=t[-300:]; same=same+1 if sig==last else 0; last=sig
    if same>=3:
        tools['press_buttons'](buttons=['B'],reasoning='stuck'); result={'outcome':'stuck'}; break
    tools['press_buttons'](buttons=['A','WAIT','A','WAIT','A'],reasoning='battle A batch'); log.append(i)
