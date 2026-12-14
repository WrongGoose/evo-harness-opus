"""cinnabar_gym_quiz_answer

Answers one Cinnabar Gym quiz machine in a single call. Stand adjacent to the machine (normally BELOW it, args face='UP'). The skill presses face+A to open the quiz, then presses A until the YES/NO prompt appears (detected via state_text, with a press cap as fallback). It selects args answer ('YES' or 'NO'; NO = DOWN,A), then presses A until the dialog closes. Pass answer='auto' to choose from the question text. Known answers: Caterpie evolves to Metapod?=YES; 9 certified badges?=NO; Poliwag evolves 3 times?=NO; Thunder moves effective vs Ground?=NO; same kind and level not identical?=YES; TM28 is Tombstony?=NO (it is DIG). A correct answer opens the next gate; a wrong answer starts a trainer battle.

effectiveness: medium
"""
