
# Vacuum Cleaner Agent - Goal Based

def goal_test(state):
    if state["A"] == "CLEAN" and state["B"] == "CLEAN":
        return True
    return False


def vacuum_cleaner():
    print("GOAL BASED VACUUM CLEANER AGENT")

    location = input("Enter vacuum location (A/B): ").upper()

    if location not in ["A", "B"]:
        print("Invalid location!")
        return

    state = {}

    state["A"] = input("Enter status of Room A (DIRTY/CLEAN): ").upper()
    state["B"] = input("Enter status of Room B (DIRTY/CLEAN): ").upper()

    if state["A"] not in ["DIRTY", "CLEAN"] or state["B"] not in ["DIRTY", "CLEAN"]:
        print("Invalid room status!")
        return

    print("\nInitial State:", state)
    print("Vacuum Location:", location)

    while not goal_test(state):

        print("\nObserving Current State...")

        if location == "A" and state["A"] == "DIRTY":
            action = "PICK UP DUST"
            state["A"] = "CLEAN"

        elif location == "B" and state["B"] == "DIRTY":
            action = "PICK UP DUST"
            state["B"] = "CLEAN"

        elif location == "A" and state["A"] == "CLEAN":
            action = "MOVE RIGHT"
            location = "B"

        elif location == "B" and state["B"] == "CLEAN":
            action = "MOVE LEFT"
            location = "A"

        print("Action:", action)
        print("Room A:", state["A"])
        print("Room B:", state["B"])
        print("Vacuum Location:", location)

    print("\nGoal Achieved!")
    print("Both rooms are CLEAN.")


vacuum_cleaner()
