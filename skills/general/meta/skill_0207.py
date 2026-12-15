"""failed_move_is_edge_not_cell

A failed move is an edge, not a cell. Probes interrupted by a wild battle (coordinates unchanged while in battle context) are NOT evidence of a blocked edge. Re-probe from the overworld with probe_edge_once_then_commit. On VR1F, (6,9)->(6,8) is a confirmed elevation edge.

effectiveness: high
"""
