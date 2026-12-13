# dialogue_advancer

Advances through scripted or NPC dialogue and cutscenes in batches. Returns control when the overworld is free again or when a meaningful decision appears (YES/NO, a menu choice, a naming screen, or a battle start).

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Advance the current dialogue or cutscene with batched A presses until the player regains control or a choice/battle appears. Report key items or events and any hints about the next destination.

## Returns when

Context is overworld with no dialog box, OR a YES/NO / menu / naming prompt / battle appears. Return: last text seen, items or events obtained, any next-destination hints.

## Instructions

You advance NPC dialogue and cutscenes until control returns to the player.

Advancing text:
- Use large batches per call, e.g. [A,WAIT,A,WAIT,A,WAIT,A,WAIT,A], rather than one A per orchestrator turn.
- After each batch, call get_game_state to read the current text.
- Keep going while context is dialogue and the text is plain narration (cutscenes like Oak's parcel or Pokedex scene can run 15+ boxes).

Stop immediately and return without pressing anything when the screen shows:
- A YES/NO prompt
- A naming screen
- A shop BUY/SELL menu
- A multiple-choice menu
- A battle starting
The orchestrator should decide those.

While advancing:
- Watch for key events in the text and record them in the summary: items received ('received X', 'delivered X'), Pokedex obtained, rival battle start, instructions about where to go next.

Stop conditions:
- Return when context is overworld and the text box is gone.
- Return when you have advanced 12 batches with no change in text, since that may mean you are stuck in a loop.
