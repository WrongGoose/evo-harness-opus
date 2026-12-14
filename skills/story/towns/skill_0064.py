"""heal_and_restock_cerulean

Recovery routine for poisoned or low HP near Route 9 or Cerulean, as done in steps 2657-2678. Go to the Cerulean Pokecenter door at (19,17), heal with UP×4 then A repeatedly, and exit with B then DOWN. Then go to the Mart door at (25,25), use the counter at (2,5), and BUY POTION (one DOWN from POKé BALL), UP to raise quantity, then A×3. Note: the route back to Route 9 from the Mart side needs the CUT tree at (19,28); use plan_path_through_cut_trees with edge='E'.

effectiveness: medium
"""
