# verified: Route13->Route12->Lavender

verified step 5653: Route12 gate (10,21) north via BFS; gate1F (4,7) UP x8 exits Route12 north (10,15); nav_to (9,0)+UP -> Lavender (9,17). Route14 (19,10)+RIGHT -> Route13 (1,10); (19,12) fenced. Fuchsia (39,17)+RIGHT -> Route15 (0,9). Route20 west of x=62 is a pocket; skip Seafoam. Lesson: when nav_to fails, run BFS route finder immediately and don't hand-trace.
