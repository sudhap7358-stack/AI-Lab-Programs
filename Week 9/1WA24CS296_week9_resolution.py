
# Resolution in First Order Logic

def is_variable(x):
    return isinstance(x, str) and x[0].islower()


def substitute(term, subst):
    while term in subst:
        term = subst[term]
    return term


def unify(x, y, subst):
    x = substitute(x, subst)
    y = substitute(y, subst)

    if x == y:
        return subst

    if is_variable(x):
        subst[x] = y
        return subst

    if is_variable(y):
        subst[y] = x
        return subst

    return None


# Rename variables to avoid conflicts
def standardize(clause, suffix):
    mapping = {}

    for neg, pred, args in clause:
        for arg in args:
            if is_variable(arg):
                mapping[arg] = arg + "_" + str(suffix)

    return frozenset(
        (neg, pred, tuple(mapping.get(a, a) for a in args))
        for neg, pred, args in clause
    )


# Apply substitution to a clause
def apply_subst(clause, subst):
    return frozenset(
        (neg, pred, tuple(substitute(a, subst) for a in args))
        for neg, pred, args in clause
    )


# Resolution between two clauses
def resolve(c1, c2, count):
    c1 = standardize(c1, count)
    c2 = standardize(c2, count + 1)

    resolvents = []

    for l1 in c1:
        for l2 in c2:

            neg1, pred1, args1 = l1
            neg2, pred2, args2 = l2

            # Check complementary literals
            if neg1 != neg2 and pred1 == pred2:
                if len(args1) != len(args2):
                    continue

                subst = {}

                for a, b in zip(args1, args2):
                    subst = unify(a, b, subst)

                    if subst is None:
                        break

                if subst is not None:

                    remaining = (
                        (c1 - {l1}) | (c2 - {l2})
                    )

                    resolvent = apply_subst(
                        remaining, subst
                    )

                    resolvents.append(resolvent)

    return resolvents


# Display clauses
def show_clause(clause):
    if not clause:
        return "{}"

    parts = []

    for neg, pred, args in sorted(clause):
        sign = "~" if neg else ""
        parts.append(
            sign + pred + "(" + ", ".join(args) + ")"
        )

    return " OR ".join(parts)


# Resolution algorithm
def resolution(kb, query):

    clauses = list(kb)

    # Negate the query
    neg_query = frozenset({
        (True, query[1], query[2])
    })

    clauses.append(neg_query)

    print("\nInitial Clauses:")
    for c in clauses:
        print(show_clause(c))

    print("\nNegated Query:", show_clause(neg_query))

    # Set of support
    support = [neg_query]

    count = 1

    while support:

        current = support.pop(0)

        for clause in clauses:

            if current == clause:
                continue

            results = resolve(current, clause, count)
            count += 2

            for new_clause in results:

                if new_clause not in clauses:

                    print("\nResolvent:",
                          show_clause(new_clause))

                    if not new_clause:
                        print("\nEmpty Clause {} Derived!")
                        print("Query Successfully Proved!")
                        return True

                    clauses.append(new_clause)
                    support.append(new_clause)

    print("\nResolution Failed!")
    print("Query could not be proved.")

    return False


# Main Program
print("FIRST ORDER LOGIC - RESOLUTION")

# Knowledge Base in CNF
kb = [

    # ~food(x) OR likes(John,x)
    frozenset({
        (True, "food", ("x",)),
        (False, "likes", ("John", "x"))
    }),

    # food(Apple)
    frozenset({
        (False, "food", ("Apple",))
    }),

    # food(Vegetables)
    frozenset({
        (False, "food", ("Vegetables",))
    }),

    # ~eats(y,z) OR killed(y) OR food(z)
    frozenset({
        (True, "eats", ("y", "z")),
        (False, "killed", ("y",)),
        (False, "food", ("z",))
    }),

    # eats(Anil,Peanuts)
    frozenset({
        (False, "eats", ("Anil", "Peanuts"))
    }),

    # alive(Anil)
    frozenset({
        (False, "alive", ("Anil",))
    }),

    # ~eats(Anil,w) OR eats(Harry,w)
    frozenset({
        (True, "eats", ("Anil", "w")),
        (False, "eats", ("Harry", "w"))
    }),

    # killed(g) OR alive(g)
    frozenset({
        (False, "killed", ("g",)),
        (False, "alive", ("g",))
    }),

    # ~alive(k) OR ~killed(k)
    frozenset({
        (True, "alive", ("k",)),
        (True, "killed", ("k",))
    })
]

# Query to prove
query = (False, "likes", ("John", "Peanuts"))

# Execute Resolution
resolution(kb, query)
