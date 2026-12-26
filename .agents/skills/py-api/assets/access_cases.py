"""Example inputs for a read in workspace 5."""

CASES = [
    ("anonymous", None, 401),
    ("no grants", frozenset(), 403),
    ("wrong scope", frozenset({(5, "revision.write")}), 403),
    (
        "mixed memberships",
        frozenset({(5, "revision.write"), (6, "revision.read")}),
        403,
    ),
    ("reader", frozenset({(5, "revision.read")}), 200),
]
