
# Knowledge Base using Propositional Logic
# Checking whether a Query is Entailed

from itertools import product


# Evaluate a logical expression
def evaluate(expression, model):
    return bool(eval(expression, {"__builtins__": {}}, model))


# Check entailment using truth table
def check_entailment(symbols, knowledge_base, query):

    models_found = 0
    entailment = True

    print("\nTRUTH TABLE")
    print("-" * 60)

    print(" ".join(symbols), "| KB | Query")
    print("-" * 60)

    for values in product([False, True], repeat=len(symbols)):

        model = dict(zip(symbols, values))

        # Check whether all KB statements are true
        kb_true = all(
            evaluate(statement, model)
            for statement in knowledge_base
        )

        query_true = evaluate(query, model)

        print(
            " ".join(str(model[s])[0] for s in symbols),
            "|", kb_true, "|", query_true
        )

        # Consider only models satisfying the KB
        if kb_true:
            models_found += 1

            if not query_true:
                entailment = False

    print("-" * 60)

    if models_found == 0:
        print("Knowledge Base is inconsistent.")
    elif entailment:
        print("Knowledge Base ENTAILS the query.")
    else:
        print("Knowledge Base DOES NOT ENTAIL the query.")


# Main program
print("PROPOSITIONAL LOGIC - KNOWLEDGE BASE")

n = int(input("Enter number of propositions: "))

symbols = input(
    "Enter proposition symbols separated by spaces: "
).split()

if n != len(symbols) or len(set(symbols)) != n:
    print("Invalid proposition symbols!")
    raise SystemExit

knowledge_base = []

m = int(input("Enter number of statements in KB: "))

print("\nEnter KB statements:")
print("Use 'not', 'and', 'or' for logical operators.")

for i in range(m):
    statement = input("Statement " + str(i + 1) + ": ")
    knowledge_base.append(statement)

query = input("\nEnter query: ")

# Validate expressions
try:
    for values in product([False, True], repeat=n):
        model = dict(zip(symbols, values))

        for statement in knowledge_base:
            evaluate(statement, model)

        evaluate(query, model)

except Exception as error:
    print("Invalid logical expression:", error)
    raise SystemExit

print("\nKnowledge Base:", knowledge_base)
print("Query:", query)

check_entailment(symbols, knowledge_base, query)
