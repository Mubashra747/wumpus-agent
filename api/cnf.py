"""
CNF utilities for Wumpus Agent
"""

def negate(literal):
    if literal.startswith("~"):
        return literal[1:]
    return "~" + literal


def biconditional_to_cnf(A, neighbors):
    """
    A <=> (B ∨ C ∨ D)

    CNF:
    (~A ∨ B ∨ C ∨ D)
    (~B ∨ A)
    (~C ∨ A)
    ...
    """

    clauses = []

    # (~A ∨ B ∨ C ∨ D)
    clauses.append(set([f"~{A}"] + neighbors))

    # (~B ∨ A), (~C ∨ A), ...
    for n in neighbors:
        clauses.append({negate(n), A})

    return clauses
