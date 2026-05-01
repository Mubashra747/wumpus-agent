from backend.logic.cnf import negate

def resolve(ci, cj):
    resolvents = []

    for di in ci:
        for dj in cj:
            if di == negate(dj):
                new_clause = (ci - {di}) | (cj - {dj})
                resolvents.append(frozenset(new_clause))

    return resolvents


def resolution(kb, query):
    inference_steps = 0

    clauses = set(frozenset(c) for c in kb)

    # add negation of query
    clauses.add(frozenset([negate(query)]))

    while True:
        new = set()
        pairs = [(c1, c2) for c1 in clauses for c2 in clauses if c1 != c2]

        for ci, cj in pairs:
            inference_steps += 1

            resolvents = resolve(ci, cj)

            if frozenset() in resolvents:
                return True, inference_steps

            new.update(resolvents)

        # if nothing new is generated
        if new.issubset(clauses):
            return False, inference_steps

        clauses.update(new)