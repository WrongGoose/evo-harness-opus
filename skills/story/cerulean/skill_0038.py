"""nugget_bridge_gauntlet

Route 24 Nugget Bridge: from the bridge south end (Route24 ~(10,35)) walk UP one tile at a time. Each trainer on x=10 triggers a battle; the skill A-spams dialogue, fights with move slot args['slot'] (default 4), and declines switches with B. Continues until y <= args['stop_y'] (default 15, past the 5 trainers and Rocket) or HP falls below 30%. After the final trainer the Rocket gives a Nugget and asks you to join Team Rocket; answer NO (B), which triggers the Rocket battle. Heal at the Cerulean Pokecenter first.

effectiveness: medium
"""
