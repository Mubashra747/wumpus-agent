# Knowledge Base for Wumpus Agent (CNF clauses storage)

KB = []  # list of clauses (each clause is a set of literals)


def reset_kb():
    """
    Clears the entire knowledge base.
    """
    global KB
    KB = []


def add_clause(clause):
    """
    Adds a clause to the KB.

    Args:
        clause (iterable): Example ["~P_1_2", "W_1_3"]

    Each clause is stored as a set of literals.
    """
    global KB

    clause_set = set(clause)

    # Avoid adding duplicate clauses
    if clause_set not in KB:
        KB.append(clause_set)


def get_kb():
    """
    Returns a copy of the knowledge base.
    """
    return KB.copy()


def print_kb():
    """
    Debug helper: prints all clauses in KB.
    """
    print("\n--- Knowledge Base ---")
    for i, clause in enumerate(KB):
        print(f"{i}: {clause}")
    print("----------------------\n")