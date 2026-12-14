"""plan_walk_to_target_or_edge

Plan and walk to a target tile or a map edge. LIMITATION: treats CUT trees as walls. If it returns empty or unreachable (e.g. Cerulean south area to the east edge), the route is likely gated by a cuttable tree. Call plan_path_through_cut_trees instead of hand-tracing grid rows.

effectiveness: low
"""
