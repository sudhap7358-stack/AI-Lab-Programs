

def is_variable(x):
    return isinstance(x, str) and x[0].islower()


def substitute(term, subst):
    if isinstance(term, str):
        while term in subst:
            term = subst[term]
        return term

    if isinstance(term, tuple):
        return tuple(substitute(t, subst) for t in term)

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

    if isinstance(x, tuple) and isinstance(y, tuple):
        if len(x) != len(y):
            return None

        for a, b in zip(x, y):
            subst = unify(a, b, subst)

            if subst is None:
                return None

        return subst

    return None


# Match all premises of a rule with known facts
def match_all(premises, facts, subst):
    if not premises:
        return [subst]

    first = substitute(premises[0], subst)
    results = []

    for fact in facts:
        new_subst = unify(first, fact, subst.copy())

        if new_subst is not None:
            results.extend(
                match_all(premises[1:], facts, new_subst)
            )

    return results


# Forward Chaining Algorithm
def forward_chaining(kb, query):

    facts = set(kb["facts"])
    rules = kb["rules"]

    print("\nInitial Knowledge Base:")
    for fact in facts:
        print(fact)

    while True:
        new_facts = set()

        for premises, conclusion in rules:

            substitutions = match_all(
                premises, facts, {}
            )

            for subst in substitutions:
                inferred = substitute(conclusion, subst)

                if inferred not in facts:
                    new_facts.add(inferred)

        if not new_facts:
            break

        print("\nNew Facts Inferred:")
        for fact in new_facts:
            print(fact)

        facts.update(new_facts)

        if query in facts:
            print("\nQuery Proved:", query)
            return True

    if query in facts:
        print("\nQuery Proved:", query)
        return True
    else:
        print("\nQuery Cannot Be Proved:", query)
        return False


# Main Program
print("FIRST ORDER LOGIC - FORWARD CHAINING")

# Knowledge Base
kb = {

    
    "facts": {
        ("American", "Robert"),
        ("Owns", "A", "T1"),
        ("Missile", "T1"),
        ("Enemy", "A", "America")
    },

    # FOL Rules
    "rules": [

        
        (
            [
                ("American", "x"),
                ("Weapon", "y"),
                ("Sells", "x", "y", "z"),
                ("Hostile", "z")
            ],
            ("Criminal", "x")
        ),

        # Missile(x) AND Owns(A,x) -> Sells(Robert,x,A)
        (
            [
                ("Missile", "x"),
                ("Owns", "A", "x")
            ],
            ("Sells", "Robert", "x", "A")
        ),

        # Missile(x) -> Weapon(x)
        (
            [("Missile", "x")],
            ("Weapon", "x")
        ),

        # Enemy(x,America) -> Hostile(x)
        (
            [("Enemy", "x", "America")],
            ("Hostile", "x")
        )
    ]
}

# Query to prove
query = ("Criminal", "Robert")

# Execute Forward Chaining
forward_chaining(kb, query)
