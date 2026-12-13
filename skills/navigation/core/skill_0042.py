"""route_walk_with_trainer_interrupts

Walks to (args['x'], args['y']) on the current map. It replans a BFS path over get_map_data() grid each chunk and walks up to args['chunk'] steps at a time (default 6). When the position stops changing or trainer text or a battle appears, it advances dialogue and auto-fights with the remembered move (A,A; B on switch prompts), then replans and continues. Built for trainer gauntlets like Route 25 to Bill's house and Nugget Bridge. Stops on low HP so the agent can heal.

effectiveness: medium
"""
