
# Vacuum Cleaner Agent - Simple Reflex

def goal_test(state):
    if state["A"] == "CLEAN" and state["B"] == "CLEAN":
        return True
    else:
        return False


def vacuum_cleaner():
    print("SIMPLE REFLEX VACUUM CLEANER AGENT")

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

        # Observe current percept
        current_location = location
        current_status = state[location]

        print("\nCurrent Percept:")
        print("Location:", current_location)
        print("Status:", current_status)

        # Apply simple reflex rules
        if current_status == "DIRTY":
            action = "PICK UP DUST"
            state[location] = "CLEAN"

        elif current_location == "A" and current_status == "CLEAN":
            action = "MOVE RIGHT"
            location = "B"

        elif current_location == "B" and current_status == "CLEAN":
            action = "MOVE LEFT"
            location = "A"

        print("Action:", action)
        print("Room A:", state["A"])
        print("Room B:", state["B"])
        print("Vacuum Location:", location)

    print("\nGoal Achieved!")
    print("Both rooms are CLEAN.")


vacuum_cleaner()
