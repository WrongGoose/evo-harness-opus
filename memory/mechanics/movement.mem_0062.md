# Planner run_code: use string keys for JSON output

When printing planner results with json.dumps in run_code, tuple dict keys raise an error. Convert coordinates to strings like '15,3' first. The reachable-warps list returns tuples, which are fine as list values.
