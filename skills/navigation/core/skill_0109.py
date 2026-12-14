"""nav2

Alias of the 'nav' skill. The agent repeatedly guesses 'nav2' when 'nav' fails, so this exists to avoid wasted steps. Accepts {x,y} or {edge,ymin,ymax,xmin,xmax}. It runs a simplified BFS walker and stops on battle, dialogue or map change.

effectiveness: medium
"""
