
def is_variable(x):
    return isinstance(x, str) and x[0].islower()


def occurs_check(var, term, subst):
    term = substitute(term, subst)

    if var == term:
        return True

    if isinstance(term, tuple):
        return any(occurs_check(var, arg, subst) for arg in term[1:])

    return False


def substitute(term, subst):
    if isinstance(term, str):
        while term in subst:
            term = subst[term]
        return term

    if isinstance(term, tuple):
        return (term[0],) + tuple(
            substitute(arg, subst) for arg in term[1:]
        )

    return term


def unify(x, y, subst):
    x = substitute(x, subst)
    y = substitute(y, subst)

    if x == y:
        return subst

    if is_variable(x):
        if occurs_check(x, y, subst):
            return None
        subst[x] = y
        return subst

    if is_variable(y):
        if occurs_check(y, x, subst):
            return None
        subst[y] = x
        return subst

    if isinstance(x, tuple) and isinstance(y, tuple):
        if x[0] != y[0] or len(x) != len(y):
            return None

        for a, b in zip(x[1:], y[1:]):
            subst = unify(a, b, subst)

            if subst is None:
                return None

        return subst

    return None


# Main program
print("UNIFICATION IN FIRST ORDER LOGIC")

# Example: Eats(x, Apple) and Eats(Riya, y)
expr1 = ("Eats", "x", "Apple")
expr2 = ("Eats", "Riya", "y")

print("\nExpression 1:", expr1)
print("Expression 2:", expr2)

result = unify(expr1, expr2, {})

if result is None:
    print("\nUnification Failed!")
else:
    print("\nUnification Successful!")
    print("Substitution:", result)
    print("Unified Expression:", substitute(expr1, result))
