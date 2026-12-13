"""battle_handler

Spams A batches in battle (FIGHT->first move TACKLE) until battle ends, a prompt appears, own HP < hp_frac (default 0.3), or stuck. args: max_iter, hp_frac.

effectiveness: medium
"""
import re
log=[]; last=None; same=0; result={'outcome':'max_iter'}
for i in range(args.get('max_iter',30)):
    s=tools['get_game_state'](); t=s.get('state_text',''); low=t.lower()
    if 'battle mode' not in low:
        result={'outcome':'ended','log':log}; break
    if any(k in low for k in ['forget','evolv','nickname']):
        result={'outcome':'prompt','text':t[-400:]}; break
    m=re.search(r'YOUR POK.MON ---\s*\n.*?\n\s*HP: (\d+)/(\d+)',t)
    if m and int(m.group(2))>0 and int(m.group(1))/int(m.group(2))<args.get('hp_frac',0.3):
        result={'outcome':'low_hp','hp':m.group(0)}; break
    sig=t[-600:]; same=same+1 if sig==last else 0; last=sig
    if same>=4:
        tools['press_buttons'](buttons=['B'],reasoning='stuck'); result={'outcome':'stuck'}; break
    tools['press_buttons'](buttons=['A','WAIT','A','WAIT','A'],reasoning='battle A batch'); log.append(i)
